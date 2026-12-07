# Musique de fond générée maison (aucun droit d'auteur) pour les vidéos AMD Parfum.
# Usage : import music as MU ; y = MU.track(total, style='afro', seed=3) ; MU.duck(y, voix)
# Styles : 'afro' (afrobeat / amapiano chill), 'trap' (trap drôle), 'pop' (pop joyeuse),
#          'lofi' (lo-fi doux), 'funk' (funk / disco), 'suspense' (tension comique)
import numpy as np
SR = 44100

STYLES = {
 #            bpm  mode     swing  kick pattern (16 pas)      snare/clap                hats
 'afro':     (108, 'minor', 0.10, '1000001000100000', '0000100000001000', '1011101110111011'),
 'trap':     (140, 'minor', 0.00, '1000000010100000', '0000000010000000', '1111111111111111'),
 'pop':      (118, 'major', 0.00, '1000100010001000', '0000100000001000', '1010101010101010'),
 'lofi':     (84,  'major', 0.18, '1000000100100000', '0000100000001000', '1010101010101010'),
 'funk':     (112, 'major', 0.06, '1000001010000010', '0000100000001000', '1111111111111111'),
 'suspense': (96,  'minor', 0.00, '1000000010000000', '0000000000001000', '0010001000100010'),
}
PROG = {'major': [[0, 4, 7], [-3, 0, 4], [5, 9, 12], [7, 11, 14]],      # I vi IV V
        'minor': [[0, 3, 7], [-4, 0, 3], [-7, -3, 0], [-2, 2, 5]]}     # i VI iv VII
SCALE = {'major': [0, 2, 4, 7, 9, 12, 14, 16], 'minor': [0, 3, 5, 7, 10, 12, 15, 17]}

def _f(semi, root): return root * 2 ** (semi / 12)
def _env(n, a=0.005, r=0.2):
    t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / r)

def _kick(rng):
    n = int(0.3 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(50 + 110 * np.exp(-t * 35)) / SR) * np.exp(-t * 9)
def _snare(rng, clap=False):
    n = int(0.22 * SR); t = np.arange(n) / SR
    noise = rng.standard_normal(n) * np.exp(-t * (28 if clap else 22))
    tone = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * (0 if clap else 0.6)
    return (noise * 0.55 + tone) * 0.8
def _hat(rng, open_=False):
    n = int((0.12 if open_ else 0.04) * SR); x = np.diff(rng.standard_normal(n + 1))
    return x * np.exp(-np.arange(n) / SR * (25 if open_ else 90)) * 0.18
def _bass(freq, d, style):
    n = int(d * SR); t = np.arange(n) / SR
    if style in ('trap',):   # 808 qui glisse
        f = freq * (1 + 0.15 * np.exp(-t * 20))
        y = np.tanh(2.2 * np.sin(2 * np.pi * np.cumsum(f) / SR))
        return y * np.minimum(1, t / 0.005) * np.exp(-t * 2.2) * 0.55
    y = np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(4 * np.pi * freq * t)
    return y * _env(n, 0.006, d * 0.6) * 0.5
