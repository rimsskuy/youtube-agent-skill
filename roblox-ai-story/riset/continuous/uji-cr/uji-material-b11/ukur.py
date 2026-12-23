"""Ukur render uji material: hotspot wajah, luminans kulit, rasio R/B kulit, noise sweater. python3 ukur.py"""
import json, os
import numpy as np
from PIL import Image, ImageFilter

D = os.path.dirname(os.path.abspath(__file__))

def load(name):
    return np.asarray(Image.open(os.path.join(D, name)).convert('RGB'), dtype=np.float64) / 255

def erode(m, n=4):  # buang tepi anti-alias / bevel siluet
    for _ in range(n):
        m = m & np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)
    return m

mk = load('mask.png')
head = erode((mk[..., 0] > .5) & (mk[..., 1] < .5) & (mk[..., 2] < .5))
arms = erode((mk[..., 1] > .5) & (mk[..., 0] < .5))
torso = erode((mk[..., 2] > .5) & (mk[..., 0] < .5))
skin = head | arms
assert head.sum() > 1000 and torso.sum() > 1000, 'masker kosong'
wall = np.zeros_like(head); wall[40:300, 60:300] = True  # pojok kiri atas = dinding saja

def lum(im):
    return im @ np.array([.2126, .7152, .0722])

res = {}
for f in ('A_64.png', 'B_64.png', 'B_16.png'):
    im = load(f); L = lum(im)
    hp = L - np.asarray(Image.fromarray((L * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2)), dtype=np.float64) / 255
    res[f] = dict(
        hotspot_wajah_pct=round(100 * (L[head] > .92).mean(), 3),
        lum_wajah_maks=round(L[head].max(), 3),
        lum_kulit_rata=round(L[skin].mean(), 3),
        RB_kulit=round(im[skin][:, 0].mean() / im[skin][:, 2].mean(), 3),
        lum_dinding=round(L[wall].mean(), 3),
        RB_dinding=round(im[wall][:, 0].mean() / im[wall][:, 2].mean(), 3),
        std_highpass_sweater=round(hp[torso].std(), 5),
        std_sweater_mentah=round(L[torso].std(), 4),
    )
json.dump(res, open(os.path.join(D, 'ukur.json'), 'w'), indent=1)
for k, v in res.items():
    print(k, v)

# uji kasus terburuk (hotspot_*.png, RGBA): muka depan kubus kulit = piksel opak dengan R/B > 1.08
for v in ('A', 'B'):
    im = np.asarray(Image.open(os.path.join(D, f'hotspot_{v}.png')).convert('RGBA'), dtype=np.float64) / 255
    rgb = im[..., :3]; L = lum(rgb)
    face = erode((im[..., 3] > .99) & (rgb[..., 0] > 1.08 * rgb[..., 2]), 3)
    assert face.sum() > 1000, 'muka kubus tak terdeteksi'
    p50, p99 = np.percentile(L[face], [50, 99])
    res[f'hotspot_{v}'] = dict(px=int(face.sum()), lum_maks=round(L[face].max(), 3), p50=round(p50, 3), p99=round(p99, 3),
                               kontras_kilap_p99_p50=round(p99 - p50, 3), pct_lum_gt_092=round(100 * (L[face] > .92).mean(), 3),
                               pct_gt_p50_plus_010=round(100 * (L[face] > p50 + .10).mean(), 2))
    print(f'hotspot_{v}', res[f'hotspot_{v}'])
json.dump(res, open(os.path.join(D, 'ukur.json'), 'w'), indent=1)
