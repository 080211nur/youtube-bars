"""Vertical Shorts v2: Chill walk -> DANCE TIME! with twists and a funny ending."""
import math, random, subprocess, wave, sys, os
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw
import song as S
import kids_colors_en as KC
import peace as P

W, H, FPS = 1080, 1920, 30
HERE = S.HERE; OUTL = S.OUTL
BPM = 120; BEAT = 60 / BPM
T_CALM, T_TWIST, T_GO = 1.6, 2.0, 2.4
T_DROP = 6.0
DANCE_BEATS = 14
T_END = T_DROP + DANCE_BEATS * BEAT          # 13.0
TOTAL = T_END + 3.4

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)

def frog_img(scale, rot=0.0):
    L = Image.new("RGBA", (int(320 * scale) + 4, int(320 * scale) + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    KC.obj(d, "frog", L.width / 2, L.height / 2 + 20 * scale, scale, (60, 185, 80))
    return L.rotate(rot, resample=Image.BICUBIC) if abs(rot) > 0.5 else L

def paste_c(img, L, x, y):
    img.paste(L, (int(x - L.width / 2), int(y - L.height / 2)), L)

def disco(img, t, strength=1.0):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for j in range(6):
        a = math.pi / 2 + 0.9 * math.sin(t * 1.7 + j * 1.05)
        c = S.RAINBOW[j % 6]
        x0, y0 = W / 2 + (j - 2.5) * 120, -40
        L = 2300
        p1 = (x0 + L * math.cos(a - 0.09), y0 + L * math.sin(a - 0.09)); p2 = (x0 + L * math.cos(a + 0.09), y0 + L * math.sin(a + 0.09))
        d.polygon([(x0, y0), p1, p2], fill=c + (int(70 * strength),))
    for j in range(14):  # sparkles
        x = (j * 137 + t * 90) % W; y = (j * 311 + t * 40) % 1100 + 100
        r = 6 + 5 * math.sin(t * 8 + j)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, int(200 * strength)))
    img.paste(ov, (0, 0), ov)

def flash(img, k):
    if k <= 0: return img
    return Image.blend(img, Image.new("RGB", (W, H), (255, 255, 255)), clamp(k))

def shake_xy(t, t0, dur=0.3, amp=22):
    dt = t - t0
    if 0 <= dt < dur:
        a = amp * (1 - dt / dur); return int(a * math.sin(dt * 90)), int(a * 0.6 * math.cos(dt * 110))
    return 0, 0

def shift(img, dx, dy):
    if dx == 0 and dy == 0: return img
    out = Image.new("RGB", (W, H), (240, 240, 240)); out.paste(img, (dx, dy)); return out

def group(img, t, g, kid_kw, papa_kw, jump=0.0, tilt=0.0, frog_xy=None, frog_rot=0.0, star_rot=0.0, papa_y=0.0):
    d = ImageDraw.Draw(img)
    feet = 1250 + 640 * (g - 0.5) / 0.5
    P.star_char(d, 540 + 360 * g, feet - 900 * g - jump * g, 120 * g, star_rot)
    P.put(img, "papa", 1.05 * g, 600 + 20 * g, feet - 40 * g - jump * 0.6 * g - papa_y, tilt=-tilt, **papa_kw)
    fx, fy = frog_xy if frog_xy else (540 + 380 * g, feet - 120 * g)
    paste_c(img, frog_img(1.1 * g, frog_rot), fx, fy - 20 * g)
    P.put(img, "kid", 0.82 * g, 540 - 260 * g, feet + 30 * g - jump * g, mirror=True, tilt=tilt, **kid_kw)
    return feet

def caption(d, txt, size, col, s, y=320):
    S.big_text(d, (W / 2, y), txt, size, col, s)

