#!/usr/bin/env python3
"""Generate a catalogue photo for every spare part with free Hugging Face image models.

Run on any computer with internet (not needed on the web server):
    pip install gradio_client pillow
    python tools/generate_images.py              # all parts that have no image yet
    python tools/generate_images.py --only fermator-track-roller,gate-lock-o
    python tools/generate_images.py --redo fermator-d-lock   # regenerate one you didn't like

Optional, for a bigger free daily quota: create a free read token at
https://huggingface.co/settings/tokens and set it in your own terminal (never share it):
    export HF_TOKEN=hf_xxx        (Windows: set HF_TOKEN=hf_xxx)

Output: img/parts/<id>.webp (800x800, white background) and js/images.js, which the site reads.
Check every image against the real part before publishing; regenerate any that look wrong.
"""
import argparse, json, os, re, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "img" / "parts"
SPACES = ["mcp-tools/Qwen-Image-Fast", "evalstate/flux1_schnell"]

STYLE = ("Professional e-commerce catalogue product photograph, single object centred, three-quarter view, "
         "isolated on a seamless pure white background, soft even studio lighting, subtle contact shadow, "
         "sharp focus, realistic materials, no text, no logo, no watermark, no hands, no people.")

# Most specific first. Each describes what the real lift part looks like.
DESCRIBE = [
 (r"escalator step roller", "an escalator step roller: solid polyurethane wheel about 70 mm diameter and 25 mm wide on a steel ball bearing"),
 (r"handrail roller", "an escalator handrail drive roller: wide rubber-tyred wheel with a sealed bearing"),
 (r"6301 roller", "a small elevator door roller: white nylon wheel moulded around a 6301 ball bearing"),
 (r"eccentric roller", "an elevator door eccentric (up-thrust) roller: small polyurethane wheel on a ball bearing with an offset threaded steel stud and hex nut for adjustment"),
 (r"track roller|sill roller|bottom roller", "an elevator door hanger track roller: round polyurethane tyre about 60 mm diameter on a sealed steel ball bearing, with a threaded steel axle stud and hex nut"),
 (r"rope roller|rope pulley|car rope pulley", "an elevator door rope pulley: grooved polyamide pulley wheel with a centre ball bearing and a short steel axle"),
 (r"gate lock roller", "an elevator landing door lock roller: small rubber roller on a ball bearing with a threaded steel pin"),
 (r"osg rubber roller|osg roller", "an elevator overspeed governor tension roller: grooved rubber-lined pulley wheel with a steel bearing hub"),
 (r"idle pulley|belt reduction pulley|belt pulley|hanger pulley", "an elevator door operator idler pulley: toothed timing-belt pulley in grey plastic with a bearing and mounting bolt"),
 (r"motor pulley", "an elevator door motor timing pulley: black toothed belt pulley with a bored hub and keyway/set screw"),
 (r"diverter pulley", "an elevator diverter sheave: large cast iron grooved pulley wheel with spokes and a central bearing hub, painted yellow"),
 (r"osg double groove", "an elevator overspeed governor with a double-groove cast sheave, yellow painted, mounted on a steel base frame with a centrifugal flyweight mechanism"),
 (r"\bosg\b", "an elevator overspeed governor: grooved cast iron sheave about 200 mm diameter with centrifugal flyweights, mounted on a grey painted steel base with a trip switch"),
 (r"oil tank", "an elevator counterweight guide rail oil can collector: small white plastic oil tank with a felt wick holder and mounting bracket"),
 (r"buffer spring", "an elevator pit buffer: heavy coil spring in black steel welded to a square steel base plate"),
 (r"buffer rubber", "a small black rubber buffer stopper for an elevator door with a threaded mounting stud"),
 (r"belt m5|belt m8|belt m5-htd|belt m5-eagle", "a roll of black rubber elevator door timing belt with fine teeth, steel reinforced"),
 (r"v-belt", "a black rubber V-belt loop"),
 (r"belt lock|belt tightening knob", "an elevator door belt clamp: black zinc-plated steel bracket with screws that clamps a toothed timing belt to the door hanger"),
 (r"d-lock rod", "an elevator door D-lock release rod: bent steel wire rod with a black plastic end and a small bracket"),
 (r"d-lock", "an elevator landing door interlock (D-lock): steel and plastic lock body with a hook latch and electrical contact, zinc plated"),
 (r"auto door key", "an elevator landing door triangular emergency release key: T-shaped metal key with a triangular socket"),
 (r"coupler knife|coupler", "an elevator car door coupler (clutch): black steel two-vane assembly with pivot links and rollers that engages the landing door lock"),
 (r"coupler (spacer|centre|center|security)|retainer pad", "a small black moulded plastic pad used in an elevator door coupler"),
 (r"coupler lock clamp|coupler hammer|lock stopper|spring catcher|security retainer", "a small zinc-plated pressed steel elevator door lock component with holes and a bent tab"),
 (r"auto door cam|r\. cam set", "an elevator retiring cam (door cam) assembly: long zinc-plated steel cam plate with linkage arms and a small motor or solenoid"),
 (r"cam coil", "an elevator retiring cam solenoid coil: cylindrical copper coil wrapped in brown insulating tape with a label"),
 (r"mechanical lock", "an elevator landing door mechanical lock assembly: zinc-plated steel plate with a hook latch, roller and spring"),
 (r"gate lock", "an elevator collapsible gate lock assembly: vertical steel rod mechanism with a lever arm and an electrical contact box on a base plate"),
 (r"contact switch", "an elevator door contact switch: clear polycarbonate switch body with silver contacts and a black plastic contact blade (bridge)"),
 (r"limit switch|cntd|schmersal|honeywell", "an industrial roller-lever limit switch: metal body with a pivoting arm and a black rubber roller"),
 (r"scissor switch|safety switch|cargate switch|element switch|cargate bracket", "an elevator shaft safety switch: zinc-plated steel box with a lever arm and roller"),
 (r"reed switch|bi-stable", "an elevator magnetic reed switch: plastic cylindrical sensor body with a two-core cable"),
 (r"photoelectric", "an orange U-shaped (fork) photoelectric slot sensor with a grey cable"),
 (r"weco door sensor", "an elevator light curtain door sensor: two long slim black aluminium sensor bars with cables"),
 (r"fireman", "an elevator fireman's switch box: red steel box with a 'break glass' window and a key switch"),
 (r"emergency alarm", "an elevator emergency alarm bell unit: stainless steel speaker grille box with battery"),
 (r"junction box|inspection", "an elevator car-top inspection box: yellow and black steel enclosure with red emergency stop, push buttons and sockets"),
 (r"pit switch", "an elevator pit stop switch: yellow box with a red mushroom emergency stop button"),
 (r"auto attendant lock", "a small chrome key switch lock with two keys"),
 (r"hooter", "a black cylindrical electronic hooter siren with mounting bracket"),
 (r"speaker", "a 4 inch round loudspeaker with gold coloured frame"),
 (r"door announcer", "a small beige wall-mounted voice announcer box with a speaker grille"),
 (r"magnet tray|reed patta|reed patti|limit patta|j bolt patta|magnet patta|pencil reed bracket", "an elevator shaft mounting bracket: slotted zinc-plated steel strip with bolts"),
 (r"^magnet", "a rectangular black ferrite magnet block"),
 (r"lamp grill", "an elevator pit lamp protective wire cage"),
 (r"trunking", "a length of grey PVC cable trunking with lid"),
 (r"travelling cable|traveling cable", "a coil of flat or round black elevator travelling cable with multicoloured cores visible at the end"),
 (r"round cable|telephone cable|wire bundle|ribbon wire", "a coil of electrical cable"),
 (r"cable hanger", "an orange moulded PVC elevator travelling cable hanger with slots"),
 (r"ms flat cable hanger", "a bent zinc-plated steel flat cable hanger bracket"),
 (r"forged clip|guide clip", "elevator guide rail clips: forged steel rail clamp with bolt and nut"),
 (r"anchor fastener", "a zinc-plated steel anchor fastener bolt with sleeve, nut and washer"),
 (r"rope sturdy clamp", "an orange painted elevator rope clamp block with bolts"),
 (r"bulldog clip", "galvanised wire rope bulldog grips (U-bolt clips) in several sizes"),
 (r"i-bolt thimble", "an elevator rope termination: threaded steel rod with an eye and a compression spring"),
 (r"thimble", "a galvanised steel wire rope thimble"),
 (r"wire rope", "a coil of steel wire rope"),
 (r"machine rubber pad", "a thick black rubber anti-vibration pad with mounting holes"),
 (r"counterweight shoe liner|liner", "an elevator guide shoe liner (gib): moulded nylon U-channel insert"),
 (r"guide shoe|counterweight shoe|car shoe", "an elevator sliding guide shoe: cast steel holder with a nylon liner channel that runs on the T-guide rail"),
 (r"door shoe|door spacer|gate shoe|door shoe cap|door shoe core", "an elevator door sill guide shoe (door gib): moulded nylon slider block with a steel mounting plate and screw"),
 (r"bottom sill", "an extruded aluminium elevator door sill with grooves"),
 (r"landing header|car header", "an elevator automatic door hanger header: long steel track with hanger plates, rollers and drive belt"),
 (r"door drive|drive motor|drive and motor|drive & motor", "an elevator door operator drive: small electric motor with a gearbox and an electronic control board"),
 (r"induction motor|pm motor", "a small elevator door operator electric motor with a pulley"),
 (r"encoder", "a small rotary encoder with a cable and connector"),
 (r"co door|tc door|glass door", "an elevator automatic door panel in brushed stainless steel"),
 (r"hanger bolt|door hanger bolt|car hanger bolt|landing hanger bolt|arm link", "an elevator door hanger bolt: threaded steel bolt with an eccentric head and nuts"),
 (r"hanger clip|retainer clamp|spring clamp", "a small zinc-plated pressed steel clip for an elevator door hanger"),
 (r"rope lock pin", "a short brass-plated steel pin"),
 (r"re-closing spring|spring", "an elevator door closing tension spring with hook ends"),
 (r"pu bolt cap|pu stopper|double mould bush", "a small white polyurethane bush or stopper"),
 (r"blower grill|fan grill", "a black plastic ventilation fan grille cover"),
 (r"blower", "a cross-flow tangential blower fan for an elevator car roof"),
 (r"fan", "a 12 inch axial ventilation fan with a wire guard"),
 (r"ms bearing", "a steel ball bearing roller wheel for a collapsible gate"),
 (r"door handle", "a blue powder-coated steel pull handle"),
 (r"^roller$", "a collapsible gate track roller: grooved steel wheel with a vertical bolt"),
]

