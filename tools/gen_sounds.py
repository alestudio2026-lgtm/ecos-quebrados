"""Sintetiza los sonidos (.ogg) de Ecos Quebrados y escribe sounds.json."""
import json, os, subprocess, tempfile
import numpy as np
from scipy.io import wavfile
from scipy import signal

MOD = 'ecosquebrados'
A = os.path.join(os.path.dirname(__file__), '..', 'src', 'main', 'resources', 'assets', MOD)
SR = 44100
rng = np.random.default_rng(7)

def t(d): return np.linspace(0, d, int(SR * d), endpoint=False)

def env(n, a=0.01, r=0.2, sustain=1.0):
    e = np.ones(n) * sustain
    na, nr = int(a * SR), int(r * SR)
    na = max(1, min(na, n)); nr = max(1, min(nr, n - na))
    e[:na] = np.linspace(0, sustain, na)
    e[-nr:] = np.linspace(sustain, 0, nr)
    return e

def lp(x, fc, order=4):
    b, a = signal.butter(order, fc / (SR / 2), 'low')
    return signal.lfilter(b, a, x)

def bp(x, lo, hi, order=3):
    b, a = signal.butter(order, [lo / (SR / 2), hi / (SR / 2)], 'band')
    return signal.lfilter(b, a, x)

def saw(phase): return 2 * (phase % 1.0) - 1

def fm_phase(freq_curve):
    return np.cumsum(freq_curve) / SR

def norm(x, peak=0.85):
    m = np.max(np.abs(x)) or 1
    return x / m * peak

def write(rel, x):
    path = f'{A}/sounds/{rel}.ogg'
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tmp:
        wavfile.write(tmp.name, SR, (norm(x) * 32767).astype(np.int16))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp.name, '-ac', '1', '-c:a', 'libvorbis', '-q:a', '4', path], check=True)
        os.unlink(tmp.name)

# ------------------------------------------------------------------ voces de criaturas
def caw(base, dur=0.32, seed=0):
    r = np.random.default_rng(seed)
    tt = t(dur)
    f = base * (1.15 - 0.35 * (tt / dur)) * (1 + 0.03 * np.sin(2 * np.pi * 30 * tt))
    ph = fm_phase(f)
    x = saw(ph) * 0.6 + saw(ph * 2.01) * 0.25 + np.sign(np.sin(2 * np.pi * ph * 3)) * 0.1
    x += r.normal(0, 0.35, len(tt))
    x = bp(x, 500, 3200)
    return x * env(len(tt), 0.015, 0.12)

def bleat(base, dur=0.6, seed=0):
    tt = t(dur)
    vib = 1 + 0.04 * np.sin(2 * np.pi * 7 * tt)
    f = base * vib * (1 + 0.1 * np.sin(np.pi * tt / dur))
    ph = fm_phase(f)
    x = sum(np.sin(2 * np.pi * ph * k) / k ** 1.3 for k in range(1, 8))
    x += np.random.default_rng(seed).normal(0, 0.08, len(tt))
    x = lp(x, 2500)
    return x * env(len(tt), 0.05, 0.25)

def groan(base, dur=1.3, seed=0):
    r = np.random.default_rng(seed)
    tt = t(dur)
    f = base * (1 + 0.12 * np.sin(2 * np.pi * 1.3 * tt + seed)) * (1.1 - 0.25 * tt / dur)
    ph = fm_phase(f)
    x = saw(ph) + 0.5 * saw(ph * 1.5)
    x = lp(x, 700)
    breath = bp(r.normal(0, 1, len(tt)), 300, 1500) * 0.35
    chime = np.sin(2 * np.pi * (2400 + 300 * seed) * tt) * np.exp(-tt * 3) * 0.08
    return (x + breath + chime) * env(len(tt), 0.15, 0.4)

def shatter(dur=0.5, seed=0):
    r = np.random.default_rng(seed)
    tt = t(dur)
    x = r.normal(0, 1, len(tt)) * np.exp(-tt * 14)
    x = bp(x, 2000, 9000)
    for k in range(6):
        fr = r.uniform(2500, 6000)
        st = r.uniform(0, 0.15)
        x += np.sin(2 * np.pi * fr * tt) * np.exp(-np.clip(tt - st, 0, None) * 18) * (tt > st) * 0.25
    return x

def bell(f0=1150, dur=1.0):
    tt = t(dur)
    x = np.zeros_like(tt)
    for ratio, amp, dec in ((1, 1, 3), (2.76, 0.5, 5), (5.4, 0.3, 8), (8.93, 0.15, 12)):
        x += amp * np.sin(2 * np.pi * f0 * ratio * tt) * np.exp(-tt * dec)
    shimmer = bp(rng.normal(0, 1, len(tt)), 5000, 12000) * np.exp(-tt * 10) * 0.2
    return (x + shimmer) * env(len(tt), 0.002, 0.1)

# ------------------------------------------------------------------ ambiente y musica
def drone(dur=7.0):
    tt = t(dur)
    x = np.zeros_like(tt)
    for f, a in ((55, 1.0), (82.4, 0.6), (110.3, 0.35), (164.8, 0.15)):
        x += a * np.sin(2 * np.pi * f * tt + np.sin(2 * np.pi * 0.2 * tt) * 0.8)
    whisper = bp(rng.normal(0, 1, len(tt)), 900, 3000) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.35 * tt)) * 0.25
    return (lp(x, 400) + whisper) * env(len(tt), 1.5, 2.5)

