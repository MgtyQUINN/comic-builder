# Fixed set – mandatory before every comic

Do this for **every** comic, after the script is written and before any panel is drawn.

Why: an image AI does not remember the previous picture. If every panel is drawn freely, the
table changes, chairs and screens move, people stand in one place and then in another, and the
balloons end up far from the speaker with long tails. A text reminder ("same room") does not fix
this. Geometry and reused pictures do.

## 1. Build the set in 3D

- One model per location, made once: walls, windows, doors, shelves, table, chairs, screens and
  every prop that is seen more than once. Same objects, same size, same place in the whole book.
- Use `templates/fixed_set.py` (Blender, free, runs headless), `templates/fixed_set_sand3d.py`
  (the same room written with [sand3d](https://github.com/Sandflow-ai/sand3d), shorter and easier
  for an AI to write) or another 3D tool you have. Simple blocks and mannequins are enough; the
  model fixes geometry, not style.
- The sand3d variant needs no Blender app, only Python 3.13 (or 3.11) and `pip install sand3d`
  (bpy comes with it). Walls get windows and doors with `cut()`, repeated parts are placed with
  `at(part, on=[frames])`, and chairs and figures are built facing east and turned with `rz=`, so
  there is no corner arithmetic. Cameras and rendering are plain bpy in both templates.

## 2. Give everyone a fixed place

- Each character has **one seat or spot per scene** and keeps it. People sit or stand still while
  they talk. They move only when the story needs the movement; then name the new place and the
  panel where it happens.
- Prefer rewriting the action (no pulling up chairs, no pacing) over adding another position.
  Do not change dialogue to do this without asking the author.

## 3. Few camera setups

- Usually 3–5 per scene: one wide shot, one over-the-shoulder or close shot per speaker, one from
  behind, and a straight-on shot of screens, papers or other key objects.
- Keep the camera on the same side of the conversation. Who is left and who is right stays the
  same unless a true reverse angle is rendered from the model.
- Make a table that maps **every panel** to one setup.

```bash
blender -b -P "<folder>/set/fixed_set.py"                      # Blender template
<sand3d-env>/bin/python "<folder>/set/fixed_set_sand3d.py"     # or the sand3d template
<skill>/.venv/bin/python <skill>/scripts/set_sheet.py "<folder>/set/render"
```

**Show the sheet of renders and the panel → setup table. Wait for approval.**

## 4. One finished base image per setup

- Draw one finished picture per setup, with the 3D render as the **binding** first reference,
  then a style reference and the character sheets.
- Hands that do not tell the story are hidden in the base image: in the lap, in a pocket, behind
  the back, the body or an object, under a coat. If a hand must hold something, let the object
  cover the whole hand when the story allows it.
- The image AI may copy placeholder shapes as real objects (a cylinder standing in for a cape, flat
  blocks for buildings outside). Say in the prompt what each placeholder stands for.
- Check it against the render: same furniture, same seats, nothing added or moved, faces and
  clothes as on the character sheets.
- **Show ONE finished base image first and wait for approval** before drawing the others.

## 5. Reuse the base images

- Every panel in a setup starts from its base image. Vary with `focus` and `zoom`.
- When only an expression, a mouth or a hand with a story purpose changes: edit that region and
  paste everything else back from the base image pixel for pixel. Never redraw the whole room.
- Screen contents, signs and reflections are laid on top of the base image, not redrawn into it.
- Use the same base image again when the scene returns to the same place; change light or clothes
  only when the story says so, by editing that base image.

## 6. Balloons next to the speaker

- Leave real drawn space beside or above each speaker's fixed place when the base image is made.
- Put the balloon right next to the speaker. Keep the tail **short: at most about 8 mm** on the
  printed page. Set `"tail_max_mm": 8` in comic.json and keep hand-drawn `tail_polygon` tails
  within the same length. A long tail means the balloon is in the wrong place: move the balloon
  or choose another crop.

## Checklist

- [ ] One 3D model per location
- [ ] Fixed seat or spot for every character in every scene
- [ ] Every panel mapped to a camera setup
- [ ] Sheet of renders approved
- [ ] One base image approved
- [ ] All other base images checked against their renders
- [ ] Panels cropped or locally edited from base images
- [ ] No tail longer than about 8 mm on the printed page
