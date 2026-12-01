import json, re, difflib
import numpy as np
from scipy.optimize import linear_sum_assignment
tiles = json.load(open("tiles.json")); parts = json.load(open("/home/claude/site/tools/parts.json"))
exec(open("match.py").read().split("tiles = []")[0].split("boxes = json.load")[0])
PAGES = {2:["fermator"],3:["fermator"],4:["fermator"],5:["synergy"],6:["wittur","genesis"],7:["schindler","johnson","selcom"],8:["2sg","other-door"],9:["other-door","gate-lock","fan"],10:["electric"],11:["electric","cables"],12:["guide-clip","wire-rope","rcam"],13:["guide-shoe"],14:["switchgear","osg"],15:["rcam","collapsible"]}
G=["fermator","synergy","wittur","genesis","schindler","johnson","selcom","2sg","other-door","gate-lock","electric","cables","guide-clip","wire-rope","rcam","guide-shoe","switchgear","osg","collapsible","fan"]
grp=lambda pid: next(g for g in G if pid.startswith(g+"-"))
norm=lambda s: re.sub(r"[^a-z0-9]+"," ",s.lower()).strip()
S=np.zeros((len(tiles),len(parts)))
for i,t in enumerate(tiles):
    for j,p in enumerate(parts):
        if grp(p["id"]) in PAGES[t["page"]]:
            S[i,j]=difflib.SequenceMatcher(None,norm(t["cap"]),norm(p["name"]+" "+p["variant"])).ratio()
r,c=linear_sum_assignment(-S)
amap={}
for i,j in zip(r,c):
    if S[i,j]>0: amap[parts[j]["id"]]=(int(i),round(float(S[i,j]),2))
un=[p["id"] for p in parts if p["id"] not in amap]
low=sorted([(v[1],k,tiles[v[0]]["cap"][:35]) for k,v in amap.items() if v[1]<0.75])
json.dump({k:v[0] for k,v in amap.items()},open("assign.json","w"))
print(len(amap),"assigned; unassigned parts:",len(un)); print(un)
print("low:"); [print(x) for x in low]
