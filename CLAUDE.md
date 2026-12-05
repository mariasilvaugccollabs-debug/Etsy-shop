# Etsy digital products: MaridigitalshopCo

Etsy shop of digital products (clip art, editable cards), promoted on Pinterest.
Talk to the user in European Portuguese. Listings and pins are in English.

## Rules (always)
- Texts never say the user designed the products.
- Every description includes the line "Made with AI assistance and human-tested." in the PLEASE NOTE section. The user decided this on 2026-12-05, after Etsy's AI policy update of 22 October 2026. `who_made` stays `i_did`. Listings published before that date stay unchanged (the user decided not to edit them).
- Get the user's OK before every AnythingMCP write call (create, upload, publish), unless they already approved the whole plan in this conversation.
- Never ask for passwords, API keys or tokens in chat.
- Do not copy other sellers' designs: research trends, then draw our own.
- Do not put files on third-party hosting.
- Save tokens: look only at contact sheets (`sheet.py`) and listing images, not every file. Edit files with small patches instead of rewriting them. Gather feedback in one round.

## Clip art pipeline (`clipart/`)
A pack `<p>` is made of these Python modules, which return SVG drawn in code:
- `<p>_core.py`: palette, SVG filters, primitives, `page()`, `FONTS`
- `<p>_illus.py` (`ILLUS`), `<p>_words.py` (`WORDS`), `<p>_frames.py` (`FRAMES`), `<p>_patterns.py` (`PATTERNS`, 300x300 seamless tiles built with `vd_patterns.wrap/tossed`)
- `packs/<p>.env`: PACKNAME, SHORT, TITLE, sizes ILL/WRD/FRM, COUNTS, SIZES, IMGS (3 illustration file names shown in the PDF), NZIP
- `listing_<p>.py`: listing images and pins (uses `listing_pack.Pack`)

Build everything with one command: `./make_pack.sh <p>`.
To run only some steps: `./make_pack.sh <p> export zip`.
- Steps: build, render, export, guide, zip, listing.
- Output in `final_<p>/`:
  - folders 01_Illustrations, 02_Word_Art, 03_Frames_Tags_Borders, 04_Digital_Papers_12x12
  - `zips/`
  - READ_ME PDF
  - `listing/*.jpg` (8 listing images, 3000x2250, and pins, 1000x1500)
- Contact sheet: `WORK=work_<p> python3 sheet.py illus_ out.jpg 7`
- Etsy allows 5 files per listing, each up to about 20 MB. `package.py` fills ZIPs up to 19 MB each. If a pack is too big, lower ILL/FRM in the .env.
- Existing packs:
  - `vd` (watercolor, the original build used `work2` and `final`)
  - `retro`
  - `cute`
- Texts: `final_<p>/listing_texts.md`, with title (max 140 characters), 13 tags (max 20 characters each), description and pins.

## Publishing on Etsy (AnythingMCP)
- shop_id 69483667, currency EUR.
- AnythingMCP allows only **50 file uploads per day**. One listing uses about 13 (8 images and 5 files).

Steps:
1. Call `etsy_create_listing_draft` with:
   - type `download`, taxonomy_id `6844` (Clip Art & Image Files);
   - who_made `i_did`, when_made `2020_2026`, is_supply `true`;
   - return_policy_id `1`, quantity `999`, should_auto_renew `true`, is_taxable `true`;
   - tags as a comma-separated string.
2. For each file, call `file_upload_link` with `{filename, size_bytes}`. Then upload it with `curl -sS -H 'Content-Type: application/octet-stream' -T <file> <upload_url>`. Upload one at a time and retry on 429.
3. Call `etsy_add_listing_image` with `image_url: <file_ref>`, plus rank and alt_text.
4. Call `etsy_upload_listing_file` with `file_url: <file_ref>`, plus name and rank.
5. Call `etsy_set_listing_property` for each property below.
6. Call `etsy_edit_listing` with state `active`, who_made, when_made and is_supply.

Properties for taxonomy 6844:

| Property | ID | Values |
| --- | --- | --- |
| Craft type | 47626759760 | 538 Card making & stationery, 584 Scrapbooking, 541 Collage, 562 Kids' crafts |
| Primary color | 200 | Pink 7, Red 9, Yellow 11, Orange 6, Purple 8, Blue 2, Brown 3, Beige 1213 |
| Secondary color | 52047899002 | same value IDs as Primary color |
| Holiday | 46803063659 | Valentine's Day 48, Christmas 35 |
| Art subject (max 3) | 400394338806 | Love & friendship 439, Food & drink 425, Flowers 2952, Animal 2558, Humorous saying 2954, Phrase & saying 2962 |

