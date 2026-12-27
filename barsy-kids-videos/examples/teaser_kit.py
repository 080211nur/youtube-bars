"""teaser_kit: turn a scene of a LONG story cartoon (story_kit based: kite.py, cake.py, ...) into a 9:16 Shorts TEASER.

Layout 1080x1920: coloured burst background, big TITLE in the top band, the long video's own frames shown as a
960x1080 crop (scaled 1.125x -> 1080x1215) that pans with the action, then an end card
"<question>  Watch the full cartoon on our channel!" and the standard S.short_sub_end.

    T = Teaser(long_mod, segs=[(t0, t1, cx0, cx1), ...], title="PAPA CAN FLY?!", ...)
    build_audio, frame, TOTAL, MOUTH = T.build_audio, T.frame, T.TOTAL, T.MOUTH   (module-level names for K.main)

segs: long-video times + crop centre x at the start/end of the segment (eased pan);
("wide", cx) = a 1440-wide slice centred at cx, None = the whole 16:9 frame (both over a blurred backdrop).
SUPER HOOK (first 2 s): frame-0 flash + extra zoom punch + double shake, speed lines, optional hook_word burst,
Barsy reaction sticker "WHAT?!" (react_txt) and S.hook_sfx2.
Audio = the long video's own mix (dialogue babble, music, sfx) cut at the same times (short fades) + a hook hit,
a whoosh at every cut, a groove under the end card and the subscribe sfx. The long module's MOUTH is filled
from its own audio so lip-sync still matches. Original material only: everything comes from our own cartoon."""
import math, os, wave
import numpy as np
from PIL import Image, ImageDraw
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
CW = 960; SCL = W / CW; FH = int(1080 * SCL)      # crop 960x1080 -> 1080x1215
Y0 = 400                                          # top of the video window
END_LEN = 3.0                                     # question + "Watch the full cartoon on our channel!"
SUB_LEN = 3.8                                     # S.short_sub_end
FADE = 0.03

def _read_wav(path):
    with wave.open(path, "rb") as w:
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32767
    return a

def slam(d, xy, txt, sz, col, tt):
    """title that slams in (1.14x -> 1x in 0.12 s, visible from frame 0), then pulses gently."""
    if tt < 0: return
    k = 1 + 0.14 * (1 - ease(clamp(tt / 0.12))) + 0.035 * math.sin(tt * 9) * (tt > 0.12)
    B.big_text(d, xy, txt, sz, col, k)

