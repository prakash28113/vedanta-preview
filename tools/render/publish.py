"""Convert finished renders to catalogue photos: tight square crop around the part, white background, WebP,
then list available groups in js/images.js."""
import glob, json, os
from PIL import Image, ImageChops
SITE = "/home/claude/site"
os.makedirs(f"{SITE}/img/parts", exist_ok=True)
done = []
for f in sorted(glob.glob("/home/claude/render/out/*.png")):
    k = os.path.basename(f)[:-4]
    im = Image.open(f).convert("RGB")
    # find the part: pixels clearly darker than the background
    bg = Image.new("RGB", im.size, im.getpixel((5, 5)))
    diff = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 9 else 0)
    box = diff.getbbox() or (0, 0, *im.size)
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    side = max(box[2] - box[0], box[3] - box[1]) * 1.28
    side = min(max(side, 0.62 * min(im.size)), min(im.size))
    l = max(0, min(im.width - side, cx - side / 2)); t = max(0, min(im.height - side, cy - side / 2))
    im = im.crop((int(l), int(t), int(l + side), int(t + side))).resize((600, 600), Image.LANCZOS)
    im.save(f"{SITE}/img/parts/{k}.webp", "WEBP", quality=84, method=6)
    done.append(k)
existing = []
try:
    txt = open(f"{SITE}/js/images.js").read()
    existing = json.loads(txt[txt.index("["):txt.rindex("]") + 1])
except Exception:
    pass
ids = sorted(set(existing) | set(done))
open(f"{SITE}/js/images.js", "w").write("/* Groups or parts that have a photo in img/parts/<name>.webp */\nwindow.PART_IMAGES = " + json.dumps(ids) + ";\n")
print(len(done), "published:", " ".join(done))
