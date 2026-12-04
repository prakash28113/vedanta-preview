{
const {$, $$, esc, RM, GROUPS, watch} = window.VD;
/* Stock photos: Unsplash, free licence (commercial use, no attribution required). Change an id to swap a photo. */
const U = (id, w = 900) => `https://images.unsplash.com/photo-${id}?auto=format&fit=crop&w=${w}&q=72`;

/* ---------- hero slider ---------- */
const hero = $(".hero"), slides = $$(".slide"), thumbs = $("#thumbs");
thumbs.innerHTML = slides.map((s, i) => `<button class="th" role="tab" aria-selected="${!i}" aria-label="${esc(s.dataset.label)}"><img src="${s.dataset.thumb}" alt="" loading="lazy"><span>${esc(s.dataset.label)}</span><i></i></button>`).join("");
const ths = $$(".th");
let cur = 0, timer;
function go(i) {
 cur = (i + slides.length) % slides.length;
 slides.forEach((s, k) => { s.classList.toggle("on", k === cur); s.setAttribute("aria-hidden", k !== cur); if (k === cur || k === (cur + 1) % slides.length) s.querySelector("img").loading = "eager"; });
 ths.forEach((t, k) => { t.setAttribute("aria-selected", k === cur); const bar = t.querySelector("i"); bar.style.animation = "none"; void bar.offsetWidth; bar.style.animation = ""; });
}
const auto = () => { clearInterval(timer); if (!RM) timer = setInterval(() => go(cur + 1), 7000); };
$("#next").onclick = () => { go(cur + 1); auto(); }; $("#prev").onclick = () => { go(cur - 1); auto(); };
ths.forEach((t, k) => t.addEventListener("click", () => { go(k); auto(); }));
hero.addEventListener("mouseenter", () => { clearInterval(timer); hero.classList.add("paused"); });
hero.addEventListener("mouseleave", () => { hero.classList.remove("paused"); go(cur); auto(); });
let sx = null; hero.addEventListener("touchstart", e => sx = e.touches[0].clientX, {passive: true});
hero.addEventListener("touchend", e => { if (sx === null) return; const dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) { go(cur + (dx < 0 ? 1 : -1)); auto(); } sx = null; });
document.addEventListener("keydown", e => { if (e.target.closest("input,textarea")) return; const r = hero.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) return; if (e.key === "ArrowRight") { go(cur + 1); auto(); } if (e.key === "ArrowLeft") { go(cur - 1); auto(); } });
go(0); auto();