def frame(t):
    # ---------- calm hook ----------
    if t < T_GO:
        img = P.BG.copy(); P.fog_layer(img, t, 820)
        opened = t >= T_CALM
        grin = t >= T_TWIST
        z = 1 + 0.03 * min(t, T_CALM) + (0.12 * ease((t - T_TWIST) / 0.15) if grin else 0)
        kw = dict(mirror=True, left_front=True)
        if not opened:
            kw.update(arm=-62, arm_l=62, blink=True)
        elif not grin:
            kw.update(arm=-62, arm_l=62, eyes="half", look=(-14, 0))
        else:
            kw.update(arm=150, arm_l=-150, laugh=False, mouth=0.9, brows=1, look=(0, 0))
        P.put(img, "kid", 1.75 * z, 540, 2050 + (60 if grin else 0), **kw)
        d = ImageDraw.Draw(img)
        if not opened:
            for j in range(8):
                a = j * 0.785 + t * 0.8
                S.star(d, 540 + 470 * math.cos(a), 900 + 280 * math.sin(a), 14 + 6 * math.sin(t * 4 + j), (255, 240, 150))
            caption(d, "inner peace...", 110, (255, 255, 255), max(0.9, S.pop(t, 0.3)))
            caption(d, "Shhh...", 70, (200, 230, 255), max(0.85, S.pop(t - 0.5, 0.4)), 460)
        elif not grin:
            caption(d, "...?", 160, (255, 255, 255), S.pop(t - T_CALM, 0.25))
        else:
            disco(img, t, 0.6); d = ImageDraw.Draw(img)
            caption(d, "LET'S GO!", 150, (255, 220, 60), S.pop(t - T_TWIST, 0.25))
            img = flash(img, 1 - (t - T_TWIST) / 0.15)
            img = shift(img, *shake_xy(t, T_TWIST))
        return img
    # ---------- cool walk ----------
    if t < T_DROP:
        tw = t - T_GO
        g = 0.5 + 0.44 * ease(tw / (T_DROP - T_GO))
        b = t / BEAT
        bob = abs(math.sin(math.pi * b)) * 16
        step = math.sin(math.pi * b)
        kid = dict(arm=25 + 40 * step, arm_l=-25 + 40 * step, mouth=0.0, look=(0, 0), brows=1)
        papa = dict(arm=25 - 40 * step, arm_l=-25 - 40 * step, brows=1)
        img = P.BG.copy(); P.fog_layer(img, t, 820)
        feet = 1250 + 640 * (g - 0.5) / 0.5
        # frog lagging behind, hopping to catch up
        catch = ease((tw - 1.2) / 2.2)
        fx = 540 + 380 * g; fy_base = feet - 120 * g - (1 - catch) * 260 * g
        hop = abs(math.sin(t * 9)) * 90 * g
        group(img, t, g, kid, papa, jump=bob, tilt=4 * step, frog_xy=(fx, fy_base - hop), star_rot=0.3 * math.sin(t * 3))
        d = ImageDraw.Draw(img)
        caption(d, "Chill walk", 120, (255, 255, 255), S.pop(tw, 0.35))
        if 1.3 < tw < 3.2:
            S.big_text(d, (fx + 40, fy_base - hop - 170 * g), "wait for me!", 64, (60, 185, 80), S.pop(tw - 1.3, 0.3))
        if tw > T_DROP - T_GO - 0.8:  # riser: anticipation zoom
            k = (tw - (T_DROP - T_GO - 0.8)) / 0.8
            z = 1 + 0.08 * k; nw, nh = W / z, H / z
            img = img.crop((int((W - nw) / 2), int((H - nh) / 2), int((W + nw) / 2), int((H + nh) / 2))).resize((W, H), Image.BILINEAR)
            d = ImageDraw.Draw(img)
            caption(d, "3... 2... 1...", 90, (255, 220, 60), S.pop(tw - (T_DROP - T_GO - 0.8), 0.2), 470)
        return img
    # ---------- DANCE TIME ----------
    if t < T_END:
        td = t - T_DROP; b = int(td / BEAT); k = (td % BEAT) / BEAT
        img = P.BG.copy(); P.fog_layer(img, t, 820)
        img = Image.blend(img, Image.new("RGB", (W, H), (40, 20, 90)), 0.35)
        disco(img, t)
        seg = b // 2
        punch = 1 - ease(k / 0.35) if b % 2 == 0 else 0
        if seg == 1:   # Papa solo
            P.put(img, "papa", 1.75, 560, 2000 - 30 * abs(math.sin(math.pi * td / BEAT)), tilt=10 * math.sin(math.pi * td / BEAT),
                  arm=120 + 30 * math.sin(td * 10), arm_l=-120 - 30 * math.sin(td * 10), laugh=True)
            d = ImageDraw.Draw(img); caption(d, "PAPA!", 150, (45, 110, 230), S.pop(td - 2 * BEAT, 0.25))
        elif seg == 2:  # Frog spin
            paste_c(img, frog_img(3.0, (td - 4 * BEAT) * 720), 540, 1150)
            d = ImageDraw.Draw(img); caption(d, "FROGGY!", 150, (60, 185, 80), S.pop(td - 4 * BEAT, 0.25))
        elif seg == 3:  # Star spin
            d = ImageDraw.Draw(img); P.star_char(d, 540, 1100, 380, (td - 6 * BEAT) * 8)
            caption(d, "STAR!", 150, (255, 200, 40), S.pop(td - 6 * BEAT, 0.25))
        elif seg == 4:  # Barsy jump
            j = 260 * math.sin(math.pi * clamp(k))
            P.put(img, "kid", 1.7, 540, 2050 - j, mirror=True, arm=160, arm_l=-160, laugh=True)
            d = ImageDraw.Draw(img); caption(d, "BARSY!", 150, (250, 140, 30), S.pop(td - 8 * BEAT, 0.25))
        else:          # group moves
            mv = {0: "up", 5: "clap", 6: "jump"}[seg]
            jump = 0.0; tilt = 0.0
            if mv == "up": kw = dict(arm=150 + 12 * math.sin(td * 12), arm_l=-150 - 12 * math.sin(td * 12), laugh=True); lab = "DANCE TIME!"
            elif mv == "clap": kw = dict(arm=-62 if k < 0.3 else 35, arm_l=62 if k < 0.3 else -35, left_front=True, laugh=True); lab = "CLAP! CLAP!"
            else: kw = dict(arm=160, arm_l=-160, laugh=True); jump = 150 * math.sin(math.pi * k); lab = "JUMP!"
            group(img, t, 0.96, kw, dict(kw), jump=jump, tilt=tilt, frog_rot=(td * 360 if mv == "up" else 0), star_rot=td * 4)
            d = ImageDraw.Draw(img); caption(d, lab, 140 if len(lab) < 10 else 120, S.RAINBOW[b % 6], S.pop(k * BEAT if b % 2 == 0 else BEAT, 0.25))
        if punch > 0.01:
            z = 1 + 0.07 * punch; nw, nh = W / z, H / z
            img = img.crop((int((W - nw) / 2), int((H - nh) / 2), int((W + nw) / 2), int((H + nh) / 2))).resize((W, H), Image.BILINEAR)
        if td < 0.2: img = flash(img, 1 - td / 0.2)
        img = shift(img, *shake_xy(t, T_DROP, 0.4, 28))
        return img
    # ---------- funny ending: frog lands on Papa's head ----------
    te = t - T_END
    img = P.BG.copy(); P.fog_layer(img, t, 820)
    g = 0.96; feet = 1250 + 640 * (g - 0.5) / 0.5
    papa_head = (600 + 20 * g, feet - 40 * g - (900 - 175) * 1.05 * g)
    start = (540 + 380 * g, feet - 120 * g)
    landed = te >= 1.1
    if te < 1.1:
        k = te / 1.1
        fx = start[0] + (papa_head[0] - start[0]) * k
        fy = start[1] + (papa_head[1] - 60 - start[1]) * k - 900 * math.sin(math.pi * k) * 0.9
        frog = (fx, fy); frot = te * 540
        papa_kw = dict(arm=150, arm_l=-150, laugh=True); kid_kw = dict(arm=150, arm_l=-150, laugh=True)
    else:
        sq = 1 - 0.25 * max(0, 1 - (te - 1.1) / 0.2)
        frog = (papa_head[0], papa_head[1] - 60 * sq); frot = 0
        surprised = te < 1.9
        papa_kw = dict(arm=25, arm_l=-28, brows=1, mouth=0.8, look=(0, -14)) if surprised else dict(arm=150, arm_l=-150, laugh=True)
        kid_kw = dict(arm=-62, arm_l=62, left_front=True, laugh=True) if te < 2.4 else dict(arm=150, arm_l=-150, laugh=True)
    d = ImageDraw.Draw(img)
    P.star_char(d, 540 + 360 * g, feet - 900 * g, 120 * g, 0.2 * math.sin(te * 6))
    P.put(img, "papa", 1.05 * g, 600 + 20 * g, feet - 40 * g, **papa_kw)
    paste_c(img, frog_img(1.1 * g, frot), frog[0], frog[1])
    P.put(img, "kid", 0.82 * g, 540 - 260 * g, feet + 30 * g - (abs(math.sin(te * 7)) * 30 if landed and te > 1.9 else 0), mirror=True, **kid_kw)
    d = ImageDraw.Draw(img)
    if not landed:
        caption(d, "Super JUMP!", 120, (60, 185, 80), S.pop(te, 0.25))
    elif te < 1.9:
        caption(d, "PLOP!", 160, (60, 185, 80), S.pop(te - 1.1, 0.2))
        img = shift(img, *shake_xy(t, T_END + 1.1, 0.25, 16))
    else:
        d = ImageDraw.Draw(img)
        caption(d, "Ha ha ha!", 140, (255, 220, 60), S.pop(te - 1.9, 0.3), 280)
        sp = S.pop(te - 2.4, 0.3)
        if sp > 0.05:
            f = S.font(70 * sp); txt = "SUBSCRIBE"
            bb = d.textbbox((W / 2, 450), txt, font=f, anchor="mm")
            d.rounded_rectangle([bb[0] - 40, bb[1] - 26, bb[2] + 40, bb[3] + 26], radius=int(40 * sp), fill=(230, 30, 40), outline=(255, 255, 255), width=8)
            d.text((W / 2, 450), txt, font=f, fill=(255, 255, 255), anchor="mm")
    return img

