"""Original 3D brand imagery for Sesson Strategic Solutions (Blender 4.2, Cycles, CPU).

    blender -b -P scenes.py -- <scene> <out.png> <width> <height> <samples> [quality] [grid]

scenes: terrain_hero | terrain_top | terrain_summit | braille | wedge
Everything is modelled procedurally here: no stock photos, no downloaded assets.
"""
import json
import math
import sys

import bmesh
import bpy
import numpy as np
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
SCENE, OUT, W, H, SAMPLES = argv[0], argv[1], int(argv[2]), int(argv[3]), int(argv[4])
Q = float(argv[5]) if len(argv) > 5 else 1.0
GRID = float(argv[6]) if len(argv) > 6 else 0.0   # 0 = no planning grid on the ground, else line brightness

NAVY, BLUE, GOLD = "#0B1F3A", "#004E92", "#C89B3C"


def lin(h, a=1.0):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return (f(r), f(g), f(b), a)


def mul(c, k):
    return (c[0] * k, c[1] * k, c[2] * k, 1.0)


def reset(world_k=0.3, exposure=0.0):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = SAMPLES
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = 0.015
    sc.cycles.use_denoising = True
    try:
        sc.cycles.denoiser = "OPENIMAGEDENOISE"
    except Exception:
        pass
    sc.cycles.max_bounces = 6
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = W, H, 100
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB"
    sc.render.dither_intensity = 1.5
    sc.render.threads_mode = "FIXED"
    sc.render.threads = 2
    try:
        sc.view_settings.view_transform = "Khronos PBR Neutral"
    except Exception:
        sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    sc.view_settings.exposure = exposure
    w = bpy.data.worlds.new("W")
    sc.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs[0].default_value = mul(lin(NAVY), world_k)
    bg.inputs[1].default_value = 1.0
    # the world lights the scene but is black to the camera: no horizon line behind the table
    nt = w.node_tree
    lp, mx, dark = nt.nodes.new("ShaderNodeLightPath"), nt.nodes.new("ShaderNodeMixShader"), nt.nodes.new("ShaderNodeBackground")
    dark.inputs[0].default_value = (0, 0, 0, 1)
    nt.links.new(lp.outputs["Is Camera Ray"], mx.inputs[0])
    nt.links.new(bg.outputs[0], mx.inputs[1])
    nt.links.new(dark.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], nt.nodes["World Output"].inputs["Surface"])
    return sc


