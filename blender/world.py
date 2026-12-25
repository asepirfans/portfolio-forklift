"""python world.py [--res 2048] [--spp 24] [--zones 0,1,..] : the road from Garut to Cikarang, with its light baked per zone."""
import sys, os, math, random, json, argparse, time
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import bpy, numpy as np
from mathutils import Vector, Matrix
from kit import *; import kit
ap = argparse.ArgumentParser(); ap.add_argument('--res', type=int, default=2048); ap.add_argument('--spp', type=int, default=24); ap.add_argument('--zones', default='all'); A = ap.parse_args()
OUT, TMP = H+'/../web/assets/', H+'/bakes/'; PI = math.pi
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = A.spp; sc.cycles.max_bounces = 5; sc.view_settings.view_transform = 'Standard'
ZW, X0, NZ, Z0, Z1 = 20, -90, 10, -26, 14                 # zone width, left edge, zones, back and front of the ground
def surf(name, a, b, scale=1.2, amt=.5, rough=.9):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; p = t.nodes['Principled BSDF']; p.inputs['Roughness'].default_value = rough; p.inputs['Specular IOR Level'].default_value = .1
    g = t.nodes.new('ShaderNodeNewGeometry'); n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 6; r = t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .5-amt/2; r.color_ramp.elements[1].position = .5+amt/2; r.color_ramp.elements[0].color = lin(b); r.color_ramp.elements[1].color = lin(a)
    t.links.new(g.outputs['Position'], n.inputs['Vector']); t.links.new(n.outputs['Fac'], r.inputs['Fac']); t.links.new(r.outputs['Color'], p.inputs['Base Color']); return m
C = dict(grass=('A7C957', '86AE45'), dirt=('E3BE8C', 'CFA270'), road=('6B7078', '5A5F67'), conc=('DAD5C9', 'C2BCAF'), white=('F6F2E8', 'E2DCCD'), terra=('D9654A', 'B94E37'), blue=('3E86C2', '2D6CA3'), teal=('2FA89A', '23897E'), yel=('F7B91C', 'E09F0C'), dark=('34383F', '272A30'), steel=('A9B0B6', '8D949B'), wood=('C58B52', 'A5703D'), leaf=('5B9E3E', '447F2E'), leaf2=('86BE4B', '69A038'), tea=('4C8C46', '3A7238'), trunk=('8A6242', '6F4C32'), red=('E2472F', 'C2371F'), pink=('F39A9A', 'E07F80'), cream=('FBE6C2', 'EFD3A5'), water=('5FC1CC', '46A7B6'), paddy=('B9D66A', '9BC04F'), mtn=('6FA08B', '55836F'), mtn2=('93B7A8', '7DA496'), glass=('8FD0DE', '6FB6C8'), org=('F58A2B', 'DD7317'))
M = {k: surf(k, *v, scale=(.35 if k in ('grass', 'dirt', 'road', 'conc', 'mtn', 'mtn2', 'paddy') else 1.4)) for k, v in C.items()}
sets = [Set(0) for _ in range(NZ)]; G = Set(0); solid = []; toys = []; signs = []; random.seed(5)
class Z:                                                  # the zone things are being added to
    s = None
