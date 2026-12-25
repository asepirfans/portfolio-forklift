"""python actors.py : everything that moves by itself, rigged and animated in Blender, exported as named clips.
driver (armature, hands held on the wheel by IK), chicken, flag (cloth simulation), yard crane, factory robot, archive cabinet, crate lid."""
import sys, os, math, random
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import bpy
from mathutils import Vector, Matrix, Quaternion
from kit import *
PI, sin, cos = math.pi, math.sin, math.cos
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.fps = 30; T4 = TURN; Ti = TURN.inverted(); random.seed(3)
def mm(n, c, r=.55, metal=0, coat=0): return mat(c, r, 'a_'+n, metal=metal, coat=coat)
YE, BK, GR, RE, WH, OR_, SK, BL, ST, CB, WD = mm('yellow', 'F7B51A', .38, coat=.5), mm('black', '26292E', .6), mm('grey', '6C737B', .5, .3), mm('red', 'E2472F', .5), mm('white', 'F6F2E8', .55), mm('orange', 'F07C1E', .5), mm('skin', 'C98E62', .7), mm('blue', '2F6FAE', .6), mm('steel', 'B8BEC3', .35, .8), mm('card', 'D9A566', .9), mm('wood', 'C58B52', .8)

# ---- helpers: parts with pivots, keys given in three.js axes, one NLA track per clip
def empty(n, at=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(n, None); bpy.context.collection.objects.link(o); o.location = P(*at); o.parent = parent; o.rotation_mode = 'QUATERNION'; return o
def part(n, at, parent, fn):
    s = Set(0); fn(s); bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in s.objs]; bpy.context.view_layer.objects.active = s.objs[0]
    if len(s.objs) > 1: bpy.ops.object.join()
    o = s.objs[0]; o.name = o.data.name = n; o.location = P(*at); o.parent = parent; o.rotation_mode = 'QUATERNION'; return o
def quat(r, last=None):
    q = (T4 @ rot(*r) @ Ti).to_quaternion()
    if last and q.dot(last) < 0: q.negate()
    return q
def clip(owner, name, dense=False):
    """Moves the action that was just keyed onto its own NLA track, which becomes one clip in the glb."""
    ad = owner.animation_data; a = ad.action
    if dense:
        for f in a.layers[0].strips[0].channelbag(ad.action_slot).fcurves:
            for k in f.keyframe_points: k.interpolation = 'LINEAR'
    t = ad.nla_tracks.new(); t.name = name; s = t.strips.new(name, int(a.frame_range[0]), a); s.action_slot = ad.action_slot; ad.action = None; t.mute = True
def keyed(o, name, frames, fn, step=2):
    """fn(phase 0..1) -> dict(at=, r=, s=): sampled along the clip, first and last frame alike for loops."""
    q0 = None; rest = o.location.copy()
    for f in range(0, frames+1, step):
        d = fn(f/frames)
        if 'at' in d: o.location = P(*d['at']); o.keyframe_insert('location', frame=f)
        if 'r' in d: q0 = quat(d['r'], q0); o.rotation_quaternion = q0; o.keyframe_insert('rotation_quaternion', frame=f)
        if 's' in d: a, b, c = d['s']; o.scale = (a, c, b); o.keyframe_insert('scale', frame=f)
    clip(o, name, True); o.location = rest; o.rotation_quaternion = (1, 0, 0, 0); o.scale = (1, 1, 1)
def ease(x): x = min(1, max(0, x)); return x*x*x*(x*(6*x-15)+10)
def track(p, pts):                                                  # eased moves between timed poses
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        if p <= b: k = ease((p-a)/(b-a)) if b > a else 1; return tuple(x+(y-x)*k for x, y in zip(va, vb))
    return pts[-1][1]

