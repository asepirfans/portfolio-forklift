"""Small modelling kit. Every position is given the way three.js sees it:
x right, y up, z towards the camera. Blender itself is z-up, so P() converts."""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix

def P(x, y, z): return Vector((x, -z, y))
TURN = Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))   # three axes -> blender axes

def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return [(v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4) for v in c] + [1]

_m = {}
def mat(hexcol, rough=1.0, name=None, metal=0, coat=0, emit=0):
    k = name or f'{hexcol}_{rough}'
    if k in _m: return _m[k]
    m = bpy.data.materials.new(k); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; c = lin(hexcol)
    b.inputs['Base Color'].default_value = c
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    b.inputs['Coat Weight'].default_value = coat
    if rough == 1.0: b.inputs['Specular IOR Level'].default_value = 0
    if emit:
        b.inputs['Emission Color'].default_value = c
        b.inputs['Emission Strength'].default_value = emit
    _m[k] = m; return m

class Set:
    """Collects the objects of one room. `dyn` names a part that moves later."""
    def __init__(s, x0): s.x0 = x0; s.objs = []; s.raw = []; s.pivots = {}; s.dyn = None
    def add(s, o, m, raw=False):
        o.data.materials.clear(); o.data.materials.append(m)
        o['dyn'] = s.dyn or ''
        (s.raw if raw else s.objs).append(o); return o
    def part(s, name, x, y, z): s.dyn = name; s.pivots[name] = (x, y, z)
    def still(s): s.dyn = None

def _obj(bm, name='o', smooth=False):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if smooth:
        for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); return o

def rot(rx=0, ry=0, rz=0):
    return Matrix.Rotation(rz,4,'Z') @ Matrix.Rotation(ry,4,'Y') @ Matrix.Rotation(rx,4,'X')

def place(o, x, y, z, r=(0,0,0), off=0):
    # geometry is authored in three axes; bake the conversion into the mesh
    o.data.transform(TURN @ Matrix.Translation((x+off, y, z)) @ rot(*r)); 
    o.data.update(); return o

def bevel(bm, w, seg=2):
    if w > 0: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=w, segments=seg, affect='EDGES', profile=.5, clamp_overlap=True)

def box(s, x, y, z, w, h, d, m, b=.05, r=(0,0,0), seg=2, raw=False, name='o'):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=(w, h, d), verts=bm.verts); bevel(bm, min(b, w*.49, h*.49, d*.49), seg)
    o = _obj(bm, name, seg > 2); return s.add(place(o, x, y, z, r, s.x0), m, raw)

def cyl(s, x, y, z, rad, h, m, axis='y', r2=None, n=32, b=.03, r=(0,0,0), raw=False, name='o'):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=rad, radius2=rad if r2 is None else r2, depth=h)
    if b: 
        e = [e for e in bm.edges if len(e.link_faces) == 2 and any(len(f.verts) > 4 for f in e.link_faces)]
        bmesh.ops.bevel(bm, geom=e, offset=b, segments=2, affect='EDGES', profile=.5, clamp_overlap=True)
    pre = {'y': rot(-math.pi/2), 'x': rot(0, math.pi/2), 'z': Matrix.Identity(4)}[axis]
    bm.transform(pre); o = _obj(bm, name, True)
    o.data.set_sharp_from_angle(angle=math.radians(38))
    return s.add(place(o, x, y, z, r, s.x0), m, raw)

def ball(s, x, y, z, rad, m, sc=(1,1,1), r=(0,0,0), raw=False, sub=3, name='o'):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=rad)
    bmesh.ops.scale(bm, vec=sc, verts=bm.verts)
    return s.add(place(_obj(bm, name, True), x, y, z, r, s.x0), m, raw)

def blob(s, balls, m, voxel=.07):
    """Overlapping balls melted into one soft skin, for clouds."""
    bm = bmesh.new()
    for x, y, z, r in balls: bmesh.ops.create_icosphere(bm, subdivisions=3, radius=r, matrix=Matrix.Translation((x, y, z)))
    o = _obj(bm, 'blob', True); q = o.modifiers.new('r', 'REMESH'); q.mode = 'VOXEL'; q.voxel_size = voxel; q.use_smooth_shade = True
    k = o.modifiers.new('s', 'SMOOTH'); k.iterations = 10; d = o.modifiers.new('d', 'DECIMATE'); d.ratio = .3
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    o = bpy.data.objects.new('blob', me); bpy.context.collection.objects.link(o); return s.add(place(o, 0, 0, 0, off=s.x0), m)