def mat(name, color, rough=0.5, metallic=0.0, emit=0.0, coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    c = lin(color) if isinstance(color, str) else color
    b.inputs["Base Color"].default_value = c
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metallic
    if emit:
        b.inputs["Emission Color"].default_value = c
        b.inputs["Emission Strength"].default_value = emit
    if coat:
        b.inputs["Coat Weight"].default_value = coat
        b.inputs["Coat Roughness"].default_value = 0.25
    return m


def link(obj):
    bpy.context.scene.collection.objects.link(obj)
    return obj


def obj_from_bm(name, bm, material, smooth=True):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if smooth:
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    me.materials.append(material)
    return link(bpy.data.objects.new(name, me))


def look(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def light(kind, name, loc, target, energy, color=(1, 1, 1), size=1.0, spot=60, blend=1.0):
    L = bpy.data.lights.new(name, kind)
    L.energy = energy
    L.color = color
    if kind == "AREA":
        L.size = size
    else:
        L.shadow_soft_size = size
        if kind == "SPOT":
            L.spot_size = math.radians(spot)
            L.spot_blend = blend
    o = link(bpy.data.objects.new(name, L))
    o.location = loc
    look(o, target)
    return o


def camera(loc, target, lens=50, fstop=None, focus=None, ortho=None):
    c = bpy.data.cameras.new("cam")
    c.lens = lens
    c.sensor_width = 36
    c.clip_start, c.clip_end = 0.01, 200
    if ortho:
        c.type = "ORTHO"
        c.ortho_scale = ortho
    o = link(bpy.data.objects.new("cam", c))
    o.location = loc
    look(o, target)
    if fstop:
        c.dof.use_dof = True
        c.dof.aperture_fstop = fstop
        c.dof.focus_distance = (Vector(focus if focus else target) - Vector(loc)).length
    bpy.context.scene.camera = o
    return o


def sstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


# ------------------------------------------------------------------ terrain
HALF, ZS, LEVELS = 2.0, 0.82, 30


def heightfield(n):
    """Smooth height 0..1 on an n x n grid; identical landscape at every n (fixed low-frequency spectrum)."""
    m = 256
    rng = np.random.default_rng(11)
    fx = np.fft.fftfreq(m)[:, None] * m
    fy = np.fft.fftfreq(m)[None, :] * m
    k = np.sqrt(fx ** 2 + fy ** 2)
    k[0, 0] = 1
    amp = k ** -2.2 * np.exp(-(k / 20.0) ** 2)
    amp[0, 0] = 0
    S = amp * np.exp(2j * np.pi * rng.random((m, m)))
    Sp = np.zeros((n, n), complex)
    h = min(m, n) // 2
    Sp[:h, :h], Sp[:h, -h:], Sp[-h:, :h], Sp[-h:, -h:] = S[:h, :h], S[:h, -h:], S[-h:, :h], S[-h:, -h:]
    noise = np.fft.ifft2(Sp).real * (n * n) / (m * m)
    noise = (noise - noise.mean()) / noise.std()
    u = np.linspace(-1, 1, n)
    U, V = np.meshgrid(u, u, indexing="xy")

    def g(cx, cy, sx, sy, rot=0.0):
        dx, dy = U - cx, V - cy
        c, s = math.cos(rot), math.sin(rot)
        a, b = dx * c + dy * s, -dx * s + dy * c
        return np.exp(-(a * a / (2 * sx * sx) + b * b / (2 * sy * sy)))

    base = (1.00 * g(0.40, 0.16, 0.26, 0.17, 0.55) + 0.56 * g(0.04, 0.50, 0.34, 0.15, -0.30)
            + 0.34 * g(0.88, -0.22, 0.20, 0.22) + 0.30 * g(0.10, -0.46, 0.24, 0.13, 0.25)
            + 0.20 * g(-0.40, -0.02, 0.26, 0.15, 0.5) + 0.12 * g(-0.66, 0.42, 0.22, 0.22))
    calm = 0.25 + 0.75 * sstep(-0.9, 0.10, U)
    hgt = base + 0.11 * noise * calm * (0.55 + 1.2 * base) + 0.03
    d = np.minimum(1 - np.abs(U), 1 - np.abs(V))
    hgt = np.clip(hgt, 0, None) * sstep(0.0, 0.16, d)
    return hgt / hgt.max()


def terrace(hgt):
    t = hgt * LEVELS
    b = np.floor(t)
    f = t - b
    w = 0.16
    s = np.clip((f - (1 - w)) / w, 0, 1)
    return (b + s * s * (3 - 2 * s)) / LEVELS


def sample(arr, u, v):
    n = arr.shape[0]
    fx, fy = (u + 1) / 2 * (n - 1), (v + 1) / 2 * (n - 1)
    x0, y0 = int(np.clip(math.floor(fx), 0, n - 2)), int(np.clip(math.floor(fy), 0, n - 2))
    tx, ty = fx - x0, fy - y0
    return float((arr[y0, x0] * (1 - tx) + arr[y0, x0 + 1] * tx) * (1 - ty) + (arr[y0 + 1, x0] * (1 - tx) + arr[y0 + 1, x0 + 1] * tx) * ty)


def catmull(pts, per=40):
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = (np.array(P[i + j], float) for j in (-1, 0, 1, 2))
        for t in np.linspace(0, 1, per, endpoint=False):
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(np.array(pts[-1], float))
    return out


def add_grid(m, base, line, major=0.5, minor=0.125, wmaj=0.0045, wmin=0.0020, kmin=0.38):
    """Planning-table grid on the ground: major and fainter minor lines, in object space."""
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs[0])

    def node(op, a=None, v=None):
        n = nt.nodes.new("ShaderNodeMath")
        n.operation = op
        if a is not None:
            nt.links.new(a.outputs[0], n.inputs[0])
        if v is not None:
            n.inputs[1].default_value = v
        return n

    def lines(axis, spacing, width):
        a = nt.nodes.new("ShaderNodeMath")
        a.operation = "MULTIPLY"
        a.inputs[1].default_value = 1.0 / spacing
        nt.links.new(sep.outputs[axis], a.inputs[0])
        return node("GREATER_THAN", node("ABSOLUTE", node("SUBTRACT", node("FRACT", a), 0.5)), 0.5 - width / spacing)

    def mx(p, q):
        n = nt.nodes.new("ShaderNodeMath")
        n.operation = "MAXIMUM"
        nt.links.new(p.outputs[0], n.inputs[0])
        nt.links.new(q.outputs[0], n.inputs[1])
        return n

    fac = mx(mx(lines("X", major, wmaj), lines("Y", major, wmaj)),
             node("MULTIPLY", mx(lines("X", minor, wmin), lines("Y", minor, wmin)), kmin))
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.inputs[6].default_value = base
    mix.inputs[7].default_value = line
    nt.links.new(fac.outputs[0], mix.inputs[0])
    nt.links.new(mix.outputs[2], b.inputs["Base Color"])


def build_terrain(window=0.5, share=0.75):
    # H / T: uniform reference field (route, pins and summit are read from it, so they never move with the mesh density)
    N = 2800 if Q >= 1 else 1400
    H = heightfield(N)
    T = terrace(H)
    ref = np.linspace(-1, 1, N)
    iy, ix = np.unravel_index(np.argmax(H), H.shape)
    su, sv = float(ref[ix]), float(ref[iy])
    n = int(1100 * Q)

    def axis(c):
        """`share` of the samples inside +-`window` of the summit: the steep terraces there stay crisp."""
        a, b = max(-1.0, c - window), min(1.0, c + window)
        n_in = int(n * share)
        n_lo = int(round((n - n_in) * (a + 1) / ((a + 1) + (1 - b))))
        n_hi = n - n_in - n_lo
        return np.concatenate([np.linspace(-1, a, n_lo, endpoint=False), np.linspace(a, b, n_in, endpoint=False), np.linspace(b, 1, n_hi)])

    ux, uy = axis(su), axis(sv)
    fx, fy = (ux + 1) / 2 * (N - 1), (uy + 1) / 2 * (N - 1)
    x0, y0 = np.clip(np.floor(fx).astype(int), 0, N - 2), np.clip(np.floor(fy).astype(int), 0, N - 2)
    tx, ty = (fx - x0)[None, :], (fy - y0)[:, None]
    hs = ((H[np.ix_(y0, x0)] * (1 - tx) + H[np.ix_(y0, x0 + 1)] * tx) * (1 - ty)
          + (H[np.ix_(y0 + 1, x0)] * (1 - tx) + H[np.ix_(y0 + 1, x0 + 1)] * tx) * ty)
    ht = terrace(hs)
    U, V = np.meshgrid(ux, uy, indexing="xy")
    co = np.stack([U * HALF, V * HALF, ht * ZS], axis=-1).astype(np.float32)
    idx = np.arange(n * n).reshape(n, n)
    quads = np.stack([idx[:-1, :-1], idx[:-1, 1:], idx[1:, 1:], idx[1:, :-1]], axis=-1).reshape(-1, 4)
    nf = quads.shape[0]
    me = bpy.data.meshes.new("terrain")
    me.vertices.add(n * n)
    me.vertices.foreach_set("co", co.reshape(-1))
    me.loops.add(nf * 4)
    me.loops.foreach_set("vertex_index", quads.reshape(-1).astype(np.int32))
    me.polygons.add(nf)
    me.polygons.foreach_set("loop_start", np.arange(0, nf * 4, 4, dtype=np.int32))
    try:
        me.polygons.foreach_set("loop_total", np.full(nf, 4, dtype=np.int32))
    except Exception:
        pass
    me.polygons.foreach_set("use_smooth", np.ones(nf, dtype=bool))
    me.update(calc_edges=True)
    # material: navy valleys -> federal blue summit
    m = bpy.data.materials.new("terrain")
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    rng = nt.nodes.new("ShaderNodeMapRange")
    rng.inputs["From Min"].default_value = 0.0
    rng.inputs["From Max"].default_value = ZS
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = mul(lin(NAVY), 1.25)
    ramp.color_ramp.elements[1].position = 1.0
    ramp.color_ramp.elements[1].color = mul(lin(BLUE), 1.15)
    nt.links.new(geo.outputs["Position"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], rng.inputs["Value"])
    nt.links.new(rng.outputs["Result"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.58
    b.inputs["Coat Weight"].default_value = 0.05
    b.inputs["Coat Roughness"].default_value = 0.3
    me.materials.append(m)
    link(bpy.data.objects.new("terrain", me))
    # ground continues the lowest level to the horizon
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=60)
    gm = mat("ground", mul(lin(NAVY), 1.25), rough=0.9)
    gm.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = 0.15
    if GRID:
        add_grid(gm, mul(lin(NAVY), 1.25), mul(lin(BLUE), GRID))
    g = obj_from_bm("ground", bm, gm, smooth=False)
    g.location.z = 0.0012

    # route: from the plains (lower left) up to the summit
    ctrl = [(-0.86, -0.74), (-0.60, -0.58), (-0.36, -0.52), (-0.16, -0.36), (-0.06, -0.14), (0.08, -0.10),
            (0.20, -0.02), (0.22, 0.10), (0.30, 0.12), (su, sv)]
    pts = catmull(ctrl, 48)
    gold = mat("gold", GOLD, rough=0.3, metallic=1.0, emit=0.55)
    cu = bpy.data.curves.new("route", "CURVE")
    cu.dimensions = "3D"
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    R = 0.0075
    for p, q in zip(sp.points, pts):
        p.co = (q[0] * HALF, q[1] * HALF, sample(H, q[0], q[1]) * ZS + R + 0.003, 1)
    cu.bevel_depth = R
    cu.bevel_resolution = 6
    cu.use_fill_caps = True
    cu.materials.append(gold)
    link(bpy.data.objects.new("route", cu))

    def pin(uv, height, head=0.03, flag=False):
        x, y = uv[0] * HALF, uv[1] * HALF
        z0 = sample(T, uv[0], uv[1]) * ZS
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=0.006, radius2=0.006, depth=height)
        o = obj_from_bm("pole", bm, gold)
        o.location = (x, y, z0 + height / 2)
        if flag:
            bm = bmesh.new()
            v = [bm.verts.new(c) for c in ((0, 0, 0), (0.22, 0, -0.07), (0, 0, -0.14))]
            bm.faces.new(v)
            f = obj_from_bm("pennant", bm, gold, smooth=False)
            f.location = (x, y, z0 + height)
            f.rotation_euler = (0, 0, math.radians(-18))
            s = f.modifiers.new("s", "SOLIDIFY")
            s.thickness = 0.006
            s.offset = 0
        else:
            bm = bmesh.new()
            bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=head)
            s = obj_from_bm("head", bm, gold)
            s.location = (x, y, z0 + height + head * 0.6)
        return Vector((x, y, z0 + height + (0.0 if flag else head * 0.6)))

    marks = {"start": pin(ctrl[1], 0.20), "plan": pin(ctrl[4], 0.20), "train": pin(ctrl[7], 0.20),
             "summit": pin((su, sv), 0.42, flag=True)}
    return H, T, marks, (su, sv)