# ---------------------------------------------------------------- driver
arm = bpy.data.armatures.new('driver_rig'); rig = bpy.data.objects.new('driver', arm); bpy.context.collection.objects.link(rig); bpy.context.view_layer.objects.active = rig
WC, WR, WT = Vector((.54, .24, 0)), .15, .55                         # steering wheel, seen from the seat
def rim(phi): return WC+Vector((-sin(WT)*sin(phi), cos(WT)*sin(phi), cos(phi)))*WR
def elbow(a, b, L=.295, side=1): m = (a+b)/2; h = math.sqrt(max(.0004, L*L-(b-a).length_squared/4)); return m+Vector((-.25, -.8, .55*side)).normalized()*h
J = dict(root=((0, .02, 0), (0, .12, 0), None), spine=((0, .12, 0), (0, .5, 0), 'root'), head=((0, .5, 0), (0, .8, 0), 'spine'))
for n, s in (('R', 1), ('L', -1)): sh = Vector((.01, .42, .2*s)); h = rim(.15 if s > 0 else PI-.15); e = elbow(sh, h, side=s); J['up'+n] = (sh, e, 'spine'); J['fo'+n] = (e, h, 'up'+n)
bpy.ops.object.mode_set(mode='EDIT')
for n, (a, b, p) in J.items():
    q = arm.edit_bones.new(n); q.head, q.tail = P(*a), P(*b); q.parent = arm.edit_bones[p] if p else None
bpy.ops.object.mode_set(mode='OBJECT')
def body(s):
    def g(o, f):                                                     # weights: f(three-space vertex) -> {bone: weight}
        for v in o.data.vertices:
            c = Ti @ v.co
            for b, w in f(c).items():
                if w > 0: (o.vertex_groups.get(b) or o.vertex_groups.new(name=b)).add([v.index], w, 'REPLACE')
    tor = lambda c: (lambda k: dict(spine=k, root=1-k))(ease((c.y-.06)/.14)); hd = lambda c: dict(head=1); rt = lambda c: dict(root=1)
    g(box(s, 0, .3, 0, .27, .44, .36, OR_, .11, seg=4), tor); g(box(s, .0, .31, 0, .285, .05, .375, WH, .02), tor); g(box(s, .0, .2, 0, .285, .035, .375, WH, .015), tor)
    for q in (-1, 1): g(tube(s, [(-.02, .1, q*.09), (.3, .12, q*.11), (.42, -.12, q*.11)], .075, BL, k=10, smooth=5), rt); g(box(s, .47, -.19, q*.11, .2, .1, .12, BK, .04, seg=3), rt)
    for n, q in (('R', 1), ('L', -1)):
        a, e = J['up'+n][0], Vector(J['up'+n][1]); h = J['fo'+n][1]; e2 = e; n2 = n
        def aw(c, a=a, e=e, h=h, n=n):
            d = ((h-e).normalized()+(e-a).normalized()).normalized(); k = ease(((c-e).dot(d)+.05)/.1); return {'fo'+n: k, 'up'+n: 1-k}
        g(tube(s, [a+Vector((0, .02, -.03*q)), a, a.lerp(e, .5), e, e.lerp(h, .5), e.lerp(h, .9)], lambda t: .068-.018*t, OR_, k=10, smooth=5), aw); g(ball(s, *h, .058, WH, (1.1, 1, 1), sub=2), lambda c, n=n: {'fo'+n: 1})
    y = .52
    for o in (ball(s, 0, y+.15, 0, .17, SK, (1, 1.08, 1)), ball(s, -.02, y+.2, 0, .185, BK, (1, .85, 1.02)), ball(s, 0, y+.24, 0, .2, WH, (1.05, .72, 1.02)), cyl(s, .05, y+.225, 0, .235, .03, WH, n=24, b=.01), box(s, .165, y+.07, 0, .02, .018, .08, BK, .004), cyl(s, 0, y-.02, 0, .06, .1, SK, n=12, b=0), *[ball(s, .16, y+.14, q*.06, .022, BK, sub=1) for q in (-1, 1)], *[ball(s, 0, y+.13, q*.17, .035, SK, sub=2) for q in (-1, 1)]): g(o, hd)