/* ---------- lifts & cranes showcase ---------- */
const LIFTS = [
 {t: "Passenger elevators", s: "Offices, apartments, hospitals", p: "Smooth, safe passenger lifts with custom cabin finishes, automatic doors and dependable controls.", f: ["Custom cabin finishes", "Automatic doors", "Installation & AMC"], img: "1645500863298-859a4df01554"},
 {t: "Residential lifts", s: "Villas and small buildings", p: "Compact home lifts sized to the shaft you have, with a quiet ride and an elegant cabin.", f: ["Compact shaft", "Glass or steel cabin", "Quiet ride"], img: "1719266076518-a382624987fb"},
 {t: "Goods lifts", s: "Factories, warehouses, godowns", p: "Heavy-duty material lifts built for daily loading, with strong platforms and safe gates.", f: ["Heavy-duty platform", "Collapsible or auto gates", "Built to your load"], img: "1698622543340-78e25a611a07"},
 {t: "Hydraulic lifts", s: "Goods and passenger", p: "Hydraulic lifts driven by cylinders and power packs that we design and manufacture in-house.", f: ["In-house cylinders", "Own power packs", "No machine room"], img: "1596711684682-2f3ea5d2d739"},
 {t: "Mechanical lifts", s: "Goods lifting machines", p: "Mechanical goods-lifting machines for sites where hydraulics aren't practical.", f: ["Rope or chain drive", "Simple maintenance", "Custom capacity"], img: "1684466198117-f589d2a4edde"},
 {t: "Gantry & overhead cranes", s: "Workshops and yards", p: "Gantry and overhead cranes fabricated in our works and erected on your site.", f: ["Fabricated in-house", "Workshop & yard use", "On-site erection"], img: "1722842895153-ba7bf9d53dfb"},
 {t: "Jib cranes", s: "Workstations and bays", p: "Pillar and wall-mounted jib cranes for fast lifting right where the work happens.", f: ["Pillar or wall-mounted", "Slewing arm", "Workstation lifting"], img: "1606836277487-3fc59b51683d"},
 {t: "Hoists & winches", s: "Plant and site use", p: "Chain hoists, motorised goods hoists and winch assemblies built for tough daily use.", f: ["Chain & wire-rope", "Motorised winches", "Plant & site use"], img: "1652837135986-d737901cc7d7"}
];
$("#stage").innerHTML = `<div class="prog" id="prog"></div>` + LIFTS.map((l, i) => `<div class="st${i ? "" : " on"}" role="tabpanel" id="lp${i}" aria-hidden="${!!i}"><img src="${U(l.img, 1600)}" alt="${esc(l.t)}"${i ? ' loading="lazy"' : ""}><div class="info"><span class="num">0${i + 1} / 0${LIFTS.length} · ${esc(l.s)}</span><h3>${esc(l.t)}</h3><p>${esc(l.p)}</p><div class="feats">${l.f.map(x => `<span>${esc(x)}</span>`).join("")}</div><div class="acts"><a class="btn gold" href="#enquiry" data-lift="${esc(l.t)}">Enquire about ${esc(l.t.toLowerCase())}</a><a class="btn glass" href="https://wa.me/917702001596?text=${encodeURIComponent("Hi Vedanta, I'd like to enquire about " + l.t.toLowerCase())}" target="_blank" rel="noopener">WhatsApp an engineer</a></div></div></div>`).join("");
$("#liftTabs").innerHTML = LIFTS.map((l, i) => `<button class="tab" role="tab" aria-selected="${!i}" aria-controls="lp${i}"><span class="n">0${i + 1}</span><img src="${U(l.img, 200)}" alt="" loading="lazy"><span><b>${esc(l.t)}</b><small>${esc(l.s)}</small></span><i aria-hidden="true">→</i></button>`).join("");
let li = 0, lt;
const tabs = $$(".tab"), sts = $$(".st"), prog = $("#prog");
function showLift(i, user) {
 li = (i + LIFTS.length) % LIFTS.length;
 sts.forEach((s, k) => { s.classList.toggle("on", k === li); s.setAttribute("aria-hidden", k !== li); });
 tabs.forEach((t, k) => t.setAttribute("aria-selected", k === li));
 if (user && innerWidth < 1000) tabs[li].scrollIntoView({block: "nearest", inline: "center", behavior: RM ? "auto" : "smooth"});
 prog.classList.remove("run"); void prog.offsetWidth; if (!RM && !paused) prog.classList.add("run");
}
let paused = false, inView = false;
const tick = () => { clearInterval(lt); if (!RM && !paused && inView) lt = setInterval(() => showLift(li + 1), 7000); };
tabs.forEach((t, k) => t.addEventListener("click", () => { showLift(k, true); tick(); }));
const showEl = $("#lifts .show-grid");
showEl.addEventListener("mouseenter", () => { paused = true; clearInterval(lt); prog.classList.remove("run"); });
showEl.addEventListener("mouseleave", () => { paused = false; showLift(li); tick(); });
new IntersectionObserver(es => { inView = es[0].isIntersecting; if (inView) { showLift(li); tick(); } else clearInterval(lt); }, {threshold: .35}).observe(showEl);
$("#liftTabs").addEventListener("keydown", e => { if (e.key === "ArrowDown" || e.key === "ArrowRight") { e.preventDefault(); showLift(li + 1, true); tabs[li].focus(); } if (e.key === "ArrowUp" || e.key === "ArrowLeft") { e.preventDefault(); showLift(li - 1, true); tabs[li].focus(); } });
$("#stage").addEventListener("click", e => { const a = e.target.closest("[data-lift]"); if (!a) return; const m = $("#enqForm textarea"); if (m && !m.value) m.value = `Enquiry about ${a.dataset.lift}: `; const r = $(`#topics input[value="${/crane|hoist/i.test(a.dataset.lift) ? "Crane" : "New lift"}"]`); if (r) r.checked = true; });

/* ---------- services gallery ---------- */
const SVC = [
 {t: "Lift installation", s: "New lifts", p: "Survey, design, supply and installation of goods, hydraulic and passenger lifts, commissioned and tested on site.", img: U("1547377528-536d6cd031ad", 1400)},
 {t: "Servicing & AMC", s: "Lifts", p: "Planned maintenance, breakdown call-outs and part replacement to keep every lift running safely.", img: U("1562654501-9a587e8638d8", 1400)},
 {t: "Cranes & hydraulic pumps", s: "Heavy lifting", p: "On-site repair and overhaul of heavy cranes, hydraulic pumps and power packs.", img: U("1776090188332-1bbad85e7ce3", 1400)},
 {t: "Engines & gearboxes", s: "Machinery", p: "All types of engines, gearboxes and hydraulic systems, stripped, rebuilt and tested.", img: U("1565377167263-d29b5ac85479", 1400)},
 {t: "Heavy generators", s: "Power", p: "Diesel generator servicing, overhaul and repair.", img: U("1523559094051-53bac879eb80", 1400)},
 {t: "Valves, pumps & bearings", s: "Plant care", p: "Industrial valves, vacuum pumps and plummer blocks reconditioned and replaced.", img: U("1745571479548-7e8c708c4eb0", 1400)}
];
$("#svc").innerHTML = SVC.map((s, i) => `<button class="sv${i ? "" : " on"}" aria-expanded="${!i}"><img src="${s.img}" alt="" loading="lazy"><span class="vt">${esc(s.t)}</span><span class="body"><small>${esc(s.s)}</small><h3>${esc(s.t)}</h3><p>${esc(s.p)}</p></span></button>`).join("");
$("#svc").addEventListener("click", e => { const a = e.target.closest(".sv"); if (!a) return; $$(".sv").forEach(x => { x.classList.toggle("on", x === a); x.setAttribute("aria-expanded", x === a); }); });

