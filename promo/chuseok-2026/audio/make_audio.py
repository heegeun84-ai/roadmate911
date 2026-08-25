# Synthesizes the 20s soundtrack for the Chuseok promo video: a gentle
# gayageum-style plucked pentatonic melody over a warm pad, plus restrained
# SFX cued to the animation timeline (scene whooshes, seal stamp, price
# reveals, typing ticks, search chime). Pure numpy — no samples needed.
#
#   python3 make_audio.py   ->  audio.wav (44.1kHz stereo, 20.0s)
import numpy as np
import wave

SR = 44100
DUR = 20.0
N = int(SR * DUR)
t_all = np.arange(N) / SR
rng = np.random.default_rng(20260925)  # fixed seed: deterministic output

L = np.zeros(N)
R = np.zeros(N)

def put(sig, t0, pan=0.0, gain=1.0):
    """pan: -1..1"""
    i0 = int(t0 * SR)
    n = min(len(sig), N - i0)
    if n <= 0: return
    gl = gain * min(1.0, 1.0 - pan)
    gr = gain * min(1.0, 1.0 + pan)
    L[i0:i0+n] += sig[:n] * gl
    R[i0:i0+n] += sig[:n] * gr

def env_ar(n, a, r):
    e = np.ones(n)
    na, nr = int(a*SR), int(r*SR)
    if na + nr > n:
        f = n / (na + nr)
        na = int(na * f); nr = n - na
    if na > 0: e[:na] = np.linspace(0, 1, na)
    if nr > 0: e[-nr:] *= np.linspace(1, 0, nr)
    return e

def midi(m): return 440.0 * 2 ** ((m - 69) / 12)

# ---------- Karplus-Strong pluck (gayageum-ish) ----------
def pluck(freq, dur=1.8, damp=0.9985):
    n = int(dur * SR)
    p = int(SR / freq)
    buf = rng.uniform(-1, 1, p)
    buf = np.convolve(buf, [.5, .3, .2], 'same')      # soften attack
    out = np.empty(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = damp * 0.5 * (buf[i % p] + buf[(i + 1) % p])
    out *= env_ar(n, 0.002, 0.25)
    return out

def echo(sig, d=0.31, fb=0.30, mix=0.55):
    nd = int(d * SR)
    out = np.copy(sig)
    out = np.pad(out, (0, nd*3))
    out[nd:] += np.pad(sig, (0, nd*2)) * fb * mix
    out[nd*2:] += np.pad(sig, (0, nd)) * fb * fb * mix
    return out

# ---------- BGM: pad chords ----------
# D -> Bm -> G -> Asus4, resolving on D. Midi notes.
CHORDS = [
    (0.0,  5.2, [50, 57, 62, 66]),   # D3 A3 D4 F#4
    (5.0,  5.2, [47, 54, 59, 62]),   # B2 F#3 B3 D4
    (10.0, 5.2, [43, 50, 55, 59]),   # G2 D3 G3 B3
    (15.0, 4.2, [45, 52, 57, 62]),   # A2 E3 A3 D4
    (18.9, 1.1, [50, 57, 62]),       # final D
]
for t0, dur, notes in CHORDS:
    n = int(dur * SR)
    tt = np.arange(n) / SR
    seg = np.zeros(n)
    for m in notes:
        f = midi(m)
        for det, w in [(0.9985, .5), (1.0015, .5)]:
            fd = f * det
            seg += w * (np.sin(2*np.pi*fd*tt) + .45*np.sin(4*np.pi*fd*tt) + .12*np.sin(6*np.pi*fd*tt))
    seg /= len(notes) * 2
    seg *= env_ar(n, 1.1, 1.6)
    put(seg, t0, pan=-0.12, gain=0.052)
    put(seg, t0 + 0.008, pan=0.12, gain=0.052)   # haas widening

# ---------- BGM: plucked melody (D major pentatonic) ----------
# (time, midi, velocity, pan)
D5, E5, Fs5, A5, B5 = 74, 76, 78, 81, 83
D4, E4, Fs4, A4, B4 = 62, 64, 66, 69, 71
MELODY = [
    (0.65, D5, .13, -.1), (1.275, A4, .10, .1),
    (3.0,  Fs4,.10, -.1),
    (3.75, D5, .13, .1), (4.375, E5, .11, -.1), (5.0, Fs5, .12, .1),
    (6.25, A4, .10, -.1), (6.875, B4, .11, .1),
    (7.5,  D5, .13, -.1), (8.125, E5, .11, .1), (8.75, Fs5, .12, -.1),
    (10.0, B4, .11, .1), (10.625, A4, .10, -.1),
    (11.25, D5, .12, .1), (11.875, E5, .11, -.1), (12.5, Fs5, .12, .1),
    (13.75, B4, .11, -.1), (14.375, A4, .10, .1),
    (16.25, E5, .11, -.1), (16.875, Fs5, .12, .1),
    (17.5,  D5, .11, -.1),
    (18.75, E5, .10, .1),
]
for t0, m, vel, pan in MELODY:
    put(echo(pluck(midi(m))), t0, pan=pan, gain=vel)

# final resolving chord
for i, m in enumerate([D4, A4, D5, Fs5]):
    put(echo(pluck(midi(m), dur=1.1)), 19.0 + i*0.012, pan=(i-1.5)*.12, gain=.10)

# ---------- BGM: soft low pulse ----------
for t0 in [5.0, 7.5, 10.0, 12.5]:
    n = int(0.22 * SR)
    tt = np.arange(n) / SR
    f = 62 * np.exp(-tt * 6) + 46
    thump = np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-tt*22)
    put(thump, t0, gain=0.05)