class Teaser:
    def __init__(self, long_mod, segs, title, title_col, bg=((255, 215, 70), (255, 160, 40)), title2=None, title2_col=(255, 255, 255),
                 question="", q_col=(232, 52, 52), hook_zoom=1.35, hook_cx=None, hook_cy=540, chords=("C", "G", "Am", "F"),
                 hook_word=None, hook_col=(232, 52, 52), react_txt="WHAT?!"):
        self.L = long_mod; self.segs = segs; self.title = title; self.title_col = title_col; self.title2 = title2; self.title2_col = title2_col
        self.question = question; self.q_col = q_col; self.hook_zoom = hook_zoom; self.hook_cx = hook_cx; self.hook_cy = hook_cy; self.chords = chords
        self.hook_word = hook_word; self.hook_col = hook_col; self.react_txt = react_txt
        self.starts = []; t = 0.0
        for (a, b, c0, c1) in segs: self.starts.append(t); t += b - a
        self.ENDT = t; self.SUBT = t + END_LEN; self.TOTAL = self.SUBT + SUB_LEN
        self.MOUTH = {}
        self.BG = self._bg(bg)

    # ---------- audio ----------
    def build_audio(self, path):
        lw = path.replace(".wav", "_long.wav")
        self.L.build_audio(lw); self.L.MOUTH.update(B.load_mouth(lw))
        src = _read_wav(lw); SR = K.SR
        mix = B.Mixer(self.TOTAL)
        nf = int(FADE * SR)
        for (a, b, c0, c1), st in zip(self.segs, self.starts):
            seg = src[int(a * SR):int(b * SR)].copy()
            if len(seg) > 2 * nf: seg[:nf] *= np.linspace(0, 1, nf); seg[-nf:] *= np.linspace(1, 0, nf)
            mix.add(st, seg, 1.0)
            if st > 0: mix.add(st - 0.12, S.whoosh(0.3, 0.35, True, seed=int(st * 10)))
        S.hook_sfx2(mix, 0.0)                         # SUPER HOOK sound (hit + whoosh + boing + "wow")
        # end card: groove + chime, then the subscribe sfx
        K.groove(mix, self.ENDT, self.TOTAL, 0.5, list(self.chords), "bouncy", 0.6)
        mix.chime(self.ENDT + 0.1, (523.25, 659.25, 783.99), 0.12); mix.pop(self.ENDT + 1.0, 0.4)
        S.short_sub_sfx(mix, self.SUBT)
        for p in (lw, lw + ".mouth.npz"):
            try: os.remove(p)
            except OSError: pass
        mix.save(path)

    # ---------- visuals ----------
    def _bg(self, cols):
        img = B.rays(W, H, cols[0], cols[1], 22, W / 2, 230).convert("RGB"); d = ImageDraw.Draw(img)
        # little confetti dots in the bottom band
        rnd = np.random.default_rng(3)
        for k in range(28):
            x, y = rnd.uniform(30, W - 30), rnd.uniform(Y0 + FH + 40, H - 40); r = rnd.uniform(8, 16)
            d.ellipse([x - r, y - r, x + r, y + r], fill=B.RAINBOW[k % 6], outline=OUTL, width=3)
        return img

    def _crop(self, im, cx, zoom=1.0, cy=540):
        cw, ch = CW / zoom, 1080 / zoom
        x0 = min(max(cx - cw / 2, 0), 1920 - cw); y0 = min(max(cy - ch / 2, 0), 1080 - ch)
        return im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, FH), Image.LANCZOS)

    def _window(self, img, view, shake=0.0):
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([14 + shake, Y0 - 14, W - 14 + shake, Y0 + FH + 14], radius=26, fill=(255, 255, 255), outline=OUTL, width=8)
        img.paste(view, (int(shake), Y0))
        d.rectangle([shake, Y0, W + shake, Y0 + FH], outline=OUTL, width=6)

    def long_time(self, t):
        for (a, b, c0, c1), st in zip(self.segs, self.starts):
            if t < st + (b - a):
                k = (t - st) / (b - a); return a + (t - st), (c0 if c0 is None or isinstance(c0, tuple) else c0 + (c1 - c0) * ease(k))
        a, b, c0, c1 = self.segs[-1]; return b - 1 / 30, c1

    def frame(self, t):
        img = self.BG.copy(); d = ImageDraw.Draw(img)
        tl, cx = self.long_time(min(t, self.ENDT - 1 / 30))
        view = self.L.frame(tl)
        zoom = 1.0; cy = 540; shake = 0.0
        if t < 1.4:                                   # hook: punch-in that eases out
            k = ease(clamp((t - 0.6) / 0.8)); zoom = self.hook_zoom + (1 - self.hook_zoom) * k
            cx = (self.hook_cx if self.hook_cx is not None else cx) * (1 - k) + cx * k; cy = self.hook_cy * (1 - k) + 540 * k
            zoom *= 1 + 0.16 * math.exp(-t * 8)       # extra punch on frame 0
            shake = 30 * math.exp(-t * 6) * math.sin(t * 60) + (18 * math.exp(-(t - 0.5) * 8) * math.sin(t * 70) if t > 0.5 else 0)
        if cx is None or isinstance(cx, tuple):       # WIDE: a 1440-wide (or whole 1920) slice over a blurred backdrop
            from PIL import ImageFilter
            wc = 960 if cx is None else cx[1]; ww = 1920 if cx is None else 1440
            back = self._crop(view, wc, 1.0).filter(ImageFilter.GaussianBlur(18))
            x0 = int(min(max(wc - ww / 2, 0), 1920 - ww))
            fw = view.crop((x0, 0, x0 + ww, 1080)).resize((W, int(W * 1080 / ww)), Image.LANCZOS)
            back.paste(fw, (0, (FH - fw.height) // 2)); view = back
        else:
            view = self._crop(view, cx, zoom, cy)
        if t >= self.ENDT:                            # freeze + dim the last frame for the end card
            from PIL import ImageEnhance
            view = ImageEnhance.Brightness(view).enhance(0.55)
        if t < 1.2:                                   # SUPER HOOK: flash + speed lines inside the window
            view = S.hook_flash(view, t); S.speed_lines(ImageDraw.Draw(view), t, (0, 0, W, FH), W / 2, FH / 2)
        self._window(img, view, shake); d = ImageDraw.Draw(img)
        if t < 2.2:                                   # SUPER HOOK: exploding word + Barsy's reaction
            if self.hook_word: S.hook_burst(d, W / 2 + 120, Y0 + FH * 0.86, self.hook_word, self.hook_col, t - 0.1, 130)
            img = S.react(img, t - 0.3, 175, H + 10, self.react_txt, 0.44, bub=1.0); d = ImageDraw.Draw(img)
        # top band: title (slams in on frame 0), later the question
        if t < self.ENDT:
            sz = 118 if len(self.title) <= 14 else 100
            if self.title2:
                slam(d, (W / 2, 175), self.title, sz, self.title_col, t)
                slam(d, (W / 2, 310), self.title2, 92, self.title2_col, t - 0.3)
            else:
                slam(d, (W / 2, 235), self.title, sz, self.title_col, t)
        elif t < self.SUBT:
            te = t - self.ENDT
            words = self.question.split(" "); half = (len(words) + 1) // 2
            B.big_text(d, (W / 2, 180), " ".join(words[:half]), 108, self.q_col, pop(te, 0.3))
            B.big_text(d, (W / 2, 310), " ".join(words[half:]), 108, self.q_col, pop(te - 0.1, 0.3))
        if t >= self.ENDT:
            te = t - self.ENDT; y = Y0 + FH / 2 - 30
            for j, (ln, col) in enumerate([("Watch the", (255, 255, 255)), ("FULL CARTOON", (255, 215, 60)), ("on our channel!", (255, 255, 255))]):
                B.big_text(d, (W / 2, y + (j - 1) * 150), ln, 112 if j == 1 else 96, col, pop(te - 0.4 - 0.15 * j, 0.3) * (1 + 0.03 * math.sin(te * 7)))
        if t >= self.SUBT:
            d.rectangle([0, 0, W, Y0 - 16], fill=None)
            img.paste(self.BG.crop((0, 0, W, Y0 - 16)), (0, 0)); d = ImageDraw.Draw(img)
            S.short_sub_end(img, d, W, H, t - self.SUBT)
        return img


def cover_save(img, path):
    """Shorts cover 1080x1920 + a 180x320 preview for the size check."""
    img = B.cinematic(img, vignette=0.06); img.save(path, quality=93)
    img.resize((180, 320), Image.LANCZOS).save(path.replace(".jpg", "_small.png"))
    return path
