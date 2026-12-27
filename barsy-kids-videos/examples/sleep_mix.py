"""30-minute 'Lullabies for Babies' compilation: Twinkle + Hush + ~25 min sleepy music box (night loop, everyone asleep).
Visual loop is periodic (60 s) so it can be repeated seamlessly; music is one long non-repeating medley."""
import math, os, sys, wave, random, subprocess
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hush as Hh
import sleep_music2
B = Hh.B
W, H, FPS = 1920, 1080, 30
LOOP = 60.0
SR = 44100
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/user/kids_en"
TMP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sleep_tmp"); os.makedirs(TMP, exist_ok=True)

# ---------------- music ----------------
N = {}
for name, f in [("C", 261.63), ("D", 293.66), ("E", 329.63), ("F", 349.23), ("G", 392.0), ("A", 440.0), ("B", 493.88)]:
    N[name + "4"] = f; N[name + "5"] = f * 2; N[name + "6"] = f * 4
TWINKLE = []
TL = {"A": ["C5", "C5", "G5", "G5", "A5", "A5", "G5"], "B": ["F5", "F5", "E5", "E5", "D5", "D5", "C5"], "C": ["G5", "G5", "F5", "F5", "E5", "E5", "D5"]}
TCH = {"A": "CCFC", "B": "FCGC", "C": "CFCG"}
for lt in "ABCCAB":
    TWINKLE.append((list(zip(TL[lt], [1, 1, 1, 1, 1, 1, 2])), [(c, 2) for c in TCH[lt]]))
def bra(notes, durs, chords): return (list(zip(notes, durs)), chords)
BRAHMS = [   # 3/4, pickup folded in
    bra(["E5", "E5", "G5", "E5", "E5", "G5"], [.5, .5, 2, .5, .5, 2], [("C", 3), ("C", 3)]),
    bra(["E5", "G5", "C6", "B5", "A5", "A5", "G5"], [.5, .5, 1, 1, 1, 1, 1], [("C", 3), ("G", 3)]),
    bra(["D5", "E5", "F5", "D5", "E5", "F5"], [.5, .5, 2, .5, .5, 2], [("G", 3), ("G", 3)]),
    bra(["D5", "F5", "B5", "A5", "G5", "B5", "C6"], [.5, .5, 1, .5, .5, 1, 2], [("G", 3), ("C", 3)]),
    bra(["C5", "C5", "C6", "A5", "F5", "G5"], [.5, .5, 2, 1, 1, 1], [("F", 3), ("C", 3)]),
    bra(["E5", "C5", "F5", "G5", "A5", "G5"], [.5, .5, .5, .5, 1, 3], [("F", 3), ("C", 3)]),
    bra(["C5", "C5", "C6", "A5", "F5", "G5"], [.5, .5, 2, 1, 1, 1], [("F", 3), ("C", 3)]),
    bra(["E5", "C5", "G5", "F5", "E5", "D5", "C5"], [.5, .5, 1, .5, .5, 1, 2], [("G", 3), ("C", 3)]),
]
HUSH = []
for l1, l2 in Hh.COUPLETS[:2] + [Hh.COUPLETS[8]]:
    for li, txt in enumerate((l1, l2)):
        notes, durs = Hh.fit(Hh.T1 if li == 0 else Hh.T2, len(txt.split()))
        HUSH.append((list(zip(notes, durs)), [("C", 4), ("G", 4)] if li == 0 else [("G", 4), ("C", 4)]))
for i, (m, ch) in enumerate(TWINKLE): TWINKLE[i] = (m, ch)

CHORD = {"C": [130.81, 164.81, 196.0], "F": [174.61, 220.0, 261.63], "G": [98.0, 123.47, 146.83]}
TUNES = [("twinkle", TWINKLE, 64), ("brahms", BRAHMS, 84), ("hush", HUSH, 62)]