## Status (2026-12-05)
- Live:
  - 3 Christmas cards
  - Watercolor Valentine clip art (4632918342, €6.90)
  - Retro Valentine clip art (4633027655, €5.90)
- **Not finished: Cute Critters (4633033496, €5.90) is a draft.**
  - Done: images 1–5 and all properties.
  - Still to upload: images `final_cute/listing/06_papers.jpg`, `07_ideas.jpg` and `08_details.jpg` (ranks 6–8; alt texts below).
  - Still to upload: the 5 ZIPs in `final_cute/zips/`, which already include the PDF. They are not in git; recreate them first with `cd clipart && ./make_pack.sh cute`.
  - Then publish.
  - Alt texts for images 6–8:
    - 6: "Fourteen cute Valentine digital papers: critter faces, crayon hearts, gingham, sweet treats and rainbows"
    - 7: "Ideas: classroom Valentine cards and stickers made with cute critter clip art"
    - 8: "File details: 99 PNG and JPG files, 300 DPI, 5 ZIP files, commercial use"
- New Year's Eve Party Kit 2027 is **live: 4633280042** (€6.90, taxonomy 1350 Party Games, is_supply false). The user published it by hand on 2026-12-05. The old draft 4633272610 is a duplicate that the user deletes in Etsy.
  - Alt texts for images 1–8 are in `nye/final/listing_texts.md`.
  - Pins: 8 in `nye/listing/pin_*.jpg`, made by `nye/pins_v2.py` (run after `listing.py`). Texts and posting calendar in `nye/final/pinterest.md`. The user chose this pin style (2026-12-05): dark marble table with gold confetti and glasses, cream label card with a short, huge, heavy black headline (Bodoni Moda 900), product big, gold "Instant download" strip. Thin gold text on dark was hard to read: avoid it. Use this style for future pins.
  - Alt texts for images 1–8:
    - 1: "Printable New Year's Eve party kit 2027 in black and gold Art Deco style with a HAPPY NEW YEAR banner"
    - 2: "All 27 printable pages of the New Year's Eve party kit"
    - 3: "New Year's Eve party games: bingo cards, traditions trivia and Toast or Tell cards"
    - 4: "Welcome to our New Year's Eve 2027 sign, fill-in invitations and Cheers to 2027 bar sign"
    - 5: "New Year's Eve decorations: cupcake toppers, photo booth props, food tent cards and banner"
    - 6: "2026 year in review, 2027 predictions and resolution cards"
    - 7: "Countdown to midnight bag tags, Toast or Tell cards and photo booth props"
    - 8: "What's included: 27 pages, US Letter and A4 PDF files, instant download"
- Pins (Pinterest) for retro and cute: texts in `final_<p>/listing_texts.md`, images in `final_<p>/listing/pin_*.jpg`.
- Next: a Christmas clip art pack (new conversation).

## Other products (not clip art)
- `galentine/`: Galentine's Party Games, a 25-page printable PDF in the watercolor style.
  - `build.py` makes the HTML pages and `render.js` turns them into PDFs (US Letter and A4) plus page previews.
  - `listing.py` + `listing_render.js` make the listing images; `pins_v2.py` makes the pins.
  - Output in `final/`. Not on Etsy yet.
- `nye/`: New Year's Eve Party Kit 2027, a 27-page printable PDF in the Neo Deco style (emerald-black, gold, ivory; Bodoni Moda + Josefin Sans; no watercolor, no script fonts).
  - `build.py` makes the HTML pages, `render.js` makes the PDFs (US Letter and A4) and previews, `check.js` flags anything that runs off a page.
  - `listing.py` + `listing_render.js` make the listing images; `pins_v2.py` makes the pins. Gold text is solid colour (gradient text leaves lines in the PDF); the gold gradient is only on SVG ornaments.
  - Output in `final/` (PDFs, `listing_texts.md`) and `listing/`. Live on Etsy as 4633280042 (see Status).
- `wedding/`: Wedding Budget Planner, an .xlsx file for Excel and Google Sheets.
  - `build.py` makes the workbook; `DEMO=1 python3 build.py` makes a version full of sample data, used only for the screenshots.
  - Recalculate with the xlsx skill's `recalc.py`.
  - Screenshots come from a LibreOffice PDF export, in `prev/shot_*.png`.
  - Output in `final/`. Not on Etsy yet.