def describe(p):
    n = f"{p['name']} {p['variant']}".lower().strip()
    for pat, d in DESCRIBE:
        if re.search(pat, n):
            return d
    return f"an elevator spare part: {p['name']}"

def prompt(p):
    if p.get("_prompt"): return p["_prompt"]
    extra = f" Variant: {p['variant']}." if p["variant"] else ""
    return f"{STYLE} Subject: {describe(p)}.{extra}"

def write_manifest():
    ids = sorted(f.stem for f in OUT.glob("*.webp"))
    (ROOT / "js" / "images.js").write_text(
        "/* Written by tools/generate_images.py */\nwindow.PART_IMAGES = " + json.dumps(ids) + ";\n")
    return len(ids)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="", help="comma-separated part ids")
    ap.add_argument("--redo", default="", help="comma-separated part ids to regenerate")
    ap.add_argument("--dry", action="store_true", help="print prompts only")
    ap.add_argument("--groups", action="store_true", help="one photo per look-alike group (77 images, see tools/types.json) instead of one per part")
    a = ap.parse_args()
    parts = json.loads((ROOT / "tools" / "parts.json").read_text())
    if a.groups:
        types = json.loads((ROOT / "tools" / "types.json").read_text())
        parts = [{"id": k, "name": v["desc"], "variant": "", "_prompt": v["prompt"]} for k, v in types.items()]
    want = set(filter(None, (a.only + "," + a.redo).split(",")))
    redo = set(filter(None, a.redo.split(",")))
    OUT.mkdir(parents=True, exist_ok=True)
    todo = [p for p in parts if (not want or p["id"] in want) and (p["id"] in redo or not (OUT / f"{p['id']}.webp").exists())]
    if a.dry:
        for p in todo: print(p["id"], "\n  ", prompt(p))
        write_manifest()
        return
    from gradio_client import Client
    from PIL import Image
    token = os.environ.get("HF_TOKEN")
    client, space = None, None
    for s in SPACES:
        try:
            client = Client(s, hf_token=token) if token else Client(s); space = s; break
        except Exception as e:
            print("Could not open", s, e)
    if not client: sys.exit("No image Space reachable.")
    info = client.view_api(return_format="dict", print_info=False)["named_endpoints"]
    api = next(iter(info)); names = {x["parameter_name"] for x in info[api]["parameters"]}
    def args_for(p):
        cand = {"prompt": prompt(p), "seed": 42, "randomize_seed": False, "aspect_ratio": "1:1",
                "width": 768, "height": 768}
        return {k: v for k, v in cand.items() if k in names}
    print(f"Using {space} {api}. {len(todo)} images to make.")
    for i, p in enumerate(todo, 1):
        for attempt in range(3):
            try:
                res = client.predict(api_name=api, **args_for(p))
                path = res[0] if isinstance(res, (list, tuple)) else res
                if isinstance(path, dict): path = path.get("path") or path.get("url")
                im = Image.open(path).convert("RGB"); im.thumbnail((800, 800))
                im.save(OUT / f"{p['id']}.webp", "WEBP", quality=84)
                print(f"[{i}/{len(todo)}] {p['id']}"); break
            except Exception as e:
                msg = str(e); print(f"  retry {p['id']}: {msg[:160]}")
                if "quota" in msg.lower():
                    write_manifest(); sys.exit("Free GPU quota used up for now. Run again later (or set HF_TOKEN); finished images are kept.")
                time.sleep(8)
    print("Images listed in js/images.js:", write_manifest())

if __name__ == "__main__":
    main()
