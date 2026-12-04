/* Shared by every page: menu, enquiry list storage, enquiry form, reveal on scroll. */
window.VD = (() => {
 const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
 const esc = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
 const slug = s => s.toLowerCase().replace(/["″]/g, "in").replace(/×/g, "x").replace(/&/g, "and").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
 const RM = matchMedia("(prefers-reduced-motion:reduce)").matches;
 const SITE = window.SITE || {};
 $$(".yr").forEach(e => e.textContent = new Date().getFullYear());

 /* catalogue model (shared so the enquiry form can list chosen parts on any page) */
 const GROUPS = (window.CATALOG || []).map(g => {
  const ab = g.id.replace(/[^a-z0-9]/g, "").slice(0, 3).toUpperCase();
  return {...g, short: g.name.replace(/-compatible/, "").replace(/ \(.*\)/, ""), parts: g.parts.map((p, i) => { const [name, variant = ""] = Array.isArray(p) ? p : [p];
   return {id: slug(`${g.id} ${name} ${variant}`), name, variant, group: g.id, gname: g.name, code: `VPE-${ab}-${String(i + 1).padStart(3, "0")}`, hay: `${name} ${variant} ${g.name}`.toLowerCase()}; })};
 });
 const ALL = GROUPS.flatMap(g => g.parts), BYID = Object.fromEntries(ALL.map(p => [p.id, p]));

 /* menu */
 const nav = $("#nav"), mb = $("#menuBtn");
 if (mb) { mb.onclick = () => { const o = nav.classList.toggle("open"); mb.setAttribute("aria-expanded", o); };
  nav.addEventListener("click", e => { if (e.target.closest("a")) { nav.classList.remove("open"); mb.setAttribute("aria-expanded", false); } }); }

 /* toast */
 function toast(m) { const t = $("#toast"); if (!t) return; t.textContent = m; t.classList.add("show"); clearTimeout(toast.h); toast.h = setTimeout(() => t.classList.remove("show"), 2300); }

 /* enquiry list (kept in this browser) */
 let cart = {}; try { cart = JSON.parse(localStorage.getItem("vpe-cart") || "{}") || {}; } catch { cart = {}; }
 for (const k in cart) if (!BYID[k]) delete cart[k];
 const listeners = [];
 const save = () => { try { localStorage.setItem("vpe-cart", JSON.stringify(cart)); } catch {} ; refresh(); };
 function refresh() {
  const n = Object.keys(cart).length; $$("#cartCount").forEach(b => { b.textContent = n; b.dataset.n = n; });
  const pk = $("#picked");
  if (pk) pk.innerHTML = n ? `<b>${n} spare part${n > 1 ? "s" : ""} will be included</b>${Object.keys(cart).slice(0, 4).map(k => esc(BYID[k].name) + " × " + cart[k]).join(", ")}${n > 4 ? ` and ${n - 4} more` : ""}. <a href="parts.html#list">Edit list</a>` : "";
  listeners.forEach(f => f());
 }
 const cartApi = { get: () => cart, add(id) { cart[id] = (cart[id] || 0) + 1; save(); }, set(id, q) { if (q > 0) cart[id] = Math.min(q, 9999); else delete cart[id]; save(); }, clear() { cart = {}; save(); }, on(f) { listeners.push(f); } };

 /* enquiry form */
 const TOPICS = ["Spare parts", "New lift", "Crane", "Installation / AMC", "Repair & servicing", "Fabrication / CNC", "Vendor registration", "Other"];
 const tp = $("#topics");
 if (tp) tp.innerHTML = TOPICS.map((t, i) => `<label class="tp"><input type="radio" name="topic" value="${esc(t)}"${i === (document.body.dataset.page === "parts" ? 0 : 1) ? " checked" : ""}><span>${esc(t)}</span></label>`).join("");
 $$("[data-topic]").forEach(a => a.addEventListener("click", () => { const r = $(`#topics input[value="${a.dataset.topic}"]`); if (r) r.checked = true; }));
 function validate(f) { let ok = true; f.querySelectorAll("[required], input[type=email]").forEach(i => { const v = i.value.trim(); const bad = (i.required && !v) || (i.type === "tel" && v.replace(/\D/g, "").length < 10) || (i.type === "email" && v && !EM(v)); i.classList.toggle("invalid", bad); if (bad && ok) { i.focus(); ok = false; } }); return ok; }
 const EM = v => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test((v || "").trim());
 async function deliver(subject, text, out, form, d) {
  const ok = () => { out.innerHTML = "<b>Thank you. Your enquiry has reached our team.</b> We'll call you back shortly."; form.reset(); return true; };
  const btn = form.querySelector("button[type=submit]"); if (btn) btn.disabled = true; out.textContent = "Sending…";
  if (SITE.web3formsKey) {
   try { const r = await fetch("https://api.web3forms.com/submit", {method: "POST", headers: {"Content-Type": "application/json", Accept: "application/json"}, body: JSON.stringify({access_key: SITE.web3formsKey, subject, from_name: "Vedanta website", name: d.name, phone: d.phone, email: EM(d.email) ? d.email : undefined, replyto: EM(d.email) ? d.email : undefined, botcheck: d["bot-field"] || "", message: text})});
    const j = await r.json(); if (j.success) { if (btn) btn.disabled = false; return ok(); } } catch {} }
  try { const r = await fetch("https://formsubmit.co/ajax/" + SITE.email, {method: "POST", headers: {"Content-Type": "application/json", Accept: "application/json"}, body: JSON.stringify({_subject: subject, _template: "box", _captcha: "false", _honey: d["bot-field"] || "", Topic: d.topic, Name: d.name, Phone: d.phone, Company: d.company || "-", Email: d.email || "-", Enquiry: text})});
   const j = await r.json(); if (r.ok && String(j.success) === "true") { if (btn) btn.disabled = false; return ok(); } } catch {}
  if (btn) btn.disabled = false;
  const mail = `mailto:${SITE.email}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(text)}`;
  out.innerHTML = `<b>Your enquiry is ready.</b> Send it from your email app, or copy it and send it any way you like. You can also <a href="https://wa.me/917702001596" target="_blank" rel="noopener">message us on WhatsApp</a>.<pre></pre><div class="acts"><a class="btn gold sm" href="${mail}">Open email app</a><button type="button" class="btn line sm cp">Copy enquiry</button></div>`;
  out.querySelector("pre").textContent = text;
  out.querySelector(".cp").onclick = async e => { try { await navigator.clipboard.writeText(text); e.target.textContent = "Copied"; } catch { e.target.textContent = "Select the text above to copy"; } };
  return false;
 }
 const ef = $("#enqForm");
 if (ef) ef.addEventListener("submit", async e => { e.preventDefault(); if (!validate(ef)) return; const d = Object.fromEntries(new FormData(ef)); const ids = Object.keys(cart);
  const parts = ids.length ? `\n\nSpare parts:\n${ids.map((k, i) => { const p = BYID[k]; return `${i + 1}. ${p.name}${p.variant ? ` (${p.variant})` : ""} [${p.code}] × ${cart[k]}`; }).join("\n")}` : "";
  const text = `Enquiry: ${d.topic}\nName: ${d.name}\nPhone: ${d.phone}\nCompany: ${d.company || "-"}\nEmail: ${d.email || "-"}\n\n${d.message}${parts}`;
  if (await deliver(`Website enquiry: ${d.topic} (${d.name})`, text, $("#enqResult"), ef, d) && ids.length) cartApi.clear(); });

 /* reveal on scroll */
 const ro = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); ro.unobserve(e.target); } }), {rootMargin: "0px 0px -8% 0px"});
 const watch = () => $$(".rv:not(.in)").forEach(el => ro.observe(el));
 watch();

 refresh();
 return {$, $$, esc, RM, GROUPS, ALL, BYID, cart: cartApi, toast, watch};
})();
