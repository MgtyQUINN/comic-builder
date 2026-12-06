"""Fixed set for a comic, written with sand3d: one room, fixed seats, a few named camera setups.
The same room, seats and setups as fixed_set.py, in shorter code (references/fixed-set.md).

sand3d (github.com/Sandflow-ai/sand3d, Apache-2.0) is 3D modelling in Python over Blender's bpy.
Install it once in its own environment (Python 3.13, or 3.11; bpy comes with it):
    uv venv --python 3.13 ~/sand3d-env && uv pip install --python ~/sand3d-env/bin/python sand3d
    # or: python3.13 -m venv ~/sand3d-env && ~/sand3d-env/bin/pip install sand3d

Copy this file to <comic folder>/set/, replace the example room, seats and setups, then run:
    ~/sand3d-env/bin/python set/fixed_set_sand3d.py                  # all setups
    ~/sand3d-env/bin/python set/fixed_set_sand3d.py "A1 wide"        # only the named setup(s)
Renders go to set/render/, the model to set/fixed_set_sand3d.blend.

Units are metres, x = east, y = north, z = up. Directions are degrees: 0 = east, 90 = north.
sand3d basics used here: every solid starts on z = 0, centred in x and y; at() places it;
at(part, on=[frames]) repeats it; cut() makes openings; group() + at(..., rz=) turns a whole object.
Cameras and rendering are plain bpy (sand3d has no camera verbs).
"""
import os
import sys

import bpy
from mathutils import Vector
import sand3d as s3d

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "render")
os.makedirs(OUT, exist_ok=True)
ONLY = sys.argv[1:]
s3d.empty_scene()
s3d.units("m")
SCENE = bpy.context.scene

WALL = "#e5dac8"; WOOD = "#bc9976"; FLOOR = "#ad9076"; TEAL = "#3f9595"; BLACK = "#303035"   # sRGB hex
SCREEN = "#e1f1f9"; GLASS = "#81a2c4"; WHITE = "#f3f3ef"; SKIN = "#d4b199"; RED = "#bc5950"


# ---------- building blocks ----------
def paint(obj, colour, kind="plastic"):
    s3d.material(obj, kind, color=colour)
    return obj


def block(name, x0, x1, y0, y1, z0, z1, colour=None, kind="plastic"):
    """A box between two corners, like box() in fixed_set.py."""
    o = s3d.at(s3d.box(name, abs(x1 - x0), abs(y1 - y0), abs(z1 - z0)), x=(x0 + x1) / 2, y=(y0 + y1) / 2, z=min(z0, z1))
    return paint(o, colour, kind) if colour else o


def at_points(part, points):
    """One copy of part on each (x, y, z) point; the original is used up."""
    return s3d.at(part, on=[s3d.Frame(p) for p in points])


def wall(name, x0, x1, y0, y1, height, openings=()):
    """A whole wall with openings cut out: (along0, along1, z0, z1) along its long side."""
    w = block(name, x0, x1, y0, y1, 0, height, WALL, "concrete")
    for a0, a1, z0, z1 in openings:
        if abs(x1 - x0) > abs(y1 - y0):
            hole = block("opening", a0, a1, y0 - .1, y1 + .1, z0, z1)
        else:
            hole = block("opening", x0 - .1, x1 + .1, a0, a1, z0, z1)
        w = s3d.cut(w, hole)
    return w


def chair(x, y, facing, colour=TEAL):
    """Built facing +x (east), then turned: no corner arithmetic."""
    seat = paint(s3d.at(s3d.box("seat", .46, .46, .06), z=.43), colour, "fabric")
    back = paint(s3d.at(s3d.box("backrest", .06, .46, .49), x=-.2, z=.49), colour, "fabric")
    leg = paint(s3d.cylinder("chair leg", .07, .43), BLACK, "painted_metal")
    s3d.at(s3d.group("chair", seat, back, leg), x=x, y=y, rz=facing)


# ---------- the set: replace with your own room(s). Build each location once. ----------
def room():
    block("floor", -2.6, 2.6, -2.4, 2.3, -.05, 0, FLOOR, "oak")
    wall("wall west", -2.72, -2.6, -2.4, 2.3, 2.8)
    wall("wall south", -2.6, 2.6, -2.52, -2.4, 2.8)
    wall("wall east", 2.6, 2.72, -2.4, 2.3, 2.8, [(-1.5, -.5, 0, 2.15)])
    wall("wall north", -2.6, 2.6, 2.3, 2.42, 2.8, [(-1.3, 1.3, .75, 2.45)])
    block("door", 2.66, 2.70, -1.5, -.5, 0, 2.15, TEAL)
    block("view", -1.3, 1.3, 2.44, 2.46, .75, 2.45, GLASS, "light")
    at_points(paint(s3d.box("window bar", .05, .04, 1.7), WOOD, "oak"), [(x, 2.3, .75) for x in (-1.3, -.43, .43, 1.3)])
    block("table top", -.9, .9, .1, .9, .72, .76, WOOD, "oak")
    at_points(paint(s3d.box("table leg", .06, .06, .72), BLACK, "painted_metal"), [(x, y, 0) for x in (-.85, .85) for y in (.15, .85)])
    block("screen stand", -.38, -.32, .78, .82, .76, .90, BLACK)
    block("screen frame", -.65, -.05, .76, .80, .88, 1.28, BLACK)
    block("screen", -.63, -.07, .755, .76, .90, 1.26, SCREEN, "light")
    block("keyboard", -.53, -.17, .24, .38, .76, .775, BLACK)
    paint(s3d.at(s3d.shell(s3d.cylinder("mug", .08, .1), .004, open="top"), x=.215, y=.305, z=.76), WHITE, "ceramic")
    for z in (.55, 1.05, 1.55, 2.05):
        block("shelf", -2.6, -2.28, -.4, 1.6, z, z + .035, WOOD, "oak")
        for i in range(12):
            block("binder", -2.56, -2.34, -.35 + i * .15, -.25 + i * .15, z + .035, z + .30 + (i % 3) * .03, TEAL if i % 2 else RED)
    chair(-.35, -.35, 90)
    chair(.55, -.35, 90)


