import cv2, json, glob, sys, time, numpy as np, os
tiles = json.load(open("tiles.json")); A = json.load(open("assign.json")); files = sorted(glob.glob("p-*.jpg"))
MODEL = os.environ.get("SR", "edsr"); OUT = os.environ.get("OUT", "/home/claude/site/img/parts/pdf")
sr = cv2.dnn_superres.DnnSuperResImpl_create(); sr.readModel(f"/home/claude/sr/{MODEL.upper()}_x4.pb"); sr.setModel(MODEL, 4)
os.makedirs(OUT, exist_ok=True); os.makedirs("crops", exist_ok=True)
pages = {}
only = sys.argv[1:]
SHARD = os.environ.get("SHARD")
for pid, ti in sorted(A.items()):
    if only and pid not in only: continue
    if SHARD and __import__("zlib").crc32(pid.encode()) % 2 != int(SHARD): continue
    if os.path.exists(f"{OUT}/{pid}.webp") and os.environ.get("SKIP"): continue
    t = tiles[ti]; p = t["page"]
    if p not in pages: pages[p] = cv2.imread(files[p - 2])
    im = pages[p]; x, y, w, h = t["box"]; ins = max(10, int(0.035 * min(w, h))) + (34 if pid == "fermator-belt-m5-eagle" else 0)
    c = im[y + ins: y + h - ins, x + ins: x + w - ins]
    g = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY); ys, xs = np.where(g < 238)
    if len(xs): c = c[max(0, ys.min() - 4): ys.max() + 5, max(0, xs.min() - 4): xs.max() + 5]
    hh, ww = c.shape[:2]; s = max(hh, ww); pad = int(s * 0.08)
    sq = np.full((s + 2 * pad, s + 2 * pad, 3), 255, np.uint8)
    sq[pad + (s - hh) // 2: pad + (s - hh) // 2 + hh, pad + (s - ww) // 2: pad + (s - ww) // 2 + ww] = c
    cv2.imwrite(f"crops/{pid}.png", sq)
    up = sr.upsample(sq)
    up = cv2.resize(up, (720, 720), interpolation=cv2.INTER_AREA)
    up = cv2.detailEnhance(up, sigma_s=4, sigma_r=0.08) if False else up
    cv2.imwrite(f"{OUT}/{pid}.webp", up, [cv2.IMWRITE_WEBP_QUALITY, 88])
print("ok")
