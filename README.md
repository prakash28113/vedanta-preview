# Vedanta Precitoltek Engineering: website

A static website (HTML, CSS, JavaScript). It has no server code and no database, and it runs on any hosting:
cPanel/Hostinger, Netlify, Vercel, GitHub Pages or Cloudflare Pages.

## Pages

- `index.html`: home page (slider, about, lifts and cranes, services, spare parts teaser, manufacturing, projects, enquiry)
- `parts.html`: the full spare parts catalogue with search, family filters and an enquiry list
- `fermator-door-parts.html`, `lift-guide-shoes.html` and 14 more: one landing page per spare part family (8+ parts), written by `tools/seo_build.js` from `parts.html`. Don't edit them by hand; edit `js/data.js` or the `FAM` list in the script and rebuild.

Stock photos load straight from Unsplash's servers (free licence; see CREDITS.md), so the site needs internet to show them.
To swap a photo, change its `photo-...` id.

## Folder

```
index.html          home page
parts.html          spare parts catalogue
css/styles.css      all styling (colours at the top: --cob, --y)
js/data.js          the spare parts catalogue: edit this to add or rename parts
js/config.js        contact email, phones, form delivery key
js/images.js        list of parts that have a photo (written by the image tool)
js/common.js        menu, enquiry form, enquiry list (shared)
js/home.js          home page slider and sections
js/parts.js         catalogue page
js/parts-art.js     drawn part images used until real photos exist
img/work/           client's own project photos (from the company profile)
img/parts/          spare part photos, one <part-id>.webp per part
tools/              image generator + parts list
```

## Deploy
Hosted on GitHub Pages (branch `gh-pages`, custom domain in `CNAME`, HTTPS enforced). Push the site files to `main` and `gh-pages`.

## SEO and GEO
Run `node tools/seo_build.js` after editing content (`js/data.js`, `js/home.js`). It rewrites the head tags and JSON-LD in both pages, the FAQ section, crawlable fallbacks for the lifts, services and parts sections, and `robots.txt`, `sitemap.xml`, `llms.txt` and `site.webmanifest`. Edit FAQ answers in the script.

## Enquiry form
Enquiries go to vedantaengineering.01@gmail.com through Web3Forms (key in `js/config.js`), with FormSubmit as a backup.
