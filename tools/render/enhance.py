"""Punch up renders: grey studio background -> pure white, stronger contrast/colour/sharpness, tight crop."""
import glob, os, json
from PIL import Image, ImageChops, ImageEnhance, ImageFilter, ImageOps
import numpy as np
SITE = "/home/claude/site"
for f in sorted(glob.glob("out/*.png")):
    k = os.path.basename(f)[:-4]
    im = Image.open(f).convert("RGB")
    a = np.asarray(im).astype(np.float32)
    h, w, _ = a.shape
    corners = np.concatenate([a[:40, :40].reshape(-1, 3), a[:40, -40:].reshape(-1, 3)])
    bg = np.percentile(corners, 60, axis=0)           # background (top corners, away from floor shadow)
    # levels: background -> white, deepen blacks slightly
    lo = 12.0
    a = (a - lo) / (bg - lo) * 255.0
    a = np.clip(a, 0, 255)
    # gentle S-curve for contrast
    x = a / 255.0
    x = x ** 1.35                                      # deepen midtones, keep white background white
    im = Image.fromarray((x * 255).astype(np.uint8))
    im = ImageEnhance.Color(im).enhance(1.45)
    im = ImageEnhance.Contrast(im).enhance(1.05)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=90, threshold=2))
    # crop around the part
    diff = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L").point(lambda v: 255 if v > 14 else 0)
    box = diff.getbbox() or (0, 0, w, h)
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    side = max(box[2] - box[0], box[3] - box[1]) * 1.22
    side = min(max(side, 0.55 * min(w, h)), min(w, h))
    l = max(0, min(w - side, cx - side / 2)); t = max(0, min(h - side, cy - side / 2))
    im = im.crop((int(l), int(t), int(l + side), int(t + side))).resize((600, 600), Image.LANCZOS)
    im.save(f"{SITE}/img/parts/{k}.webp", "WEBP", quality=86, method=6)
print("done")
