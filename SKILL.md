---
name: comic-builder
description: Turn a screenplay, short story, synopsis or idea into a finished comic / graphic novel – pages with panels, the same characters on every page, real speech balloons, thought bubbles, captions and sound effects set as text (never baked into the AI image), in colour or black-and-white, delivered as a reading PDF, a print file with bleed and a flip-book. The user picks colour or black-and-white and the inspiration (e.g. classic Marvel four-colour, newspaper adventure strips like Agent X9, ligne claire like Tintin, manga, noir) and any image AI they like. Use whenever the user says comic, graphic novel, comic book, manga, bande dessinée, webcomic pages, "make my script into a comic", "pages with panels and speech balloons", or wants a story turned into sequential art.
---

# Comic builder

From script or idea to a finished, printable comic.


## Mandatory face clearance and anatomical checks – 30 November 2026

Apply the [continuity contract](references/continuity-contract.md) to every new comic and every revision. Trace RIGHT shoulder to RIGHT hand and LEFT shoulder to LEFT hand in every pose; inspect the complete arm, wrist, thumb, grip and props. Keep every balloon, caption, thought balloon and its entire tail clear of every face and head outline, with a visible gap; point to the actual speaker without entering the face. Check the final rendered page after crop, overlays, lettering and each format change. Face detection and shortened tails do not guarantee clearance. Record each affected panel as checked/correct, hidden/not verifiable, or a specific unresolved defect. Do not accept or deliver a panel with known defects or pending required checks.


## Binding continuity throughout production

Read and follow [the binding continuity instructions](references/continuity-contract.md)
BEFORE planning or drawing any panel and throughout every edit. Approved templates,
3D models, room maps and locked character/prop references are the source of truth,
not suggestions and not merely a delivery checklist. Never substitute a different
physical arrangement for speed or composition. Use the actual room/camera render.

Write a per-panel continuity record using `templates/panel-continuity.json` before
generation: sources, fixed world positions/seats, camera and projected image sides,
outfit/scene phase, each arm's anatomical side and shoulder-to-finger chain, palm/back
orientation and thumb side, ring hand/finger, props and speakers. Put the relevant
explicit constraints in that panel's prompt. RIGHT hand belongs to RIGHT shoulder;
LEFT hand belongs to LEFT shoulder in EVERY orientation, including upside down.

Check the actual result against that record and adjacent panels after EVERY attempt,
before accepting it or using it as a reference. Inspect hands close up. A plausible
image, correct prompt or successful PDF build is not proof of continuity. Do not
continue from a known error or claim a pending check is complete. Clarify an actual
unresolved conflict before dependent work; honor the user's latest explicit choice.

**The one rule that makes it work:** the image AI only makes *pictures* – one panel at a time,
always without any text. All lettering (balloons, captions, sound effects, titles) is set by
`scripts/build_comic.py` as real text. So the spelling is always right (also å, é, ñ, ü …), lines
can be fixed without new images, the book can be translated with the same images, and the pages
are clean and printable.

```
script / idea
  → 1 clarify  → 2 agree on the look → 3 comic script (comic.json) → 4 sketch PDF ⟶ user approves
  → 5 character sheets → 6 fixed set in 3D ⟶ user approves set and ONE base image
  → 7 trial panels ⟶ user approves → 8 all panels
  → 9 lettering → 10 quality check → 11 deliver (PDF, print, flip-book)
```

Talk to the user in their language. Write image prompts in English. Lettering is in the book's language.

**Folder per comic** (create it where the user keeps their work):
`<Title>/` with `comic.json` (or `make_comic.py` → `comic.json`), `characters/`, `panels/`,
`prompts/`, `set/` (3D model, renders, base images), and the built PDFs. Keep every version: build new ones with `--variant "<name>"`,
never overwrite a version the user has seen.

**Setup once** (in the skill folder): `python3 -m venv .venv && .venv/bin/pip install pillow numpy`
(needed for the print styles). Google Chrome, Chromium or Edge must be installed (it renders the
pages). macOS adds automatic face framing and PNG export; on Windows/Linux, PNG export needs
`pdftoppm` (poppler) or `pip install pymupdf` in the .venv.

## 1. Clarify (at most four questions)

- **Source:** a script (PDF/Fountain/FDX/docx), a short story, a synopsis, or an idea. Read it yourself.
- **Length:** trial chapter (8–12 pages, the recommended start), short comic (24–48 pages) or a
  full graphic novel (`references/adaptation.md`).
