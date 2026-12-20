# CR2 (timing · light · sound) + CR3 (angka): Arka melompat ke peti. mode robot|directed
import sys, os, math; sys.path.insert(0, os.path.dirname(__file__)); import arkalib as A
import bpy
mode, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
sc = A.reset(360, 640, 12)
A.world((0.12, 0.16, 0.3), 0.12)                                     # malam biru, isi redup
grass = A.mat('g', (0.2, 0.32, 0.18), 0.85, noise=0.3, bump=0.2)
A.box('ground', (14, 14, 0.2), (0, 0, -0.1), grass, bevel=0)
A.box('crate', (0.9, 0.9, 0.7), (0, 2.2, 0.35), A.mat('c', (0.55, 0.38, 0.22), 0.7, noise=0.3, bump=0.1))
for x, y in [(-2.5, 4), (2.8, 5), (-4, 1)]:
    A.box('rock', (0.8, 0.7, 0.5), (x, y, 0.25), A.mat('r', (0.4, 0.4, 0.42), 0.8, noise=0.3, bump=0.3), bevel=0.15)
# SATU cahaya hangat (bulan rendah di belakang = rim), sisanya bayangan; isi wajah dari lentera hangat kecil
A.light('SUN', (0, 10, 5), 2.2, (1.0, 0.78, 0.5), target=(0, 0, 0))
A.light('POINT', (1.6, -0.6, 1.6), 45, (1.0, 0.7, 0.4), size=0.1)
a = A.Arka(1.5, (0, 0, 0), yaw=math.pi)                                # menghadap peti (+Y)
cam = A.camera((3.0, -1.6, 1.1), (0, 1.1, 1.0), lens=30)
FPS, N = 24, 84
T_CROUCH, T_TAKE, T_LAND = 14, 26, 44
crate_top = 0.7

def spring():
    st = {'x': 0.0, 'v': 0.0, 'p': None}
    def step(target, dt=1 / FPS, k=160, d=7):
        vel = 0 if st['p'] is None else (target - st['p']) / dt; st['p'] = target
        a_ = -k * st['x'] - d * st['v'] - vel * 3; st['v'] += a_ * dt; st['x'] += st['v'] * dt; return st['x']
    return step
sp_str, sp_pin = spring(), spring()
events = []   # (frame, sound) untuk bunyi
for f in range(N):
    sc.frame_set(f); a.pose_reset()
    y = 0.0; z = 0.0; sq = 1.0; armx = 0.0
    if mode == 'robot':
        if f >= T_TAKE:
            u = min(1, (f - T_TAKE) / (T_LAND - T_TAKE)); y = 2.2 * u; z = crate_top * u + 1.2 * math.sin(math.pi * u)
    else:
        if T_CROUCH <= f < T_TAKE:                                      # ANTISIPASI: jongkok 12 frame, tangan ke belakang
            u = (f - T_CROUCH) / (T_TAKE - T_CROUCH); e = math.sin(u * math.pi / 2); sq = 1 - 0.18 * e; armx = -0.9 * e   # tangan ke belakang (sumbu +x lengan = ke depan)
        elif T_TAKE <= f < T_LAND:                                      # satu gravitasi (parabola), tangan ke atas
            u = (f - T_TAKE) / (T_LAND - T_TAKE); y = 2.2 * u; z = crate_top * u + 1.3 * 4 * u * (1 - u)
            sq = 1.08 if u < 0.25 else 1.0; armx = 2.4 * min(1, u * 3)
        elif f >= T_LAND:
            fl = f - T_LAND; y = 2.2; z = crate_top
            if fl < 7: sq = 0.85; armx = 0.6                           # squash 15% tahan 7 frame
            elif fl < 7 + 18: sq = 0.92; armx = 0.3                     # tahan jongkok
            else: u = min(1, (fl - 25) / 12); sq = 0.92 + 0.08 * (1 - (1 - u) ** 3)
    a.place((0, y, z), sq=sq)
    a.rot('armL', x=armx); a.rot('armR', x=armx)
    if mode == 'directed':                                               # FOLLOW-THROUGH tali hoodie & jepit rambut
        s = sp_str(z * 3 + y * 0.5); p = sp_pin(z * 3)
        a.rot('string-1', x=0.6 * s); a.rot('string1', x=0.6 * s); a.rot('pin0', y=0.4 * p); a.rot('pin1', y=0.4 * p)
        # guncang kamera 20 px di frame benturan
        cam.location = (3.0 + (0.05 if f == T_LAND else 0), -1.6, 1.1 + (0.04 if f == T_LAND else (-0.02 if f == T_LAND + 1 else 0)))
    A.render_still(os.path.join(out, f'f{f:03d}.png'))
print('done', mode, 'T_CROUCH', T_CROUCH, 'T_TAKE', T_TAKE, 'T_LAND', T_LAND)
