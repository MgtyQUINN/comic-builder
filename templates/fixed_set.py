"""Fixed set for a comic: one room, fixed seats, a few named camera setups (references/fixed-set.md).

Copy this file to <comic folder>/set/, replace the example room, seats and setups, then run:
    blender -b -P set/fixed_set.py                      # all setups
    blender -b -P set/fixed_set.py -- "A1 wide"         # only the named setup(s)
Renders go to set/render/, the model to set/fixed_set.blend.

Units are metres, x = east, y = north, z = up. Directions are degrees: 0 = east, 90 = north.
"""
import math
import os
import sys

import bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "render")
os.makedirs(OUT, exist_ok=True)
ONLY = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
bpy.ops.wm.read_factory_settings(use_empty=True)
SCENE = bpy.context.scene
MATERIALS = {}

WALL = (0.78, 0.70, 0.58); WOOD = (0.50, 0.32, 0.18); FLOOR = (0.42, 0.28, 0.18)
TEAL = (0.05, 0.30, 0.30); BLACK = (0.03, 0.03, 0.035); SCREEN = (0.75, 0.88, 0.95)
GLASS = (0.22, 0.36, 0.55); WHITE = (0.9, 0.9, 0.86); SKIN = (0.66, 0.44, 0.32)


# ---------- building blocks ----------
def material(rgb):
    if rgb not in MATERIALS:
        m = bpy.data.materials.new(str(rgb))
        m.diffuse_color = (*rgb, 1)
        MATERIALS[rgb] = m
    return MATERIALS[rgb]


def finish(obj, rgb, name):
    obj.name = name
    obj.data.materials.append(material(rgb))
    return obj


def box(name, x0, x1, y0, y1, z0, z1, rgb):
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
    o = bpy.context.object
    o.scale = (abs(x1 - x0), abs(y1 - y0), abs(z1 - z0))
    return finish(o, rgb, name)


def ball(name, pos, r, rgb, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=pos, segments=24, ring_count=12)
    o = bpy.context.object
    o.scale = scale
    return finish(o, rgb, name)


def rod(name, a, b, r, rgb):
    a, b = Vector(a), Vector(b)
    d = b - a
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d.length, location=(a + b) / 2, vertices=14)
    o = bpy.context.object
    o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = d.to_track_quat("Z", "Y")
    return finish(o, rgb, name)


def chair(x, y, facing, rgb=TEAL):
    a = math.radians(facing)
    fx, fy = math.cos(a), math.sin(a)
    box("seat", x - .23, x + .23, y - .23, y + .23, .43, .49, rgb)
    bx, by = x - fx * .23, y - fy * .23
    wx, wy = (.23, .03) if abs(fy) > .5 else (.03, .23)
    box("backrest", bx - wx, bx + wx, by - wy, by + wy, .49, .98, rgb)
    rod("chair leg", (x, y, 0), (x, y, .43), .035, BLACK)


# ---------- the set: replace with your own room(s). Build each location once. ----------
def room():
    box("floor", -2.6, 2.6, -2.4, 2.3, -.05, 0, FLOOR)
    box("wall west", -2.72, -2.6, -2.4, 2.3, 0, 2.8, WALL)
    box("wall south", -2.6, 2.6, -2.52, -2.4, 0, 2.8, WALL)
    box("wall east, south part", 2.6, 2.72, -2.4, -1.5, 0, 2.8, WALL)
    box("wall east, north part", 2.6, 2.72, -.5, 2.3, 0, 2.8, WALL)
    box("door", 2.66, 2.70, -1.5, -.5, 0, 2.15, TEAL)
    box("wall north, left", -2.6, -1.3, 2.3, 2.42, 0, 2.8, WALL)
    box("wall north, right", 1.3, 2.6, 2.3, 2.42, 0, 2.8, WALL)
    box("below window", -1.3, 1.3, 2.3, 2.42, 0, .75, WALL)
    box("above window", -1.3, 1.3, 2.3, 2.42, 2.45, 2.8, WALL)
    box("view", -1.3, 1.3, 2.44, 2.46, .75, 2.45, GLASS)
    for x in (-1.3, -.43, .43, 1.3):
        box("window bar", x - .025, x + .025, 2.28, 2.32, .75, 2.45, WOOD)
    box("table top", -.9, .9, .1, .9, .72, .76, WOOD)
    for x in (-.85, .85):
        for y in (.15, .85):
            box("table leg", x - .03, x + .03, y - .03, y + .03, 0, .72, BLACK)
    box("screen stand", -.38, -.32, .78, .82, .76, .90, BLACK)
    box("screen frame", -.65, -.05, .76, .80, .88, 1.28, BLACK)
    box("screen", -.63, -.07, .755, .76, .90, 1.26, SCREEN)
    box("keyboard", -.53, -.17, .24, .38, .76, .775, BLACK)
    box("mug", .18, .25, .27, .34, .76, .86, WHITE)
    for z in (.55, 1.05, 1.55, 2.05):
        box("shelf", -2.6, -2.28, -.4, 1.6, z, z + .035, WOOD)
        for i in range(12):
            box("binder", -2.56, -2.34, -.35 + i * .15, -.25 + i * .15, z + .035, z + .30 + (i % 3) * .03, TEAL if i % 2 else (.5, .1, .08))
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
    "Alex": ((.05, .08, .16), (.07, .11, .22), (.12, .065, .03)),
    "Sam": ((.17, .19, .07), (.05, .05, .055), (.07, .035, .02)),
}


def figure(name, seat):
    """Mannequin. Sitting figures keep their hands in the lap (hidden hands = no hand errors)."""
    x, y, facing, sitting = SEATS[seat]
    a = math.radians(facing)
    fx, fy = math.cos(a), math.sin(a)
    top, legs, hair = PEOPLE[name]

    def p(forward, side, z):
        return (x + fx * forward - fy * side, y + fy * forward + fx * side, z)

    before = set(bpy.data.objects)
    hip = .55 if sitting else .95
    for s in (-.1, .1):
        if sitting:
            rod("thigh", p(0, s, .54), p(.38, s, .54), .075, legs)
            rod("shin", p(.38, s, .54), p(.40, s, .06), .065, legs)
        else:
            rod("leg", p(0, s, .05), p(0, s * .8, hip), .075, legs)
        ball("shoe", p(.44 if sitting else .05, s, .05), .07, BLACK, (1, 1, .7))
    rod("torso", p(0, 0, hip), p(0, 0, hip + .52), .155, top)
    for s in (-.22, .22):
        elbow = p(.03, s * 1.1, hip + .2)
        hand = p(.24, s * .45, hip + .07) if sitting else p(.06, s * 1.1, hip - .1)
        rod("upper arm", p(0, s, hip + .48), elbow, .05, top)
        rod("forearm", elbow, hand, .042, top)
        ball("hand", hand, .045, SKIN)
    head = hip + .74
    ball("head", p(0, 0, head), .105, SKIN, (1, 1, 1.2))
    ball("hair", p(-.025, 0, head + .045), .115, hair, (1, 1, .95))
    ball("nose", p(.105, 0, head - .01), .022, SKIN)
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
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "fixed_set.blend"))
    done = 0
    for name, (pos, target, lens, ratio, people) in SETUPS.items():
        if ONLY and name not in ONLY:
            continue
        added = []
        for person, seat in people.items():
            added += figure(person, seat)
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