- **Format and language:** `us` (US graphic novel 168×260 mm), `a5`, `a4` or `album` (240×320).
- **Image AI:** whatever the user has – Google Flow/Gemini, ChatGPT, Midjourney, Firefly, an API,
  local Stable Diffusion, or existing pictures (`references/image-engines.md`).

## 2. Agree on the look – colour or black-and-white, and the inspiration

Read `references/styles.md`. Ask:
1. **Colour or black-and-white?** → `print_style`: `none` (full colour), `four-color` (classic
   four-colour print), `bw-ink`, `bw-screentone`, `greyscale`.
2. **What should it feel like – which comics do you love?** Offer the catalogue (classic
   four-colour superhero, modern superhero, ligne claire, Franco-Belgian adventure, humour
   cartoon, painted, watercolour, colour noir; newspaper adventure strip, pulp with screentones,
   stark noir, manga, underground, graphic memoir, ink and wash, horror) or take the user's own
   references.

Names of series, publishers and artists are only for the conversation. **Never write them into
image prompts** – translate the inspiration into technique words and put that sentence in `style`.
Say the agreement back in one sentence and record it in the project notes.

## 3. Write the comic script

Read `references/adaptation.md`, `references/page-rhythm.md` and `references/comic-json.md`.
- Split the story into pages. Every page ends with a hook; reveals go on **left-hand pages**
  (even numbers – seen only after the page turn). Page 1 is a right-hand page.
- 3–6 panels per page (average ~5), rarely more than 7. Splash only for big moments.
- **Variety:** 2–3 calm grid pages, then one that breaks the pattern. Use the ready-made layouts
  (`"layout": "diagonal"`, `"inset"`, `"round"`, `"zoom-steps"`, `"montage"`, `"spread-panorama"`,
  `"spread-monologue"` … 27 in all). Spreads always start on a left-hand page. Consider at least
  one spread per chapter.
- At most ~25 words per balloon, 2–3 balloons per panel, ~150–200 words per page. Cut film
  dialogue by about half.
