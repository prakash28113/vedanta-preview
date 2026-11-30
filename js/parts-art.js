/* Shaded product-style renders of each spare part, shown until a real photo exists. */
{
const DEFS = `<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
 <linearGradient id="gSteel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f5f7"/><stop offset=".45" stop-color="#a9afb7"/><stop offset=".55" stop-color="#d9dde2"/><stop offset="1" stop-color="#6d737b"/></linearGradient>
 <linearGradient id="gSteelV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef0f3"/><stop offset=".5" stop-color="#9aa1a9"/><stop offset="1" stop-color="#d4d8dd"/></linearGradient>
 <radialGradient id="gRubber" cx=".38" cy=".32" r=".75"><stop offset="0" stop-color="#5a5e64"/><stop offset=".55" stop-color="#26282b"/><stop offset="1" stop-color="#0e0f10"/></radialGradient>
 <linearGradient id="gNylon" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#cfd3d8"/></linearGradient>
 <linearGradient id="gZinc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4e6a6"/><stop offset=".5" stop-color="#c9ac4e"/><stop offset="1" stop-color="#8e7a35"/></linearGradient>
 <linearGradient id="gYellow" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe066"/><stop offset="1" stop-color="#e0a800"/></linearGradient>
 <linearGradient id="gRed" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff6b5a"/><stop offset="1" stop-color="#b3221a"/></linearGradient>
 <linearGradient id="gCoil" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a5a2b"/><stop offset=".45" stop-color="#e0a866"/><stop offset="1" stop-color="#7a4d22"/></linearGradient>
 <linearGradient id="gClear" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffffee"/><stop offset="1" stop-color="#b9c4cf99"/></linearGradient>
 <filter id="fSh" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="4" flood-color="#000" flood-opacity=".25"/></filter>
</defs></svg>`;
document.body.insertAdjacentHTML("afterbegin", DEFS);
const G = (b) => `<g filter="url(#fSh)">${b}</g>`;
const tyre = { rubber:"url(#gRubber)", nylon:"url(#gNylon)", red:"url(#gRed)" };
const R = {
 wheel:(t="rubber",ecc=false)=>G(`<ellipse cx="60" cy="60" rx="38" ry="43" fill="#111"/><ellipse cx="54" cy="60" rx="38" ry="43" fill="${tyre[t]}"/>
  <ellipse cx="54" cy="60" rx="29" ry="33" fill="none" stroke="#000" stroke-opacity=".25" stroke-width="2"/>
  <ellipse cx="54" cy="60" rx="17" ry="19" fill="url(#gSteel)"/><ellipse cx="54" cy="60" rx="11" ry="12.5" fill="#4b5058"/><ellipse cx="54" cy="60" rx="7" ry="8" fill="url(#gSteel)"/>
  <rect x="${ecc?58:54}" y="${ecc?52:56}" width="48" height="9" rx="1.5" fill="url(#gSteelV)"/>${Array.from({length:9},(_,i)=>`<path d="M${(ecc?72:68)+i*4} ${ecc?52:56}v9" stroke="#6d737b" stroke-width="1"/>`).join("")}
  <path d="M100 ${ecc?47:51}l7 3v13l-7 3-7-3V${ecc?50:54}z" fill="url(#gSteel)" stroke="#6d737b"/>`),
 shoe:(c="url(#gNylon)",side="#d5d9de",side2="#bcc2c9")=>G(`<path d="M14 74 60 54 106 70 60 92z" fill="url(#gSteel)"/><path d="M14 74v5l46 18v-5z" fill="#7c828a"/><path d="M60 97l46-22v-5L60 92z" fill="#959ba3"/>
  <path d="M34 52 60 41 86 51 60 62z" fill="${c}"/><path d="M34 52 60 62v24L34 76z" fill="${side}"/><path d="M60 62 86 51v24L60 86z" fill="${side2}"/>
  <path d="M46 54 60 48 74 54" stroke="#0002" stroke-width="2" fill="none"/><ellipse cx="96" cy="72" rx="4" ry="2.5" fill="#4b5058"/><ellipse cx="24" cy="76" rx="4" ry="2.5" fill="#4b5058"/>`),
 liner:(f="#fff6c2",s="#e0b400",t="#ffe066")=>G(`<path d="M28 76h22l44-22H72z" fill="${s}" opacity=".65"/><path d="M58 40v44l44-22V18z" fill="${s}"/>
  <path d="M20 40h8l44-22h-8zM50 40h8l44-22h-8z" fill="${t}"/><path d="M20 40v44h38V40h-8v34H28V40z" fill="${f}" stroke="#0001"/>`),
 lock:()=>G(`<path d="M14 36h72l12 12v46H14z" fill="url(#gZinc)"/><path d="M86 36v12h12" fill="#8e7a35"/>
  ${[[26,48],[26,82],[74,82]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="5" fill="#3b3522"/>`).join("")}
  <path d="M52 30q30-8 38 16l-10 5q-6-14-26-10z" fill="#25272a"/><circle cx="58" cy="66" r="10" fill="url(#gRubber)"/><circle cx="58" cy="66" r="4" fill="url(#gSteel)"/>
  <rect x="64" y="52" width="22" height="16" rx="2" fill="url(#gClear)" stroke="#9aa"/><path d="M68 60h14" stroke="#c0c4c9" stroke-width="3"/>`),
 coupler:()=>G(`<path d="M16 26h88v12H16z" fill="url(#gZinc)"/><path d="M28 38h14v62H28zM78 38h14v62H78z" fill="#26282b"/><path d="M42 38h4v62h-4zM92 38h4v62h-4z" fill="#45484d"/>
  <path d="M46 52 78 84M46 84 78 52" stroke="url(#gSteelV)" stroke-width="6" stroke-linecap="round"/><circle cx="62" cy="68" r="6" fill="url(#gSteel)"/><circle cx="35" cy="32" r="3" fill="#3b3522"/><circle cx="85" cy="32" r="3" fill="#3b3522"/>`),
 cam:()=>G(`<path d="M8 74 104 50l8 6-96 24z" fill="url(#gZinc)"/><path d="M16 80v6l96-24v-6z" fill="#8e7a35"/>
  <path d="M34 70 46 38h8l-6 30zM74 60l10-28h8l-6 26z" fill="url(#gSteelV)"/><path d="M50 40 88 32" stroke="url(#gSteelV)" stroke-width="5"/>
  <circle cx="50" cy="38" r="7" fill="url(#gRubber)"/><circle cx="88" cy="31" r="7" fill="url(#gRubber)"/><circle cx="100" cy="58" r="3" fill="#3b3522"/><circle cx="20" cy="78" r="3" fill="#3b3522"/>`),
 contact:()=>G(`<path d="M22 46 64 30 100 44 58 60z" fill="#eef3f8"/><path d="M22 46v26l36 14V60z" fill="url(#gClear)" stroke="#9fb0c0"/><path d="M58 60v26l42-16V44z" fill="#dbe4ec" stroke="#9fb0c0"/>
  <path d="M34 56l8 3M46 61l8 3M70 66l10-4M84 60l8-3" stroke="#a7adb4" stroke-width="4"/><path d="M48 92h30v-22h6v28H42V70h6z" fill="#1f2124"/>`),
 limit:()=>G(`<rect x="22" y="44" width="46" height="56" rx="4" fill="url(#gSteelV)"/><rect x="22" y="44" width="46" height="12" rx="3" fill="#5d6f86"/>
  <path d="M68 70h8v10h-8z" fill="#454a50"/><path d="M45 44 84 18" stroke="#2a2c2f" stroke-width="6" stroke-linecap="round"/><circle cx="45" cy="44" r="6" fill="url(#gSteel)"/>
  <circle cx="88" cy="16" r="12" fill="url(#gRubber)"/><circle cx="88" cy="16" r="4" fill="url(#gSteel)"/><circle cx="32" cy="90" r="3" fill="#3b3e42"/>`),
 sensor:()=>G(`<path d="M18 58 74 34" stroke="#1d1f22" stroke-width="16" stroke-linecap="round"/><path d="M18 58 74 34" stroke="#ffffff30" stroke-width="3" stroke-linecap="round" transform="translate(-2 -5)"/>
  <path d="M74 34 82 30" stroke="url(#gSteelV)" stroke-width="12"/><path d="M84 30c18-8 22 20 6 30s-8 30 12 30" fill="none" stroke="#2a2c2f" stroke-width="4"/>`),
 box:(c="url(#gYellow)",dark="#b58600",btn=true)=>G(`<path d="M18 42 60 26 102 40 60 56z" fill="${c}"/><path d="M18 42v40l42 16V56z" fill="${dark}"/><path d="M60 56v42l42-18V40z" fill="${c}"/>
  ${btn?`<ellipse cx="78" cy="58" rx="9" ry="6" fill="#7a1410"/><ellipse cx="78" cy="55" rx="9" ry="6" fill="url(#gRed)"/><circle cx="92" cy="70" r="4" fill="#2a8a3a"/><circle cx="66" cy="76" r="4" fill="#1f5fae"/>`:`<path d="M70 52l20-8v14l-20 8z" fill="#111" opacity=".75"/>`}`),
 speaker:()=>G(`<circle cx="60" cy="60" r="42" fill="url(#gZinc)"/><circle cx="60" cy="60" r="34" fill="#1d1f22"/><circle cx="60" cy="60" r="20" fill="#2b2e32"/><circle cx="60" cy="60" r="9" fill="url(#gSteel)"/>`),
 cable:(c="#1b1c1e")=>G(`${[40,32,24].map((r,i)=>`<ellipse cx="60" cy="${66-i*6}" rx="${r+8}" ry="${r*.55+4}" fill="none" stroke="${c}" stroke-width="11"/><ellipse cx="60" cy="${66-i*6}" rx="${r+8}" ry="${r*.55+4}" fill="none" stroke="#fff" stroke-opacity=".14" stroke-width="2" transform="translate(0 -3)"/>`).join("")}
  <path d="M104 60c8 10 2 20-8 24" stroke="${c}" stroke-width="10" fill="none"/>${["#e33","#2a2","#26c","#ee2","#fff"].map((k,i)=>`<path d="M94 ${86+i*0}l${-6+i*4} 14" stroke="${k}" stroke-width="3"/>`).join("")}`),
 belt:()=>G(`<ellipse cx="60" cy="64" rx="46" ry="26" fill="none" stroke="#202225" stroke-width="12"/><ellipse cx="60" cy="58" rx="34" ry="18" fill="none" stroke="#2c2f33" stroke-width="10"/>
  <ellipse cx="60" cy="64" rx="40" ry="20" fill="none" stroke="#0b0b0c" stroke-width="3" stroke-dasharray="2 3"/><path d="M98 76l14 22" stroke="#202225" stroke-width="12"/>`),
 motor:()=>G(`<ellipse cx="80" cy="58" rx="16" ry="28" fill="#5b6067"/><path d="M28 30h52v56H28z" fill="url(#gSteelV)"/>${[36,44,52,60,68].map(x=>`<path d="M${x} 30v56" stroke="#7d838b" stroke-width="2"/>`).join("")}
  <ellipse cx="28" cy="58" rx="16" ry="28" fill="url(#gSteel)"/><ellipse cx="28" cy="58" rx="5" ry="9" fill="#4b5058"/><path d="M8 58h-6" stroke="url(#gSteelV)" stroke-width="6"/>
  <path d="M40 86h30l6 12H34z" fill="#3a3e44"/><rect x="84" y="78" width="30" height="20" rx="2" fill="#1f6b3a"/><path d="M88 84h8M100 84h10M88 90h20" stroke="#d8c36b" stroke-width="2"/>`),
 bolt:()=>G(`<path d="M24 34l14-8 14 8v14l-14 8-14-8z" fill="url(#gSteel)" stroke="#7d838b"/><path d="M34 52h10v52H34z" fill="url(#gSteelV)"/>${Array.from({length:11},(_,i)=>`<path d="M34 ${58+i*4}l10 2" stroke="#6d737b"/>`).join("")}
  <path d="M60 58l40-14 8 6-40 14z" fill="url(#gZinc)"/><circle cx="90" cy="50" r="4" fill="#3b3522"/><path d="M60 58v8l8 4v-6z" fill="#8e7a35"/>`),
 spring:()=>G(`<path d="M18 60${Array.from({length:9},(_,i)=>` q4 -22 ${10} 0`).join("")}" fill="none" stroke="url(#gSteelV)" stroke-width="5" stroke-linecap="round"/>
  <path d="M18 60c-8 0-10-14 0-14M108 60c8 0 10-14 0-14" fill="none" stroke="url(#gSteelV)" stroke-width="5"/>`),
 header:()=>G(`<path d="M4 48 116 30v12L4 62z" fill="url(#gSteelV)"/><path d="M4 62l112-20v4L4 66z" fill="#6d737b"/>
  ${[22,78].map(x=>`<path d="M${x-14} ${64-x*.16}h30v40h-30z" fill="url(#gSteel)" stroke="#7d838b"/><circle cx="${x-4}" cy="${52-x*.16}" r="7" fill="url(#gRubber)"/><circle cx="${x+10}" cy="${50-x*.16}" r="7" fill="url(#gRubber)"/>`).join("")}
  <path d="M10 70 112 52" stroke="#1d1f22" stroke-width="2.5"/>`),
 fan:()=>G(`<circle cx="60" cy="60" r="46" fill="#26282b"/><circle cx="60" cy="60" r="42" fill="none" stroke="url(#gSteel)" stroke-width="3"/>${[28,16].map(r=>`<circle cx="60" cy="60" r="${r}" fill="none" stroke="#9aa0a8" stroke-width="1.6"/>`).join("")}
  ${[0,120,240].map(a=>`<path d="M60 60c-6-22 8-34 24-30 4 16-10 28-24 30z" fill="url(#gSteel)" transform="rotate(${a} 60 60)"/>`).join("")}<circle cx="60" cy="60" r="8" fill="#3a3e44"/>`),
 grill:()=>G(`<rect x="16" y="16" width="88" height="88" rx="8" fill="#26282b"/>${[38,28,18,8].map(r=>`<circle cx="60" cy="60" r="${r}" fill="none" stroke="#4d5157" stroke-width="5"/>`).join("")}<path d="M60 18v84M18 60h84" stroke="#4d5157" stroke-width="3"/>`),
 coil:()=>G(`<path d="M30 30h60v62H30z" fill="url(#gCoil)"/><ellipse cx="60" cy="92" rx="30" ry="8" fill="#7a4d22"/><ellipse cx="60" cy="30" rx="30" ry="8" fill="#e8b77a"/><ellipse cx="60" cy="30" rx="12" ry="3.5" fill="#5a3a1a"/>
  <rect x="44" y="48" width="32" height="16" fill="#f2efe6"/><path d="M48 54h24M48 59h16" stroke="#c22" stroke-width="2"/>`),
 osg:()=>G(`<path d="M24 92h72l8 14H16z" fill="#6f7a87"/><path d="M40 92 54 56h12l14 36z" fill="#8994a1"/>
  <circle cx="60" cy="48" r="36" fill="#c89500"/><circle cx="60" cy="48" r="30" fill="url(#gYellow)"/><circle cx="60" cy="48" r="26" fill="none" stroke="#b58600" stroke-width="3"/>
  ${[0,60,120].map(a=>`<path d="M60 22v52" stroke="#b58600" stroke-width="5" transform="rotate(${a} 60 48)"/>`).join("")}<circle cx="60" cy="48" r="8" fill="url(#gSteel)"/>`),
 key:()=>G(`<path d="M20 70 66 40" stroke="url(#gZinc)" stroke-width="12" stroke-linecap="round"/><path d="M60 26h40l-6 26H66z" fill="url(#gZinc)" stroke="#8e7a35"/><path d="M16 74l4 18 14-10z" fill="#8e7a35"/>`),
 rail:()=>G(`<path d="M6 70 104 40l10 6-98 30z" fill="url(#gZinc)"/><path d="M16 76v6l98-30v-6z" fill="#8e7a35"/>${[24,48,72,96].map(x=>`<ellipse cx="${x}" cy="${71-x*.3}" rx="6" ry="2.6" fill="#3b3522" transform="rotate(-17 ${x} ${71-x*.3})"/>`).join("")}`),
 door:()=>G(`<path d="M30 14h56v94H30z" fill="url(#gSteelV)"/><path d="M86 14l8 4v94l-8-4z" fill="#8a9098"/>${Array.from({length:14},(_,i)=>`<path d="M${33+i*4} 16v90" stroke="#fff" stroke-opacity=".25"/>`).join("")}`),
 trunk:()=>R.liner("#d7dade","#9aa0a8","#c3c8ce"),
 pad:()=>G(`<path d="M18 62 60 44 102 60 60 80z" fill="#3a3d42"/><path d="M18 62v12l42 18V80z" fill="#1d1f22"/><path d="M60 80v12l42-20V60z" fill="#2a2d31"/><ellipse cx="60" cy="62" rx="9" ry="4" fill="#111"/>`),
 handle:()=>G(`<path d="M16 76c10-30 78-30 88 0" fill="none" stroke="#3f7fc8" stroke-width="10" stroke-linecap="round"/><ellipse cx="16" cy="80" rx="9" ry="5" fill="url(#gZinc)"/><ellipse cx="104" cy="80" rx="9" ry="5" fill="url(#gZinc)"/>`),
 thimble:()=>G(`<path d="M60 18c-26 18-30 48-20 70h40c10-22 6-52-20-70z" fill="none" stroke="url(#gSteelV)" stroke-width="10"/><path d="M60 30c-16 14-18 36-12 52h24c6-16 4-38-12-52z" fill="none" stroke="#7d838b" stroke-width="2"/>`)
};
function render3d(name, variant){
 const n = `${name} ${variant}`.toLowerCase();
 const t = /kone/.test(n) ? "red" : /rope roller|6301|white|sebiem|otis|trio|ece|bst|e-shine|2sg|car eccentric|landing eccentric|landing rope|car rope roller/.test(n) ? "nylon" : "rubber";
 if (/osg(?! limit)|governor|diverter pulley/.test(n)) return R.osg();
 if (/escalator step|handrail/.test(n)) return R.wheel(/step/.test(n)?"red":"rubber");
 if (/eccentric/.test(n)) return R.wheel(t, true);
 if (/roller|pulley|bearing|idle/.test(n)) return R.wheel(t);
 if (/coupler(?! (spacer|centre|security|lock|hammer))|knife/.test(n)) return R.coupler();
 if (/cam coil/.test(n)) return R.coil();
 if (/\bcam\b/.test(n)) return R.cam();
 if (/door key/.test(n)) return R.key();
 if (/gate lock|d-lock|mechanical lock|lock stopper|security retainer|spring catcher|coupler/.test(n)) return R.lock();
 if (/contact switch/.test(n)) return R.contact();
 if (/limit|scissor|safety switch|cargate|element switch/.test(n)) return R.limit();
 if (/reed switch|photoelectric|sensor|bi-stable/.test(n)) return R.sensor();
 if (/fireman/.test(n)) return R.box("url(#gRed)","#7a1410",false);
 if (/speaker|announcer/.test(n)) return R.speaker();
 if (/alarm|hooter|attendant/.test(n)) return R.box("url(#gSteelV)","#7d838b",false);
 if (/box|pit switch/.test(n)) return R.box();
 if (/liner/.test(n)) return /red|imp/.test(n) ? R.liner("#ff8a7a","#b3221a","#e04a3a") : /yellow|johnson|orana/.test(n) ? R.liner() : /schindler|9 mm orange/.test(n) ? R.liner("#ffd29a","#d07a12","#f0a040") : R.liner("#ffffff","#b8bfc7","#e3e7eb");
 if (/guide shoe|counterweight shoe|car shoe|hydraulic guide/.test(n)) return R.shoe("#2b2e32","#1d1f22","#3a3e44");
 if (/door shoe|gate shoe|spacer|shoe cap|shoe core|stopper|bolt cap|bush/.test(n)) return /yellow|genesis|kone|prolift|door shoe tc|2sg/.test(n) ? R.shoe("#fff2b0","#efd77a","#d9bd55") : /ms\b/.test(n) ? R.shoe("#2b2e32","#1d1f22","#3a3e44") : R.shoe();
 if (/trunking|sill/.test(n)) return R.trunk();
 if (/belt/.test(n)) return R.belt();
 if (/travelling|cable|wire|ribbon|telephone/.test(n)) return R.cable(/wire bundle/.test(n)?"#c62a22":"#1b1c1e");
 if (/wire rope/.test(n)) return R.cable("#8d939b");
 if (/motor|drive|encoder/.test(n)) return R.motor();
 if (/spring/.test(n)) return R.spring();
 if (/header/.test(n)) return R.header();
 if (/door$|glass door|co door|tc door/.test(n)) return R.door();
 if (/blower grill|fan grill/.test(n)) return R.grill();
 if (/fan|blower/.test(n)) return R.fan();
 if (/rubber pad|buffer rubber|pad$/.test(n)) return R.pad();
 if (/handle/.test(n)) return R.handle();
 if (/thimble/.test(n)) return R.thimble();
 if (/magnet\b(?! patta| tray)/.test(n)) return R.pad();
 if (/bolt|pin|rod|fastener|clip|hanger|link|knob|clamp/.test(n)) return R.bolt();
 return R.rail();
}


window.partArt = render3d;
}
