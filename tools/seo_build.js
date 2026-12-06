// SEO + GEO build: run `node tools/seo_build.js` from the site folder after editing content.
// Writes head tags, JSON-LD, static crawlable fallbacks for JS sections, FAQ, robots.txt, sitemap.xml, llms.txt, 404.html.
const fs = require("fs");
const SITE = "https://vedantaprecitoltekengineering.co.in";
const TODAY = new Date().toISOString().slice(0, 10);
const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const read = f => fs.readFileSync(f, "utf8");

global.window = {};
eval(read("js/data.js"));
const CATALOG = window.CATALOG;
const partName = p => Array.isArray(p) ? `${p[0]} (${p[1]})` : p;
const NPARTS = CATALOG.reduce((n, g) => n + g.parts.length, 0);
const home = read("js/home.js");
const grab = name => eval(home.match(new RegExp(`const ${name} = (\\[[\\s\\S]*?\\n\\]);`))[1].replace(/\bU\([^)]*\)/g, '""'));
const LIFTS = grab("LIFTS"), SVC = grab("SVC");

const ORG_ID = SITE + "/#org";
const ADDRESS = {"@type": "PostalAddress", streetAddress: "D Block, Mini Industrial Area, Autonagar", addressLocality: "Visakhapatnam", postalCode: "530013", addressRegion: "Andhra Pradesh", addressCountry: "IN"};
const BRANDS = "Fermator, Wittur, Synergy, Genesis, Schindler, Johnson, Selcom, Omega, 2SG, Kone, Otis, Trio and BST";

const FAQ = [
 ["What does Vedanta Precitoltek Engineering do?", `Vedanta Precitoltek Engineering is an engineering company in Autonagar, Visakhapatnam, Andhra Pradesh. It designs, manufactures, installs and services lifts under the VD Elevators name, builds cranes, hoists and hydraulic cylinders, supplies ${NPARTS} elevator spare parts, and does CNC machining, water-jet cutting and heavy fabrication.`],
 ["What is VD Elevators?", "VD Elevators is the lift brand of Vedanta Precitoltek Engineering, Visakhapatnam. VD Elevators supplies and installs passenger, residential, goods, hydraulic and mechanical lifts, and the same Vedanta engineers maintain them after installation."],
 ["Which types of lifts does VD Elevators install?", `VD Elevators installs ${LIFTS.filter(l => !/crane|hoist/i.test(l.t)).map(l => l.t.toLowerCase()).join(", ")}. Each lift is designed for its load, shaft and site. Hydraulic lifts use cylinders and power packs that Vedanta manufactures in-house.`],
 ["Do you provide lift maintenance and AMC in Visakhapatnam?", "Yes. Vedanta provides annual maintenance contracts (AMC), planned servicing, breakdown call-outs and part replacement for lifts in Visakhapatnam, using its own engineers and its own spare parts stock."],
 ["Which elevator spare parts do you supply?", `Vedanta supplies ${NPARTS} elevator spare parts in ${CATALOG.length} families, compatible with ${BRANDS} systems: door rollers, door locks and couplers, door shoes, guide shoes and liners, retiring cams, switches and sensors, travelling cables, OSG (overspeed governor) parts, pulleys, buffers, fans and electrical accessories. The full list is on the spare parts catalogue page.`],
 ["Do you manufacture cranes and hoists?", "Yes. Vedanta fabricates gantry cranes, overhead cranes, pillar and wall-mounted jib cranes, chain hoists, motorised goods hoists and winch assemblies in its Autonagar works, and erects them on site."],
 ["What manufacturing and machining work do you do?", "CNC machining, water-jet cutting, high-precision engraving, structural and heavy fabrication, piping, pressure vessels and marine work. Vedanta also makes hydraulic cylinders, power packs, cut gears, machinery spare parts and special bolts and nuts."],
 ["Do you repair industrial machinery?", `Yes. ${SVC.slice(2).map(s => s.p.replace(/\.$/, "")).join(". ")}.`],
 ["How do I get a quote or contact Vedanta?", "Send an enquiry through the form on this website, message the team on WhatsApp, or email vedantaengineering.01@gmail.com. Engineers reply the same working day. The works is at D Block, Mini Industrial Area, Autonagar, Visakhapatnam 530013."],
 ["When was Vedanta Precitoltek Engineering founded and who leads it?", "Vedanta Precitoltek Engineering has operated since 2020 and is led by Managing Director Sri Sarvasuddhi Likith Sai. Its founders bring both electrical and mechanical engineering to lift technology."]
];