# ---------- SFX helpers ----------
def bandnoise(dur, lo, hi):
    n = int(dur * SR)
    x = rng.uniform(-1, 1, n)
    X = np.fft.rfft(x)
    fr = np.fft.rfftfreq(n, 1/SR)
    X[(fr < lo) | (fr > hi)] = 0
    return np.fft.irfft(X, n)

def whoosh(t0, gain=0.07):
    dur = 0.5
    n = int(dur * SR)
    e = np.sin(np.linspace(0, np.pi, n)) ** 2.2
    put(bandnoise(dur, 220, 1500) * e, t0, gain=gain)

def stamp(t0, gain=0.2):
    n = int(0.18 * SR)
    tt = np.arange(n) / SR
    f = 115 * np.exp(-tt * 16) + 42
    body = np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-tt*24)
    click = bandnoise(0.02, 400, 3200) * np.exp(-np.arange(int(0.02*SR))/SR*260)
    put(body, t0, gain=gain)
    put(click, t0, gain=gain*0.4)

def tick(t0, gain=0.05):
    click = bandnoise(0.012, 1800, 6800) * np.exp(-np.arange(int(0.012*SR))/SR*420)
    put(click, t0, gain=gain)

def sparkle(t0, gain=0.05):
    for i, f in enumerate([1174.7, 1480.0, 1760.0]):   # D6 F#6 A6
        n = int(0.30 * SR)
        tt = np.arange(n) / SR
        s = np.sin(2*np.pi*f*tt) * np.exp(-tt*14)
        put(s, t0 + i*0.05, pan=(i-1)*.2, gain=gain)

def bell(t0, f=880.0, gain=0.075):
    n = int(1.2 * SR)
    tt = np.arange(n) / SR
    s = np.sin(2*np.pi*f*tt)*np.exp(-tt*3.2) + .4*np.sin(2*np.pi*f*2.42*tt)*np.exp(-tt*6)
    put(s, t0, gain=gain)

def softpop(t0, f=300.0, gain=0.05):
    n = int(0.09 * SR)
    tt = np.arange(n) / SR
    s = np.sin(2*np.pi*(f*np.exp(-tt*8) + 90)*tt) * np.exp(-tt*40)
    put(s, t0, gain=gain)

# ---------- SFX cues (matched to video.html timeline) ----------
softpop(0.43, 340, .045); softpop(0.65, 300, .045)      # hook lines pop
stamp(2.30, .20)                                        # 秋夕 seal stamp
softpop(2.87, 320, .045)                                # deal capsule
for t0 in [3.3, 7.0, 10.7, 14.4, 16.8]: whoosh(t0)      # scene transitions
for t0 in [5.55, 9.25, 12.95]:                          # price reveals
    for i, m in enumerate([D4, A4, D5]):
        put(pluck(midi(m), dur=1.3), t0 + i*0.012, gain=.16)
    sparkle(t0 + 0.06)
for t0, m in [(14.78, D4), (14.94, Fs4), (15.10, A4), (15.35, D5)]:  # bulk bars rise
    put(pluck(midi(m), dur=1.0), t0, gain=.12)
softpop(17.45, 260, .05)                                # search bar pop
for i in range(5): tick(17.70 + i*0.13, .05)            # typing
bell(18.50, 880.0, .07)                                 # magnifier chime
stamp(19.37, .10)                                       # end seal (quieter)

# ---------- master ----------
mix = np.stack([L, R])
# gentle fades
nf = int(0.12 * SR)
mix[:, :nf] *= np.linspace(0, 1, nf)
no = int(0.7 * SR)
mix[:, -no:] *= np.linspace(1, 0, no) ** 0.8
# soft saturation + normalize to -1.5 dBFS
mix = np.tanh(mix * 1.4)
mix *= 0.84 / max(np.abs(mix).max(), 1e-9)
pcm = (mix.T * 32767).astype('<i2')

with wave.open('audio.wav', 'wb') as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())

peak = np.abs(mix).max()
rms = np.sqrt((mix**2).mean())
print(f'audio.wav written: {DUR}s stereo, peak {20*np.log10(peak):.1f} dBFS, rms {20*np.log10(rms):.1f} dBFS')
for a, b in [(0,2),(2,5),(5,10),(10,15),(15,20)]:
    seg = mix[:, int(a*SR):int(b*SR)]
    print(f'  {a:>2}-{b:<2}s rms {20*np.log10(np.sqrt((seg**2).mean())):.1f} dBFS')
