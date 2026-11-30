{
const {$, $$, esc, RM, GROUPS, watch} = window.VD;
/* Stock photos: Unsplash, free licence (commercial use, no attribution required). Change an id to swap a photo. */
const U = (id, w = 900) => `https://images.unsplash.com/photo-${id}?auto=format&fit=crop&w=${w}&q=72`;

/* ---------- hero slider ---------- */
const slides = $$(".slide"), dots = $("#dots");
dots.innerHTML = slides.map((_, i) => `<button aria-label="Slide ${i + 1}"${i ? "" : ' aria-current="true"'}></button>`).join("");
let cur = 0, timer;
function go(i) {
 cur = (i + slides.length) % slides.length;
 slides.forEach((s, k) => { s.classList.toggle("on", k === cur); s.setAttribute("aria-hidden", k !== cur); const im = s.querySelector("img"); if (k === cur) im.loading = "eager"; });
 $$("button", dots).forEach((d, k) => d.setAttribute("aria-current", k === cur));
 $("#counter").textContent = `0${cur + 1} / 0${slides.length}`;
}
const auto = () => { clearInterval(timer); if (!RM) timer = setInterval(() => go(cur + 1), 6500); };
$("#next").onclick = () => { go(cur + 1); auto(); }; $("#prev").onclick = () => { go(cur - 1); auto(); };
dots.addEventListener("click", e => { const b = e.target.closest("button"); if (b) { go($$("button", dots).indexOf(b)); auto(); } });
const hero = $(".hero"); hero.addEventListener("mouseenter", () => clearInterval(timer)); hero.addEventListener("mouseleave", auto);
let sx = null; hero.addEventListener("touchstart", e => sx = e.touches[0].clientX, {passive: true});
hero.addEventListener("touchend", e => { if (sx === null) return; const dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) { go(cur + (dx < 0 ? 1 : -1)); auto(); } sx = null; });
go(0); auto();

/* ---------- lifts & cranes carousel ---------- */
const LIFTS = [
 {t: "Passenger elevators", p: "Smooth, safe passenger lifts for offices, apartments and hospitals.", img: U("1719463814218-52e17f720e8a"), l: "Passenger"},
 {t: "Residential lifts", p: "Compact home lifts sized to the shaft you have.", img: U("1746702475459-89ff401cafd8"), l: "Home"},
 {t: "Goods lifts", p: "Heavy-duty material lifts for factories, warehouses and godowns.", img: U("1554283329-071a1ca2caef"), l: "Industrial"},
 {t: "Hydraulic lifts", p: "Hydraulic goods and passenger lifts with our own cylinders and power packs.", img: U("1585293878107-569e3ebdab53"), l: "Hydraulic"},
 {t: "Mechanical lifts", p: "Mechanical goods-lifting machines where hydraulics aren't practical.", img: U("1785005670379-88abacb8a6cf"), l: "Mechanical"},
 {t: "Gantry & jib cranes", p: "Gantry, pillar and wall-mounted jib cranes for yards and workstations.", img: U("1759390304892-dfb3cae59a1f"), l: "Cranes"},
 {t: "Overhead cranes", p: "Overhead travelling cranes for workshops and production bays.", img: U("1722842895153-ba7bf9d53dfb"), l: "Cranes"},
 {t: "Hoists & winches", p: "Motorised goods hoists and winch assemblies for plant and site use.", img: "img/work/winch-assembly.jpg", l: "Our work"}
];
$("#liftTrack").innerHTML = LIFTS.map(l => `<article class="pcard"><div class="im"><img src="${l.img}" alt="${esc(l.t)}" loading="lazy"><span class="lbl">${esc(l.l)}</span></div><div class="tx"><h3>${esc(l.t)}</h3><a class="go" href="#enquiry" aria-label="Enquire about ${esc(l.t)}">→</a></div><p>${esc(l.p)}</p></article>`).join("");
$$(".cbtn").forEach(b => b.onclick = () => { const t = $("#liftTrack"); t.scrollBy({left: +b.dataset.dir * (t.firstElementChild.offsetWidth + 22), behavior: RM ? "auto" : "smooth"}); });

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
 {h: "rollers", t: "Door rollers", art: "Track Roller", re: /roller/},
 {h: "locks", t: "Locks & couplers", art: "D-Lock", re: /lock|coupler/},
 {h: "shoes", t: "Door & guide shoes", art: "Door Shoe", re: /shoe|liner/},
 {h: "switches", t: "Switches & sensors", art: "Limit Switch", re: /switch|sensor|reed/},
 {h: "cables", t: "Cables & wiring", art: "Travelling Cable", re: /cable|wire|trunking/},
 {h: "osg", t: "OSG & pulleys", art: "OSG Regular", re: /osg|pulley|buffer/}
];
$("#famTiles").innerHTML = FAMS.map(f => `<a class="ft" href="parts.html#${f.h}"><span class="ic"><svg viewBox="0 0 120 120" aria-hidden="true">${window.partArt(f.art, "")}</svg></span><b>${f.t}</b><span>${count(f.re)} parts</span></a>`).join("");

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
