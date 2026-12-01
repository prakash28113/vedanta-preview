import cv2, json, glob, re, difflib, pytesseract
boxes = json.load(open("boxes.json")); files = sorted(glob.glob("p-*.jpg"))
parts = json.load(open("/home/claude/site/tools/parts.json"))
PAGES = {2:["fermator"],3:["fermator"],4:["fermator"],5:["synergy"],6:["wittur","genesis"],7:["schindler","johnson","selcom"],
 8:["2sg","other-door"],9:["other-door","gate-lock","fan"],10:["electric"],11:["electric","cables"],12:["guide-clip","wire-rope","rcam"],
 13:["guide-shoe"],14:["switchgear","osg"],15:["rcam","collapsible"]}
grp = lambda pid: next(g for g in ["fermator","synergy","wittur","genesis","schindler","johnson","selcom","2sg","other-door","gate-lock","electric","cables","guide-clip","wire-rope","rcam","guide-shoe","switchgear","osg","collapsible","fan"] if pid.startswith(g+"-"))
norm = lambda s: re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()
tiles = []
for page, bl in boxes.items():
    im = cv2.imread(files[int(page) - 2]); H, W = im.shape[:2]
    for n, (x, y, w, h) in enumerate(bl):
        cap = im[y + h + 2: min(H, y + h + int(0.045 * H)), max(0, x - 40): min(W, x + w + 40)]
        txt = pytesseract.image_to_string(cap, config="--psm 6").replace("\n", " ").strip()
        tiles.append({"page": int(page), "n": n, "box": [x, y, w, h], "cap": txt})
for t in tiles:
    cands = [p for p in parts if grp(p["id"]) in PAGES[t["page"]]]
    sc = sorted(((difflib.SequenceMatcher(None, norm(t["cap"]), norm(p["name"] + " " + p["variant"])).ratio(), p["id"]) for p in cands), reverse=True)
    t["best"] = sc[:3]
json.dump(tiles, open("tiles.json", "w"), indent=0)
for t in tiles: print(t["page"], t["n"], repr(t["cap"][:40]), "->", t["best"][0][1], round(t["best"][0][0], 2))