const org = {
 "@type": ["LocalBusiness", "Organization"], "@id": ORG_ID,
 name: "Vedanta Precitoltek Engineering", alternateName: ["VD Elevators", "Vedanta Engineering", "Vedanta Precitoltek"],
 slogan: "Precision • Tolerance • Technical Squad",
 description: "Visakhapatnam engineering company: VD Elevators lifts (passenger, residential, goods, hydraulic), cranes and hoists, lift AMC, elevator spare parts, CNC machining, water-jet cutting and fabrication.",
 url: SITE + "/", logo: SITE + "/img/logo-full.jpg", image: [SITE + "/img/og-image.jpg", SITE + "/img/work/goods-lift.jpg", SITE + "/img/work/gantry-crane.jpg"],
 email: "vedantaengineering.01@gmail.com", foundingDate: "2020", address: ADDRESS,
 hasMap: "https://www.google.com/maps/search/?api=1&query=D+Block+Mini+Industrial+Area+Autonagar+Visakhapatnam+530013",
 areaServed: [{"@type": "City", name: "Visakhapatnam"}, {"@type": "State", name: "Andhra Pradesh"}],
 employee: {"@type": "Person", name: "Sri Sarvasuddhi Likith Sai", jobTitle: "Managing Director"},
 contactPoint: [{"@type": "ContactPoint", contactType: "sales", email: "vedantaengineering.01@gmail.com", url: "https://wa.me/917702001596", availableLanguage: ["English", "Telugu", "Hindi"], areaServed: "IN"}],
 knowsAbout: ["Elevators", "Lift installation", "Lift AMC", "Hydraulic lifts", "Goods lifts", "Elevator spare parts", "Gantry cranes", "Jib cranes", "Hoists", "Hydraulic cylinders", "CNC machining", "Water-jet cutting", "Fabrication"],
 brand: {"@type": "Brand", name: "VD Elevators"},
 makesOffer: [...LIFTS.map(l => ({"@type": "Offer", itemOffered: {"@type": "Service", name: l.t, description: l.p}})), ...SVC.map(s => ({"@type": "Offer", itemOffered: {"@type": "Service", name: s.t, description: s.p}}))],
 hasOfferCatalog: {"@type": "OfferCatalog", name: "Elevator spare parts", url: SITE + "/parts.html", itemListElement: CATALOG.map(g => ({"@type": "OfferCatalog", name: g.name, description: g.note, itemListElement: g.parts.map(p => ({"@type": "Offer", itemOffered: {"@type": "Product", name: partName(p), category: g.name}}))}))}
};
const website = {"@type": "WebSite", "@id": SITE + "/#website", url: SITE + "/", name: "VD Elevators · Vedanta Precitoltek Engineering", publisher: {"@id": ORG_ID}, inLanguage: "en-IN"};

