"""Trilha original + efeitos sonoros, gerados em código (sem direitos autorais de terceiros).

Lê TIMELINE.json e grava:
  assets/sfx/*.wav                  amostras de efeito (whoosh, pop, brilho, tick, confete, destaque)
  assets/audio/sfx-mix.wav          efeitos já posicionados na timeline
  assets/audio/trilha-kidmais.wav   trilha com evolução por seção e ducking sob a narração

Rode: python3 tools/build_audio.py   (requer numpy e ffmpeg)
"""
import json, os, subprocess, wave
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 44100
TL = json.load(open(os.path.join(ROOT, "TIMELINE.json")))
DUR = TL["duracao"]
N = int(SR * DUR)
rng = np.random.default_rng(7)  # semente fixa: mesmo resultado sempre


def write_wav(path, x, stereo=True):
    x = np.clip(x, -1, 1)
    if x.ndim == 1 and stereo:
        x = np.stack([x, x], 1)
    data = (x * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2 if data.ndim == 2 else 1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())


def env_adsr(n, a, d, s, r):
    a, d, r = int(a * SR), int(d * SR), int(r * SR)
    e = np.full(n, s, dtype=float)
    e[:a] = np.linspace(0, 1, a) if a else 1
    if d:
        e[a:a + d] = np.linspace(1, s, len(e[a:a + d]))
    if r:
        e[-r:] *= np.linspace(1, 0, len(e[-r:]))
    return e


def lowpass(x, cutoff):
    # filtro de um polo simples, aplicado duas vezes
    a = np.exp(-2 * np.pi * cutoff / SR)
    for _ in range(2):
        y = np.empty_like(x)
        acc = 0.0
        for i in range(len(x)):
            acc = (1 - a) * x[i] + a * acc
            y[i] = acc
        x = y
    return x


def lp_fast(x, cutoff):
    # versão vetorizada (FFT) para sinais longos
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / np.sqrt(1 + (f / cutoff) ** 4)
    return np.fft.irfft(X, len(x))


def hp_fast(x, cutoff):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= (f / cutoff) ** 2 / np.sqrt(1 + (f / cutoff) ** 4)
    return np.fft.irfft(X, len(x))


def midi(m):
    return 440.0 * 2 ** ((m - 69) / 12)


# ---------------- efeitos ----------------
def sfx_whoosh(d=0.55):
    n = int(SR * d)
    t = np.arange(n) / SR
    noise = rng.standard_normal(n)
    # varredura de filtro: sobe e desce
    out = np.zeros(n)
    seg = 8
    for k in range(seg):
        i0, i1 = k * n // seg, (k + 1) * n // seg
        c = 300 + 3200 * np.sin(np.pi * (k + 0.5) / seg)
        out[i0:i1] = lp_fast(noise, c)[i0:i1]
    out = hp_fast(out, 180)
    e = np.sin(np.pi * t / d) ** 2
    return out * e / (np.abs(out).max() + 1e-9) * 0.8


def sfx_pop(d=0.14):
    n = int(SR * d)
    t = np.arange(n) / SR
    f = 900 * np.exp(-t * 18) + 380
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * np.exp(-t * 32)
    return x * 0.9


def sfx_tick(d=0.12):
    n = int(SR * d)
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * 2400 * t) + 0.5 * np.sin(2 * np.pi * 3700 * t)) * np.exp(-t * 60)
    return x * 0.6


def bell(freq, d, decay=4.0):
    n = int(SR * d)
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(2 * np.pi * freq * 2.76 * t) * np.exp(-t * 6)
         + 0.2 * np.sin(2 * np.pi * freq * 5.4 * t) * np.exp(-t * 10))
    return x * np.exp(-t * decay) * np.minimum(1, t / 0.004)


def sfx_brilho(d=0.9):
    n = int(SR * d)
    out = np.zeros(n)
    for k, m in enumerate([88, 91, 95, 100]):
        s = int(k * 0.06 * SR)
        b = bell(midi(m), d - k * 0.06, 6) * (0.7 - 0.1 * k)
        out[s:s + len(b)] += b[: n - s]
    return out * 0.45


def sfx_confete(d=0.8):
    n = int(SR * d)
    out = np.zeros(n)
    for k in range(9):
        s = int(rng.uniform(0, 0.45) * SR)
        p = sfx_pop(0.1) * rng.uniform(0.3, 0.7)
        out[s:s + len(p)] += p[: n - s]
    out += sfx_brilho(d)[:n] * 0.6
    return out * 0.7


