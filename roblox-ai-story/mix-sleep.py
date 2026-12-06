#!/usr/bin/env python3
"""Sound design for the Bimo sleep-monster episode, using Epidemic Sound SFX (via Higgsfield).
usage: python3 mix-sleep.py <sfx_dir> <narration.wav> <tl-sleep.json> <out.wav>
Every cue is placed on a story beat; levels are set relative to the narration's speech RMS."""
import json, subprocess, sys
import numpy as np

SFX, NARR, TLF, OUT = sys.argv[1:5]
SR = 44100
tl = json.load(open(TLF)); TOTAL = tl['total']; N = int(TOTAL * SR)

def load(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
def rms_db(x):
    x = x[np.abs(x).max(1) > 1e-4] if len(x) else x
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
def fade(x, fi=0.03, fo=0.3):
    n = len(x); a = min(int(fi * SR), n); b = min(int(fo * SR), n)
    if a: x[:a] *= np.linspace(0, 1, a)[:, None]
    if b: x[-b:] *= np.linspace(1, 0, b)[:, None]
    return x
def lowpass(x, fc):  # one-pole, for "heard through walls" / distance
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(2, fc, fs=SR, output='sos'), x, axis=0).astype(np.float32)

narr = load(NARR)[:N]; narr = np.pad(narr, ((0, N - len(narr)), (0, 0)))
VOICE = rms_db(narr)                       # speech RMS reference
F = {k: load(f'{SFX}/bimo_sfx_{k}.mp3') for k in ['bell', 'boom', 'poweroff', 'pulse', 'siren', 'snow', 'stairs', 'sting', 'wind', 'wood']}
mix = np.zeros((N, 2), np.float32)

def cue(name, at, src_from=0.0, dur=None, rel_db=-12.0, fi=0.03, fo=0.3, lp=None, ref=None):
    """place F[name][src_from:src_from+dur] at time `at`, loudness = VOICE + rel_db (measured on ref span or the clip)."""
    x = F[name][int(src_from * SR): int((src_from + dur) * SR) if dur else None].copy()
    if lp: x = lowpass(x, lp)
    x *= 10 ** ((VOICE + rel_db - rms_db(x if ref is None else F[name][int(ref[0] * SR):int(ref[1] * SR)])) / 20)
    x = fade(x, fi, fo); s = int(at * SR); e = min(N, s + len(x)); mix[s:e] += x[:e - s]

# --- ambience: cold night wind under the whole town section, muffled once we are inside the tower
wind = np.concatenate([F['wind'][int(1.0 * SR):int(59 * SR)]] * 3)[:N].copy()
wind *= 10 ** ((VOICE - 27 - rms_db(wind)) / 20)
t = np.arange(N) / SR
inside = np.clip((t - tl['b20']) / 0.4, 0, 1)
wind_in = lowpass(wind, 500) * 0.55
mix += (wind * (1 - inside)[:, None] + wind_in * inside[:, None]) * fade(np.ones((N, 1), np.float32), 1.5, 2.0)

# --- story cues
cue('bell', tl['b7'] + 3.0, 0, 5.4, -11, fo=1.5)                                   # first look at the clock tower
for at, d in [(tl['b8b'], 3.4), (tl['b15c'], 2.6), (tl['b23'], 1.6)]:              # every "weeoo": distant wail
    cue('siren', at, 1.0, d, -9, fi=0.25, fo=0.6, lp=2600)
cue('boom', tl['b13'] + 0.85, 0, 5.0, -3, fi=0.005, fo=1.2)                       # power plant explodes
cue('poweroff', tl['b14'] + 0.25, 0.0, 4.5, -13, fo=0.8)                           # town lights die
cue('snow', tl['b16'] + 0.1, 2.0, tl['b17'] - tl['b16'], -15, fo=0.4)              # footprints coming closer
cue('snow', tl['b19'] + 3.5, 4.0, tl['b20'] - tl['b19'] - 3.5, -12, fo=0.2)        # Bimo runs to the tower
cue('stairs', tl['b20'] + 0.05, 1.0, tl['b21'] - tl['b20'] - 0.6, -12, fo=0.3)     # 144 steps, stops at the top
cue('bell', tl['b22'] + 0.3, 0, 5.4, -16, fo=1.5, lp=1800)                          # the clock still says 2:17
cue('wood', tl['b24'] + 0.4, 0, tl['b25'] - tl['b24'] - 0.4, -11, fo=0.2)         # footsteps behind me
cue('sting', tl['b25'] + 0.55, 0, 5.0, -3, fi=0.005, fo=1.5)                       # he turns around: monster
cue('wood', tl['b26'] + 0.2, 5.0, tl['b27'] - tl['b26'] - 0.2, -13, fo=0.4)        # it steps closer, slowly
cue('sting', tl['end'] + 0.25, 5.5, 4.0, -8, fi=0.005, fo=1.2)                     # PART 2?

# --- music bed: dark pulse loop, ducked under the voice, silent on the key beats
p = F['pulse'][int(0.3 * SR):int(10.8 * SR)]
bed = np.zeros((N + len(p), 2), np.float32); step = int(10.0 * SR); i = 0
while i < N:
    seg = fade(p.copy(), 0.25, 0.5); bed[i:i + len(seg)] += seg; i += step
bed = bed[:N]; bed *= 10 ** ((VOICE - 17 - rms_db(bed)) / 20)
env = np.convolve(np.abs(narr).mean(1), np.ones(int(0.05 * SR)) / int(0.05 * SR), 'same')
duck = np.where(env > 10 ** ((VOICE - 18) / 20), 0.55, 1.0)
duck = np.convolve(duck, np.ones(int(0.25 * SR)) / int(0.25 * SR), 'same')
gate = np.ones(N)
for a, b in [(tl['b13'] + 0.8, tl['b14'] + 1.5), (tl['b21'] - 0.4, tl['b21'] + 1.6), (tl['b25'] + 0.4, tl['b25'] + 2.0), (tl['b27'], TOTAL)]:
    gate[int(a * SR):int(b * SR)] = 0
gate = np.convolve(gate, np.ones(int(0.3 * SR)) / int(0.3 * SR), 'same')
mix += bed * (duck * gate)[:, None] * fade(np.ones((N, 1), np.float32), 1.0, 0.1)

out = narr + mix
out /= max(1.0, np.abs(out).max() / 0.95)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', OUT], input=out.astype(np.float32).tobytes(), check=True)
print('mix ok', OUT, 'voice rms', round(VOICE, 1))