/* ---------- spare parts teaser ---------- */
const count = re => GROUPS.flatMap(g => g.parts).filter(p => re.test(p.name.toLowerCase())).length;
const FAMS = [
 {h: "rollers", t: "Door rollers", art: "Track Roller", ph: "other-door-kone-track-roller", re: /roller/},
 {h: "locks", t: "Locks & couplers", art: "D-Lock", ph: "fermator-mechanical-lock", re: /lock|coupler/},
 {h: "shoes", t: "Door & guide shoes", art: "Door Shoe", ph: "guide-shoe-guide-shoe-car-9-10-16-mm", re: /shoe|liner/},
 {h: "switches", t: "Switches & sensors", art: "Limit Switch", ph: "switchgear-honeywell-limit-switch-no-and-nc", re: /switch|sensor|reed/},
 {h: "cables", t: "Cables & wiring", art: "Travelling Cable", ph: "cables-pvc-cable-hanger-big", re: /cable|wire|trunking/},
 {h: "osg", t: "OSG & pulleys", art: "OSG Regular", ph: "osg-diverter-pulley", re: /osg|pulley|buffer/}
];
$("#famTiles").innerHTML = FAMS.map(f => `<a class="ft" href="parts.html#${f.h}"><span class="ic"><img src="img/parts/pdf/${f.ph}.webp" alt="" loading="lazy" style="width:82%;height:88%;object-fit:contain;mix-blend-mode:multiply"></span><b>${f.t}</b><span>${count(f.re)} parts</span></a>`).join("");

/* ---------- manufacturing ---------- */
const CAPS = [
 {t: "CNC machining", p: "Turning, milling and precision components to drawing.", img: U("1717386255773-1e3037c81788")},
 {t: "Water-jet & laser cutting", p: "Clean profile cutting in steel, stainless and more.", img: U("1764114235891-66ff86abaf87")},
 {t: "Welding & fabrication", p: "Mechanical fabrication from brackets to full assemblies.", img: U("1504328345606-18bbc8c9d7d1")},
 {t: "Heavy structural & erection", p: "Structures, roofing sheds and on-site erection.", img: U("1563391017873-6e6beab67fed")},
 {t: "Gears & special fasteners", p: "Gear cutting and special bolts and nuts made to order.", img: U("1643933874388-fbb0efe17ca8")},
 {t: "Grinding & finishing", p: "High-tolerance finishing and engraving.", img: U("1598302936625-6075fbd98dd7")}
];
$("#caps").innerHTML = CAPS.map(c => `<article class="mcap rv"><img src="${c.img}" alt="${esc(c.t)}" loading="lazy"><div class="tx"><h3>${esc(c.t)}</h3><p>${esc(c.p)}</p></div></article>`).join("");
$("#taglist").innerHTML = ["Hydraulic cylinders", "Power packs", "Pressure vessels", "Piping", "Furnaces", "Heat exchangers", "Boilers", "Storage tanks", "Heavy marine works", "Roofing sheds"].map(t => `<span>${t}</span>`).join("");

/* ---------- projects: client's own photos ---------- */
const PROJ = [["goods-lift", "Goods lift"], ["gantry-crane", "Gantry crane"], ["hydraulic-lift", "Hydraulic lift"], ["hydraulic-cylinder", "Hydraulic cylinder"], ["ms-storage-tanks", "Storage tanks"], ["roofing-shed", "Roofing shed"], ["precision-flanges", "Precision flanges"], ["machined-rollers", "Machined rollers"]];
$("#pgrid").innerHTML = PROJ.map(([f, c]) => `<figure class="rv"><img src="img/work/${f}.jpg" alt="${esc(c)} by Vedanta Precitoltek" loading="lazy"><figcaption>${esc(c)}</figcaption></figure>`).join("");

watch();
}