def t_(d): return np.arange(int(d * SR)) / SR
def inst(kind, f, dur):
    tt = t_(dur)
    if kind == "box":
        w = np.sin(2*np.pi*f*tt) + 0.4*np.sin(4*np.pi*f*tt)*np.exp(-tt*4) + 0.25*np.sin(2*np.pi*f*3.01*tt)*np.exp(-tt*7)
        return w * np.minimum(1, tt/0.004) * np.exp(-tt*1.6)
    if kind == "harp":
        return (np.sin(2*np.pi*f*tt) + 0.3*np.sin(4*np.pi*f*tt)) * np.minimum(1, tt/0.006) * np.exp(-tt*2.2)
    if kind == "flute":
        ph = 2*np.pi*np.cumsum(f*(1 + 0.005*np.sin(2*np.pi*5*tt)))/SR
        return (np.sin(ph) + 0.2*np.sin(2*ph)) * np.minimum(1, tt/0.12) * np.minimum(1, np.maximum(0, dur - tt)/0.25) * 0.7
    if kind == "bell":
        return (np.sin(2*np.pi*f*tt) + 0.4*np.sin(2*np.pi*f*2.76*tt)*np.exp(-tt*3)) * np.exp(-tt*1.3)
    if kind == "pad":
        return sum(np.sin(2*np.pi*f*k*tt) for k in (0.997, 1.0, 1.003)) / 3 * np.minimum(1, tt/0.8) * np.minimum(1, np.maximum(0, dur - tt)/0.8)
    return np.sin(2*np.pi*f*tt) * np.minimum(1, tt/0.02) * np.exp(-tt*1.0)   # soft bass

ARR = [("box", None), ("harp", "flute"), ("bell", None), ("box", "harp"), ("flute", None), ("harp", None)]

def render_pass(tune, bpm, arr_i, seed):
    beat = 60 / bpm
    length = sum(sum(d for _, d in m) for m, _ in tune) * beat + 2.5
    out = np.zeros(int(length * SR) + SR)
    def add(st, s, g):
        i0 = int(st * SR); L = min(len(s), len(out) - i0); out[i0:i0 + L] += g * s[:L]
    lead, second = ARR[arr_i % len(ARR)]
    t = 0.0
    for m, chords in tune:
        ct = t
        for c, nb in chords:
            for f in CHORD[c]: add(ct, inst("pad", f * 2, nb * beat + 0.6), 0.035)
            add(ct, inst("bass", CHORD[c][0] / (1 if c == "G" else 2) , nb * beat + 0.5), 0.12)
            for j in range(int(nb * 2)):   # soft broken-chord harp
                if (j + seed) % 2 == 0: add(ct + j * beat / 2, inst("harp", CHORD[c][j % 3] * 2, 1.4), 0.03)
            ct += nb * beat
        for nt, d in m:
            f = N[nt] * (0.5 if lead == "flute" else 1)
            add(t, inst(lead, f, d * beat + (0.1 if lead == "flute" else 1.4)), {"box": 0.17, "harp": 0.2, "bell": 0.12, "flute": 0.16}[lead])
            if second: add(t, inst(second, f / 2 if second == "harp" else f, d * beat + 0.8), 0.06)
            t += d * beat
    return out[:int((t + 2.5) * SR)]