def karplus(freq, dur, decay=0.996):
    n = int(SR * dur)
    p = int(SR / freq)
    buf = rng.uniform(-1, 1, p)
    out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = decay * 0.5 * (buf[i % p] + buf[(i + 1) % p])
    return out

def note(n):  # midi -> hz
    return 440.0 * 2 ** ((n - 69) / 12)

def music():
    bpm = 66
    beat = 60 / bpm
    bars = 24
    total = bars * 4 * beat + 6
    N = int(SR * total)
    mix = np.zeros(N)
    # progresion en Re menor: Dm - Bb - F - A
    chords = [[50, 53, 57, 62], [46, 50, 53, 58], [48, 53, 57, 60], [45, 49, 52, 57]]
    for bar in range(bars):
        ch = chords[bar % 4]
        start = int(bar * 4 * beat * SR)
        d = 4 * beat + 1.5
        tt = t(d)
        pad = np.zeros_like(tt)
        for k, m in enumerate(ch):
            f = note(m)
            pad += np.sin(2 * np.pi * f * tt + 0.3 * np.sin(2 * np.pi * 0.25 * tt + k)) * 0.22
            pad += np.sin(2 * np.pi * f * 2.003 * tt) * 0.05
        pad = lp(pad, 1200) * env(len(tt), 1.2, 1.5)
        end = min(N, start + len(pad))
        mix[start:end] += pad[:end - start]
        # bajo
        bass = np.sin(2 * np.pi * note(ch[0] - 12) * tt) * 0.35 * env(len(tt), 0.3, 1.2)
        mix[start:end] += bass[:end - start]
    # melodia de arpa (escala menor armonica)
    melody = [74, 72, 69, 70, 69, 65, 67, 69, None, 74, 77, 76, 74, 73, 74, None,
              69, 70, 72, 70, 69, 67, 65, 64, None, 62, 65, 69, 70, 69, 67, 69]
    step = beat
    for rep in range(2):
        for i, mn in enumerate(melody):
            if mn is None:
                continue
            pos = int((rep * 16 * 4 * beat / 2 + 8 * beat + i * step) * SR)
            if pos >= N:
                break
            pl = karplus(note(mn), 2.2) * 0.45
            end = min(N, pos + len(pl))
            mix[pos:end] += pl[:end - pos]
    # eco
    delay = int(beat * 0.75 * SR)
    wet = np.zeros_like(mix)
    wet[delay:] = mix[:-delay] * 0.35
    mix = mix + wet
    mix *= env(N, 3.0, 5.0)
    return mix

def main():
    sounds = {}
    def reg(event, files, subtitle=None, stream=False):
        e = {'sounds': [{'name': f'{MOD}:{f}', 'stream': True} if stream else f'{MOD}:{f}' for f in files]}
        if subtitle: e['subtitle'] = subtitle
        sounds[event] = e

    for i, b in enumerate((520, 600, 470)):
        write(f'entity/raven/caw{i + 1}', caw(b, seed=i))
    reg('entity.raven.caw', ['entity/raven/caw1', 'entity/raven/caw2', 'entity/raven/caw3'], 'subtitles.ecosquebrados.raven.caw')
    write('entity/raven/hurt1', caw(800, 0.18, 9))
    reg('entity.raven.hurt', ['entity/raven/hurt1'], 'subtitles.ecosquebrados.raven.hurt')

    write('entity/ashen_deer/ambient1', bleat(330, 0.6, 1))
    write('entity/ashen_deer/ambient2', bleat(290, 0.8, 2))
    reg('entity.ashen_deer.ambient', ['entity/ashen_deer/ambient1', 'entity/ashen_deer/ambient2'], 'subtitles.ecosquebrados.ashen_deer.ambient')
    write('entity/ashen_deer/hurt1', bleat(480, 0.3, 3))
    reg('entity.ashen_deer.hurt', ['entity/ashen_deer/hurt1'], 'subtitles.ecosquebrados.ashen_deer.hurt')

    for i, b in enumerate((95, 110, 82)):
        write(f'entity/withered/ambient{i + 1}', groan(b, 1.2 + 0.2 * i, i))
    reg('entity.withered.ambient', [f'entity/withered/ambient{i}' for i in (1, 2, 3)], 'subtitles.ecosquebrados.withered.ambient')
    write('entity/withered/hurt1', shatter(0.35, 1) + groan(140, 0.35, 5) * 0.6)
    write('entity/withered/hurt2', shatter(0.35, 2) + groan(125, 0.35, 6) * 0.6)
    reg('entity.withered.hurt', ['entity/withered/hurt1', 'entity/withered/hurt2'], 'subtitles.ecosquebrados.withered.hurt')
    d = groan(100, 1.6, 9)
    s = shatter(1.6, 4)
    write('entity/withered/death1', d * np.linspace(1, 0.2, len(d)) + s * 0.8)
    reg('entity.withered.death', ['entity/withered/death1'], 'subtitles.ecosquebrados.withered.death')

    write('item/silver/smite1', bell(1150))
    write('item/silver/smite2', bell(1290))
    reg('item.silver.smite', ['item/silver/smite1', 'item/silver/smite2'], 'subtitles.ecosquebrados.silver.smite')

    write('ambient/withered_forest/mood1', drone())
    reg('ambient.withered_forest.mood', ['ambient/withered_forest/mood1'])
    write('music/withered_forest', music())
    reg('music.withered_forest', ['music/withered_forest'], stream=True)

    with open(f'{A}/sounds.json', 'w') as f:
        json.dump(sounds, f, indent=2)
    print('sounds ok')

if __name__ == '__main__':
    main()
