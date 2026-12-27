"""Beautiful sleep medley — famous PUBLIC-DOMAIN classics re-arranged from scratch (soft piano / harp / celesta / kalimba,
strings pad, crickets): Pachelbel Canon, Satie Gymnopedie No.1 (style), Silent Night, Brahms Lullaby, Fur Elise, Frere Jacques (round)."""
import math, wave, random
import numpy as np
SR = 44100
NAMES = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}
def midi(n): return NAMES[n[:-1]] + 12 * (int(n[-1]) + 1)
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
CH = {"C": ["C3", "E3", "G3"], "F": ["F2", "A2", "C3"], "G": ["G2", "B2", "D3"], "Am": ["A2", "C3", "E3"], "E": ["E2", "G#2", "B2"],
      "D": ["D3", "F#3", "A3"], "A": ["A2", "C#3", "E3"], "Bm": ["B2", "D3", "F#3"], "F#m": ["F#2", "A2", "C#3"],
      "Gmaj7": ["G2", "B3", "D4", "F#4"], "Dmaj7": ["D2", "A3", "C#4", "F#4"], "G7": ["G2", "B2", "F3"], "Em": ["E2", "G2", "B2"]}

def t_(d): return np.arange(max(1, int(d * SR))) / SR
def tone(kind, f, dur):
    tt = t_(dur)
    if kind == "piano":
        w = sum((1 / k ** 1.7) * np.sin(2*np.pi*f*k*(1 + 0.0003*k*k)*tt) * np.exp(-tt*(0.7 + 0.6*k)) for k in range(1, 7))
        return w * np.minimum(1, tt/0.005) * np.minimum(1, np.maximum(0, dur - tt) / 0.3)
    if kind == "kalimba":
        return (np.sin(2*np.pi*f*tt) + 0.3*np.sin(2*np.pi*f*5.4*tt)*np.exp(-tt*25) + 0.15*np.sin(4*np.pi*f*tt)*np.exp(-tt*6)) * np.minimum(1, tt/0.002) * np.exp(-tt*2.4)
    if kind == "celesta":
        return (np.sin(2*np.pi*f*tt) + 0.3*np.sin(8*np.pi*f*tt)*np.exp(-tt*5) + 0.18*np.sin(2*np.pi*f*2.76*tt)*np.exp(-tt*4)) * np.exp(-tt*1.6) * np.minimum(1, tt/0.003)
    if kind == "box":
        w = np.sin(2*np.pi*f*tt) + 0.4*np.sin(4*np.pi*f*tt)*np.exp(-tt*4) + 0.25*np.sin(2*np.pi*f*3.01*tt)*np.exp(-tt*7)
        return w * np.minimum(1, tt/0.004) * np.exp(-tt*1.6)
    if kind == "harp":
        return (np.sin(2*np.pi*f*tt) + 0.3*np.sin(4*np.pi*f*tt) + 0.1*np.sin(6*np.pi*f*tt)) * np.minimum(1, tt/0.006) * np.exp(-tt*1.9)
    if kind == "flute":
        ph = 2*np.pi*np.cumsum(f*(1 + 0.005*np.sin(2*np.pi*5*tt)))/SR
        return (np.sin(ph) + 0.18*np.sin(2*ph)) * np.minimum(1, tt/0.12) * np.minimum(1, np.maximum(0, dur - tt)/0.3) * 0.7
    if kind == "strings":
        ph = 2*np.pi*np.cumsum(f*(1 + 0.004*np.sin(2*np.pi*5.2*tt)))/SR
        w = sum(np.sin(ph * k * dt) / k for k in (1, 2, 3) for dt in (0.998, 1.002)) / 3
        return w * np.minimum(1, tt/0.7) * np.minimum(1, np.maximum(0, dur - tt)/0.9)
    if kind == "pad":
        return sum(np.sin(2*np.pi*f*k*tt) for k in (0.997, 1.0, 1.003)) / 3 * np.minimum(1, tt/0.8) * np.minimum(1, np.maximum(0, dur - tt)/0.8)
    return np.sin(2*np.pi*f*tt) * np.minimum(1, tt/0.02) * np.exp(-tt*0.9)       # bass