def sfx_destaque(d=0.7):
    n = int(SR * d)
    out = np.zeros(n)
    for k, m in enumerate([76, 79, 84]):
        s = int(k * 0.07 * SR)
        b = bell(midi(m), d - k * 0.07, 5)
        out[s:s + len(b)] += b[: n - s] * 0.5
    return out * 0.6


SFX = {"whoosh": sfx_whoosh(), "pop": sfx_pop(), "tick": sfx_tick(), "brilho": sfx_brilho(),
       "confete": sfx_confete(), "destaque": sfx_destaque()}

# ---------------- trilha ----------------
BPM = TL["trilha"]["bpm"]
BEAT = 60 / BPM
BAR = BEAT * 4
# progressão I–V–vi–IV em Dó (C G Am F); notas como MIDI
CHORDS = [[60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]]
BASS = [36, 43, 45, 41]
SECTIONS = TL["trilha"]["secoes"]

LEVELS = {  # pluck, pad, bass, kick, clap, shaker, glock, piano
    "dinamico":     dict(pluck=0.9, pad=0.35, bass=0.8, kick=0.8, clap=0.5, shaker=0.5, glock=0.5, piano=0.0),
    "leve":         dict(pluck=0.6, pad=0.55, bass=0.45, kick=0.0, clap=0.0, shaker=0.3, glock=0.0, piano=0.45),
    "alegre":       dict(pluck=0.85, pad=0.4, bass=0.75, kick=0.65, clap=0.45, shaker=0.45, glock=0.55, piano=0.0),
    "alegre_cheio": dict(pluck=0.95, pad=0.45, bass=0.85, kick=0.8, clap=0.55, shaker=0.55, glock=0.7, piano=0.0),
    "delicado":     dict(pluck=0.0, pad=0.7, bass=0.3, kick=0.0, clap=0.0, shaker=0.0, glock=0.0, piano=0.75),
    "acolhedor":    dict(pluck=0.55, pad=0.6, bass=0.55, kick=0.35, clap=0.0, shaker=0.35, glock=0.3, piano=0.4),
    "comercial":    dict(pluck=0.95, pad=0.45, bass=0.85, kick=0.85, clap=0.6, shaker=0.55, glock=0.65, piano=0.0),
}


def level_curve(name):
    """Curva de volume de um instrumento ao longo do tempo, com rampas de 0.6s entre seções."""
    c = np.zeros(N)
    for s in SECTIONS:
        i0, i1 = int(s["inicio"] * SR), min(N, int(s["fim"] * SR))
        c[i0:i1] = LEVELS[s["clima"]][name]
    k = int(0.6 * SR)
    ker = np.ones(k) / k
    return np.convolve(c, ker, mode="same")


def add(buf, start_s, x, gain=1.0):
    i = int(start_s * SR)
    if i >= len(buf) or i + len(x) <= 0:
        return
    j = min(len(buf), i + len(x))
    buf[i:j] += x[: j - i] * gain


def pluck(freq, d=0.45):
    n = int(SR * d)
    t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * freq * h * t) / h ** 1.6 for h in range(1, 6))
    return x * np.exp(-t * 7) * np.minimum(1, t / 0.003)


def piano(freq, d=1.8):
    n = int(SR * d)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * freq * t) + 0.4 * np.sin(4 * np.pi * freq * t) * np.exp(-t * 3) + 0.15 * np.sin(6 * np.pi * freq * t) * np.exp(-t * 5)
    return x * np.exp(-t * 1.6) * np.minimum(1, t / 0.005)


def pad(chord, d):
    n = int(SR * d)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for m in chord:
        for det in (-0.08, 0.0, 0.08):
            f = midi(m + 12) * 2 ** (det / 12)
            x += np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)
    return x / (len(chord) * 3) * env_adsr(n, 0.35, 0.2, 0.85, 0.45)


def kick():
    n = int(SR * 0.35)
    t = np.arange(n) / SR
    f = 50 + 90 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)


def clap():
    n = int(SR * 0.22)
    t = np.arange(n) / SR
    x = hp_fast(rng.standard_normal(n), 900) * np.exp(-t * 22)
    return x / np.abs(x).max()


def shaker():
    n = int(SR * 0.08)
    t = np.arange(n) / SR
    x = hp_fast(rng.standard_normal(n), 5000) * np.exp(-t * 55)
    return x / np.abs(x).max()


