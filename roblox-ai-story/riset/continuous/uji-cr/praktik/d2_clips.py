# CR5 (lucasmill): rig di headless Blender -> klip Idle / Walk / Attack + putaran 360°, satu lembar QC
import sys, os, math; sys.path.insert(0, os.path.dirname(__file__)); import arkalib as A
import bpy
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
sc = A.reset(300, 420, 16, look='AgX - Base Contrast')
A.world((0.85, 0.88, 0.95), 0.6)
A.box('floor', (10, 10, 0.1), (0, 0, -0.05), A.mat('f', (0.16, 0.2, 0.3), 0.6), bevel=0)
A.light('AREA', (-2, -3, 4), 400, (1, 0.95, 0.9), target=(0, 0, 0.8), size=3)
A.light('AREA', (2.5, 2, 2.5), 150, (0.6, 0.75, 1), target=(0, 0, 1), size=2)
a = A.Arka(1.5)
A.camera((2.2, -3.6, 1.2), (0, 0, 0.78), lens=40)

def idle(t):   # napas 2 dtk: dada naik 2%, kepala menunduk sedikit, tangan berayun kecil
    s = math.sin(2 * math.pi * t / 2.0)
    a.place((0, 0, 0), sq=1 + 0.012 * s); a.rot('headPiv', x=0.04 * s); a.rot('armL', y=-0.04 - 0.02 * s); a.rot('armR', y=0.04 + 0.02 * s)
def walk(t):   # siklus 1 dtk: kaki ±0,55 rad, tangan berlawanan ±0,5, badan naik turun 2x per siklus
    p = 2 * math.pi * t / 1.0; s = math.sin(p)
    a.place((0, 0, 0.04 * abs(math.cos(p)))); a.rot('legL', x=-0.55 * s); a.rot('legR', x=0.55 * s)
    a.rot('armL', x=0.5 * s); a.rot('armR', x=-0.5 * s); a.rot('headPiv', x=0.03 * math.cos(2 * p))
def attack(t): # 0,8 dtk: antisipasi tarik 0,25 dtk -> pukul cepat 0,1 dtk -> tahan -> pulih (ease-out)
    if t < 0.25: u = t / 0.25; armx = -1.0 * math.sin(u * math.pi / 2); tw = 0.25 * u   # +x lengan = ke depan
    elif t < 0.35: u = (t - 0.25) / 0.1; armx = -1.0 + 2.6 * u; tw = 0.25 - 0.55 * u
    elif t < 0.5: armx = 1.6; tw = -0.3
    else: u = min(1, (t - 0.5) / 0.3); e = 1 - (1 - u) ** 3; armx = 1.6 * (1 - e); tw = -0.3 * (1 - e)
    a.place((0, 0, 0), sq=0.96 if 0.25 <= t < 0.5 else 1.0); a.rot('armR', x=armx); a.rot('torso', z=tw); a.rot('legL', x=-0.2); a.rot('legR', x=0.15)

clips = {'idle': (idle, [0, 0.4, 0.8, 1.2, 1.6, 2.0]), 'walk': (walk, [0, 0.167, 0.333, 0.5, 0.667, 0.833]), 'attack': (attack, [0, 0.15, 0.25, 0.3, 0.4, 0.7])}
for name, (fn, ts) in clips.items():
    for i, t in enumerate(ts):
        a.pose_reset(); fn(t); bpy.context.view_layer.update()
        A.render_still(os.path.join(out, f'{name}_{i}.png'))
a.pose_reset(); a.place((0, 0, 0))
for i in range(6):                     # putaran 360° (viewer QC)
    a.root.rotation_euler[2] = i * math.pi / 3; A.render_still(os.path.join(out, f'turn_{i}.png'))
print('done')