- Every panel gets an `id`, a shot (wide / medium / close-up / over-the-shoulder / bird's-eye),
  a `prompt` (English) and its `text` in reading order (left→right, top→bottom; arrange balloons in reading order without moving characters out of their locked physical positions).
- Use the author's own lines, names and events. Invent nothing.

For anything longer than ~40 pages write the script as a generator: copy
`templates/make_comic.py` into the comic folder and fill in characters, places, look and pages.

## 4. Sketch PDF – and wait for approval

Build the book before there are images. Panels without an image become grey placeholders with
the id and the start of the prompt, and the lettering is already in place:

```bash
python3 <skill>/scripts/build_comic.py "<folder>/comic.json" --plan > "<folder>/plan.txt"
python3 <skill>/scripts/build_comic.py "<folder>/comic.json" --variant sketch --png
```

`--plan` lists each panel's size and the image ratio to make it in (16:9, 4:3, 1:1, 3:4, 9:16).
(With the generator: run `make_comic.py` again after `--plan`, so balloons are sized to the real
panels.) Show the sketch pages and a short page list (page → what happens). **Make no images until
the user says go.**

## 5. Character sheets

One sheet per main character (front, three-quarter, profile, 2–3 expressions, white background,
no text) in the agreed style. Use the engine's character/reference feature so faces stay the same.
Write the traits in `characters` and repeat what is easy to get wrong in every prompt
("satchel over his RIGHT shoulder"). Show the sheets before panels are made.

## 6. Fixed set – mandatory before every comic

Read and follow [references/fixed-set.md](references/fixed-set.md). **No panel is drawn before this
is done**, also in short comics and in new editions of an old one.

1. Build each location once in 3D (copy `templates/fixed_set.py` or the sand3d variant
   `templates/fixed_set_sand3d.py` to `<folder>/set/`, or use another 3D tool): identical walls,
   table, chairs, screens and props in the whole book. If sand3d is installed, prefer the sand3d
   variant: shorter code, openings with `cut()`, objects turned with `rz=`.
2. Give every character a fixed seat or spot. People sit still while they talk; they move only when
   the story needs it.
3. Choose a few camera setups per scene and map every panel to one of them. Render, make the sheet
   with `scripts/set_sheet.py`, show it and **wait for approval**.
4. Draw one finished base image per setup with the render as binding reference. Hide hands that tell
   nothing. **Show ONE base image and wait for approval** before the others.
5. Every panel is a crop or a local edit of its base image; paste everything else back unchanged.
6. Balloons go right next to the speaker with a short tail, at most about 8 mm on the printed page
   (`"tail_max_mm": 8` in comic.json).

## 7. Trial panels

3–4 panels from different pages (wide shot, close-up, a dark scene), made from the approved base images. Build them with the print
style. If the user hesitates between colour and black-and-white, build both from the same images
(`--print-style none` / `--print-style bw-ink`, each with its own `--variant`). Lock `style` and
`print_style` when approved and never change them mid-book.

## 8. All panels

- Start each panel from the base image of its camera setup (section 6) – never redraw a room freely.
  One image file per panel in the ratio from `--plan`, saved as `panels/pNN-N.jpg` (page NN, panel N);
  the prompt in `prompts/pNN-N.txt`.
- Every prompt ends with the style sentence and
  `No text, no letters, no numbers, no speech bubbles, no captions, no logos, no panel borders.`
- Give balloons room with **real drawn surroundings** above the heads: `generous headroom, the ceiling and upper wall with shelves and lamps visible above the characters`. **Never** ask for a reserved zone ("reserve the top 30 %", "empty / negative / quiet space", "heads entirely below") – the model paints a flat, single-colour band and cuts the heads off.
- **Continuity of the room:** say in every prompt where people already in the scene are, especially those who fell or sat down (`the bald thug lies unconscious on the floor right in front of the glass counter, where he fell`). The model does not remember the previous panel.
- One image can serve several panels with different `focus` ("x% y%") and `zoom` (1–3) –
  alternate crops without new images. A crop does not reverse the camera or change physical seat positions; a true reverse angle needs its correct geometric view.
- Work panel by panel from the continuity record. Validate each actual image against the model and references before continuing; use a contact sheet additionally for sequence rhythm, never as the sole hand/anatomy check.

**Fixed workflow for panels that break the frame or must become wider** (plan them from the start,
not only when something needs repair):
1. Mark them in the script (`"break": true` on the panel – a planning marker, the builder ignores it)
   and make them with the whole figure, feet included.
2. **Photoshop** (or another background remover) cuts the figure out (Select Subject) and fills the
   old silhouette.
3. **Nano Banana** (Google Flow / Gemini) enlarges or extends where the figure is cut off (shoulder,
   legs); an image model makes a wider room without the figure when the panel must become wider.
4. **Photoshop** adds the outline and shadow; the cut-out goes into comic.json as `overlay`.
5. **Photoshop Generative Fill** fixes hair, walls and flat bands; **Nano Banana** fixes hands.

## 9. Lettering

Build with a grid and look at every page:

```bash
python3 <skill>/scripts/build_comic.py "<folder>/comic.json" --grid --png --pages 3-4
```

The grid shows 10 % squares in each panel. For each balloon set `x`, `y` (top-left corner in % of
the panel), `w` (width in %, so the text runs 2–4 lines) and `tail` ([x, y] in %) pointing **just
at the mouth or chin**, never into the face. Balloons must not cover faces, hands or key objects.
Captions sit in a corner (`x: 0, y: 0`). Build without `--grid` when it is right.

**Short tails.** Move the balloon next to the speaker first; keep tails at most about 8 mm on the page
(`"tail_max_mm": 8`). **The tail must point clearly at the speaker.** Only when the balloon cannot be
placed close enough, use `tail_polygon`: `[[x,y] base1, [x,y] base2, [x,y] tip]` in % of the panel, base on the balloon's lower edge, tip just above the head or at the mouth. Check that no tail points into an empty wall or into a forehead.

## 10. Final export check — in addition to continuous checks

These are additional export checks, not the first continuity check. Follow “Binding continuity throughout production” at every production step. Look at every page (PNG from `--png`):
- Same face, hair and clothes from panel to panel; props in the right hand / on the right side.
- No text or letters inside the AI images (remake the panel – never cover it up).
- Balloons read in the right order, tails point at the right person, no text is cut off.
- No heads cut by the panel edge (the build warns: `WARNING: a face does not fit …`).
- **Flat bands:** no single-colour field with a hard horizontal edge at the top of a panel cutting heads.
- **Continuity of the room:** people who fell stay where they fell in the next panels; chairs, doors and props stay put.
- **Fixed set:** compare panels from the same setup – same table, chairs, screens and seats. No tail
  longer than about 8 mm on the page.
- **Overlays:** a figure breaking the frame is whole, has no "ghosts" (leftovers of the old figure, a double arm), and covers no text.
- Each page ends with a hook; reveals come after a page turn.
Remake a panel at most twice; then repair it instead (below) or tell the user what is still wrong.

### Repairing a panel

| Job | Tool | Note |
|---|---|---|
| Hair, wall, ceiling, filling a flat band, extending upward | Photoshop Generative Fill | a short *description* of what goes inside the selection ("wet blond hair, dark wall"); an instruction like "Edit this panel…" removes the subject |
| Hands, extending a body, moving a person in the panel | Nano Banana (Google Flow, Gemini) with the panel as reference | an *instruction*: "Edit this comic panel. Move ONLY … Keep everything else exactly the same." |
| An empty room without the main figure (wider panel) | any image model with the panel as reference | then put the cut-out figure back on top |
| Cut-out, scale, outline and shadow | Photoshop (Select Subject) or any background remover + Pillow | |

Edit results usually come back as 16:9: crop them back to the panel's own framing before use. Always make two variants and let the user choose from a sheet (original | A | B).

### Breaking the frame

A figure, a foot, a hand, a weapon, a sound word – anything can break out of the panel. Use it on 3–5 big moments, not on every page. Recipe: cut the figure out; remove the old figure from the background by filling its whole silhouette grown by ~10 px; scale from the point that must stay put (the feet when standing, the hand when holding someone); move by the face and hair (not the shoulders) so the head clears the gutter; add a 3 px ink outline and a soft shadow; clip it at the frame line on the sides that should not break. In comic.json: the empty background as `image`, the figure as `"overlay": {"image","x","y","w"}` (y may be negative).

## 11. Deliver

```bash
# reading PDF + page images
python3 <skill>/scripts/build_comic.py "<folder>/comic.json" --variant final --png
# flip-book (one HTML file, spreads like a printed book)
python3 <skill>/scripts/flipbook.py "<folder>/pages-png - final" "<folder>/<Title> - flip-book.html" --title "<Title>"
# print file: 3 mm bleed, full resolution
python3 <skill>/scripts/build_comic.py "<folder>/comic.json" --bleed 3 --variant print
```

**Copyright line** with the © sign ("Copyright © 2026 Name") on the copyright page and the title page.

Also useful: a version without lettering (empty `text` lists, `--variant "no text"`) for
translation and layout programs. For print: page count divisible by 4, see `references/publishing.md`
(copyright of AI images, ISBN, resolution).

## Scripts

| Script | What it does |
|---|---|
| `scripts/build_comic.py` | comic.json → HTML + PDF via headless Chrome (two steps: the page script draws the balloons, then a static page is printed). `--plan`, `--grid`, `--pages`, `--png`, `--bleed`, `--format`, `--variant`, `--print-style`, `--px` (reading PDF downsizes images to 1600 px; print with `--bleed` uses full resolution) |
| `scripts/comic_aliases.py` | English field names ↔ internal names |
| `scripts/print_style.py` | the print styles (Pillow + NumPy in `.venv`); dot size is computed per panel so the screen is the same size on the whole page |
| `scripts/layouts.py` | geometry of the 27 ready-made layouts |
| `scripts/focus.py`, `scripts/faces.swift` | automatic framing with Apple Vision (macOS; skipped elsewhere) |
| `scripts/pdf_to_png.swift` | PDF → page001.png … on macOS (used by `--png`) |
| `scripts/set_sheet.py` | 3D renders → labelled sheet of camera setups for approval |
| `templates/fixed_set.py` | Blender script: one room, fixed seats, named camera setups (section 6) |
| `templates/fixed_set_sand3d.py` | the same room, seats and setups written with sand3d (`pip install sand3d`, Python 3.13/3.11; no Blender app needed) |
| `scripts/flipbook.py` | page PNGs → one self-contained flip-book HTML |
| `templates/make_comic.py` | comic script as a generator, with all looks from `styles.md` |
| `fonts/` | Comic Neue (lettering) and Bangers (sound effects, titles), both SIL OFL – free, also commercially |
