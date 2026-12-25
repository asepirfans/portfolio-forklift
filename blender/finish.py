"""Denoises the zone bakes and writes WebP."""
import os, glob, numpy as np, oidn
from oidn import constants as K
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); dev = oidn.NewDevice(); oidn.CommitDevice(dev); O = H+'/../web/assets/'
for f in sorted(glob.glob(H+'/bakes/*.npy')):
    n = os.path.basename(f)[:-4]; a = np.load(f).astype('f4'); s = np.ascontiguousarray(np.clip(np.where(a <= .0031308, a*12.92, 1.055*np.maximum(a, 1e-6)**(1/2.4)-.055), 0, 1).astype('f4')); h, w = s.shape[:2]; o = np.zeros_like(s)
    q = oidn.NewFilter(dev, 'RT'); oidn.SetSharedFilterImage(q, 'color', s, K.FORMAT_FLOAT3, w, h); oidn.SetSharedFilterImage(q, 'output', o, K.FORMAT_FLOAT3, w, h); oidn.CommitFilter(q); oidn.ExecuteFilter(q); oidn.ReleaseFilter(q)
    Image.fromarray((np.clip(o, 0, 1)*255+.5).astype('u1')).save(O+n+'.webp', quality=82, method=5)
for f in glob.glob(H+'/bakes/ground_*.png'): Image.open(f).convert('RGB').save(O+os.path.basename(f)[:-4]+'.webp', quality=84, method=5)