def write_marks(marks, cam):
    sc = bpy.context.scene
    bpy.context.view_layer.update()
    out = {}
    for k, v in marks.items():
        p = world_to_camera_view(sc, cam, v)
        out[k] = {"x": round(p.x, 4), "y": round(1 - p.y, 4)}
    with open(OUT.rsplit(".", 1)[0] + ".json", "w") as f:
        json.dump(out, f, indent=1)


def terrain_lights(sx, sy):
    # key: warm, from behind-right, grazing the terraces; fill: cool, from the camera side
    light("SPOT", "key", (sx + 3.2, sy + 2.4, 4.6), (sx - 0.5, sy - 0.6, 0.2), 5200, (1.0, 0.90, 0.76), size=0.7, spot=54)
    light("AREA", "fill", (-3.5, -5.0, 3.0), (sx, sy, 0.2), 260, (0.55, 0.72, 1.0), size=6)
    light("SPOT", "rim", (sx - 3.0, sy + 3.6, 1.6), (sx, sy, 0.45), 1100, (1.0, 0.84, 0.6), size=0.5, spot=40)


def terrain_hero():
    """Home hero, 2:1. The model sits in the right 60 % of the frame; the left stays dark and calm for the headline."""
    reset(world_k=0.32)
    hs, ht, marks, (su, sv) = build_terrain()
    sx, sy = su * HALF, sv * HALF
    terrain_lights(sx, sy)
    cam = camera((-2.35, -4.75, 1.75), (-1.00, -0.08, 0.30), lens=32, fstop=2.2, focus=(sx - 0.3, sy - 0.5, 0.4))
    write_marks(marks, cam)


