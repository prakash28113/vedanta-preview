"""Point each part at the image that matches the brochure."""
import json, re
SITE = "/home/claude/site"
# start from the original grouping each run
_t = json.load(open(f"{SITE}/tools/types.json"))
open(f"{SITE}/js/part-types.js", "w").write("window.PART_TYPE = " + json.dumps({p: k for k, v in _t.items() for p in v["parts"]}) + ";\n")
t = open(f"{SITE}/js/part-types.js").read(); m = json.loads(t[t.index("{"):t.rindex("}") + 1])
parts = {p["id"]: p for p in json.load(open(f"{SITE}/tools/parts.json"))}
WHITE = re.compile(r"sebiem|otis|ece|trio|e-shine|2sg-(track|eccentric)|bst-eccentric|car-eccentric|landing-eccentric|6301")
for pid, g in list(m.items()):
    n = (parts[pid]["name"] + " " + parts[pid]["variant"]).lower()
    if pid.startswith("other-door-kone") and "roller" in pid: m[pid] = "kone-roller"
    elif g in ("track-roller", "rope-roller", "eccentric-roller") and WHITE.search(pid): m[pid] = "rope-roller"
    elif g in ("eccentric-roller", "rope-roller"): m[pid] = "track-roller"
    elif g == "door-shoe":
        if "gate-shoe" in pid: m[pid] = "gate-shoe"
        elif re.search(r"cap|spacer|core", n): m[pid] = "shoe-cap"
    elif re.search(r"coupler-(spacer|centre|security)|coupler-hammer", pid): m[pid] = "coupler-pad"
    elif g == "d-lock" and not pid.startswith("fermator"): m[pid] = "d-lock-cast"
    elif pid in ("fermator-door-drive-vf5", "fermator-door-drive-24-v-dc", "fermator-door-drive"): m[pid] = "drive-controller"
    elif pid == "fermator-retainer-clamp": m[pid] = "retainer-clamp"
    elif pid == "fermator-spring-clamp": m[pid] = "spring-clamp"
    elif pid == "synergy-double-mould-bush": m[pid] = "double-mould-bush"
    elif pid == "fermator-belt-reduction-pulley": m[pid] = "belt-reduction-pulley"
    elif pid == "cables-ms-flat-cable-hanger": m[pid] = "ms-flat-cable-hanger"
    elif pid == "cables-ribbon-wire": m[pid] = "ribbon-wire"
    elif g == "contact-switch" and re.match(r"(johnson|selcom)", pid): m[pid] = "contact-switch-red"
open(f"{SITE}/js/part-types.js", "w").write("/* part id -> image group. Images in img/parts/<group>.webp */\nwindow.PART_TYPE = " + json.dumps(m) + ";\n")
import collections; c = collections.Counter(m.values()); print(len(c), "groups;", {k: c[k] for k in ["track-roller", "rope-roller", "kone-roller", "eccentric-roller", "door-shoe", "gate-shoe", "shoe-cap", "coupler-pad", "d-lock", "d-lock-cast", "drive-controller", "contact-switch-red"]})