function head(page) {
 const p = page === "index"
  ? {url: SITE + "/", title: "VD Elevators by Vedanta Precitoltek Engineering | Lifts, Cranes & Spare Parts, Visakhapatnam", desc: `VD Elevators by Vedanta Precitoltek Engineering, Visakhapatnam: passenger, goods and hydraulic lifts, lift AMC, gantry and jib cranes, ${NPARTS} elevator spare parts, CNC, water-jet cutting and fabrication.`}
  : {url: SITE + "/parts.html", title: "Elevator Spare Parts Catalogue | VD Elevators · Vedanta Precitoltek Engineering", desc: `${NPARTS} elevator spare parts for ${BRANDS}: rollers, locks, door shoes, guide shoes, switches, cables, OSG. Build an enquiry list and get prices from Vedanta, Visakhapatnam.`};
 const graph = page === "index"
  ? [{...org, hasOfferCatalog: {"@type": "OfferCatalog", name: "Elevator spare parts", url: SITE + "/parts.html", numberOfItems: NPARTS}}, website, {"@type": "WebPage", "@id": p.url + "#webpage", url: p.url, name: p.title, description: p.desc, isPartOf: {"@id": SITE + "/#website"}, about: {"@id": ORG_ID}, primaryImageOfPage: SITE + "/img/og-image.jpg", dateModified: TODAY, inLanguage: "en-IN"},
     {"@type": "FAQPage", "@id": SITE + "/#faq", mainEntity: FAQ.map(([q, a]) => ({"@type": "Question", name: q, acceptedAnswer: {"@type": "Answer", text: a}}))}]
  : [{"@id": ORG_ID, "@type": ["LocalBusiness", "Organization"], name: org.name, url: org.url, address: ADDRESS, email: org.email, logo: org.logo, image: org.image[0], hasOfferCatalog: org.hasOfferCatalog}, website,
     {"@type": "CollectionPage", "@id": p.url + "#webpage", url: p.url, name: p.title, description: p.desc, isPartOf: {"@id": SITE + "/#website"}, about: {"@id": ORG_ID}, dateModified: TODAY, inLanguage: "en-IN",
      mainEntity: {"@type": "ItemList", name: "Elevator spare parts by family", numberOfItems: CATALOG.length, itemListElement: CATALOG.map((g, i) => ({"@type": "ListItem", position: i + 1, name: `${g.name} (${g.parts.length} parts)`, url: `${SITE}/parts.html#${g.id}`}))}},
     {"@type": "BreadcrumbList", itemListElement: [{"@type": "ListItem", position: 1, name: "Home", item: SITE + "/"}, {"@type": "ListItem", position: 2, name: "Spare parts", item: p.url}]}];
 return `<!--seo:start-->
<title>${esc(p.title)}</title>
<meta name="description" content="${esc(p.desc)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="${p.url}">
<meta name="author" content="Vedanta Precitoltek Engineering">
<meta name="theme-color" content="#24221f">
<meta name="geo.region" content="IN-AP"><meta name="geo.placename" content="Visakhapatnam">
<meta property="og:type" content="website"><meta property="og:site_name" content="VD Elevators · Vedanta Precitoltek Engineering"><meta property="og:locale" content="en_IN">
<meta property="og:title" content="${esc(p.title)}"><meta property="og:description" content="${esc(p.desc)}"><meta property="og:url" content="${p.url}">
<meta property="og:image" content="${SITE}/img/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="VD Elevators by Vedanta Precitoltek Engineering, Visakhapatnam">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="${esc(p.title)}"><meta name="twitter:description" content="${esc(p.desc)}"><meta name="twitter:image" content="${SITE}/img/og-image.jpg">
<link rel="manifest" href="site.webmanifest">
<link rel="alternate" type="text/plain" title="LLM summary" href="llms.txt">
<script type="application/ld+json">${JSON.stringify({"@context": "https://schema.org", "@graph": graph})}</script>
<!--seo:end-->`;
}
const between = (h, a, b, mid) => { const i = h.indexOf(a), j = h.indexOf(b); if (i < 0 || j < 0) throw new Error("marker " + a); return h.slice(0, i) + mid + h.slice(j + b.length); };
function setHead(h, page) {
 if (!h.includes("<!--seo:start-->")) {
  h = h.replace(/<title>[\s\S]*?<\/title>\n?/, "").replace(/<meta name="description"[^>]*>\n?/, "").replace(/<script type="application\/ld\+json">[\s\S]*?<\/script>\n?/, "");
  h = h.replace(/(<meta name="viewport"[^>]*>\n)/, `$1<!--seo:start--><!--seo:end-->\n`);
 }
 return between(h, "<!--seo:start-->", "<!--seo:end-->", head(page));
}
const fill = (h, id, inner) => h.replace(new RegExp(`(<div[^>]*id="${id}"[^>]*>)[\\s\\S]*?(</div><!--/${id}-->|</div>)`), `$1${inner}</div><!--/${id}-->`);

// ---- index.html
let h = setHead(read("index.html"), "index");
h = fill(h, "stage", LIFTS.map(l => `<article><h3>${esc(l.t)}</h3><p>${esc(l.s)}. ${esc(l.p)}</p><ul>${l.f.map(x => `<li>${esc(x)}</li>`).join("")}</ul></article>`).join(""));
h = fill(h, "svc", SVC.map(s => `<article><h3>${esc(s.t)}</h3><p>${esc(s.p)}</p></article>`).join(""));
const faqHtml = `<!--faq:start--><section class="sec faq" id="faq" style="padding-top:0">
 <div class="wrap">
  <div class="center rv" style="margin-bottom:30px"><span class="eyebrow">FAQ</span><h2>Questions we hear often</h2><p class="lead">Quick answers about VD Elevators, our services and spare parts.</p></div>
  <div class="faq-list">${FAQ.map(([q, a], i) => `<details class="fq"${i ? "" : " open"}><summary>${esc(q)}</summary><p>${esc(a)}</p></details>`).join("")}</div>
 </div>
</section><!--faq:end-->`;
h = h.includes("<!--faq:start-->") ? between(h, "<!--faq:start-->", "<!--faq:end-->", faqHtml) : h.replace('<section class="enq" id="enquiry">', faqHtml + "\n\n" + '<section class="enq" id="enquiry">');
fs.writeFileSync("index.html", h);