def crickets(length, seed):
    rs = np.random.RandomState(seed); out = np.zeros(int(length * SR) + SR); t = rs.uniform(0, 2)
    while t < length - 1:
        f = rs.choice([4300, 4700, 5100]); n = rs.randint(2, 5)
        for k in range(n):
            seg = t_(0.06); i0 = int((t + k * 0.11) * SR)
            out[i0:i0 + len(seg)] += np.sin(2*np.pi*f*seg) * (0.5 + 0.5*np.sin(2*np.pi*45*seg)) * np.sin(np.pi*seg/0.06)
        t += rs.uniform(0.9, 3.5)
    return out[:int(length * SR)]

# -------- songs: list of sections (melody [(note|None, beats)], chords [(name|None, beats)]) --------
def M(s):
    out = []
    for tok in s.split():
        n, d = tok.split(":"); out.append((None if n == "r" else n, float(d)))
    return out

CANON_CH = [(c, 2) for c in ["D", "A", "Bm", "F#m", "G", "D", "G", "A"]]
CANON = [(M("r:16"), CANON_CH),
         (M("F#5:2 E5:2 D5:2 C#5:2 B4:2 A4:2 B4:2 C#5:2"), CANON_CH),
         (M("D5:2 C#5:2 B4:2 A4:2 G4:2 F#4:2 G4:2 E4:2"), CANON_CH),
         (M("D5:1 F#5:1 A5:1 G5:1 F#5:1 D5:1 F#5:1 E5:1 D5:1 B4:1 D5:1 A5:1 G5:1 B5:1 A5:1 G5:1"), CANON_CH),
         (M("F#5:1 D5:1 E5:1 F#5:1 F#5:1 E5:1 D5:1 C#5:1 B4:1 A4:1 B4:1 C#5:1 D5:1 E5:1 F#5:1 G5:1"), CANON_CH),
         (M("F#5:2 E5:2 D5:2 C#5:2 B4:2 A4:2 B4:2 C#5:2"), CANON_CH),
         (M("D5:8 r:8"), [("D", 8), ("D", 8)])]
GYM_CH = [("Gmaj7", 3), ("Dmaj7", 3)] * 4
GYM = [(M("r:24"), GYM_CH),
       (M("r:1 F#5:1 A5:1 G5:1 F#5:1 C#5:1 B4:1 C#5:1 D5:1 A4:3 F#4:12"), GYM_CH),
       (M("r:1 F#5:1 A5:1 G5:1 F#5:1 C#5:1 B4:1 C#5:1 D5:1 A4:3 F#4:12"), GYM_CH),
       (M("r:1 B4:1 C#5:1 D5:1 E5:1 F#5:1 E5:3 D5:3 C#5:3 B4:3 A4:6"), GYM_CH),
       (M("r:1 F#5:1 A5:1 G5:1 F#5:1 C#5:1 B4:1 C#5:1 D5:1 A4:3 F#4:12"), GYM_CH),
       (M("D5:12 r:12"), [("Gmaj7", 3), ("Dmaj7", 3), ("Gmaj7", 3), ("Dmaj7", 15)])]
SN = [(M("G4:1.5 A4:.5 G4:1 E4:3 G4:1.5 A4:.5 G4:1 E4:3"), [("C", 12)]),
      (M("D5:2 D5:1 B4:3 C5:2 C5:1 G4:3"), [("G", 6), ("C", 6)]),
      (M("A4:2 A4:1 C5:1.5 B4:.5 A4:1 G4:1.5 A4:.5 G4:1 E4:3"), [("F", 6), ("C", 6)]),
      (M("A4:2 A4:1 C5:1.5 B4:.5 A4:1 G4:1.5 A4:.5 G4:1 E4:3"), [("F", 6), ("C", 6)]),
      (M("D5:2 D5:1 F5:1.5 D5:.5 B4:1 C5:3 E5:3"), [("G", 6), ("C", 6)]),
      (M("C5:1.5 G4:.5 E4:1 G4:1.5 F4:.5 D4:1 C4:6"), [("C", 3), ("G", 3), ("C", 6)])]
