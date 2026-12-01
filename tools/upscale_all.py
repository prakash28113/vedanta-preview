import onnxruntime as ort, numpy as np, cv2, glob, os
s = ort.InferenceSession("/home/claude/sr/realesr.onnx", providers=["CPUExecutionProvider"])
OUT = "/home/claude/site/img/parts/pdf"
import sys
ONLY = sys.argv[1:]
for f in sorted(glob.glob("/home/claude/pdfimg/crops/*.png")):
    if ONLY and os.path.basename(f)[:-4] not in ONLY: continue
    pid = os.path.basename(f)[:-4]
    im = cv2.imread(f)
    h, w = im.shape[:2]
    if max(h, w) > 420: im = cv2.resize(im, (int(w * 420 / max(h, w)), int(h * 420 / max(h, w))), interpolation=cv2.INTER_AREA)
    x = im[:, :, ::-1].astype(np.float32) / 255
    o = s.run(None, {"input": x.transpose(2, 0, 1)[None]})[0][0].transpose(1, 2, 0)
    o = (np.clip(o, 0, 1) * 255).round().astype(np.uint8)[:, :, ::-1]
    o = cv2.resize(o, (600, 600), interpolation=cv2.INTER_AREA)
    cv2.imwrite(f"{OUT}/{pid}.webp", o, [cv2.IMWRITE_WEBP_QUALITY, 76])
print("done", len(glob.glob(OUT + "/*.webp")))