// ---- parts.html
let pp = setHead(read("parts.html"), "parts");
pp = fill(pp, "catalog", `<p>${NPARTS} elevator spare parts in ${CATALOG.length} families, supplied by Vedanta Precitoltek Engineering (VD Elevators), Visakhapatnam.</p>` + CATALOG.map(g => `<section id="${g.id}"><h2>${esc(g.name)}</h2><p>${esc(g.note)}</p><ul>${g.parts.map(p => `<li>${esc(partName(p))}</li>`).join("")}</ul></section>`).join(""));
fs.writeFileSync("parts.html", pp);

// ---- crawler files
fs.writeFileSync("robots.txt", `# Search engines and AI assistants are welcome.
User-agent: *
Allow: /
Disallow: /tools/

User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-SearchBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Applebot-Extended
Allow: /
User-agent: Bingbot
Allow: /

Sitemap: ${SITE}/sitemap.xml
`);
fs.writeFileSync("sitemap.xml", `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">
 <url><loc>${SITE}/</loc><lastmod>${TODAY}</lastmod><changefreq>monthly</changefreq><priority>1.0</priority>
${fs.readdirSync("img/work").map(f => `  <image:image><image:loc>${SITE}/img/work/${f}</image:loc></image:image>`).join("\n")}
 </url>
 <url><loc>${SITE}/parts.html</loc><lastmod>${TODAY}</lastmod><changefreq>monthly</changefreq><priority>0.9</priority></url>
</urlset>
`);
fs.writeFileSync("llms.txt", `# VD Elevators · Vedanta Precitoltek Engineering

> Vedanta Precitoltek Engineering is an engineering company in Autonagar, Visakhapatnam, Andhra Pradesh, India (operating since 2020). It designs, manufactures, installs and services lifts under the VD Elevators brand, builds cranes and hoists, supplies ${NPARTS} elevator spare parts, and does CNC machining, water-jet cutting and fabrication. Tagline: Precision • Tolerance • Technical Squad.

- Website: ${SITE}/
- Address: D Block, Mini Industrial Area, Autonagar, Visakhapatnam 530013, Andhra Pradesh, India
- Email: vedantaengineering.01@gmail.com
- WhatsApp: https://wa.me/917702001596 (sales), https://wa.me/917032831498 (engineering)
- Managing Director: Sri Sarvasuddhi Likith Sai

## Pages
- [Home](${SITE}/): lifts, cranes, services, manufacturing, projects, FAQ, enquiry form
- [Spare parts catalogue](${SITE}/parts.html): ${NPARTS} elevator spare parts by family, with an enquiry list

## Lifts and cranes (VD Elevators)
${LIFTS.map(l => `- ${l.t} (${l.s}): ${l.p}`).join("\n")}

## Services
${SVC.map(s => `- ${s.t}: ${s.p}`).join("\n")}

## Manufacturing
- CNC machining, water-jet cutting, high-precision engraving
- Structural and heavy fabrication, piping, pressure vessels, marine work
- Hydraulic cylinders, power packs, cut gears, machinery spare parts, special bolts and nuts

## Elevator spare parts (${NPARTS} parts, compatible with ${BRANDS})
${CATALOG.map(g => `- ${g.name} (${g.parts.length}): ${g.note}`).join("\n")}

## FAQ
${FAQ.map(([q, a]) => `### ${q}\n${a}`).join("\n\n")}
`);
fs.writeFileSync("site.webmanifest", JSON.stringify({name: "VD Elevators · Vedanta Precitoltek Engineering", short_name: "VD Elevators", start_url: "/", display: "browser", background_color: "#f6f1ec", theme_color: "#24221f", icons: [{src: "img/logo-mark.png", sizes: "any", type: "image/png"}]}, null, 1));
console.log("ok", NPARTS, "parts,", FAQ.length, "FAQs");
