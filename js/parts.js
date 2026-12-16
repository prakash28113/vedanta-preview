{
const {$, $$, esc, RM, GROUPS, ALL, BYID, cart, toast} = window.VD;
const IMGS = new Set(window.PART_IMAGES || []);
const QUICK = {rollers: "roller", locks: "lock", shoes: "shoe", switches: "switch", cables: "cable", osg: "osg"};

/* ---------- family chips & search ---------- */
let group = document.body.dataset.family || "all";
$("#chips").innerHTML = `<button class="chip2" data-g="all" aria-pressed="${group === "all"}">All parts<em>${ALL.length}</em></button>` +
 GROUPS.map(g => `<button class="chip2" data-g="${g.id}" aria-pressed="${g.id === group}">${esc(g.short)}<em>${g.parts.length}</em></button>`).join("");
function setGroup(g) { group = g; $$(".chip2").forEach(c => c.setAttribute("aria-pressed", c.dataset.g === g)); }
$("#chips").addEventListener("click", e => { const c = e.target.closest(".chip2"); if (!c) return; setGroup(c.dataset.g); render(); c.scrollIntoView({block: "nearest", inline: "center", behavior: RM ? "auto" : "smooth"}); jump(); });
const jump = () => { const t = $("#catalog").getBoundingClientRect().top + scrollY - 200; if (scrollY > t) scrollTo({top: t, behavior: RM ? "auto" : "smooth"}); };

const TYPE = window.PART_TYPE || {};
const PHOTOS = new Set(window.PART_PHOTOS || []);
const photo = p => PHOTOS.has(p.id) ? "pdf/" + p.id : IMGS.has(p.id) ? p.id : IMGS.has(TYPE[p.id]) ? TYPE[p.id] : null;
const card = p => `<article class="card"><div class="pic">${photo(p) ? `<img src="img/parts/${photo(p)}.webp" alt="${esc(p.name)}" loading="lazy">` : `<svg viewBox="0 0 120 120" role="img" aria-label="${esc(p.name)}">${window.partArt(p.name, p.variant)}</svg>`}<span class="code">${p.code}</span></div><div class="meta"><b>${esc(p.name)}</b><small>${esc(p.variant)}</small><button class="add" data-id="${p.id}">Add to enquiry</button></div></article>`;
function render() {
 const terms = $("#q").value.toLowerCase().trim().split(/\s+/).filter(Boolean); let total = 0;
 const html = GROUPS.filter(g => group === "all" || g.id === group).map(g => {
  const ps = g.parts.filter(p => terms.every(t => p.hay.includes(t))); total += ps.length; if (!ps.length) return "";
  return `<section class="grp"><h2>${esc(g.name)}</h2><p>${esc(g.note)}</p><div class="cards">${ps.map(card).join("")}</div></section>`;
 }).join("");
 $("#catalog").innerHTML = html || `<div class="none">No parts match “${esc($("#q").value)}”. <a href="#enquiry">Send us the part name or number</a> and we'll source it.</div>`;
 $("#resultCount").textContent = `${total} part${total === 1 ? "" : "s"}`;
 marks();
}
let qt; $("#q").addEventListener("input", () => { clearTimeout(qt); qt = setTimeout(render, 120); });
$("#catalog").addEventListener("click", e => { const b = e.target.closest(".add"); if (!b) return; cart.add(b.dataset.id); toast(`${BYID[b.dataset.id].name} added to your list`); });

/* ---------- list: buttons, floating bar, drawer ---------- */
function marks() {
 const c = cart.get(), n = Object.keys(c).length;
 $$(".add").forEach(b => { const q = c[b.dataset.id]; b.classList.toggle("in", !!q); b.textContent = q ? `✓ In list · ${q}` : "Add to enquiry"; });
 $("#lbText").textContent = `${n} part${n === 1 ? "" : "s"} in your list`; $("#listbar").classList.toggle("show", n > 0 && !drawer.classList.contains("open"));
 $("#cartEmpty").hidden = n > 0;
 $("#cartList").innerHTML = Object.keys(c).map(k => { const p = BYID[k]; return `<li data-id="${k}"><div><b>${esc(p.name)}${p.variant ? ` · ${esc(p.variant)}` : ""}</b><small>${p.code} · ${esc(p.gname)}</small></div><div class="qty"><button data-q="-1" aria-label="Fewer">−</button><input value="${c[k]}" inputmode="numeric" aria-label="Quantity"><button data-q="1" aria-label="More">+</button></div><button class="rm" aria-label="Remove">×</button></li>`; }).join("");
}
cart.on(marks);
const drawer = $("#drawer"), scrim = $("#scrim");
function openList(o) { drawer.classList.toggle("open", o); drawer.setAttribute("aria-hidden", !o); drawer.inert = !o; scrim.hidden = !o; marks(); if (o) $("#dClose").focus(); }
$("#listLink").addEventListener("click", e => { e.preventDefault(); openList(true); });
$("#lbOpen").onclick = () => openList(true); $("#dClose").onclick = () => openList(false); scrim.onclick = () => openList(false);
$("#toEnq").onclick = () => openList(false);
$("#clearList").onclick = () => { cart.clear(); };
document.addEventListener("keydown", e => { if (e.key === "Escape" && drawer.classList.contains("open")) openList(false); });
$("#cartList").addEventListener("click", e => { const li = e.target.closest("li"); if (!li) return; const id = li.dataset.id, c = cart.get();
 if (e.target.closest(".rm")) cart.set(id, 0); else if (e.target.dataset.q) cart.set(id, Math.max(1, c[id] + +e.target.dataset.q)); });
$("#cartList").addEventListener("change", e => { const li = e.target.closest("li"); if (li) cart.set(li.dataset.id, Math.max(1, parseInt(e.target.value, 10) || 1)); });

/* ---------- links from the home page: #rollers, #locks, … and #list ---------- */
function fromHash() {
 const h = location.hash.slice(1);
 if (QUICK[h]) { setGroup("all"); $("#q").value = QUICK[h]; render(); setTimeout(() => scrollTo({top: $("#catalog").getBoundingClientRect().top + scrollY - 200, behavior: "auto"}), 60); }
 if (h === "list") openList(true);
}
render(); fromHash(); addEventListener("hashchange", fromHash);
}