# ---------- audio ----------
SR = 44100
def make_audio(path):
    n = int(TOTAL * SR) + SR; out = np.zeros(n)
    def seg(st, dur):
        i0 = int(st * SR); L = max(0, min(int(dur * SR), n - i0)); return i0, L, np.arange(L) / SR
    def add(st, sig):
        i0 = int(st * SR); L = min(len(sig), n - i0); out[i0:i0 + L] += sig[:L]
    def flute(st, f, dur, amp):
        i0, L, tt = seg(st, dur)
        vib = 1 + 0.006 * np.sin(2 * np.pi * 5.5 * tt); ph = 2 * np.pi * np.cumsum(f * vib) / SR
        w = np.sin(ph) + 0.25 * np.sin(2 * ph); e = np.minimum(1, tt / 0.08) * np.minimum(1, (dur - tt) / 0.12)
        out[i0:i0 + L] += amp * w * e
    def kick(st, amp=0.7):
        i0, L, tt = seg(st, 0.3); out[i0:i0 + L] += amp * np.sin(2 * np.pi * np.cumsum(130 * np.exp(-tt * 25) + 42) / SR) * np.exp(-tt * 11)
    def snare(st, amp=0.3):
        i0, L, tt = seg(st, 0.18); out[i0:i0 + L] += amp * np.random.randn(L) * np.exp(-tt * 22) + amp * 0.5 * np.sin(2 * np.pi * 190 * tt) * np.exp(-tt * 30)
    def hat(st, amp=0.08):
        i0, L, tt = seg(st, 0.05); out[i0:i0 + L] += amp * np.diff(np.random.randn(L + 1)) * np.exp(-tt * 80)
    def bass(st, f, dur, amp=0.4):
        i0, L, tt = seg(st, dur); out[i0:i0 + L] += amp * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sign(np.sin(2 * np.pi * f * tt))) * np.minimum(1, tt / 0.01) * np.exp(-tt * 3)
    def stab(st, fs, amp=0.08):
        i0, L, tt = seg(st, 0.25)
        w = sum(np.sign(np.sin(2 * np.pi * f * tt)) for f in fs) / len(fs)
        out[i0:i0 + L] += amp * w * np.exp(-tt * 12)
    def bell(st, f, amp):
        i0, L, tt = seg(st, 1.2); out[i0:i0 + L] += amp * (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(2 * np.pi * f * 2.76 * tt)) * np.exp(-tt * 3)
    # gong + calm flute
    i0, L, tt = seg(0.0, 2.0)
    out[i0:i0 + L] += 0.35 * sum(np.sin(2 * np.pi * f * tt) * a for f, a in [(98, 1), (147.3, .6), (211, .5), (289, .35)]) * np.exp(-tt * 1.3)
    for k, (f, d_) in enumerate([(659.25, .4), (783.99, .4), (880.0, .7)]): flute(0.2 + k * 0.42, f, d_, 0.1)
    # record scratch
    i0, L, tt = seg(T_CALM, 0.35)
    f = 300 + 900 * np.sin(np.pi * tt / 0.35) ** 2
    out[i0:i0 + L] *= 0.1
    out[i0:i0 + L] += 0.35 * np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.5 + 0.5 * np.random.randn(L) * 0.3) * np.exp(-tt * 3)
    # "LET'S GO" hit
    kick(T_TWIST, 0.9); snare(T_TWIST, 0.4)
    for j, f in enumerate([523.25, 659.25, 783.99]): bell(T_TWIST + j * 0.03, f, 0.08)
    # cool walk groove
    roots = [110.0, 110.0, 130.81, 146.83]
    b = 0
    while T_GO + b * BEAT < T_DROP - 0.01:
        st = T_GO + b * BEAT
        if b % 2 == 0: kick(st, 0.6)
        else: snare(st, 0.28)
        hat(st + BEAT / 2)
        bass(st, roots[(b // 2) % 4], BEAT * 0.9, 0.35)
        b += 1
    for k, (fn, d_) in enumerate([(880.0, 1), (783.99, .5), (659.25, .5), (587.33, 1), (659.25, 1)]):
        flute(T_GO + 0.25 + sum([1, .5, .5, 1, 1][:k]) * BEAT, fn, d_ * BEAT * 0.95, 0.09)
    # riser + snare roll before drop
    i0, L, tt = seg(T_DROP - 1.0, 1.0)
    nz = np.random.randn(L); out[i0:i0 + L] += 0.25 * nz * (tt / 1.0) ** 2
    for k in range(16): snare(T_DROP - 1.0 + k * (1.0 / 16), 0.08 + 0.2 * k / 16)
    # DROP groove
    chords = [[220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [196.0, 246.94, 293.66], [220.0, 261.63, 329.63]]
    for b in range(DANCE_BEATS):
        st = T_DROP + b * BEAT; ch = chords[(b // 2) % 4]
        kick(st, 0.85 if b == 0 else 0.7)
        if b % 2 == 1: snare(st, 0.32)
        hat(st + BEAT / 2, 0.1); hat(st + BEAT / 4, 0.05)
        bass(st, ch[0] / 2, BEAT * 0.8, 0.4)
        stab(st + BEAT / 2, [f * 2 for f in ch], 0.07)
        if b % 2 == 0: bell(st, ch[2] * 4, 0.05)
    # spin / jump fx
    for bb in (4, 5):  # frog spin whoosh
        i0, L, tt = seg(T_DROP + bb * BEAT, BEAT); out[i0:i0 + L] += 0.12 * np.convolve(np.random.randn(L), np.ones(8) / 8, mode="same") * np.sin(np.pi * tt / BEAT)
    for bb in (8, 9, 12, 13):
        i0, L, tt = seg(T_DROP + bb * BEAT, 0.4); out[i0:i0 + L] += 0.2 * np.sin(2 * np.pi * np.cumsum(250 + 700 * tt) / SR) * np.exp(-tt * 5)
    # ending: super jump whistle, plop, tada
    i0, L, tt = seg(T_END, 1.1); out[i0:i0 + L] += 0.18 * np.sin(2 * np.pi * np.cumsum(500 + 900 * np.sin(np.pi * tt / 1.1)) / SR)
    i0, L, tt = seg(T_END + 1.1, 0.25); out[i0:i0 + L] += 0.5 * np.sin(2 * np.pi * np.cumsum(420 * np.exp(-tt * 14) + 80) / SR) * np.exp(-tt * 12)
    for j, f in enumerate([523.25, 659.25, 783.99, 1046.5]): bell(T_END + 1.9 + j * 0.07, f, 0.11)
    for b in range(4):
        st = T_END + 1.9 + b * BEAT; kick(st, 0.5); hat(st + BEAT / 2)
    out = out[:int(TOTAL * SR)]
    t = np.arange(len(out)) / SR; out *= np.clip((TOTAL - t) / 0.6, 0, 1)
    out = out / np.max(np.abs(out)) * 0.9
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())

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
        ims = [frame(t).resize((216, 384)) for t in ts]
        c = Image.new("RGB", (216 * len(ims), 384), "white")
        for i, im in enumerate(ims): c.paste(im, (i * 216, 0))
        c.save(os.path.join(HERE, "peace2_prev.jpg")); sys.exit()
    wav = os.path.join(HERE, "peace2_audio.wav"); make_audio(wav)
    nf = int(TOTAL * FPS); nproc = 4; step = (nf + nproc - 1) // nproc
    tmp = os.path.join(HERE, "chunks_p2"); os.makedirs(tmp, exist_ok=True)
    jobs = [(k * step, min(nf, (k + 1) * step), os.path.join(tmp, f"c{k}.mp4")) for k in range(nproc)]
    with Pool(nproc) as pool: parts = pool.map(render_chunk, jobs)
    lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    mp4 = os.path.join(OUT, "shorts_chill_walk_v2.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], check=True)
    print("done", mp4, TOTAL)