BRAHMS = [(M("E5:.5 E5:.5 G5:2 E5:.5 E5:.5 G5:2"), [("C", 6)]),
          (M("E5:.5 G5:.5 C6:1 B5:1.5 A5:.5 A5:1 G5:1"), [("C", 3), ("G", 3)]),
          (M("D5:.5 E5:.5 F5:2 D5:.5 E5:.5 F5:2"), [("G", 6)]),
          (M("D5:.5 F5:.5 B5:.5 A5:.5 G5:1 B5:1 C6:2"), [("G", 3), ("C", 3)]),
          (M("C5:.5 C5:.5 C6:2 A5:.5 F5:.5 G5:2"), [("F", 3), ("C", 3)]),
          (M("E5:.5 C5:.5 F5:1 G5:1 A5:1 G5:2"), [("F", 3), ("C", 3)]),
          (M("C5:.5 C5:.5 C6:2 A5:.5 F5:.5 G5:2"), [("F", 3), ("C", 3)]),
          (M("E5:.5 C5:.5 G5:.5 F5:.5 E5:1 D5:1 C5:2"), [("G", 3), ("C", 3)])]
ELISE = [(M("E5:1 D#5:1 E5:1 D#5:1 E5:1 B4:1 D5:1 C5:1 A4:3"), [(None, 8), ("Am", 3)]),
         (M("r:1 C4:1 E4:1 A4:1 B4:3"), [("Am", 4), ("E", 3)]),
         (M("r:1 E4:1 G#4:1 B4:1 C5:3"), [("E", 4), ("Am", 3)]),
         (M("r:1 E4:1 E5:1 D#5:1 E5:1 D#5:1 E5:1 B4:1 D5:1 C5:1 A4:3"), [("Am", 2), (None, 8), ("Am", 3)]),
         (M("r:1 C4:1 E4:1 A4:1 B4:3"), [("Am", 4), ("E", 3)]),
         (M("r:1 E4:1 C5:1 B4:1 A4:6"), [("E", 4), ("Am", 6)])]
FJ_MEL = M("C5:1 D5:1 E5:1 C5:1 C5:1 D5:1 E5:1 C5:1 E5:1 F5:1 G5:2 E5:1 F5:1 G5:2 "
           "G5:.5 A5:.5 G5:.5 F5:.5 E5:1 C5:1 G5:.5 A5:.5 G5:.5 F5:.5 E5:1 C5:1 C5:1 G4:1 C5:2 C5:1 G4:1 C5:2")

SONGS = {
    "canon": dict(sec=CANON, bpm=58, meter=4),
    "gym": dict(sec=GYM, bpm=70, meter=3, arp="waltz"),
    "silent": dict(sec=SN + SN, bpm=66, meter=3),
    "brahms": dict(sec=BRAHMS + BRAHMS, bpm=70, meter=3),
    "elise": dict(sec=ELISE + ELISE, bpm=96, meter=3, arp="none"),
    "frere": dict(sec=None, bpm=72, meter=4),
}
PLAYLIST = [("canon", "piano", "strings"), ("gym", "piano", None), ("silent", "box", "strings"), ("brahms", "harp", "flute"),
            ("elise", "celesta", None), ("frere", "kalimba", "harp"),
            ("canon", "harp", "flute"), ("gym", "celesta", "strings"), ("silent", "piano", "strings"), ("brahms", "kalimba", None),
            ("elise", "piano", "strings"), ("frere", "celesta", "kalimba"),
            ("canon", "celesta", "strings"), ("gym", "harp", None), ("silent", "harp", "flute"), ("brahms", "piano", "strings")]
GAIN = {"piano": 0.26, "harp": 0.22, "celesta": 0.17, "box": 0.18, "kalimba": 0.2, "flute": 0.15}