man = part('driver_mesh', (0, 0, 0), rig, body); md = man.modifiers.new('a', 'ARMATURE'); md.object = rig
tgt = {n: empty('ik'+n, (0, 0, 0), rig) for n in 'RL'}; pb = rig.pose.bones
for n in 'RL': c = pb['fo'+n].constraints.new('IK'); c.target = tgt[n]; c.chain_count = 2
for b in pb: b.rotation_mode = 'QUATERNION'
def act(name, frames, fn):
    """fn(p) -> hands R, L and rotations of spine and head. IK solves the arms, the result is keyed on the bones."""
    keys = []
    for f in range(0, frames+1, 2):
        R, L, sp, hd = fn(f/frames)
        for n, r in (('spine', sp), ('head', hd)): B = arm.bones[n].matrix_local.to_3x3(); pb[n].rotation_quaternion = (B.inverted() @ (T4 @ rot(*r) @ Ti).to_3x3() @ B).to_quaternion()
        tgt['R'].location, tgt['L'].location = P(*R), P(*L); bpy.context.view_layer.update()
        keys.append((f, {b.name: rig.convert_space(pose_bone=b, matrix=b.matrix, from_space='POSE', to_space='LOCAL').to_quaternion() for b in pb}))
    for c in ('R', 'L'): pb['fo'+c].constraints[0].mute = True
    last = {}
    for f, d in keys:
        for b, q in d.items():
            if b in last and q.dot(last[b]) < 0: q.negate()
            last[b] = q; pb[b].rotation_quaternion = q; pb[b].keyframe_insert('rotation_quaternion', frame=f)
    clip(rig, name, True)
    for c in ('R', 'L'): pb['fo'+c].constraints[0].mute = False
    for b in pb: b.rotation_quaternion = (1, 0, 0, 0)
W = lambda p, k=1: sin(2*PI*p*k); hr, hl = .15, PI-.15
act('idle', 120, lambda p: (rim(hr+.05*W(p, 2)), rim(hl+.05*W(p, 2)), (0, .05*W(p), .02*W(p, 2)), (.03*W(p), track(p, [(0, (0,)), (.15, (0,)), (.25, (.42,)), (.42, (.42,)), (.55, (-.38,)), (.75, (-.38,)), (.88, (0,)), (1, (0,))])[0], -.03+.03*W(p, 2))))
for n, s in (('steer_l', 1), ('steer_r', -1)): act(n, 60, lambda p, s=s: (rim(hr+s*.95+.03*W(p, 2)), rim(hl+s*.95+.03*W(p, 2)), (-.1*s, .16*s, .02*W(p)), (.1*s, .42*s, 0)))
act('back', 60, lambda p: (Vector((-.3, .42, .4)), rim(hl+.05*W(p, 2)), (0, -.62+.03*W(p), .06), (0, -1.25+.1*W(p), 0)))
act('wave', 60, lambda p: (Vector((.16+.02*W(p, 4), .86, .42+.16*W(p, 4))), rim(hl), (.05, -.28, 0), (.1*W(p, 2), -.42, .06)))
act('cheer', 40, lambda p: (Vector((.12, .88+.09*W(p, 2), .34)), Vector((.12, .88+.09*W(p, 2), -.34)), (0, 0, .1+.08*W(p, 2)), (0, .1*W(p), .22)))
for o in tgt.values(): bpy.data.objects.remove(o)
for n in 'RL': pb['fo'+n].constraints.remove(pb['fo'+n].constraints[0])
part('steering_wheel', (0, 0, 0), None, lambda s: (ring(s, 0, 0, 0, .15, .02, BK, 'x', n=24, k=7), box(s, 0, 0, 0, .025, .27, .04, BK, .008), cyl(s, 0, 0, 0, .04, .05, BK, 'x', n=12, b=.005)))

