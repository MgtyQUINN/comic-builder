# Binding continuity throughout the work

Applies from planning before the first illustration, during every generation, crop, fix and
lettering pass, and at export. A final check comes in addition; it does not replace following
these rules all the way.

## The template is the basis for the drawing

Use the project's current template, approved character sheets, 3D set, room map and locked
references as the binding source of truth. Make no exceptions for speed, a prettier composition
or to get finished. Change the camera or panel layout within the source of truth. Never move
furniture, windows, doors or people to new physical places to make a picture fit. A person moves
only when the story shows or establishes the move; then record the new place and when it happens.

On conflict: follow the user's latest explicit choice. If the source of truth is still unclear or
cannot be followed, clarify the specific conflict before dependent work. Do not invent a deviation
or reopen choices already settled. A locked source must be followed; writing "locked" again is not
a fix.

## Before every panel and every edit attempt

Read the relevant references again and write a short panel record in the project's continuity log.
Use `templates/panel-continuity.json` as the field template. Record:

- Which actual source files and versions govern the room, characters, props and clothes.
- The room's physical directions, where the furniture is, each person's position/seat and body
  direction. Use room coordinates or unambiguous fixed places, not only image left/right.
- The camera position and view direction, and where each person therefore appears in the image.
  In a reverse angle the image sides often swap; the people's physical seats do not. Never mirror
  the whole image to fix one error.
- Action, time and scene outfit. Clothes, shoes, shirt tucked in or out, hair, light and props
  follow the scene agreement. Do not carry a scene outfit over to other scenes.
- Every visible arm and hand, following the anatomical method below; contact between people, which
  hand holds what, and the ring's hand and finger and when in the story it exists.
- The actual speaker of each line, reading order and room for balloons, without changing where a
  character stands for the sake of the text.

When the room is modelled, use its existing 3D model and a camera from the same model as the basis
for the drawing. Include the camera/blocking render and the relevant character and detail references
in the generation. A text reminder alone does not replace the available geometry. For a new angle:
derive the new projection from the same room and the same seats first.

## Right and left hand – the anatomical truth

The right hand always belongs to the person's right shoulder and right arm. The left hand always
belongs to the person's left shoulder and left arm. This holds whether the figure is seen from the
front, from behind, in profile, upside down, lying down, in a real mirror, or with the wrist, palm or
back of the hand rotated towards the camera. Image left/right is not the person's anatomical
left/right.

Follow each visible chain from the specific person: shoulder → upper arm → elbow → forearm → wrist →
hand → fingers. Decide the arm before drawing the hand. Keep the anatomical side through rotation; a
rotated right hand never becomes a left hand. A real mirror image must be derived from the same person
and room, never used to explain a wrong hand.

To decide the shape of the hand, use this base pose as reference: fingertips up, wrist down. With the
palm towards the camera, the right thumb is on the image's right side and the left thumb on the
image's left side. With the back of the hand towards the camera, the right thumb is on the image's
left side and the left thumb on the image's right side. This is only the base pose: rotate the whole
anatomically correct hand into the actual pose; never use these image sides as a shortcut when the
hand is rotated or the camera has moved.

Check where the thumb attaches at the base of the hand, the thumb pad on the palm side, the little
finger on the opposite edge, the finger order thumb–index–middle–ring–little, the knuckles on the back
of the hand, the wrist rotation and any bend at the elbow. Five fingers alone do not prove correct
anatomy. No extra, merged or detached fingers or hands. The project's approved human, prosthetic or
android design decides the surface; an android hand must not become a human hand after a clothing fix.

When people touch, both people's hands must be traceable to the correct shoulder, and over/under, grip
and weight must make sense. A ring follows the agreed anatomical hand AND the ring finger through every
angle. Hidden fingers or a hidden ring are recorded as hidden / not visually verifiable; never add an
extra hand or move the ring to make it visible.

Write the relevant anatomical hand, visible palm/back, rotation, thumb side in this projection,
contact and ring placement into the generation or edit prompt of every affected panel. Do not rely on
the model remembering the previous image, or on a general "correct hands" sentence being enough.

## During the work and after every attempt

Compare the actual drawing with the panel record, the 3D basis, the character sheets and the
neighbouring panels before it is used in the book or as a new reference. Inspect hand and wrist at
sufficient magnification; a small contact sheet or a correct prompt is not proof. Also check the rest
of the image after local fixes: a repaired ring may have changed the hand, and a new garment may have
removed mechanical fingers or moved a person.

Record per point: checked and correct, hidden / not verifiable, or a specific error. Never mark a panel
approved while a visible requirement still deviates. Keep the last approved source until the new fix
is checked. Never build on a known error. Respect the limit on repeated failed attempts in the main
instructions; narrow the repair or report the specific limitation instead of delivering an error as
fixed.

## Lettering and delivery

Illustration and speech balloons/captions are separate, editable elements. Tails point to the actual
speaker in the current camera angle; balloons never cover faces, hands or decisive action. Check the
page export after cropping and lettering, not just the source images. Update page numbers and the
print page count when pages are reflowed.

State exactly what has been fixed, checked, left unresolved and uploaded. Never call the comic finished
or all hands checked before that is actually done. A successful PDF export proves the layout, not the
visual continuity. These instructions are working requirements; the image AI and the build script give
no automatic guarantee of correct anatomy or room geometry.

## Face-free lettering and anatomical continuity – 30 November 2026

Applies to every new comic and every update of an existing draft, from the first prompt to the last
page export. The user should not have to repeat these requirements.

- A right hand must always be traceable to the same person's right shoulder, and a left hand to the
  left shoulder: shoulder → upper arm → elbow → forearm → wrist → hand → fingers. Camera angle,
  rotation and palm/back do not change the anatomical side. Check where the thumb attaches and points,
  the grip, contact, watch and any ring against the actual projection. Hidden parts are recorded as
  hidden, never as visually checked. Never mirror the whole image to fix one hand.
- No speech balloon, thought balloon, caption, sound effect or tail may cover, cross or touch a face,
  eyes, mouth or head outline. Keep a visible gap. The tail points towards the right speaker but ends
  outside the face. This also applies to long and hand-drawn polygon tails, tails between panels and
  people in the background.
- Check the balloon body, text, outline and the whole course of the tail, not just its tip. Do not add
  a tail if the speaker can be shown more clearly with a shorter tail and better balloon placement.
  Move or reshape the text; do not move people's locked positions or hide the action to make room.
  Change the panel layout when needed.
- Check the actually rendered page after final cropping, scaling, frame breaks, overlays and
  lettering, and repeat for every format. Check every affected panel at reading size and magnified.
  Contact sheets are an extra, never the only face or hand check.
- Face detection, automatic balloon placement and limited tail length are aids, not guarantees. They
  can miss profile faces, hidden heads, background people and crossing tails. Keep a per-panel log of
  checked/correct, hidden/not verifiable or specific error. Do not deliver as finished while a visible
  error or a required check remains.

## Fixed set before every comic – 3 December 2026

Free redrawing of each panel moves furniture and people and forces long balloon tails. Before any
panel is drawn, follow [fixed-set.md](fixed-set.md): one 3D model per location, a fixed seat for every
character, a few camera setups, one approved base image per setup reused for all its panels, hidden
hands where they tell nothing, and balloons next to the speaker with tails of at most about 8 mm.
