# Musique d'ambiance maison (aucun droit d'auteur) pour les vidéos « explication » AMD Parfum :
# nappes douces + arpège type piano + basse ronde + pulsation légère. Pas de batterie agressive.
# Usage : import ambient as AM ; y = AM.track(total, seed=1)
import numpy as np
SR = 44100

def _lp(x, k=0.08):
    # passe-bas simple (moyenne exponentielle), vectorisé par blocs via lfilter maison
    y = np.empty_like(x); acc = 0.0
    a = k
    for i in range(0, len(x), 4096):
        seg = x[i:i + 4096]
        # filtre récursif sur un bloc
        out = np.empty_like(seg)
        for j, v in enumerate(seg):
            acc += a * (v - acc); out[j] = acc
        y[i:i + 4096] = out
    return y

def _pad(freqs, d):
    n = int(d * SR); t = np.arange(n) / SR
    y = np.zeros(n)
    for f in freqs:
        for det in (-0.6, 0.0, 0.7):
            ff = f * 2 ** (det / 1200 * 8)
            y += np.sin(2 * np.pi * ff * t) + 0.25 * np.sin(4 * np.pi * ff * t) + 0.08 * np.sin(6 * np.pi * ff * t)
    env = np.minimum(1, t / 1.2) * np.minimum(1, (d - t) / 1.0).clip(0, 1)
    return y * env / (len(freqs) * 3)

def _pluck(f, d=1.6):
    n = int(d * SR); t = np.arange(n) / SR
    y = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) * np.exp(-t * 4) + 0.12 * np.sin(6 * np.pi * f * t) * np.exp(-t * 7))
    return y * np.exp(-t * 2.6) * np.minimum(1, t / 0.004)

def _sub(f, d):
    n = int(d * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 1.2) * np.minimum(1, t / 0.02)

def _pulse():
    n = int(0.35 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(45 + 60 * np.exp(-t * 30)) / SR) * np.exp(-t * 10)

def _put(buf, snd, t):
    p = int(t * SR)
    if p >= len(buf): return
    m = min(len(snd), len(buf) - p); buf[p:p + m] += snd[:m]

def track(total, seed=1, bpm=76):
    rng = np.random.default_rng(seed)
    root = 220 * 2 ** (rng.integers(-5, 3) / 12)
    prog = [[0, 4, 7, 11], [-3, 0, 4, 7], [5, 9, 12, 16], [2, 5, 9, 12]]   # Imaj7 vi7 IVmaj7 ii7
    if seed % 2: prog = [prog[0], prog[2], prog[1], prog[3]]
    beat = 60 / bpm; bar = beat * 4
    y = np.zeros(int((total + 3) * SR))
    f = lambda s: root * 2 ** (s / 12)
    nb = int(total / bar) + 2
    arp_pat = [0, 2, 1, 3, 2, 1, 3, 2] if seed % 3 else [0, 1, 2, 3, 2, 1, 2, 3]
    for b in range(nb):
        ch = prog[b % 4]; t0 = b * bar
        _put(y, _pad([f(s - 12) for s in ch], bar + 1.2) * 0.30, t0)
        _put(y, _sub(f(ch[0] - 24), bar) * 0.35, t0)
        if b >= 1:
            for k in range(8):
                note = ch[arp_pat[k]] + (12 if (k == 7 and b % 2) else 0)
                _put(y, _pluck(f(note)) * (0.16 if k % 2 == 0 else 0.11), t0 + k * beat / 2 + rng.random() * 0.01)
        if b >= 2:
            for k in (0, 2):
                _put(y, _pulse() * 0.22, t0 + k * beat)
        # petite mélodie aérienne toutes les 2 mesures
        if b >= 3 and b % 2 == 1:
            for k, s in enumerate(rng.choice([12, 14, 16, 19, 21], 3)):
                _put(y, _pluck(f(s + 12), 2.2) * 0.07, t0 + (1 + k) * beat)
    y = y[:int(total * SR)]
    fade = int(1.5 * SR); y[-fade:] *= np.linspace(1, 0, fade)
    y[:int(0.4 * SR)] *= np.linspace(0, 1, int(0.4 * SR))
    return y / (np.abs(y).max() + 1e-9) * 0.9

def duck(music, voice, depth=0.45, win=0.08):
    n = int(win * SR)
    env = np.sqrt(np.convolve(voice ** 2, np.ones(n) / n, 'same'))
    on = (env > 0.02).astype(float)
    sm = np.convolve(on, np.ones(int(0.25 * SR)) / int(0.25 * SR), 'same')
    return music * (1 - depth * np.clip(sm, 0, 1))