# ---------------------------------------------------------------- chicken
ch = empty('chicken'); cb = part('ch_body', (0, .26, 0), ch, lambda s: (ball(s, 0, 0, 0, .17, WH, (1.2, 1, .9), sub=2), ball(s, -.2, .1, 0, .1, WH, (.8, 1.3, .4), (0, 0, .6), sub=2)))
hd = part('ch_head', (.13, .08, 0), cb, lambda s: (ball(s, .05, .1, 0, .09, WH, (1, 1.15, 1), sub=2), ball(s, .05, .21, 0, .04, RE, (1.3, 1, .5), sub=1), cyl(s, .16, .09, 0, .03, .08, OR_, 'x', r2=.002, n=6, b=0), ball(s, .13, .02, 0, .025, RE, (.7, 1.3, .7), sub=1), *[ball(s, .1, .13, q*.075, .014, BK, sub=1) for q in (-1, 1)]))
wg = {q: part('ch_wing'+('R' if q > 0 else 'L'), (0, .06, q*.13), cb, lambda s, q=q: ball(s, -.03, -.06, q*.03, .12, WH, (1.15, .8, .3), sub=2)) for q in (1, -1)}
lg = {q: part('ch_leg'+('R' if q > 0 else 'L'), (0, .15, q*.06), ch, lambda s: (cyl(s, 0, -.07, 0, .013, .15, OR_, n=5, b=0), box(s, .03, -.142, 0, .09, .014, .06, OR_, 0, seg=1))) for q in (1, -1)}
def gait(n, fr, amp, bob, lean, flap):
    keyed(cb, n, fr, lambda p: dict(at=(0, .26+bob*abs(W(p)), 0), r=(.06*W(p), 0, lean)), 1); keyed(hd, n, fr, lambda p: dict(at=(.13+.035*W(p, 2), .08, 0), r=(0, 0, -lean*.8)), 1)
    for q in (1, -1): keyed(lg[q], n, fr, lambda p, q=q: dict(at=(0, .15+.03*max(0, q*cos(2*PI*p)), q*.06), r=(0, 0, q*amp*W(p))), 1); keyed(wg[q], n, fr, lambda p, q=q: dict(r=(-q*(flap*(1+W(p, 2))/2), 0, 0)), 1)
gait('ch_walk', 20, .5, .02, 0, 0.0); gait('ch_run', 10, .95, .05, -.18, 1.7)
pk = [(0, (0,)), (.12, (0,)), (.18, (-1,)), (.23, (-.5,)), (.28, (-1.05,)), (.33, (-.5,)), (.38, (-1,)), (.48, (0,)), (1, (0,))]; lk = [(0, (0,)), (.52, (0,)), (.55, (.7,)), (.68, (.7,)), (.71, (-.6,)), (.85, (-.6,)), (.89, (0,)), (1, (0,))]
keyed(cb, 'ch_idle', 120, lambda p: dict(at=(0, .26, 0), r=(0, 0, .55*track(p, pk)[0]))); keyed(hd, 'ch_idle', 120, lambda p: dict(at=(.13, .08, 0), r=(0, track(p, lk)[0], .85*track(p, pk)[0])))
for q in (1, -1): keyed(wg[q], 'ch_idle', 120, lambda p, q=q: dict(r=(-q*.5*max(0, W(p*1, 8))*(1 if .9 < p < .99 else 0), 0, 0))); keyed(lg[q], 'ch_idle', 120, lambda p, q=q: dict(at=(0, .15, q*.06), r=(0, 0, 0)), 60)

# ---------------------------------------------------------------- flag: a real cloth simulation, looped and stored as shapes
NX, NY, FW, FH = 14, 9, 1.35, .9
bm = bmesh.new(); vs = [[bm.verts.new(P(FW*i/NX, -FH*j/NY, .02*sin(i*.9))) for i in range(NX+1)] for j in range(NY+1)]
for j in range(NY):
    for i in range(NX): f = bm.faces.new((vs[j][i], vs[j+1][i], vs[j+1][i+1], vs[j][i+1])); f.material_index = 0 if j < NY/2-.4 else 1; f.smooth = True