def zone(x): Z.s = sets[int(min(NZ-1, max(0, (x-X0)//ZW)))]; return Z.s
def wall(x, z, w, d, r=0): solid.append([round(v, 2) for v in (x, z, w, d, r)])
def B(x, y, z, w, h, d, m, b=.04, r=(0, 0, 0), seg=1): return box(Z.s, x, y, z, w, h, d, M[m], b, r, seg)
def Cy(x, y, z, r, h, m, ax='y', r2=None, n=14, b=0, rr=(0, 0, 0)): return cyl(Z.s, x, y, z, r, h, M[m], ax, r2, n, b, rr)

# ------------------------------------------------------------------ the road, and what is painted on the ground
PATH = [(-106, 1.5), (-95, 3), (-84, 5.4), (-74, 4.6), (-64, 3.0), (-52, 1.6), (-40, 3), (-29, 2.4), (-18, .6), (-7, 2.8), (3, 3), (13, .8), (22, 2.8), (32, 3), (39, 1.2), (47, 2.8), (56, 2.8), (64, 1.2), (72, 3), (82, 5.2), (92, 5.8), (102, 5.4), (114, 4.4)]
def spline(p, n=14):
    q = [Vector((a, b)) for a, b in p]; out = []
    for i in range(len(q)-1):
        a, b, c, d = q[max(0, i-1)], q[i], q[i+1], q[min(len(q)-1, i+2)]
        for k in range(n): t = k/n; out.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return out+[q[-1]]
R_ = spline(PATH)
def band(off0, off1, m, y, i0=0, i1=None):
    pts = R_[i0:i1]; L, Q = [], []
    for i, p in enumerate(pts): t = (pts[min(i+1, len(pts)-1)]-pts[max(i-1, 0)]).normalized(); n = Vector((-t.y, t.x)); L.append(p+n*off0); Q.append(p+n*off1)
    shape(G, [[(v.x, v.y) for v in L]+[(v.x, v.y) for v in Q[::-1]]], .01, M[m], 0, y, 0, r=(PI/2, 0, 0))
box(G, 10, -.25, (Z0+Z1)/2, 230, .5, Z1-Z0+20, M['grass'], 0, seg=1)
def pad(x, z, w, d, m, y=.004): box(G, x, y, z, w, .012, d, M[m], 0, seg=1)
for x, z, w, d, m in ((-60, -5, 17, 12, 'dirt'), (-38, -4, 15, 9, 'conc'), (-17, -5.5, 13, 10, 'conc'), (1, -4.5, 15, 11, 'conc'), (22, -5, 19, 14, 'conc'), (39, -4, 9, 9, 'cream'), (54, -5, 15, 13, 'dirt'), (68, -3, 9, 9, 'conc'), (88, -1.5, 25, 17, 'conc')): pad(x, z, w, d, m)
band(-3.0, 3.0, 'cream', .012); band(-2.5, 2.5, 'road', .02)
for i in range(4, len(R_)-6, 4): band(-.07, .07, 'white', .028, i, i+3)
band(-2.36, -2.26, 'white', .028); band(2.26, 2.36, 'white', .028)
BUMPS = [-58.5, -29.9, -10.2, 12.6, 47.4, 77.5]
for bx in BUMPS:
    i = min(range(len(R_)), key=lambda k: abs(R_[k].x-bx)); p = R_[i]; tn = (R_[i+1]-R_[i-1]).normalized(); an = math.atan2(-tn.y, tn.x)
    for k in range(8):
        o = -2.12+k*.606; q = p+Vector((-tn.y, tn.x))*o
        shape(G, [[(-.36+.72*j/12, .085*math.sin(PI*j/12)**2) for j in range(13)]], .6, M['yel' if k % 2 else 'dark'], q.x, .02, q.y, r=(0, an, 0))
def paint(t, x, z, size, m='white', y=.034): text(G, t, x, y, z, size, .006, M[m], .001, r=(-PI/2, 0, 0), align='CENTER')
for t, x in (('GARUT', -52), ('POLMAN', -37), ('BANGKIT', -16), ('SAMUDRA', 3), ('SAMJIN', 23), ('BEST 2025', 40), ('TOOLBOX', 55), ("LET'S TALK", 69), ('PROJECTS', 88.5)):
    z = min(R_, key=lambda p: abs(p.x-x)).y; paint(t, x, z+4.75, 1.75, 'white', .02)
# canal with a bridge, and rice paddies
pad(-28, (Z0+Z1)/2, 4.2, Z1-Z0+20, 'dirt', .006); pad(-28, (Z0+Z1)/2, 3.2, Z1-Z0+20, 'water', .014)
for i in range(3):
    for j in range(2): pad(-7.5+j*3.4+.0, -13-i*4, 3.1, 3.6, 'paddy' if (i+j) % 2 else 'water', .006)

# ------------------------------------------------------------------ small things
def sways(full, top):
    def w(f):
        def g(x, z, *a, **k):
            zone(x); n = len(Z.s.objs); f(x, z, *a, **k)
            for o in Z.s.objs[n:]:
                at = o.data.attributes.new('_SWAY', 'FLOAT', 'POINT')
                for v in o.data.vertices: at.data[v.index].value = full*min(1, max(0, (v.co.z-.25)/top))**1.4
        return g
    return w
@sways(1, 4.4)
def palm(x, z, h=4.2, a=0):
    zone(x); pts = [(x+.5*math.sin(a)*(t/6)**2, h*t/6, z+.3*math.cos(a)*(t/6)**2) for t in range(7)]; tube(Z.s, pts, lambda t: .17-.07*t, M['trunk'], k=7, smooth=2); tx, ty, tz = pts[-1]
    for k in range(8):
        t = k*PI/4+a; q = [(tx+math.cos(t)*r, ty+.45*math.sin(r*1.5)-.42*(r**2)*.42, tz+math.sin(t)*r) for r in (0, .6, 1.2, 1.8)]
        for (p0, p1, w) in zip(q, q[1:], (.34, .42, .26)): v = Vector(p1)-Vector(p0); ball(Z.s, *((Vector(p0)+Vector(p1))/2), .5, M['leaf' if k % 2 else 'leaf2'], (v.length*1.25, .07, w), (0, -t, math.atan2(v.y, math.hypot(v.x, v.z))), sub=1)
    wall(x, z, .4, .4)
@sways(.8, 2.2)
def banana(x, z, s=1.0):
    zone(x); Cy(x, .8*s, z, .15*s, 1.6*s, 'leaf2', r2=.1*s, n=8)
    for k in range(7): t = k*2*PI/7+x; ball(Z.s, x+math.cos(t)*.55*s, 1.75*s+.1*(k % 2), z+math.sin(t)*.55*s, .5*s, M['leaf' if k % 2 else 'leaf2'], (1.5, .07, .42), (0, -t, .35-.5*(k % 3)*.5), sub=2)
    wall(x, z, .4, .4)
@sways(.7, 3.0)
def tree(x, z, s=1.0, m='leaf'):
    zone(x); Cy(x, .6*s, z, .13*s, 1.3*s, 'trunk', n=8)
    for dx, dy, dz, r in ((0, 1.9, 0, .95), (.55, 1.5, .2, .62), (-.5, 1.6, -.15, .66), (.1, 2.5, .1, .6)): ball(Z.s, x+dx*s, dy*s, z+dz*s, r*s, M[m], (1, .86, 1), sub=2)
    wall(x, z, .4, .4)
def lamp(x, z, d=1): zone(x); Cy(x, 2.1, z, .055, 4.2, 'dark', n=8); B(x, 4.2, z+d*.5, .08, .08, 1.1, 'dark', .02); B(x, 4.14, z+d*1.0, .22, .07, .5, 'cream', .02); wall(x, z, .25, .25)
def pole(x, z): zone(x); Cy(x, 3.1, z, .1, 6.2, 'conc', r2=.07, n=8); [B(x, y, z, .08, .08, 1.5, 'dark', .01) for y in (5.9, 5.4)]; [Cy(x, 6.0-.5*k, z+q, .05, .14, 'white', n=6) for k in range(2) for q in (-.65, 0, .65)]; wall(x, z, .3, .3)
def wire(x0, x1, z):
    for y in (6.05, 5.55):
        for q in (-.65, .65): zone((x0+x1)/2); tube(Z.s, [(x0+(x1-x0)*k/6, y-.55*math.sin(k/6*PI), z+q) for k in range(7)], .018, M['dark'], k=4, smooth=2)
def fence(x0, x1, z): zone((x0+x1)/2); n = int((x1-x0)/1.2); [Cy(x0+(x1-x0)*k/n, .5, z, .04, 1.0, 'steel', n=6) for k in range(n+1)]; [B((x0+x1)/2, y, z, x1-x0, .05, .05, 'steel', 0) for y in (.35, .9)]; wall((x0+x1)/2, z, x1-x0, .15)
def corr(x, y, z, w, d, m, tilt=0, n=None):               # corrugated sheet
    n = n or int(w/.28); B(x, y, z, w, .05, d, m, 0, (tilt, 0, 0)); 
    for k in range(n): q = Vector((x-w/2+(k+.5)*w/n, y, z)); B(*q, w/n*.42, .11, d, m, .01, (tilt, 0, 0))
def windows(x, y, z, w, n, h=.7, m='glass'):
    for k in range(n): B(x-w/2+(k+.5)*w/n, y, z, w/n*.66, h, .06, m, .01); B(x-w/2+(k+.5)*w/n, y-h/2-.04, z+.03, w/n*.74, .07, .12, 'white', .01)
def container(x, y, z, m, t=None, L=3.6, r=0):
    B(x, y+.75, z, L, 1.5, 1.45, m, .03); n = int(L/.24)
    for k in range(n): B(x-L/2+.18+k*(L-.36)/(n-1), y+.75, z+.735, .1, 1.24, .05, m, .008)
    for q in (.05, 1.46): B(x, y+q, z, L+.04, .1, 1.5, m, .01)
    for q in (-1, 1): B(x+q*L/2, y+.75, z, .08, 1.5, 1.5, m, .01)
    if t: text(Z.s, t, x, y+.48, z+.775, .56 if len(t) < 7 else .44, .03, M['white'], .004, align='CENTER')
def sign(t, x, y, z, size, m, bw=None, bm=None):
    w = bw or len(t)*size*.78
    if bm: B(x, y+size*.36, z-.08, w, size*1.35, .14, bm, .04)
    text(Z.s, t, x, y, z+.02, size, .08, M[m], .01, align='CENTER')
def warung(x, z, m='teal'):
    zone(x); B(x, .5, z, 2.6, 1.0, 1.3, 'wood', .03); B(x, 1.0, z+.1, 2.8, .1, 1.6, 'cream', .02); [Cy(x+a, 1.2, z+b, .05, 2.4, 'trunk', n=6) for a in (-1.35, 1.35) for b in (-.6, .75)]
    for k in range(6): B(x-1.38+(k+.5)*.46*1.0+.0, 2.42, z+.35, .47, .07, 2.3, m if k % 2 else 'white', .02, (.22, 0, 0))
    [Cy(x-1.0+k*.33, 1.2, z+.3, .09, .32, ('org', 'red', 'yel', 'leaf2', 'pink', 'blue')[k], n=8) for k in range(6)]; [ball(Z.s, x-.9+k*.3, 2.1, z+.95, .1, M['yel'], (.6, 1.3, .6), sub=1) for k in range(4)]; B(x, .28, z+1.9, 1.8, .1, .4, 'wood', .02); [B(x+q, .13, z+1.9, .08, .26, .34, 'wood', .01) for q in (-.7, .7)]; sign('WARUNG', x, 2.62, z+1.32, .36, 'red', 2.2, 'white'); wall(x, z, 2.9, 1.8)
def angkot(x, z, r=0, m='leaf2'):
    zone(x); q = lambda a, b: (x+a*math.cos(r)+b*math.sin(r), z-a*math.sin(r)+b*math.cos(r)); rr = (0, r, 0)
    B(x, .72, z, 2.7, .75, 1.25, m, .14, rr, 3); X, Zz = q(-.15, 0); B(X, 1.32, Zz, 2.2, .62, 1.15, m, .16, rr, 3); X, Zz = q(-.15, 0); B(X, 1.34, Zz, 1.9, .4, 1.19, 'glass', .05, rr); X, Zz = q(.92, 0); B(X, 1.3, Zz, .12, .42, .95, 'glass', .04, rr); B(x, .56, z, 2.72, .14, 1.28, 'yel', .02, rr)
    for a in (-.85, .85):
        for b in (-.58, .58): X, Zz = q(a, b); Cy(X, .28, Zz, .28, .2, 'dark', 'z', n=16, rr=rr); Cy(X, .28, Zz, .13, .23, 'steel', 'z', n=10, rr=rr)
    wall(x, z, 2.7, 1.3, r)
@sways(.3, .8)
def bush(x, z, s=.5, m='leaf'): zone(x); ball(Z.s, x, s*.45, z, s, M[m], (1.15, .8, 1), sub=2)

# ------------------------------------------------------------------ 0-1  Garut
def ridge(x0, x1, z, peaks, m, seed):
    random.seed(seed); N = 60; top = []
    for i in range(N+1):
        x = x0+(x1-x0)*i/N; y = .3
        for px, ph, pw in peaks: y = max(y, ph*max(0, 1-abs(x-px)/pw)**1.25)
        top.append((x, y+random.uniform(-.1, .12)))
    zone((x0+x1)/2); shape(Z.s, [[(x0, -.2)]+top+[(x1, -.2)]], 1.2, M[m], 0, 0, z, b=.05)
ridge(-112, -76, -24, [(-94, 14, 13), (-80, 8, 9)], 'mtn2', 4); ridge(-108, -78, -20, [(-101, 7, 9), (-86, 6, 8)], 'mtn', 5); ridge(-78, -40, -24, [(-64, 13, 12), (-48, 9, 9)], 'mtn2', 1); ridge(-76, -44, -20, [(-57, 8.5, 10), (-71, 6.5, 8)], 'mtn', 2); ridge(-40, -8, -25, [(-30, 6, 12), (-15, 5, 9)], 'mtn2', 3)
for j in range(5):                                        # tea terraces
    zone(-60); B(-61, .22+j*.45, -10.6-j*1.5, 15-j*1.4, .5+j*.9*.5, 1.6, 'dirt' if j % 2 else 'leaf2', .1)
    for k in range(int(12-j)): ball(Z.s, -67.2+j*.7+k*1.12, .62+j*.67, -10.5-j*1.5, .46, M['tea'], (1.12, .62, .85), sub=2)
for i in range(3):
    for j in range(4): zone(-80); B(-86.6+j*3.7, .1+i*.34, -5.4-i*3.5, 3.5, .2+i*.68, 3.3, 'dirt', .06); B(-86.6+j*3.7, .22+i*.68, -5.4-i*3.5, 3.1, .06, 2.9, 'water' if (i+j) % 3 == 0 else 'paddy', .02); [Cy(-87.8+j*3.7+a*.6, .4+i*.68, -6.4-i*3.5+b*.62, .07, .34, 'leaf2', r2=.16, n=5) for a in range(5) for b in range(4) if (i+j) % 3]
wall(-81, -8.9, 15.4, 10.4)
def hut(x, z, m):
    zone(x); [Cy(x+a, .5, z+b, .07, 1.0, 'trunk', n=6) for a in (-.9, .9) for b in (-.6, .6)]; B(x, 1.0, z, 2.3, .12, 1.7, 'wood', .02); [Cy(x+a, 1.7, z+b, .05, 1.4, 'trunk', n=6) for a in (-.95, .95) for b in (-.65, .65)]
    for q in (-1, 1): B(x, 2.72, z+q*.55, 2.9, .1, 1.45, m, .02, (q*.6, 0, 0))
    wall(x, z, 2.3, 1.7)
hut(-71.6, -4.6, 'terra'); hut(-77.5, 9.4, 'wood'); [palm(*p) for p in ((-73.4, -7.6, 4.8, 1), (-70.2, -8.4, 4.2, 3), (-89.2, 9.4, 4.6, 2))]; [banana(*p) for p in ((-74.4, 8.8, 1.1), (-80.6, 9.8, 1.0))]; tree(-84.6, 10.2, 1.2); tree(-93, -4, 1.3, 'leaf2')
zone(-58); B(-65, 1.0, -5.5, 3.2, 2.0, 2.6, 'white', .04); B(-65, .22, -5.5, 3.5, .44, 2.9, 'trunk', .02)
for q in (-1, 1): B(-65, 2.62, -5.5+q*.95, 4.2, .1, 2.35, 'terra', .02, (q*.62, 0, 0))
B(-64.2, .95, -4.17, .7, 1.4, .08, 'wood', .01); windows(-65.7, 1.25, -4.18, 1.5, 2, .6); wall(-65, -5.5, 3.6, 3)
zone(-48); B(-46.6, 2.6, -2.2, 1.0, 5.2, 1.0, 'white', .06); B(-46.6, .4, -2.2, 1.4, .8, 1.4, 'terra', .05); B(-46.6, 5.3, -2.2, 1.4, .3, 1.4, 'red', .05); [B(-46.6, 5.62+k*.34, -2.2, 1.7-k*.45, .22, 1.7-k*.45, 'terra' if k % 2 == 0 else 'white', .04) for k in range(3)]
B(-46.6, 4.75, 1.4, .45, .5, 6.6, 'red', .06); B(-46.6, 5.06, 1.4, .6, .12, 6.8, 'white', .03); B(-46.6, 3.95, 2.0, .16, 1.0, 5.0, 'red', .03); [B(-46.6, 4.45, z, .06, .3, .06, 'dark', 0) for z in (.2, 3.8)]; text(Z.s, 'SELAMAT JALAN', -46.7, 3.72, 2.0, .56, .06, M['white'], .006, r=(0, -PI/2, 0), align='CENTER'); wall(-46.6, -2.2, 1.4, 1.4)
warung(-54, -3.2); [banana(*p) for p in ((-62, -2.6, 1.1), (-60.6, -3.4, .9), (-50.6, -4.2, 1.2), (-49.4, -3.2, .9))]; [tree(*p) for p in ((-68.6, -2.4, 1.2), (-45, 9.2, 1.1))]; angkot(-56.6, -.95, .06, 'leaf2')
# ------------------------------------------------------------------ 1-2  Polman
zone(-38); B(-38, 1.9, -6.6, 11, 3.8, 4.2, 'white', .06); B(-38, .2, -6.6, 11.3, .4, 4.5, 'conc', .03); B(-38, 4.0, -6.6, 11.5, .3, 4.7, 'terra', .04); B(-38, 2.5, -6.6, 3.0, 5.0, 4.8, 'cream', .06); B(-38, 5.15, -6.6, 3.4, .3, 5.1, 'terra', .04)
for y in (1.15, 2.85): windows(-41.7, y, -4.47, 3.6, 4); windows(-34.3, y, -4.47, 3.6, 4)
B(-38, 1.0, -4.17, 1.6, 2.0, .1, 'glass', .02); B(-38, 2.2, -3.6, 2.6, .16, 1.4, 'terra', .03); sign('POLMAN', -38, 3.3, -4.12, .72, 'blue'); wall(-38, -6.6, 11.4, 5.2)
# greenhouse with the thesis tomatoes
zone(-32); GX, GZ = -42.5, -1.6
[ring(sets[2], GX+k*1.0-1.5, .5, GZ, 1.05, .045, M['white'], 'x', arc=.5, n=16, k=6, r=(0, 0, 0)) for k in range(4)]; 
Z.s = sets[2]; [B(GX, y, GZ+d, 3.2, .05, .05, 'white', .01) for y, d in ((1.55, 0), (1.25, .74), (1.25, -.74), (.5, 1.05), (.5, -1.05))]; B(GX, .2, GZ, 3.3, .4, 2.2, 'wood', .03)
for k in range(5): Cy(GX-1.3+k*.65, .8, GZ+.35*(-1)**k, .03, .9, 'leaf', n=5); [ball(Z.s, GX-1.3+k*.65+.16*math.cos(a), .75+.17*a, GZ+.35*(-1)**k+.16*math.sin(a), .1, M['red' if a % 2 else 'leaf2'], sub=1) for a in range(5)]
wall(GX, GZ, 3.4, 2.4); [tree(*p) for p in ((-31.6, -5.5, 1.1), (-45.2, -7, 1.2), (-31.4, 9.6, 1.0, 'leaf2'))]; [bush(x, -3.7, .42) for x in (-35.4, -34.4, -33.4)]
zone(-28); [B(-28, .3, z, 4.6, .6, .3, 'red', .05) for z in (-.4, 5.1)]; [B(-28+q*2.2, .5, z, .3, 1.0, .36, 'white', .04) for q in (-1, 0, 1) for z in (-.4, 5.1)]; wall(-28, -14, 3.6, 26); wall(-28, 12, 3.6, 13)
# ------------------------------------------------------------------ 2-3  Bangkit
zone(-17); B(-17, .3, -5.6, 7, .6, 4.4, 'conc', .05)
for k in range(5): 
    h = (3.2, 4.4, 5.4, 4.0, 2.8)[k]; x = -19.6+k*1.3; B(x, .6+h/2, -6.0, 1.15, h, 1.8, 'dark', .05); [B(x, .95+j*.42, -5.07, .85, .2, .05, ('blue', 'red', 'yel', 'teal')[(j+k) % 4] if (j*3+k) % 4 == 0 else 'steel', .01) for j in range(int((h-.4)/.42))]
Cy(-21.4, 4.4, -4.6, .08, 8.6, 'steel', n=8); Cy(-12.7, 3.6, -4.6, .08, 7, 'steel', n=8); [B(-12.7, 6.2-.5*k, -4.6, 1.2-.25*k, .06, .06, 'steel', .01) for k in range(3)]; sign('BANGKIT', -17, .9, -3.3, .62, 'white', 4.2, 'blue'); wall(-17, -5.6, 7.2, 4.6)
[palm(*p) for p in ((-24.2, -5, 4.6, 1), (-10.6, -7.5, 4.2, 2.2), (-24.6, 7.8, 4.4, 4))]
# ------------------------------------------------------------------ 3-4  Samudra
zone(2); B(1.5, 2.2, -9.6, 12, 4.4, .3, 'white', .03); [B(1.5+q*6, 2.2, -7.2, .3, 4.4, 5, 'white', .03) for q in (-1, 1)]; corr(1.5, 4.95, -7.2, 12.8, 5.6, 'blue', .12); [B(1.5+q, 2.3, -4.8, .22, 4.6, .22, 'steel', .02) for q in (-6, -2, 2, 6)]; B(1.5, 4.5, -4.75, 12.4, .8, .24, 'blue', .03); sign('SAMUDRA', 1.5, 4.24, -4.6, .62, 'white'); 
for c in range(3):                                        # cabinets on rails, the middle one drives (actors.py)
    x = -2.4+c*3.6; B(x, .12, -7.2, 3.2, .1, .1, 'yel', 0)
    if c == 1: continue
    B(x, 1.65, -7.6, 2.5, 2.9, 1.0, 'dark', .04)
    for j in range(3): [B(x-1.05+k*.21, .65+j*.92, -7.1, .16, .66, .3, ('org', 'cream', 'teal', 'red', 'yel')[(k*3+j+c) % 5], .01) for k in range(11)]
wall(1.5, -7.4, 12.4, 5); warung(-7.2, -4.4, 'red'); [banana(*p) for p in ((9.6, -7, 1.2), (10.6, -8, 1), (-10, -9.8, 1.1))]
[pole(x, -11.6) for x in (-9, 5, 19, 33, 47, 61, 75)]; [wire(a, a+14, -11.6) for a in (-9, 5, 19, 33, 47, 61)]
# ------------------------------------------------------------------ 4-5  Samjin
zone(22); B(22, 1.9, -8, 15, 3.8, 6, 'cream', .05); B(22, .25, -8, 15.3, .5, 6.3, 'dark', .03); B(22, 3.2, -4.96, 15.1, .5, .1, 'org', .02)
for k in range(5): x = 16+k*3; shape(sets[5], [[(-1.5, 0), (1.5, 0), (-1.5, 1.7)]], 6, M['white'], x, 3.8, -8, b=.02); B(x-1.46, 4.65, -8, .1, 1.3, 5.4, 'glass', .01); B(x+.03, 4.68, -8, 3.42, .1, 6.2, 'terra', .01, (0, 0, -.515))
for q, h in ((26.8, 8.4), (28.4, 7.2)): Cy(q, h/2, -12, .5, h, 'white', r2=.4, n=20); [Cy(q, h-.5-j*1.5, -12, .47, .5, 'red', n=20) for j in range(2)]
B(17.4, 1.35, -4.94, 3.2, 2.5, .12, 'steel', .02); [B(17.4, .35+j*.32, -4.86, 3.1, .05, .06, 'dark', 0) for j in range(7)]; windows(24.2, 1.7, -4.95, 4.6, 4, .9); B(21.15, .09, -2.05, 1.1, .16, 1.0, 'wood', .02); wall(22.7, -3.0, .9, .9); sign('SAMJIN', 23.6, 4.1, -4.8, .95, 'white', 5.2, 'dark'); wall(22, -8, 15.4, 6.4)
B(27.2, .55, -2.9, 5.4, .16, 1.0, 'dark', .02); [B(25+k*1.1, .25, -2.9, .1, .5, .8, 'steel', .01) for k in range(5)]
[palm(*p) for p in ((13, -9.5, 4.5, 0), (31.6, -4.6, 4.3, 3))]; [lamp(x, min(R_, key=lambda p: abs(p.x-x)).y-3.7, 1) for x in (-88, -73.5, -60.2, -33.4, -13.4, 12.0, 32.4, 42.8, 66.4)]; angkot(12.8, -4, 1.2, 'blue')
# ------------------------------------------------------------------ 5-6  the cup
zone(39); Cy(39, .2, -4.4, 2.6, .4, 'white', n=40, b=.05); Cy(39, .55, -4.4, 1.9, .4, 'red', n=40, b=.05); Cy(39, .95, -4.4, 1.2, .5, 'white', n=32, b=.04)
bm = bmesh.new(); rows = []
for r, h in ((.7, 0), (.7, .18), (.25, .4), (.18, .9), (.3, 1.15), (.85, 1.6), (1.12, 2.3), (1.18, 3.0), (1.08, 3.0), (.95, 2.3), (.3, 1.7)): rows.append([bm.verts.new((r*math.cos(t), h, r*math.sin(t))) for t in np.arange(0, 2*PI-.01, PI/16)])
for a, b in zip(rows, rows[1:]): [bm.faces.new((a[k], a[(k+1) % 32], b[(k+1) % 32], b[k])) for k in range(32)]
bmesh.ops.recalc_face_normals(bm, faces=bm.faces); Z.s.add(place(kit._obj(bm, 'cup', True), 39, 1.2, -4.4), M['yel']); [ring(Z.s, 39+q*1.25, 3.5, -4.4, .42, .1, M['yel'], n=24, k=8) for q in (-1, 1)]; wall(39, -4.4, 4.6, 4.6)
[tree(*p) for p in ((34.6, -7, 1.2), (43.6, -7.2, 1.1, 'leaf2'), (36, -9.4, 1.3))]; [bush(39+3.1*math.cos(t), -4.4+3.1*math.sin(t), .38, 'leaf2') for t in np.arange(PI*.9, PI*2.1, .35)]
for q in (-1, 1): Cy(39+q*3.7, 2.0, -2.6, .05, 4, 'steel', n=8)
# ------------------------------------------------------------------ 6-7  container yard with the skills
zone(54); L = [[('PLC', 'org'), ('MODBUS', 'blue'), ('ESP32', 'teal'), ('PYTHON', 'yel')], [('YOLO', 'red'), ('OPENCV', 'dark'), ('FASTAPI', 'teal'), ('NEXT.JS', 'dark')], [('DOCKER', 'blue'), ('FLUTTER', 'org'), ('SQL', 'red')]]
for j, row in enumerate(L):
    for k, (t, m) in enumerate(row): x = 47.8+k*3.75+(1.4 if j == 2 else .15*(-1)**j); zone(x); container(x, j*1.52, -5.6-.05*j, m, t)
wall(53.6, -5.6, 15.6, 1.8); zone(54)
[B(x, 3.6, z, .3, 7.2, .3, 'yel', .03) for x in (45.2, 62.2) for z in (-7.8, -3.4)]; [B(53.7, 7.3, z, 17.6, .4, .4, 'yel', .03) for z in (-7.8, -3.4)]; [B(x, 7.3, -5.6, .4, .4, 5, 'yel', .03) for x in (45.2, 62.2)]; [wall(x, z, .5, .5) for x in (45.2, 62.2) for z in (-7.8, -3.4)]
container(50, 0, -9.6, 'steel'); container(56, 0, -9.8, 'pink'); container(56.3, 1.52, -9.8, 'cream')
# ------------------------------------------------------------------ 7  the end of the road: billboard
zone(68); [Cy(68+q*2.4, 1.6, -4.6, .12, 3.2, 'dark', n=10) for q in (-1, 1)]; B(68, 4.3, -4.6, 7.4, 3.0, .24, 'dark', .05); B(68, 4.3, -4.45, 7.0, 2.6, .06, 'yel', .02); text(Z.s, 'SAY', 68, 4.42, -4.38, 1.55, .05, M['dark'], .006, align='CENTER'); text(Z.s, 'HELLO', 68, 3.12, -4.38, 1.55, .05, M['dark'], .006, align='CENTER'); wall(68, -4.6, 5.4, .6); warung(63.4, -4.8, 'yel'); [banana(*p) for p in ((73.4, -5, 1.2), (74.6, -4, .9))]
# ------------------------------------------------------------------ 7-8  project warehouse, open to the front
zone(88)
for x0 in (80, 96):
    pass
def part(x0, x1):
    zone((x0+x1)/2); x, w = (x0+x1)/2, x1-x0; B(x, 3.2, -8.6, w, 6.4, .3, 'white', .02); B(x, .9, -8.4, w, 1.8, .1, 'org', .01); n = int(w/3); [B(x0+(k+.5)*w/n, 4.6, -8.42, 1.8, .9, .08, 'glass', .01) for k in range(n)]; corr(x, 7.0, -6.4, w, 4.8, 'teal', .14); B(x, .55, -4.6, w, 1.1, 4.0, 'conc', .02); [B(x0+(k+.5)*w/int(w), 1.0, -2.57, .5, .2, .05, 'yel' if k % 2 else 'dark', 0) for k in range(int(w))]
part(77, 90); part(90, 100); [B(x, 3.6, -4.2, .28, 7.2, .28, 'red', .02) for x in (77.1, 82.8, 88.5, 94.2, 99.9)]; zone(88); B(88.5, 6.5, -4.1, 23, .5, .3, 'red', .03); sign('PROJECTS', 88.5, 7.2, -4.0, 1.35, 'white', 10.5, 'dark'); wall(88.5, -5.7, 23, 6.2)
[palm(*p) for p in ((75.2, -8, 4.6, 1), (102.4, -3, 4.8, 2), (103.6, 2, 4.2, 5))]
for x, z in [(-49, 11), (-40, 12), (-22, 11), (-9, 11), (-1, 12.4), (12, 11), (31, 11.6), (45, 12), (61, 11.4), (75, 11)]: tree(x, z, random.uniform(.9, 1.3), random.choice(['leaf', 'leaf2']))
random.seed(8)
for _ in range(70):
    x = random.uniform(-68, 100); z = random.choice([random.uniform(-19, -13.5), random.uniform(7, 13)])
    if abs(x+28) > 3 and not (-10 < x < -2 and z < 0): (bush if random.random() < .6 else tree)(x, z, random.uniform(.3, .55) if _ % 2 else random.uniform(.5, .8), random.choice(['leaf', 'leaf2'])) if z < 0 or abs(z-9) > 3.2 and x > -55 else None

# ------------------------------------------------------------------ things that move: lit live, each its own node
mv = {}
def mm(n, c, r=.55, metal=0, coat=0): return mat(c, r, 'm_'+n, metal=metal, coat=coat)
YE, BK, GR, RE, WH, WD, OR_, SK, BL, ST, CB = mm('yellow', 'F7B51A', .38, coat=.5), mm('black', '26292E', .6), mm('grey', '6C737B', .5, .3), mm('red', 'E2472F', .5), mm('white', 'F6F2E8', .55), mm('wood', 'C58B52', .8), mm('orange', 'F07C1E', .5), mm('skin', 'C98E62', .7), mm('blue', '2F6FAE', .6), mm('steel', 'B8BEC3', .35, .8), mm('card', 'D9A566', .9)
def node(n, fn):
    s = Set(len(mv)*30.0+400); fn(s); mv[n] = s
# forklift, facing +x, origin on the ground under the middle
def body(s):
    box(s, -.18, .52, 0, 1.5, .5, 1.0, YE, .1, seg=3); box(s, -.86, .72, 0, .42, .86, .98, YE, .14, seg=4); box(s, -.86, .5, 0, .46, .3, 1.02, BK, .05); box(s, .3, .8, 0, .5, .3, .9, YE, .06, seg=3); box(s, -.1, .3, 0, 1.3, .16, .8, BK, .03); box(s, -.35, .92, 0, .5, .16, .56, BK, .05, seg=3); box(s, -.58, 1.18, 0, .12, .46, .54, BK, .05, seg=3)
    for x, z in ((.42, -.42), (.42, .42), (-.72, -.42), (-.72, .42)): rod = [(x, .85, z), (x-.06*(1 if x > 0 else -1), 2.02, z*.92)]; tube(s, [rod[0], tuple((Vector(rod[0])+Vector(rod[1]))/2), rod[1]], .035, BK, k=8, smooth=1)
    box(s, -.15, 2.05, 0, 1.2, .06, .92, BK, .02); [box(s, -.6+k*.22, 2.09, 0, .06, .05, .84, BK, .01) for k in range(5)]; tube(s, [(.36, .95, 0), (.2, 1.12, 0), (.14, 1.18, 0)], .025, BK, k=6, smooth=1); [cyl(s, .5, 1.72, q*.36, .07, .06, WH, 'x', n=14) for q in (-1, 1)]; cyl(s, -.7, 2.17, .0, .06, .12, OR_, n=12)
    text(s, 'AIS', -.34, .44, .515, .26, .02, BK, .002, align='CENTER'); text(s, 'AIS', -.34, .44, -.515, .26, .02, BK, .002, r=(0, PI, 0), align='CENTER')
node('fk_body', body)
node('fk_wheel_f', lambda s: (cyl(s, 0, 0, 0, .28, .22, BK, 'z', n=22, b=.03), cyl(s, 0, 0, 0, .15, .24, WH, 'z', n=12, b=.01), [box(s, .1*math.cos(t), .1*math.sin(t), 0, .05, .05, .25, GR, .005) for t in (0, 2.1, 4.2)]))
node('fk_wheel_r', lambda s: (cyl(s, 0, 0, 0, .22, .18, BK, 'z', n=20, b=.03), cyl(s, 0, 0, 0, .11, .2, WH, 'z', n=12, b=.01), [box(s, .07*math.cos(t), .07*math.sin(t), 0, .04, .04, .21, GR, .005) for t in (0, 2.1, 4.2)]))
node('fk_mast', lambda s: ([box(s, 0, 1.12, q*.32, .1, 2.0, .08, BK, .015) for q in (-1, 1)], box(s, 0, 2.08, 0, .1, .08, .72, BK, .01), box(s, 0, .25, 0, .1, .1, .72, BK, .01), cyl(s, -.03, 1.0, 0, .045, 1.6, ST, n=10)))
node('fk_fork', lambda s: (box(s, .08, .32, 0, .06, .42, .86, GR, .015), [box(s, .1, .75, -.36+k*.18, .04, .5, .04, GR, .008) for k in range(5)], box(s, .1, 1.0, 0, .05, .05, .8, GR, .01), [box(s, .14, .25, q*.24, .06, .4, .12, ST, .01) for q in (-1, 1)], [box(s, .66, .07, q*.24, 1.06, .045, .12, ST, .015) for q in (-1, 1)]))
node('cone', lambda s: (box(s, 0, .03, 0, .5, .06, .5, OR_, .02), cyl(s, 0, .36, 0, .19, .62, OR_, r2=.04, n=16), cyl(s, 0, .38, 0, .137, .16, WH, r2=.1, n=16)))
node('carton', lambda s: (box(s, 0, .35, 0, .8, .7, .7, CB, .02), box(s, 0, .35, 0, .12, .71, .71, WH, .005)))
node('drum', lambda s: (cyl(s, 0, .45, 0, .3, .9, BL, n=20, b=.02), [ring(s, 0, y, 0, .3, .025, BL, 'y', n=20, k=6) for y in (.3, .6)]))
node('tyre', lambda s: ring(s, 0, .13, 0, .3, .13, BK, 'y', n=22, k=10))
node('pallet', lambda s: ([box(s, 0, .17, -.45+k*.18, 1.2, .04, .13, WD, .005) for k in range(6)], [box(s, x, .08, 0, .12, .14, 1.0, WD, .005) for x in (-.5, 0, .5)]))
def crate(s): [box(s, 0, .12+k*.27, 0, 1.76, .24, 1.3, WD, .015) for k in range(5)]; [box(s, x, .68, z, .13, 1.4, .13, WD, .012) for x in (-.86, .86) for z in (-.64, .64)]; box(s, 0, .06, 0, 1.6, .1, 1.1, GR, .01)
node('crate', crate)
node('cloud', lambda s: blob(s, [(0, 0, 0, 1.2), (-1.3, -.25, .1, .85), (1.35, -.2, 0, .95), (.5, .6, -.1, .85), (-.6, .5, .1, .75), (2.2, -.45, 0, .5), (-2.1, -.5, 0, .5)], WH, .12))
for ch in sorted(set('ASEPIRFANSETIAWAN')): node('L_'+ch, lambda s, ch=ch: text(s, ch, 0, 0, 0, 1.75, .55, YE if ch in 'AEIW' else RE if ch in 'SRN' else WH, .05, align='CENTER'))
x = -65.6
for wd, zz, m in (('ASEP', 7.0, 0), ('IRFAN', 7.0, 0)):
    pass
def toy(k, x, z, r=0, y=0): toys.append([k, round(x, 2), round(z, 2), round(r, 2), y])
for k, (x, z) in enumerate([(-43.6, 6.2), (-42.4, 6.3), (-41.2, 6.2), (-31.4, 5.9), (-24.6, -2.0), (-24.6, 5.2), (14.4, 4.6), (15.6, 5.0), (16.8, 5.3), (33.8, -.4), (34.8, -.3), (47.4, -.6), (48.6, -.5), (76.6, 1.0), (77.4, 8.0), (98.6, 1.2)]): toy('cone', x, z)
for x, z, y in ((7.4, -2.6, 0), (8.3, -2.5, 0), (7.85, -2.55, .72), (25.6, -2.9, .64), (27.2, -2.9, .64), (28.8, -2.9, .64), (44.4, -2.4, 0), (59.6, -1.6, 0), (60.5, -1.6, 0), (60.05, -1.6, .72)): toy('carton', x, z, random.uniform(-.2, .2), y)
for x, z in ((30.4, -1.2), (31.1, -1.7), (30.4, -2.2), (10.6, -3.4), (62.4, -1.0)): toy('drum', x, z)
for k in range(4): toy('tyre', -11.4, -3.2, 0, k*.27)
for x, z in ((6.2, -1.9), (46.6, -2.6)): toy('pallet', x, z, .1)
for x, z in ((-57.8, 5.8), (-58.6, 6.4), (-51.8, -.9), (-8.6, -1.6), (61.4, -2.4)): toy('chicken', x, z, random.uniform(0, 6))

# ------------------------------------------------------------------ light and bake
def active(o, others=()): bpy.ops.object.select_all(action='DESELECT'); [q.select_set(True) for q in (*others, o)]; bpy.context.view_layer.objects.active = o
def joined(objs, n):
    active(objs[0], objs[1:]); 
    if len(objs) > 1: bpy.ops.object.join()
    objs[0].name = objs[0].data.name = n; return objs[0]
t0 = time.time(); zs = [joined(s.objs, f'zone_{i}') if s.objs else None for i, s in enumerate(sets)]; ground = joined(G.objs, 'ground')
mvo = []
for n, s in mv.items(): o = joined(s.objs, n); o.data.transform(Matrix.Translation((-s.x0, 0, 0))); o.hide_render = True; mvo.append(o)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (.78, .9, 1, 1); bg.inputs[1].default_value = .85
sun = bpy.data.lights.new('s', 'SUN'); sun.energy = 3.6; sun.angle = .03; sun.color = (1, .91, .76); so = bpy.data.objects.new('s', sun); bpy.context.collection.objects.link(so); so.rotation_euler = P(.62, -.74, -.42).to_track_quat('-Z', 'Y').to_euler()
todo = [i for i in range(NZ) if zs[i] and (A.zones == 'all' or str(i) in A.zones.split(','))]
cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; co = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(co); sc.camera = co; sc.cycles.use_denoising = True; sc.render.image_settings.file_format = 'PNG'; cam.ortho_scale = 40; sc.render.resolution_x, sc.render.resolution_y = A.res//2, A.res
for o in zs: 
    if o: o.visible_camera = False
for i in todo: co.location = P(X0+(i+.5)*ZW, 40, (Z0+Z1)/2); sc.render.filepath = TMP+f'ground_{i}.png'; bpy.ops.render.render(write_still=True)
print('ground', int(time.time()-t0), flush=True)
for i in todo:
    o = zs[i]; active(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=.0012, area_weight=.2); bpy.ops.object.mode_set(mode='OBJECT')
    img = bpy.data.images.new('b', A.res, A.res, float_buffer=True); img.colorspace_settings.name = 'Linear Rec.709'
    for m in o.data.materials: n = m.node_tree.nodes.new('ShaderNodeTexImage'); n.image = img; n.name = 'BAKE'; m.node_tree.nodes.active = n
    active(o); bpy.ops.object.bake(type='COMBINED', margin=8, use_clear=True); a = np.empty(A.res**2*4, 'f4'); img.pixels.foreach_get(a); np.save(TMP+f'zone_{i}.npy', a.reshape(A.res, A.res, 4)[::-1, :, :3].astype('f2'))
    for m in o.data.materials: m.node_tree.nodes.remove(m.node_tree.nodes['BAKE'])
    bpy.data.images.remove(img); print('zone', i, int(time.time()-t0), len(o.data.polygons), flush=True)
bpy.data.objects.remove(ground)
for o in zs:
    if o: o.data.materials.clear()
bpy.ops.export_scene.gltf(filepath=OUT+'world.glb', export_format='GLB', export_yup=True, export_apply=True, export_animations=False, export_image_format='NONE', export_attributes=True)
json.dump(dict(path=PATH, bumps=BUMPS, solid=solid, toys=toys), open(OUT+'world.json', 'w')); print('glb', os.path.getsize(OUT+'world.glb')//1024, 'KB')