def build_music(path, target):
    """Write a long wav pass-by-pass (never holds 25 minutes of float in RAM at once)."""
    w = wave.open(path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    done = 0.0; i = 0; tail = np.zeros(0)
    rnd = random.Random(3)
    while done < target:
        name, tune, bpm = TUNES[i % 3]
        x = render_pass(tune, bpm * (1 - 0.04 * ((i // 3) % 3)), i // 3 + i, i)
        rev = np.zeros_like(x)
        for dl, g in [(0.037, 0.3), (0.061, 0.25), (0.09, 0.2), (0.14, 0.15), (0.21, 0.1), (0.3, 0.07)]:
            k = int(dl * SR); rev[k:] += x[:-k] * g
        x = x + rev
        x[:len(tail)] += tail[:len(x)]
        gap = int(1.2 * SR); tail = x[-gap:] if len(x) > gap else np.zeros(0)
        body = x[:-gap] if len(x) > gap else x
        if done + len(body) / SR > target:
            body = body[:int((target - done) * SR)]
            tt = np.arange(len(body)) / SR; body = body * np.clip((len(body) / SR - tt) / 8, 0, 1)
        w.writeframes((np.clip(body * 0.55, -1, 1) * 32767).astype(np.int16).tobytes())
        done += len(body) / SR; i += 1
    w.close(); return done


# ---------------- NEW sleep music: original calm pieces (piano / kalimba / celesta / harp) + crickets ----------------
SCALE = [0, 2, 4, 5, 7, 9, 11]
PENTA = [0, 2, 4, 7, 9]
CHORDS = {"I": [0, 4, 7], "ii": [2, 5, 9], "IV": [5, 9, 12], "V": [7, 11, 14], "vi": [9, 12, 16], "iii": [4, 7, 11]}
PROGS = [["I", "vi", "IV", "V"], ["I", "IV", "I", "V"], ["vi", "IV", "I", "V"], ["I", "iii", "IV", "V"], ["I", "V", "vi", "IV"], ["IV", "I", "ii", "V"]]
KEYS = [261.63, 293.66, 329.63, 349.23, 392.0, 233.08]   # C D E F G Bb
RHY = {3: [[2, 1], [1, 1, 1], [3], [1, 2], [1.5, .5, 1]], 4: [[2, 2], [1, 1, 2], [3, 1], [1, 1, 1, 1], [4], [1.5, .5, 2]]}
INSTS = [("piano", "harp"), ("kalimba", "piano"), ("celesta", "harp"), ("piano", None), ("harp", "piano"), ("kalimba", None)]

def tone2(kind, f, dur):
    tt = t_(dur); rs = np.random.RandomState(int(f) % 97)
    if kind == "piano":
        w = sum((1 / k ** 1.6) * np.sin(2*np.pi*f*k*(1 + 0.0004*k*k)*tt) * np.exp(-tt*(0.9 + 0.7*k)) for k in range(1, 7))
        return w * np.minimum(1, tt/0.004)
    if kind == "kalimba":
        return (np.sin(2*np.pi*f*tt) + 0.35*np.sin(2*np.pi*f*5.4*tt)*np.exp(-tt*25) + 0.15*np.sin(2*np.pi*f*2*tt)*np.exp(-tt*6)) * np.minimum(1, tt/0.002) * np.exp(-tt*2.6)
    if kind == "celesta":
        return (np.sin(2*np.pi*f*tt) + 0.3*np.sin(2*np.pi*f*4*tt)*np.exp(-tt*5) + 0.2*np.sin(2*np.pi*f*2.76*tt)*np.exp(-tt*4)) * np.exp(-tt*1.8) * np.minimum(1, tt/0.003)
    return inst(kind, f, dur)

def crickets(length, seed):
    rs = np.random.RandomState(seed); out = np.zeros(int(length * SR))
    t = rs.uniform(0, 2)
    while t < length - 1:
        f = rs.choice([4300, 4700, 5100]); n = rs.randint(2, 5)
        for k in range(n):
            st = t + k * 0.11; seg = t_(0.06); i0 = int(st * SR)
            out[i0:i0 + len(seg)] += np.sin(2*np.pi*f*seg) * (0.5 + 0.5*np.sin(2*np.pi*45*seg)) * np.sin(np.pi*seg/0.06)
        t += rs.uniform(0.9, 3.5)
    return out

def compose(i):
    rs = random.Random(100 + i)
    meter = 4 if i % 3 == 2 else 3; bpm = rs.uniform(58, 70); beat = 60 / bpm
    key = KEYS[i % len(KEYS)]; prog = PROGS[(i * 7) % len(PROGS)]
    lead, second = INSTS[i % len(INSTS)]
    def phrase(seed, end_root):
        r = random.Random(seed); notes = []; deg = r.choice([2, 4, 7])
        for bar in range(8):
            ch = prog[bar % 4] if bar < 7 else ("I" if end_root else "V")
            pat = r.choice(RHY[meter]) if bar < 7 else [meter]
            for j, d in enumerate(pat):
                if j == 0:
                    tones = [c % 12 + 12 * (1 if c >= 12 else 0) for c in CHORDS[ch]]
                    cand = [c + 12 * o for c in CHORDS[ch] for o in (0, 1)]
                    st = min(cand, key=lambda c: abs(c - deg) + r.random() * 3)
                else:
                    pos = [p + 12 * o for p in PENTA for o in (0, 1)]
                    near = [p for p in pos if 0 < abs(p - deg) <= 4] or pos
                    st = r.choice(near)
                if bar == 7: st = 12 if end_root else 7
                deg = max(0, min(19, st)); notes.append((deg, d, ch))
        return notes
    A = phrase(i * 11 + 1, False); A2 = A[:-1] + [(12, meter, "I")]
    Bp = phrase(i * 11 + 5, False)
    form = A + A2 + Bp + A2
    return dict(notes=form, beat=beat, meter=meter, key=key, prog=prog, lead=lead, second=second)

def render_piece(i):
    P = compose(i); beat = P["beat"]; key = P["key"]
    length = sum(d for _, d, _ in P["notes"]) * beat + 4
    out = np.zeros(int(length * SR) + SR)
    def add(st, sgl, g):
        i0 = int(st * SR); L = min(len(sgl), len(out) - i0); out[i0:i0 + L] += g * sgl[:L]
    t = 0.0; bar_t = 0.0; acc = 0.0; last_ch = None
    for deg, d, ch in P["notes"]:
        if acc % P["meter"] == 0:   # new bar -> accompaniment
            root = key * 2 ** (CHORDS[ch][0] / 12) / 2
            add(t, tone2("piano" if P["lead"] != "piano" else "harp", root / 2, P["meter"] * beat + 1), 0.10)
            for k in range(P["meter"]):
                n_ = CHORDS[ch][(k + 1) % 3]
                add(t + k * beat, tone2("harp", key * 2 ** (n_ / 12) / 2, 1.6), 0.045)
            for n_ in CHORDS[ch]: add(t, inst("pad", key * 2 ** (n_ / 12), P["meter"] * beat + 0.8), 0.022)
        f = key * 2 ** (deg / 12)
        add(t, tone2(P["lead"], f, d * beat + 1.6), 0.2)
        if P["second"] and d >= 2: add(t, tone2(P["second"], f / 2, d * beat + 1.2), 0.06)
        t += d * beat; acc += d
    add(t, tone2(P["lead"], key, 3.5), 0.15); add(t, tone2("harp", key / 2, 3.5), 0.1)
    out = out[:int((t + 3.8) * SR)]
    out += crickets(len(out) / SR, i) * 0.012
    return out

def build_music(path, target):
    w = wave.open(path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    done = 0.0; i = 0; tail = np.zeros(0)
    while done < target:
        x = render_piece(i)
        rev = np.zeros_like(x)
        for dl, g in [(0.037, 0.3), (0.061, 0.25), (0.09, 0.2), (0.14, 0.15), (0.21, 0.1), (0.3, 0.07)]:
            k = int(dl * SR); rev[k:] += x[:-k] * g
        x = x + rev
        x[:len(tail)] += tail[:len(x)]
        gap = int(1.5 * SR); tail = x[-gap:]; body = x[:-gap]
        if done + len(body) / SR > target:
            body = body[:int((target - done) * SR)]
            tt = np.arange(len(body)) / SR; body = body * np.clip((len(body) / SR - tt) / 8, 0, 1)
        w.writeframes((np.clip(body * 0.5, -1, 1) * 32767).astype(np.int16).tobytes())
        done += len(body) / SR; i += 1
    w.close(); print("pieces", i); return done

# ---------------- visuals: periodic 60 s night loop ----------------
def per(t, k, ph=0.0): return math.sin(2 * math.pi * k * t / LOOP + ph)
KID = None; PAPA = None
def sleepers():
    global KID, PAPA
    if KID is None:
        L, _ = B.character("kid", blink=True, arm=25, arm_l=-25, look=(0, 4)); L = Hh.nightcap(L)
        KID = L.resize((int(B.LW * Hh.KS), int(B.LH * Hh.KS)), Image.LANCZOS).transpose(Image.FLIP_LEFT_RIGHT)
        L, _ = B.character("papa", blink=True, arm=25, arm_l=-28, look=(-12, 8)); L = Hh.nightcap(L, (70, 160, 110), (255, 255, 255))
        PAPA = L.resize((int(B.LW * Hh.PS), int(B.LH * Hh.PS)), Image.LANCZOS)
    return KID, PAPA

def frame(t, title=False):
    kid, papa = sleepers()
    img = Hh.SKY.copy()
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for j, (x, y, r, ph, sp) in enumerate(Hh.STARS):
        k = 2 + j % 5; a = 0.55 + 0.45 * per(t, k, ph)
        Hh.tiny_star(od, x, y, r * (0.7 + 0.3 * per(t, k, ph)), a)
    img.paste(ov, (0, 0), ov)
    img.paste(Hh.MOON_Z, (60, 0), Hh.MOON_Z)
    # two slow clouds crossing once per loop
    d = ImageDraw.Draw(img)
    for j, (yy, sc) in enumerate([(180, 1.0), (330, 0.7)]):
        cx = -300 + (W + 600) * ((t / LOOP + j * 0.5) % 1)
        for (dx, dy, r) in [(-90, 0, 50), (-30, -25, 65), (45, -15, 60), (100, 5, 45), (0, 15, 60)]:
            d.ellipse([cx + (dx - r) * sc, yy + (dy - r * 0.6) * sc, cx + (dx + r) * sc, yy + (dy + r * 0.6) * sc], fill=(70, 70, 135))
    tsh = t % LOOP
    if 30 <= tsh < 31.2:
        k = (tsh - 30) / 1.2; x0, y0 = 500 + 1000 * k, 90 + 200 * k
        d.line([(x0 - 220, y0 - 45), (x0, y0)], fill=(255, 250, 220), width=6); Hh.tiny_star(d, x0, y0, 12, 1)
    img.paste(Hh.FG, (0, 0), Hh.FG)
    d = ImageDraw.Draw(img)
    for j, (x, y, ph, sp) in enumerate(Hh.FLIES):
        k = 1 + j % 3
        fx = x + 60 * per(t, k, ph); fy = y + 25 * per(t, k + 1, ph * 2)
        if per(t, 6 + j % 4, ph) > -0.4: d.ellipse([fx - 6, fy - 6, fx + 6, fy + 6], fill=(255, 245, 150))
    Hh.lantern(img, 140, 955, 2 * math.pi * 10 * t / LOOP / 3)
    for L, x, feet, k in [(kid, Hh.KX, Hh.KF, 10), (papa, Hh.PX, Hh.PF, 8)]:
        Lr = L.rotate(1.6 * per(t, k), resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
        img.paste(Lr, (int(x - L.width / 2), int(feet - L.height)), Lr)
    d = ImageDraw.Draw(img)
    for (hx, hy, kk) in [(Hh.KX - 160, B.head_y(Hh.KS, Hh.KF) - 160, 0), (Hh.PX + 230, B.head_y(Hh.PS, Hh.PF) - 170, 1)]:
        for k in range(3):
            ph = (t * 5 / LOOP + k / 3 + kk * 0.17) % 1
            sx = -1 if kk == 0 else 1
            B.big_text(d, (hx + sx * (ph * 120 + k * 10), hy - ph * 200), "Z", int(40 + ph * 50), (200, 220, 255), 1 - ph * 0.7)
    if title and t < 12:
        a = B.pop(t - 0.3, 0.8) * (1 - B.ease((t - 10) / 2))
        B.big_text(d, (1420, 330), "Sleepy Music Box", 110, (255, 220, 60), a)
        B.big_text(d, (1420, 460), "Sweet dreams!", 66, (200, 220, 255), a)
    return B.cinematic(img, warm=0.02, vignette=0.18)

def frame_title(t): return frame(t, True)

def render_loop(fn, path):
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-profile:v", "high", path], stdin=subprocess.PIPE)
    for i in range(int(LOOP * FPS)): p.stdin.write(fn(i / FPS).convert("RGB").tobytes())
    p.stdin.close(); p.wait(); return path

def _job(a):
    which, path = a
    return render_loop(frame_title if which == "title" else frame, path)

if __name__ == "__main__":
    mode = sys.argv[2] if len(sys.argv) > 2 else "full"
    if mode == "music_test":
        sleep_music2.build_music(os.path.join(TMP, "music_test.wav"), 1540); sys.exit()
    if mode == "preview":
        ts = [0.5, 3, 15, 30.5, 45, 59.9]
        B.contact_sheet(frame_title, ts, os.path.join(TMP, "sleep_prev.jpg"), thumb_w=640); sys.exit()
    from multiprocessing import Pool
    songs = [os.path.join(OUT, "twinkle_lullaby_barsy.mp4"), os.path.join(OUT, "hush_little_baby_barsy.mp4")]
    dur_songs = [float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", s])) for s in songs]
    target = 30 * 60 + 5 - sum(dur_songs)
    music = os.path.join(TMP, "sleep_music.wav")
    if mode == "remux":
        mdur = sleep_music2.build_music(music, target)
    else:
        with Pool(2) as pool:
            r = pool.map_async(_job, [("title", os.path.join(TMP, "loop_title.mp4")), ("loop", os.path.join(TMP, "loop.mp4"))])
            mdur = sleep_music2.build_music(music, target)
            r.get()
    print("music", mdur)
    # audio: each song loudness-normalized, sleep music a bit quieter
    parts = []
    for k, s in enumerate(songs):
        a = os.path.join(TMP, f"a{k}.wav")
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", s, "-vn", "-af", "loudnorm=I=-16:TP=-1.5,aresample=44100", "-ac", "1", "-ar", "44100", a], check=True)
        parts.append(a)
    a2 = os.path.join(TMP, "a2.wav")
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", music, "-af", "loudnorm=I=-20:TP=-2,aresample=44100", "-ac", "1", "-ar", "44100", a2], check=True)
    parts.append(a2)
    alst = os.path.join(TMP, "alist.txt"); open(alst, "w").write("".join(f"file '{p}'\n" for p in parts))
    audio = os.path.join(TMP, "all.wav")
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", alst, "-c", "copy", audio], check=True)
    # video: songs' video streams + title loop + N loops (stream copy)
    vids = []
    for k, s in enumerate(songs):
        v = os.path.join(TMP, f"v{k}.mp4")
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", s, "-an", "-c:v", "copy", v], check=True); vids.append(v)
    nloop = int(math.ceil(mdur / LOOP))
    vids += [os.path.join(TMP, "loop_title.mp4")] + [os.path.join(TMP, "loop.mp4")] * (nloop - 1)
    vlst = os.path.join(TMP, "vlist.txt"); open(vlst, "w").write("".join(f"file '{p}'\n" for p in vids))
    mp4 = os.path.join(OUT, "lullabies_30min_barsy.mp4")
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", vlst, "-i", audio, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", mp4], check=True)
    print("done", mp4)