me = bpy.data.meshes.new('flag'); bm.to_mesh(me); bm.free(); fl = bpy.data.objects.new('flag', me); bpy.context.collection.objects.link(fl)
for m in (RE, WH): me.materials.append(m)
g = fl.vertex_groups.new(name='pin'); g.add([j*(NX+1) for j in range(NY+1)], 1, 'REPLACE'); cm = fl.modifiers.new('c', 'CLOTH'); c = cm.settings; c.vertex_group_mass = 'pin'; c.mass = .16; c.quality = 6; c.air_damping = 1.2; c.bending_stiffness = .3; cm.point_cache.frame_end = 230; c.effector_weights.gravity = .22
bpy.ops.object.effector_add(type='WIND', location=P(-3, -.6, 1.2)); w = bpy.context.object; w.rotation_euler = P(1, .12, -.12).to_track_quat('Z', 'Y').to_euler(); w.field.strength = 420; w.field.noise = 3; w.field.flow = .15
bpy.ops.object.effector_add(type='TURBULENCE', location=P(.7, -.4, .3)); w2 = bpy.context.object; w2.field.strength = 34; w2.field.size = .75; w2.field.noise = 1; w2.keyframe_insert('location', frame=1); w2.location = P(9, -.4, .3); w2.keyframe_insert('location', frame=230)
LOOP, ST0, FADE, EV = 96, 110, 24, 4; shots = {}
for f in range(1, ST0+LOOP+1):
    sc.frame_set(f)
    if f >= ST0-FADE and (f-ST0) % EV == 0: e = fl.evaluated_get(bpy.context.evaluated_depsgraph_get()); shots[f-ST0] = [v.co.copy() for v in e.data.vertices]
fl.modifiers.remove(cm); bpy.data.objects.remove(w); bpy.data.objects.remove(w2); fl.vertex_groups.clear(); n = LOOP//EV; pose = []
for k in range(n):                                                  # the last second melts into the second before the loop started
    f = k*EV; t = max(0, (f-(LOOP-FADE))/FADE); t = t*t*(3-2*t); pose.append([a.lerp(b, t) for a, b in zip(shots[f], shots.get(f-LOOP, shots[f]))])
