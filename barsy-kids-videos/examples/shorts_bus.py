"""Vertical Shorts cut from the Wheels on the Bus video, with a strong 2-second hook."""
import math, subprocess, wave, sys, os
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw
import bus as B
import song as S

W, H, FPS = 1080, 1920, 30
HERE = S.HERE
BEAT = B.BEAT
# (source_start, beats, label, label_color)
SEGS = [
    (B.PH_START[2][1][0], 4, "BEEP BEEP!", (232, 52, 52)),
    (B.PH_START[0][1][0], 4, "ROUND & ROUND!", (250, 140, 30)),
    (B.PH_START[1][1][0], 4, "SWISH SWISH!", (45, 110, 230)),
    (B.PH_START[3][1][0], 4, "OPEN & SHUT!", (60, 185, 80)),
    (B.PH_START[4][1][0], 4, "RIBBIT!", (60, 185, 80)),
    (B.PH_START[5][1][0], 4, "UP & DOWN!", (150, 75, 200)),
    (B.PH_START[5][4][0], 6, "ALL THROUGH THE TOWN!", (255, 200, 40)),
    (B.T_INTRO + len(B.VERSES) * B.T_VERSE + 0.0, 5, "", None),
]
PRE = 0.12  # start a hair before the phrase so first beat lands cleanly
STARTS = []; acc = 0.0
for s in SEGS:
    STARTS.append(acc); acc += s[1] * BEAT
TOTAL = acc

CROP = (300, 330, 1600, 1075)
SC = W / (CROP[2] - CROP[0]); CH_ = int((CROP[3] - CROP[1]) * SC)
Y0 = 560
def make_canvas():
    c = Image.new("RGB", (W, H)); d = ImageDraw.Draw(c)
    for y in range(Y0 + 5):
        k = y / (Y0 + 5)
        d.line([(0, y), (W, y)], fill=(int(80 + 30 * k), int(170 + 25 * k), int(245 + 5 * k)))
    d.rectangle([0, Y0 + CH_ - 5, W, H], fill=(90, 95, 110))
    return c
CANVAS = make_canvas()

def seg_at(t):
    for i in range(len(SEGS) - 1, -1, -1):
        if t >= STARTS[i]: return i, t - STARTS[i]
    return 0, t

def frame(t):
    i, tl = seg_at(t)
    src_t = SEGS[i][0] - PRE + tl
    full = B.frame(src_t)
    img = CANVAS.copy()
    # punch-in on each cut (+ stronger on hook)
    k = 1 - min(1, tl / (0.35 if i == 0 else 0.2))
    z = 1 + (0.22 if i == 0 else 0.08) * k * k
    sx = sy = 0
    if i == 0:  # shake on beeps
        for b in range(3):
            dt = tl - (PRE + b * BEAT)
            if 0 <= dt < 0.18:
                sx = int(18 * math.sin(dt * 120)); sy = int(10 * math.cos(dt * 140))
    cw, chh = (CROP[2] - CROP[0]) / z, (CROP[3] - CROP[1]) / z
    cx, cy = (CROP[0] + CROP[2]) / 2 - sx, (CROP[1] + CROP[3]) / 2 - sy
    src = full.crop((int(cx - cw / 2), int(cy - chh / 2), int(cx + cw / 2), int(cy + chh / 2))).resize((W, CH_), Image.BILINEAR)
    img.paste(src, (0, Y0))
    d = ImageDraw.Draw(img)
    lab, col = SEGS[i][2], SEGS[i][3]
    if i == 0:
        s = 0.85 + 0.15 * S.pop(tl, 0.25)  # visible from frame 0
        S.big_text(d, (W / 2 + sx, 250 + sy), "BEEP BEEP!", 150, col, s)
        S.big_text(d, (W / 2, 450), "Barsy's bus is here!", 64, (255, 255, 255), max(0.85, S.pop(tl - 0.05, 0.3)))
    elif lab:
        if len(lab) > 16:
            S.big_text(d, (W / 2, 230), "ALL THROUGH", 100, col, S.pop(tl, 0.3))
            S.big_text(d, (W / 2, 360), "THE TOWN!", 100, col, S.pop(tl - 0.1, 0.3))
        else:
            S.big_text(d, (W / 2, 300), lab, 120 if len(lab) < 12 else 100, col, S.pop(tl, 0.3))
    else:
        S.big_text(d, (W / 2, 260), "Full song on", 84, (255, 255, 255), S.pop(tl - 0.6, 0.4))
        S.big_text(d, (W / 2, 380), "our channel!", 84, (255, 220, 60), S.pop(tl - 0.8, 0.4))
    if i == 0 or (i >= 1 and lab):
        S.rainbow_text(d, W / 2, Y0 + CH_ + 120, "Wheels on the Bus", 84)
        S.big_text(d, (W / 2, Y0 + CH_ + 240), "Sing along!", 60, (255, 255, 255))
    return img

def make_audio(src_wav, path):
    with wave.open(src_wav) as w:
        sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64)
    parts = []
    for (st, beats, _, _) in SEGS:
        i0 = int((st - PRE) * sr); n = int(beats * BEAT * sr)
        seg = a[i0:i0 + n].copy()
        if len(seg) < n: seg = np.concatenate([seg, np.zeros(n - len(seg))])
        f = int(0.008 * sr); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
        parts.append(seg)
    out = np.concatenate(parts)
    t = np.arange(len(out)) / sr; out *= np.clip((TOTAL - t) / 0.6, 0, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.clip(out, -32767, 32767).astype(np.int16).tobytes())

def render_chunk(args):
    i0, i1, path = args
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for i in range(i0, i1): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); return path

if __name__ == "__main__":
    OUT = sys.argv[1]; mode = sys.argv[2]
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        ims = [frame(t).resize((270, 480)) for t in ts]
        c = Image.new("RGB", (270 * len(ims), 480), "white")
        for i, im in enumerate(ims): c.paste(im, (i * 270, 0))
        c.save(os.path.join(HERE, "sbus_prev.jpg")); sys.exit()
    wav = os.path.join(HERE, "sbus_audio.wav"); make_audio(os.path.join(HERE, "bus_audio.wav"), wav)
    nf = int(TOTAL * FPS); nproc = 4; step = (nf + nproc - 1) // nproc
    tmp = os.path.join(HERE, "chunks_sb"); os.makedirs(tmp, exist_ok=True)
    jobs = [(k * step, min(nf, (k + 1) * step), os.path.join(tmp, f"c{k}.mp4")) for k in range(nproc)]
    with Pool(nproc) as pool: parts = pool.map(render_chunk, jobs)
    lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    mp4 = os.path.join(OUT, "shorts_wheels_on_the_bus.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], check=True)
    print("done", mp4, TOTAL)