def terrain_summit():
    """Close-up of the objective: the pennant on the summit, the route arriving. Shallow depth of field."""
    reset(world_k=0.32)
    hs, ht, marks, (su, sv) = build_terrain(window=0.30, share=0.70)
    sx, sy = su * HALF, sv * HALF
    terrain_lights(sx, sy)
    cam = camera((sx - 2.00, sy - 2.30, 1.12), (sx - 0.45, sy - 0.10, 0.90), lens=54, fstop=2.0, focus=(sx, sy, 0.95))
    write_marks(marks, cam)


def terrain_top():
    """Plan view, 2:1: the whole route from the start point to the objective, relief lit by a low sun."""
    reset(world_k=0.5)
    hs, ht, marks, (su, sv) = build_terrain()
    light("SUN", "sun", (-4, 4, 2.2), (0, 0, 0), 2.0, (1.0, 0.93, 0.82), size=math.radians(6))
    light("AREA", "fill", (2, -3, 6), (0, 0, 0), 300, (0.55, 0.72, 1.0), size=8)
    cam = camera((-0.25, -0.50, 12), (-0.25, -0.50, 0), ortho=4.9)
    write_marks(marks, cam)


# ------------------------------------------------------------------ braille
BR = {"a": "1", "b": "12", "c": "14", "d": "145", "e": "15", "f": "124", "g": "1245", "h": "125", "i": "24", "j": "245",
      "k": "13", "l": "123", "m": "134", "n": "1345", "o": "135", "p": "1234", "q": "12345", "r": "1235", "s": "234",
      "t": "2345", "u": "136", "v": "1236", "w": "2456", "x": "1346", "y": "13456", "z": "1356", "#": "3456", " ": ""}