# ---------- FIXED SEATS: decide once per scene. (x, y, facing, sitting) ----------
SEATS = {
    "left": (-.35, -.35, 90, True),
    "right": (.55, -.35, 90, True),
    "left_turned": (-.35, -.35, 25, True),      # same chair, turned towards the other person
    "right_turned": (.55, -.35, 155, True),
    "door": (2.2, -1.0, 175, False),
}
# name -> (top colour, trousers colour, hair colour)
PEOPLE = {
    "Alex": ("#3f506f", "#4b5d81", "#614830"),
    "Sam": ("#73794b", "#3f3f42", "#4b3527"),
}


def figure(name, seat):
    """Mannequin, built facing +x and then placed. Sitting figures keep their hands in the lap."""
    x, y, facing, sitting = SEATS[seat]
    top, legs, hair = PEOPLE[name]
    before = set(bpy.data.objects)

    def rod(part, a, b, d, colour):
        return paint(s3d.wire(part, [a, b], d), colour, "fabric")

    def ball(part, centre, d, colour, scale=(1, 1, 1)):  # a sand3d sphere stands on z = 0
        cx, cy, cz = centre
        return paint(s3d.at(s3d.sphere(part, d), scale=scale, x=cx, y=cy, z=cz - d / 2 * scale[2]), colour, "fabric")

    parts = []
    hip = .55 if sitting else .95
    for s in (-.1, .1):
        if sitting:
            parts += [rod("thigh", (0, s, .54), (.38, s, .54), .15, legs), rod("shin", (.38, s, .54), (.40, s, .06), .13, legs)]
        else:
            parts.append(rod("leg", (0, s, .05), (0, s * .8, hip), .15, legs))
        parts.append(ball("shoe", (.44 if sitting else .05, s, .05), .14, BLACK, (1, 1, .7)))
    parts.append(rod("torso", (0, 0, hip), (0, 0, hip + .52), .31, top))
    for s in (-.22, .22):
        elbow = (.03, s * 1.1, hip + .2)
        hand = (.24, s * .45, hip + .07) if sitting else (.06, s * 1.1, hip - .1)
        parts += [rod("upper arm", (0, s, hip + .48), elbow, .1, top), rod("forearm", elbow, hand, .084, top),
                  ball("hand", hand, .09, SKIN)]
    head = hip + .74
    parts += [ball("head", (0, 0, head), .21, SKIN, (1, 1, 1.2)),
              ball("hair", (-.025, 0, head + .045), .23, hair, (1, 1, .95)),
              ball("nose", (.105, 0, head - .01), .044, SKIN)]
    s3d.at(s3d.group(name, *parts), x=x, y=y, rz=facing)
    return [o for o in bpy.data.objects if o not in before]


# ---------- FEW CAMERA SETUPS: name -> (camera, look at, lens mm, ratio, {person: seat}) ----------
SETUPS = {
    "A1 wide from behind": ((.1, -2.3, 1.55), (.1, .2, 1.05), 32, "16:9", {"Alex": "left", "Sam": "right"}),
    "A2 both from the front": ((.1, 1.95, 2.2), (.12, -.35, .98), 33, "16:9", {"Alex": "left_turned", "Sam": "right_turned"}),
    "A3 towards Alex": ((1.35, .75, 1.45), (-.35, -.35, 1.18), 48, "4:3", {"Alex": "left_turned"}),
    "A4 towards Sam": ((-1.15, .75, 1.45), (.55, -.35, 1.18), 48, "4:3", {"Sam": "right_turned"}),
    "A5 screen straight on": ((-.35, -.15, 1.2), (-.35, .76, 1.07), 42, "16:9", {}),
}
SIZES = {"16:9": (1280, 720), "4:3": (1152, 864), "1:1": (1024, 1024), "3:4": (864, 1152), "9:16": (720, 1280)}


def main():
    room()
    for m in bpy.data.materials:        # Workbench shows diffuse colour: keep everything opaque
        m.diffuse_color[3] = 1
    SCENE.render.engine = "BLENDER_WORKBENCH"
    shading = SCENE.display.shading
    shading.light = "STUDIO"
    shading.color_type = "MATERIAL"
    shading.show_cavity = True
    shading.show_object_outline = True
    SCENE.view_settings.view_transform = "Standard"
    data = bpy.data.cameras.new("camera")
    data.clip_start = .05
    camera = bpy.data.objects.new("camera", data)
    SCENE.collection.objects.link(camera)
    SCENE.camera = camera
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "fixed_set_sand3d.blend"))
    done = 0
    for name, (pos, target, lens, ratio, people) in SETUPS.items():
        if ONLY and name not in ONLY:
            continue
        added = []
        for person, seat in people.items():
            added += figure(person, seat)
        for m in bpy.data.materials:
            m.diffuse_color[3] = 1
        camera.location = pos
        camera.rotation_euler = (Vector(target) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
        data.lens = lens
        SCENE.render.resolution_x, SCENE.render.resolution_y = SIZES[ratio]
        SCENE.render.filepath = os.path.join(OUT, name + ".png")
        bpy.ops.render.render(write_still=True)
        for o in added:
            bpy.data.objects.remove(o, do_unlink=True)
        done += 1
    print("DONE", done, "setups ->", OUT)


main()