def render_song(name, lead, second, seed, transpose=0):
    S = SONGS[name]; beat = 60 / S["bpm"]
    if name == "frere":
        L = sum(d for _, d in FJ_MEL) * beat * 3 + 12
    else:
        L = sum(sum(d for _, d in m) for m, _ in S["sec"]) * beat + 6
    out = np.zeros(int(L * SR) + SR)
    def add(st, sg, g):
        i0 = int(st * SR); n = min(len(sg), len(out) - i0)
        if n > 0: out[i0:i0 + n] += g * sg[:n]
    tp = 2 ** (transpose / 12)
    accomp = "piano" if lead not in ("piano",) else "harp"
    def chord(st, c, nb):
        if c is None: return
        ns = [hz(midi(n)) * tp for n in CH[c]]
        add(st, tone("bass", ns[0] / (2 if ns[0] > 120 else 1), nb * beat + 0.8), 0.13)
        for f in ns[1:]: add(st, tone("pad", f * 2, nb * beat + 0.6), 0.02)
        if second == "strings":
            for f in ns[1:]: add(st, tone("strings", f * 2, nb * beat + 0.4), 0.025)
        arp = S.get("arp", "broken")
        if arp == "waltz":
            for k in range(int(nb // 3)):
                add(st + k * 3 * beat, tone(accomp, ns[0], 3 * beat + 1), 0.12)
                for j in (1, 2):
                    for f in ns[1:]: add(st + (k * 3 + j) * beat, tone(accomp, f, 1.4), 0.045)
        elif arp == "broken":
            seq = ns[1:] + [ns[0] * 2] + ns[1:][::-1]
            for j in range(int(nb * 2)):
                add(st + j * beat / 2, tone("harp" if accomp == "harp" else accomp, seq[j % len(seq)] * 2, 1.5), 0.035)
        else:
            for j, f in enumerate([ns[0], ns[0] * 1.5, ns[0] * 2]):
                add(st + j * beat * 0.5, tone(accomp, f * 2, 1.6), 0.05)
    t = 0.0
    if name == "frere":   # 3-voice round over a C pedal
        mel = FJ_MEL; tot = sum(d for _, d in mel)
        for v, (ins, oct_, g) in enumerate([(lead, 1, 1.0), (second or "harp", 0.5, 0.7), (lead, 2, 0.45)]):
            for rep in range(2):
                tv = (v * 8 + rep * tot) * beat
                for n, d in mel:
                    add(tv, tone(ins, hz(midi(n)) * tp * oct_, d * beat + 1.2), GAIN.get(ins, 0.2) * g * 0.8); tv += d * beat
        total = (2 * tot + 16) * beat
        k = 0.0
        while k < total:
            chord(k * 1.0, "C" if int(k / (4 * beat)) % 2 == 0 else "F", 4); k += 4 * beat
        t = total
    else:
        for mel, chs in S["sec"]:
            ct = t
            for c, nb in chs: chord(ct, c, nb); ct += nb * beat
            for n, d in mel:
                if n:
                    f = hz(midi(n)) * tp
                    add(t, tone(lead, f, d * beat + (0.2 if lead == "flute" else 1.5)), GAIN[lead])
                    if second in ("flute", "kalimba", "harp") and d >= 1.5: add(t, tone(second, f / (1 if second == "flute" else 2), d * beat + 0.4), 0.06)
                t += d * beat
    end = t + 4
    out = out[:int(end * SR)]
    out += crickets(len(out) / SR, seed) * 0.01
    # reverb
    rev = np.zeros_like(out)
    for dl, g in [(0.037, 0.3), (0.061, 0.26), (0.09, 0.21), (0.14, 0.16), (0.21, 0.11), (0.31, 0.08), (0.45, 0.05)]:
        k = int(dl * SR); rev[k:] += out[:-k] * g
    return out + rev

def build_music(path, target):
    w = wave.open(path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    done = 0.0; i = 0; tail = np.zeros(0); order = []
    while target - done > 0.1:
        name, lead, second = PLAYLIST[i % len(PLAYLIST)]
        x = render_song(name, lead, second, i, transpose=[0, 0, -2, 0, 2][i // len(PLAYLIST) % 5])
        x = x / (np.max(np.abs(x)) + 1e-9) * 0.6
        x[:len(tail)] += tail[:len(x)]
        gap = int(2.0 * SR); tail = x[-gap:]; body = x[:-gap]
        if done + len(body) / SR > target:
            body = body[:int((target - done) * SR)]
            tt = np.arange(len(body)) / SR; body = body * np.clip((len(body) / SR - tt) / 10, 0, 1)
        w.writeframes((np.clip(body, -1, 1) * 32767).astype(np.int16).tobytes())
        order.append((name, lead, round(len(body) / SR)))
        done += len(body) / SR; i += 1
    w.close(); print("pieces", order); return done