DOT_XY = {"1": (0, 0), "2": (0, -1), "3": (0, -2), "4": (1, 0), "5": (1, -1), "6": (1, -2)}


def braille():
    reset(world_k=0.45)
    S = 0.025       # dot spacing (10x life size)
    CELL, LINE = 0.062, 0.105
    paper = mat("paper", mul(lin(NAVY), 1.5), rough=0.8)
    paper.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = 0.25
    nt = paper.node_tree
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 900
    nz.inputs["Detail"].default_value = 4
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = 0.06
    nt.links.new(nz.outputs["Fac"], bp.inputs["Height"])
    nt.links.new(bp.outputs["Normal"], nt.nodes["Principled BSDF"].inputs["Normal"])
    gold = mat("gold", GOLD, rough=0.28, metallic=1.0, emit=0.35)
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=4)
    obj_from_bm("sheet", bm, paper, smooth=False)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=20, radius=0.0078)
    dot = bpy.data.meshes.new("dot")
    bm.to_mesh(dot)
    bm.free()
    dot.polygons.foreach_set("use_smooth", [True] * len(dot.polygons))
    dot.materials.append(paper)
    gdot = dot.copy()
    gdot.materials.clear()
    gdot.materials.append(gold)
    # each line: (text, index range set in gold)
    lines = [("documents websites and training", None), ("information everyone can use", None),
             ("accessible to everyone", (0, 10)), ("section #ejh compliance", None),
             ("mission focused results driven", None), ("sesson strategic solutions", None),
             ("readiness leadership trust", None)]
    x0, y0 = -0.62, 0.30
    focus = None
    for li, (text, rng) in enumerate(lines):
        for ci, ch in enumerate(text):
            for d in BR[ch]:
                dx, dy = DOT_XY[d]
                is_gold = rng is not None and rng[0] <= ci < rng[1]
                o = link(bpy.data.objects.new("d", gdot if is_gold else dot))
                o.location = (x0 + ci * CELL + dx * S, y0 - li * LINE + dy * S, 0.0)
                o.scale = (1, 1, 0.62)
            if rng and ci == 5:
                focus = (x0 + ci * CELL, y0 - li * LINE - S, 0.0)
    light("SPOT", "key", (focus[0] - 1.3, focus[1] + 0.9, 0.55), focus, 90, (1.0, 0.9, 0.76), size=0.10, spot=70)
    light("AREA", "fill", (focus[0] + 0.8, focus[1] - 1.2, 1.2), focus, 10, (0.55, 0.72, 1.0), size=2.0)
    camera((focus[0] + 0.50, focus[1] - 0.62, 0.30), (focus[0] - 0.03, focus[1] + 0.01, 0), lens=70, fstop=1.6, focus=focus)