tracks = {k: np.zeros(N) for k in LEVELS["dinamico"]}
nbars = int(np.ceil(DUR / BAR)) + 1
MELODY = [[72, 76, 79, 76], [74, 79, 83, 79], [76, 72, 76, 81], [77, 81, 77, 72]]
K, C, S = kick(), clap(), shaker()
for b in range(nbars):
    t0 = b * BAR
    ci = b % 4
    ch = CHORDS[ci]
    tracks["pad"][int(t0 * SR):] += 0  # placeholder p/ legibilidade
    add(tracks["pad"], t0, pad(ch, BAR + 0.3))
    for beat in range(4):
        tb = t0 + beat * BEAT
        if beat in (0, 2):
            add(tracks["bass"], tb, pluck(midi(BASS[ci]), 0.6) * 1.2)
        add(tracks["kick"], tb, K) if beat in (0, 2) else None
        add(tracks["clap"], tb, C) if beat in (1, 3) else None
        for half in (0, 1):
            th = tb + half * BEAT / 2
            note = ch[(beat * 2 + half) % 3] + (12 if (beat * 2 + half) % 4 == 3 else 0)
            add(tracks["pluck"], th, pluck(midi(note)))
            add(tracks["shaker"], th + BEAT / 4, S * (0.6 if half else 1.0))
        add(tracks["glock"], tb, bell(midi(MELODY[ci][beat]), 0.9, 3.2))
    for k2, m in enumerate(ch):
        add(tracks["piano"], t0 + k2 * BEAT * 1.33, piano(midi(m)))
    add(tracks["piano"], t0 + BEAT * 3, piano(midi(ch[0] + 12), 1.4) * 0.6)

GAINS = dict(pluck=0.16, pad=0.22, bass=0.32, kick=0.45, clap=0.12, shaker=0.05, glock=0.09, piano=0.16)
music = np.zeros(N)
for k, x in tracks.items():
    music += x * level_curve(k) * GAINS[k]

# final: acorde de Dó sustentado nos últimos segundos
end_t = DUR - 2.6
add(music, end_t, pad(CHORDS[0], 2.6) * 0.5)
add(music, end_t, bell(midi(84), 2.4, 2.0) * 0.12)
# fade-in curto e fade-out final
fi = int(0.3 * SR)
music[:fi] *= np.linspace(0, 1, fi)
fo = int(1.6 * SR)
music[-fo:] *= np.linspace(1, 0, fo) ** 1.5

# ---------------- ducking sob a narração ----------------
def load_mp3(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32)


vo_src = load_mp3(os.path.join(ROOT, TL["narracao"]["arquivo"]))
vo_line = np.zeros(N)
for tr in TL["narracao"]["trechos"]:
    a = int(tr["media_inicio"] * SR)
    b = a + int(tr["duracao"] * SR)
    add(vo_line, tr["inicio"], vo_src[a:b])
# envelope da voz -> ganho da música
win = int(0.05 * SR)
envv = np.sqrt(np.convolve(vo_line ** 2, np.ones(win) / win, mode="same"))
active = (envv > 0.01).astype(float)
# segura 0.25s depois da fala e suaviza (ataque ~80ms, soltura ~350ms)
hold = int(0.25 * SR)
active = np.convolve(active, np.ones(hold), mode="full")[:N] > 0
g_db = np.where(active, TL["trilha"]["ducking_db"], 0.0)
k = int(0.3 * SR)
g_db = np.convolve(g_db, np.ones(k) / k, mode="same")
music *= 10 ** (g_db / 20)

# normaliza a trilha
music = music / (np.abs(music).max() + 1e-9) * 0.7
write_wav(os.path.join(ROOT, TL["trilha"]["arquivo"]), music)

# ---------------- efeitos posicionados ----------------
os.makedirs(os.path.join(ROOT, "assets/sfx"), exist_ok=True)
for name, x in SFX.items():
    write_wav(os.path.join(ROOT, f"assets/sfx/{name}.wav"), x / (np.abs(x).max() + 1e-9) * 0.8)
mix = np.zeros(N)
for ev in TL["sfx"]:
    add(mix, ev["tempo"], SFX[ev["tipo"]], ev["volume"])
mix = np.tanh(mix * 1.1) * 0.8
write_wav(os.path.join(ROOT, "assets/audio/sfx-mix.wav"), mix)
print("ok: trilha, sfx-mix e", len(SFX), "amostras de efeito")
