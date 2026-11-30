# Vedanta Precitoltek Engineering: website

A static website (HTML, CSS, JavaScript). It has no server code and no database, and it runs on any hosting:
cPanel/Hostinger, Netlify, Vercel, GitHub Pages or Cloudflare Pages.

## Pages

- `index.html`: home page (slider, about, lifts and cranes, services, spare parts teaser, manufacturing, projects, enquiry)
- `parts.html`: the full spare parts catalogue with search, family filters and an enquiry list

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

Upload everything except `tools/` and this README to the site's public folder (`public_html` on cPanel).
On Netlify you can drag and drop the folder at app.netlify.com/drop.

## Make the forms deliver to the inbox (free, 2 minutes)

1. Go to https://web3forms.com and create an access key for **vedantaengineering.01@gmail.com**.
2. Open `js/config.js` and paste the key into `web3formsKey: ""`.
3. Upload `js/config.js` again.

Without a key, both forms still work: they open the visitor's email app with the enquiry already written,
and they offer a Copy button.

## Spare part photos

The supplier brochure's photos carry the Marck Industries watermark and belong to Marck, so the site does not use them.
`tools/generate_images.py` makes a clean white-background photo for every part with free Hugging Face models
(Qwen-Image, falling back to FLUX.1-schnell). Every part has a written description of what the real part looks like.

```
pip install gradio_client pillow
python tools/generate_images.py --dry            # preview the prompts
python tools/generate_images.py                  # make all missing images
python tools/generate_images.py --redo <part-id> # remake one that looks wrong
```

Free GPU time is limited per day. If the quota runs out, the script stops and keeps what it made; run it again later.
A free Hugging Face read token, set in your own terminal as `HF_TOKEN`, raises the limit. Never paste a token into a chat or commit it.
Part IDs are listed in `tools/parts.json`.

**Check every generated image against the real part before going live.** AI images of niche lift parts can be wrong in detail,
and the client's customers will notice. Remake any that look wrong, or replace them with the client's own photos.
To use your own photos, save them as `img/parts/<part-id>.webp` and run the script with `--dry`, which also refreshes `js/images.js`.
Until a part has a photo, the site shows a line drawing for it.

## Content to confirm with the client

- Logo: the header uses a vector redraw of the VD logo. Swap in the original vector file if they have one.
- Which lift and crane types to feature, and any client logos or certifications they can show.
- Whether to show "Fermator-compatible" style brand names. Brand names identify fit only, and the page carries a trademark note.