print('flag swing', round(max((a-b).length for a, b in zip(pose[0], pose[n//2])), 2), 'seam', round(max((a-b).length for a, b in zip(pose[-1], pose[0])), 2))
for v, q in zip(me.vertices, pose[0]): v.co = q
fl.shape_key_add(name='Basis')
for k in range(1, n):
    s = fl.shape_key_add(name=f's{k}')
    for v, q in zip(s.data, pose[k]): v.co = q
sk = me.shape_keys
for k in range(1, n):
    for d, v in ((-1, 0), (0, 1), (1, 0)): sk.key_blocks[f's{k}'].value = v; sk.key_blocks[f's{k}'].keyframe_insert('value', frame=(k+d)*EV)
    sk.key_blocks[f's{k}'].value = 0
clip(sk, 'flag', True); fl.location = (0, 0, 0)

# ---------------------------------------------------------------- yard crane: the load swings because its hoist is simulated as a pendulum
FR = 480; tx = lambda p: track(p, [(0, (51.2,)), (.12, (51.2,)), (.36, (56.4,)), (.6, (56.4,)), (.86, (51.2,)), (1, (51.2,))])[0]; hy = lambda p: track(p, [(0, (4.6,)), (.03, (4.6,)), (.12, (5.15,)), (.38, (5.15,)), (.46, (4.6,)), (.52, (4.6,)), (.6, (5.15,)), (.88, (5.15,)), (.96, (4.6,)), (1, (4.6,))])[0]
th, om, sw, dt = 0., 0., [], 1/120
for lap in range(2):
    sw = []
    for i in range(FR*4):
        p = i/(FR*4); e = 1/FR; ax = (tx(min(1, p+e))-2*tx(p)+tx(max(0, p-e)))*900; L = 7.0-hy(p); air = max(0, min(1, (hy(p)-4.62)/.2)); om += (-9.8/max(L, 1)*sin(th)*.6-ax/max(L, 1)*.38-.6*om)*dt; om *= 1 if air > 0 else .9; th += om*dt; th *= 1 if air > 0 else .96
        if i % 4 == 0: sw.append(th*air)
sw.append(sw[0]); at = lambda p: sw[int(round(p*FR))]
tr = part('crane_trolley', (51.2, 7.3, -5.6), None, lambda s: (box(s, 0, 0, 0, 1.4, .5, 4.6, RE, .05), box(s, 0, .34, 0, .8, .25, 1.2, BK, .03), *[cyl(s, q*.55, .0, z, .16, .2, BK, 'z', n=14) for q in (-1, 1) for z in (-2.35, 2.35)]))
hk = part('crane_load', (0, 0, 0), tr, lambda s: (box(s, 0, 0, 0, 3.7, 1.5, 1.45, mm('mint', '7FC8A9', .6), .04), *[box(s, -1.62+k*.27, 0, .74, .1, 1.24, .05, mm('mint2', '6BB595', .6), .01) for k in range(13)], box(s, 0, .84, 0, 2.6, .16, .5, YE, .03), *[box(s, q*1.25, .84, 0, .2, .2, 1.5, YE, .03) for q in (-1, 1)]))
ca = part('crane_cable', (0, -.2, 0), tr, lambda s: [cyl(s, q, -.5, 0, .025, 1, BK, n=6, b=0) for q in (-.35, .35)])
def load(p): L = 7.1-(hy(p)+1.67); a = at(p); return L, a
keyed(tr, 'amb_crane', FR, lambda p: dict(at=(tx(p), 7.3, -5.6)), 3)
keyed(hk, 'amb_crane', FR, lambda p: (lambda L, a: dict(at=(sin(a)*(L+.9), -.2-cos(a)*(L+.92), 0), r=(0, 0, a)))(*load(p)), 3); keyed(ca, 'amb_crane', FR, lambda p: (lambda L, a: dict(r=(0, 0, a), s=(1, L, 1)))(*load(p)), 3)

# ---------------------------------------------------------------- factory robot, moves a box from the pallet to the belt and back
RB, A1, A2 = Vector((22.7, .5, -3.0)), 1.25, 1.15; bs = part('robot_base', RB, None, lambda s: (cyl(s, 0, -.25, 0, .42, .5, BK, n=24), cyl(s, 0, .1, 0, .34, .22, OR_, n=24)))
tn = part('robot_turn', (0, .2, 0), bs, lambda s: (cyl(s, 0, .12, 0, .32, .26, OR_, n=24), box(s, 0, .4, 0, .42, .5, .5, OR_, .09, seg=3)))
up = part('robot_upper', (0, .5, 0), tn, lambda s: (box(s, A1/2, 0, 0, A1+.3, .3, .3, OR_, .1, seg=3), cyl(s, 0, 0, 0, .23, .56, BK, 'z', n=20), cyl(s, A1, 0, 0, .2, .46, BK, 'z', n=20)))
fo = part('robot_fore', (A1, 0, 0), up, lambda s: (box(s, A2/2, 0, 0, A2+.1, .22, .22, OR_, .08, seg=3), cyl(s, A2, 0, 0, .13, .32, BK, 'z', n=16)))
hn = part('robot_hand', (A2, 0, 0), fo, lambda s: (cyl(s, 0, -.12, 0, .08, .2, ST, n=14), box(s, 0, -.24, 0, .5, .06, .4, GR, .02), *[cyl(s, x, -.3, z, .05, .08, BK, r2=.07, n=10, b=0) for x in (-.17, .17) for z in (-.12, .12)]))
bx = part('robot_box', (21.1, .5, -2.4), None, lambda s: (box(s, 0, 0, 0, .58, .5, .52, CB, .02), box(s, 0, 0, 0, .1, .51, .53, WH, .005)))
A_, B_ = Vector((21.15, .42, -2.05)), Vector((24.72, .89, -2.9)); grip = .59                       # box centres; the hand sits this far above
def way(p, a, b):                                                    # lift, swing around the base, lower
    pa, pb_ = a-RB, b-RB; ra, rb = math.hypot(pa.x, pa.z), math.hypot(pb_.x, pb_.z); ta, tb = math.atan2(-pa.z, pa.x), math.atan2(-pb_.z, pb_.x); k = ease(min(1, max(0, (p-.12)/.76))); t = ta+(tb-ta)*k; r = ra+(rb-ra)*k; y = a.y+(b.y-a.y)*k+.95*ease(p/.3)*ease((1-p)/.3); return t, r, y
home = Vector((22.95, 1.5, -1.5)); seq = [(0, .06, A_, A_, 0), (.06, .3, A_, B_, 1), (.3, .36, B_, B_, 0), (.36, .5, B_, home, 0), (.5, .64, home, B_, 0), (.64, .7, B_, B_, 0), (.7, .94, B_, A_, 1), (.94, 1, A_, A_, 0)]
def robot(p):
    for a, b, u, v, c in seq:
        if p <= b: k = (p-a)/(b-a); t, r, y = way(k, u, v) if u != v else way(0, u, u); break
    hx, hyy = r, y+grip-(RB.y+.7)+.0-RB.y*0; hyy = y+grip-(RB.y+.7); d = min(A1+A2-.01, math.hypot(hx, hyy)); be = math.acos(max(-1, min(1, (A1*A1+A2*A2-d*d)/(2*A1*A2)))); a1 = math.atan2(hyy, hx)+math.acos(max(-1, min(1, (A1*A1+d*d-A2*A2)/(2*A1*d)))); a2 = -(PI-be)
    q = Vector((RB.x+r*cos(t), y, RB.z-r*sin(t))); box_ = q if c else (A_ if (p < .06 or p > .9) else B_); yaw = t if c else (math.atan2(-(A_-RB).z, (A_-RB).x) if box_ is A_ else math.atan2(-(B_-RB).z, (B_-RB).x)); return t, a1, a2, box_, yaw
FR = 360
keyed(tn, 'amb_robot', FR, lambda p: dict(r=(0, robot(p)[0], 0))); keyed(up, 'amb_robot', FR, lambda p: dict(r=(0, 0, robot(p)[1]))); keyed(fo, 'amb_robot', FR, lambda p: dict(r=(0, 0, robot(p)[2]))); keyed(hn, 'amb_robot', FR, lambda p: dict(r=(0, 0, -robot(p)[1]-robot(p)[2]))); keyed(bx, 'amb_robot', FR, lambda p: dict(at=robot(p)[3], r=(0, robot(p)[4], 0)))

# ---------------------------------------------------------------- the archive cabinet that drives itself, and the lid of a crate
cd = dict(b=mm('c_dark', '23262C', .8), w=mm('c_cream', 'B5A78D', .8), o=mm('c_org', 'A85F22', .8), t=mm('c_teal', '237068', .8), r=mm('c_red', '99321F', .8), y=mm('c_yel', 'A87F17', .8))
cab = part('cabinet', (1.2, 1.65, -7.6), None, lambda s: (box(s, 0, 0, 0, 2.5, 2.9, 1.0, cd['b'], .04), *[box(s, -1.05+k*.21, -1+j*.92, .5, .16, .66, .3, cd['owtry'[(k*3+j+1) % 5]], .01) for j in range(3) for k in range(11)], box(s, 1.0, 1.52, .3, .14, .14, .14, mm('beacon', 'FF9A1F', .4), .03)))
keyed(cab, 'amb_cabinet', 420, lambda p: dict(at=(1.2+track(p, [(0, (-1.0,)), (.14, (-1.0,)), (.4, (1.0,)), (.62, (1.0,)), (.9, (-1.0,)), (1, (-1.0,))])[0], 1.65, -7.6)), 3)
lid = part('crate_lid', (0, 0, 0), None, lambda s: ([box(s, 0, .04, .05+k*.22, 1.86, .06, .2, WD, .012) for k in range(6)], [box(s, x, .09, .6, .14, .05, 1.36, WD, .01) for x in (-.6, .6)])); keyed(lid, 'lid', 40, lambda p: dict(r=(-1.15*(1-math.exp(-7*p)*cos(13*p))*ease(p*6), 0, 0)), 1)

for o in bpy.data.objects:
    for a in (o.animation_data, getattr(o.data, 'shape_keys', None) and o.data.shape_keys.animation_data):
        if a: 
            for t in a.nla_tracks: t.mute = False
bpy.ops.export_scene.gltf(filepath=H+'/bakes/actors.glb', export_format='GLB', export_yup=True, export_apply=False, export_animations=True, export_animation_mode='NLA_TRACKS', export_force_sampling=True, export_frame_step=2, export_optimize_animation_size=True, export_morph_normal=True, export_skins=True, export_image_format='NONE', export_def_bones=False)
bpy.ops.wm.save_as_mainfile(filepath=H+'/actors.blend'); print('ok', os.path.getsize(H+'/bakes/actors.glb')//1024, 'KB')
