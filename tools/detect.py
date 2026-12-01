import cv2, numpy as np, glob, json
out = {}
for i, f in enumerate(sorted(glob.glob("p-*.jpg"))):
    page = i + 2
    im = cv2.imread(f); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    H, W = g.shape
    # frame lines are mid-grey thin lines; watermark is lighter grey big glyphs
    edges = cv2.Canny(g, 40, 120)
    edges = cv2.dilate(edges, np.ones((3, 3), np.uint8))
    cnts, hier = cv2.findContours(edges, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    boxes = []
    for c in cnts:
        x, y, w, h = cv2.boundingRect(c)
        if w < W * 0.09 or h < H * 0.05 or w > W * 0.5 or h > H * 0.2: continue
        area = cv2.contourArea(c)
        if area < 0.55 * w * h: continue          # must be a mostly-closed rectangle
        boxes.append([x, y, w, h])
    # remove nested duplicates: keep outer
    boxes.sort(key=lambda b: -b[2] * b[3]); keep = []
    for b in boxes:
        if any(b[0] >= k[0] - 6 and b[1] >= k[1] - 6 and b[0] + b[2] <= k[0] + k[2] + 6 and b[1] + b[3] <= k[1] + k[3] + 6 for k in keep): continue
        keep.append(b)
    # reading order: rows by y
    keep.sort(key=lambda b: (b[1] // 60, b[0]))
    rows = []
    for b in sorted(keep, key=lambda b: b[1]):
        if rows and abs(rows[-1][0][1] - b[1]) < H * 0.03: rows[-1].append(b)
        else: rows.append([b])
    keep = [b for r in rows for b in sorted(r, key=lambda b: b[0])]
    out[page] = keep
    vis = im.copy()
    for n, (x, y, w, h) in enumerate(keep):
        cv2.rectangle(vis, (x, y), (x + w, y + h), (0, 0, 255), 6); cv2.putText(vis, str(n), (x + 8, y + 50), 0, 1.6, (0, 0, 255), 4)
    cv2.imwrite(f"vis{page}.jpg", cv2.resize(vis, (W // 3, H // 3)))
json.dump(out, open("boxes.json", "w"))
print({k: len(v) for k, v in out.items()}, sum(len(v) for v in out.values()))