def _pad(freqs, d, style):
    n = int(d * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for f in freqs:
        for det in (-0.004, 0.004):
            ph = 2 * np.pi * f * (1 + det) * t
            y += (np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.1 * np.sin(3 * ph))
    a = np.minimum(1, t / 0.08) * np.minimum(1, (d - t) / 0.12)
    if style == 'lofi': y *= 1 + 0.15 * np.sin(2 * np.pi * 5 * t)
    return y * np.clip(a, 0, 1) * 0.045
def _pluck(freq, d, style):
    n = int(d * SR); t = np.arange(n) / SR
    if style in ('afro', 'lofi'):      # marimba / log drum doux
        y = np.sin(2 * np.pi * freq * t) + 0.3 * np.sin(2 * np.pi * freq * 4.0 * t) * np.exp(-t * 30)
        return y * _env(n, 0.002, 0.18) * 0.32
    if style == 'funk':                # synthé carré
        y = np.sign(np.sin(2 * np.pi * freq * t)) * 0.5 + np.sin(2 * np.pi * freq * t) * 0.5
        return y * _env(n, 0.004, 0.12) * 0.18
    if style == 'suspense':            # pizzicato
        return np.sin(2 * np.pi * freq * t) * _env(n, 0.002, 0.09) * 0.35
    y = np.sin(2 * np.pi * freq * t) + 0.5 * np.sin(4 * np.pi * freq * t) * np.exp(-t * 8)   # cloche pop / trap
    return y * _env(n, 0.003, 0.25) * 0.26

def _put(buf, snd, t):
    p = int(t * SR); m = min(len(snd), len(buf) - p)
    if m > 0 and p >= 0: buf[p:p + m] += snd[:m]

def track(total, style='afro', seed=0, root=None):
    """Morceau complet (batterie, basse, accords, mélodie) de durée total secondes."""
    bpm, mode, swing, kp, sp, hp = STYLES[style]
    rng = np.random.default_rng(seed)
    root = root or 110 * 2 ** (rng.integers(0, 7) / 12)       # tonalité entre La et Mi
    step = 60 / bpm / 4; bar = step * 16
    prog = PROG[mode][:]
    if rng.random() < 0.5: prog = prog[1:] + prog[:1]
    sc = SCALE[mode]
    motif = [int(rng.integers(0, len(sc))) if rng.random() < 0.6 else -1 for _ in range(16)]
    motif[0] = 0 if motif[0] < 0 else motif[0]
    n = int((total + 1) * SR); drums = np.zeros(n); bass = np.zeros(n); harm = np.zeros(n); mel = np.zeros(n)
    K, S, H, HO = _kick(rng), _snare(rng, style in ('afro', 'trap', 'pop')), _hat(rng), _hat(rng, True)
    nb = int(np.ceil(total / bar)) + 1
    for b in range(nb):
        t0 = b * bar; ch = prog[b % len(prog)]
        _put(harm, _pad([_f(s + 12, root) for s in ch], bar, style), t0)
        intro = b == 0
        for i in range(16):
            t = t0 + i * step + (swing * step if i % 2 else 0)
            if kp[i] == '1': _put(drums, K, t)
            if sp[i] == '1' and not intro: _put(drums, S, t)
            if hp[i] == '1': _put(drums, HO if (style == 'funk' and i % 4 == 2) else H, t)
            if style == 'trap' and b % 2 == 1 and i >= 12: _put(drums, H * 0.8, t + step / 2)   # roulement de charley
            if kp[i] == '1' or (style in ('funk', 'pop') and i % 4 == 2):
                _put(bass, _bass(_f(ch[0] - 12, root), step * (2 if style != 'trap' else 4), style), t)
            m = motif[i] if (b % 4 != 3) else motif[(i + 4) % 16]   # variation toutes les 4 mesures
            if m >= 0 and not intro:
                semi = sc[m] + (12 if style != 'trap' else 12) + (ch[0] if rng.random() < 0.3 else 0)
                _put(mel, _pluck(_f(semi, root), step * 2, style), t)
    y = drums * 0.9 + bass * 0.9 + harm + mel * 0.8
    y = y[:int(total * SR)]
    fade = np.minimum(1, np.minimum(np.arange(len(y)) / (0.05 * SR), (len(y) - np.arange(len(y))) / (0.4 * SR)))
    y = np.tanh(y * 1.4) * fade
    return y / max(1e-6, np.abs(y).max()) * 0.9

def duck(music, voice, depth=0.35, att=0.03, rel=0.25):
    """Baisse la musique (à depth) quand la voix est présente."""
    m = min(len(music), len(voice)); v = np.abs(voice[:m])
    win = int(0.02 * SR); lvl = np.convolve(v, np.ones(win) / win, 'same')
    target = np.where(lvl > 0.02, depth, 1.0)
    g = np.empty(m); s = 1.0; ka = 1 / (att * SR); kr = 1 / (rel * SR)
    for i in range(0, m, 64):
        tg = target[i]; s += (tg - s) * min(1, (ka if tg < s else kr) * 64); g[i:i + 64] = s
    out = music.copy(); out[:m] *= g
    return out

if __name__ == '__main__':
    import sys, wave
    st = sys.argv[1] if len(sys.argv) > 1 else 'afro'
    y = track(12, st, int(sys.argv[2]) if len(sys.argv) > 2 else 0)
    w = wave.open(f'music_{st}.wav', 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((y * 32767).astype(np.int16).tobytes()); w.close(); print('ok', st)