# ------------------------------------------------------------------ wedge formation
def token(material):
    bm = bmesh.new()
    prof = [(0.0, 0.0), (0.060, 0.0), (0.063, 0.006), (0.060, 0.014), (0.050, 0.022), (0.040, 0.050), (0.030, 0.095),
            (0.023, 0.135), (0.021, 0.150), (0.025, 0.156)]
    # head: sphere profile continuing the neck
    hc, hr = 0.190, 0.042
    for a in np.linspace(-0.95, math.pi / 2, 18):
        prof.append((hr * math.cos(a), hc + hr * math.sin(a)))
    verts = [bm.verts.new((r, 0, z)) for r, z in prof]
    edges = [bm.edges.new((verts[i], verts[i + 1])) for i in range(len(verts) - 1)]
    bmesh.ops.spin(bm, geom=verts + edges, cent=(0, 0, 0), axis=(0, 0, 1), angle=math.tau, steps=64, use_merge=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new("token")
    bm.to_mesh(me)
    bm.free()
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    me.materials.append(material)
    return me


def wedge():
    reset(world_k=0.42)
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=40)
    fm = mat("floor", mul(lin(NAVY), 1.35), rough=0.85)
    fm.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = 0.2
    obj_from_bm("floor", bm, fm, smooth=False)
    blue = token(mat("blue", "#0A3F7A", rough=0.36, coat=0.35))
    gold = token(mat("gold", GOLD, rough=0.26, metallic=1.0, emit=0.30))
    link(bpy.data.objects.new("lead", gold)).location = (0, 0, 0)
    dx, dy = 0.26, 0.22
    for k in range(1, 5):
        for s in (-1, 1):
            link(bpy.data.objects.new("t", blue)).location = (-k * dx, s * k * dy, 0)
    light("SPOT", "key", (-2.8, 2.2, 2.8), (-0.4, 0, 0.1), 1700, (1.0, 0.9, 0.76), size=0.35, spot=46)
    light("AREA", "fill", (2.5, -3.0, 2.4), (0, 0, 0.1), 110, (0.55, 0.72, 1.0), size=5)
    light("SPOT", "kick", (1.8, 1.6, 1.0), (0, 0, 0.14), 200, (1.0, 0.86, 0.66), size=0.3, spot=30)
    camera((2.05, -0.85, 1.25), (-0.50, 0.05, 0.06), lens=62, fstop=2.4, focus=(0, 0, 0.15))


{"terrain_hero": terrain_hero, "terrain_top": terrain_top, "terrain_summit": terrain_summit, "braille": braille, "wedge": wedge}[SCENE]()
bpy.context.scene.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print("DONE", SCENE, OUT)