def ring(s, x, y, z, R, rad, m, axis='z', arc=1.0, start=0, n=48, k=12, r=(0,0,0), raw=False, name='o'):
    bm = bmesh.new(); rows = []; full = arc >= 1; N = n if full else n+1
    for i in range(N):
        a = start*2*math.pi + arc*2*math.pi*i/n
        rows.append([bm.verts.new(((R+rad*math.cos(t))*math.cos(a), (R+rad*math.cos(t))*math.sin(a), rad*math.sin(t)))
                     for t in [2*math.pi*j/k for j in range(k)]])
    for i in range(n):
        A, B = rows[i], rows[(i+1) % N]
        for j in range(k): bm.faces.new((A[j], B[j], B[(j+1)%k], A[(j+1)%k]))
    if not full: bm.faces.new(rows[0]); bm.faces.new(rows[-1][::-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.transform({'z': Matrix.Identity(4), 'x': rot(0, math.pi/2), 'y': rot(math.pi/2)}[axis])
    return s.add(place(_obj(bm, name, True), x, y, z, r, s.x0), m, raw)

def tube(s, pts, rad, m, k=10, raw=False, name='o', smooth=6):
    """Pipe through points, rounded with Catmull-Rom."""
    p = [Vector(q) for q in pts]; path = []
    for i in range(len(p)-1):
        a, b, c, d = p[max(i-1,0)], p[i], p[i+1], p[min(i+2,len(p)-1)]
        for t in [j/smooth for j in range(smooth)]:
            path.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    path.append(p[-1]); bm = bmesh.new(); rows = []; up = Vector((.13,.31,.94)).normalized()
    for i, q in enumerate(path):
        d = (path[min(i+1,len(path)-1)] - path[max(i-1,0)]).normalized()
        u = d.cross(up).normalized(); v = d.cross(u); R = rad(i/(len(path)-1)) if callable(rad) else rad
        rows.append([bm.verts.new(q + R*(u*math.cos(t)+v*math.sin(t))) for t in [2*math.pi*j/k for j in range(k)]])
    for A, B in zip(rows, rows[1:]):
        for j in range(k): bm.faces.new((A[j], B[j], B[(j+1)%k], A[(j+1)%k]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return s.add(place(_obj(bm, name, True), 0, 0, 0, off=s.x0), m, raw)

def shape(s, loops, depth, m, x=0, y=0, z=0, r=(0,0,0), b=0, raw=False, name='o'):
    """Flat outline (first loop) with holes, extruded towards the camera."""
    cu = bpy.data.curves.new('c', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'
    cu.extrude = max(depth/2 - b, .001); cu.bevel_depth = b; cu.bevel_resolution = 1
    for L in loops:
        sp = cu.splines.new('POLY'); sp.points.add(len(L)-1); sp.use_cyclic_u = True
        for q, v in zip(sp.points, L): q.co = (v[0], v[1], 0, 1)
    return _curve(s, cu, m, x, y, z, r, raw, name)

def _curve(s, cu, m, x, y, z, r, raw, name):
    t = bpy.data.objects.new('t', cu); bpy.context.collection.objects.link(t)
    me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(t); me.name = name
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    return s.add(place(o, x, y, z, r, s.x0), m, raw)

FONT = None
def text(s, body, x, y, z, size, depth, m, b=.03, r=(0,0,0), align='LEFT', space=1.0, raw=False, name='o'):
    global FONT
    import os
    if not FONT: FONT = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Bungee.ttf'))
    cu = bpy.data.curves.new('f', 'FONT'); cu.body = body; cu.font = FONT; cu.size = size
    cu.extrude = depth/2 - b; cu.bevel_depth = b; cu.bevel_resolution = 1; cu.align_x = align
    cu.space_character = space; cu.resolution_u = 5
    return _curve(s, cu, m, x, y, z, r, raw, name)

def arch(w, h, n=14):
    """Doorway outline: straight sides, round top. Origin at the middle of its foot."""
    r = w/2; return [(-r, 0)] + [(-r*math.cos(math.pi*i/n), h-r+r*math.sin(math.pi*i/n)) for i in range(n+1)] + [(r, 0)]
