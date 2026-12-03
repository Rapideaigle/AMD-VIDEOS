import numpy as np, wave, sys
SR = 44100
rng = np.random.default_rng(3)
def env(n, a=0.005, r=0.2):
    t = np.arange(n) / SR; e = np.minimum(1, t / a) * np.exp(-t / r); return e
def whoosh(d=0.35):
    n = int(d * SR); x = rng.standard_normal(n)
    f = np.linspace(0.02, 0.35, n); y = np.zeros(n); s = 0
    for i in range(n): s += f[i] * (x[i] - s); y[i] = s
    w = np.sin(np.linspace(0, np.pi, n)) ** 2
    return y * w * 0.9
def pop(f0=900, d=0.09):
    n = int(d * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (f0 * t + 600 * t * t * -1)) * env(n, 0.002, 0.03) * 0.6
def boing(d=0.5):
    n = int(d * SR); t = np.arange(n) / SR
    f = 220 + 120 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 4)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.003, 0.25) * 0.5
def spray(d=0.45):
    n = int(d * SR); x = rng.standard_normal(n); y = np.diff(x, prepend=0)
    return y * env(n, 0.01, 0.2) * 0.35
def ding(f0=1318, d=0.9):
    n = int(d * SR); t = np.arange(n) / SR
    return (np.sin(2*np.pi*f0*t) + 0.5*np.sin(2*np.pi*f0*2.01*t)) * env(n, 0.002, 0.3) * 0.3
def scratch(d=0.35):
    n = int(d * SR); t = np.arange(n) / SR
    f = 400 * (1 + 1.5 * np.sin(2 * np.pi * 6 * t)); x = rng.standard_normal(n) * 0.3
    return (np.sin(2*np.pi*np.cumsum(f)/SR) * 0.5 + x) * env(n, 0.003, 0.12) * 0.5
def hit(d=0.7):
    n = int(d * SR); t = np.arange(n) / SR
    f = 120 * np.exp(-t * 6) + 45
    return (np.sin(2*np.pi*np.cumsum(f)/SR) + rng.standard_normal(n) * np.exp(-t * 30) * 0.5) * env(n, 0.002, 0.25) * 0.9
def rain(d):
    n = int(d * SR); x = rng.standard_normal(n); y = np.zeros(n); s = 0
    for i in range(n): s += 0.25 * (x[i] - s); y[i] = s
    return y * 0.12 * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / (0.2 * SR))
def beat(total, bpm=104):
    n = int(total * SR); y = np.zeros(n); spb = 60 / bpm
    k = int(0.25 * SR); tk = np.arange(k) / SR
    kick = np.sin(2*np.pi*np.cumsum(60 + 90*np.exp(-tk*30))/SR) * np.exp(-tk * 12)
    h = int(0.05 * SR); hat = rng.standard_normal(h) * np.exp(-np.arange(h) / SR * 80) * 0.25
    t = 0.0; i = 0
    while t < total:
        p = int(t * SR)
        if i % 2 == 0: y[p:p + k] += kick[:max(0, min(k, n - p))]
        q = int((t + spb / 2) * SR); y[q:q + h] += hat[:max(0, min(h, n - q))]
        t += spb; i += 1
    return y * 0.22
def place(buf, snd, t):
    p = int(t * SR); m = min(len(snd), len(buf) - p)
    if m > 0: buf[p:p + m] += snd[:m]
if __name__ == '__main__':
    import json
    cfg = json.load(open(sys.argv[1])); total = cfg['total']
    buf = np.zeros(int(total * SR))
    if cfg.get('beat'): place(buf, beat(cfg['beat'][1] - cfg['beat'][0]), cfg['beat'][0])
    for kind, t, *a in cfg['events']:
        s = {'whoosh': whoosh, 'pop': pop, 'boing': boing, 'spray': spray, 'ding': ding, 'scratch': scratch, 'hit': hit}[kind]() if kind != 'rain' else rain(a[0])
        place(buf, s, t)
    buf = np.clip(buf, -1, 1)
    w = wave.open(sys.argv[2], 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((buf * 32767 * 0.8).astype(np.int16).tobytes()); w.close()
