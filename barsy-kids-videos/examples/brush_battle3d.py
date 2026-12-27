"""Sugar Bug Battle — 'soft 3D' style: same story/timeline/audio as brush_battle, new rendering (layered volume shading, depth blur, grading)."""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import brush_battle as BB
BV = BB.BV; T = BB.T; B = BB.B

B.SOFT3D = True
B.OUTL = (118, 104, 135)          # softer outlines for characters
W, H = 1920, 1080; CX, CY, S = BB.CX, BB.CY, BB.S
T0, T1, TOTAL = BB.T0, BB.T1, BB.TOTAL

def blank(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))

# backgrounds: blurred (depth of field) + graded, with contact shadows baked in where characters stand
PLAIN3D = B.cinematic(T.bathroom(W, H, None), blur=3.0, vignette=0.0)
_sb = BV.STORY_BG.filter(ImageFilter.GaussianBlur(2.5)).convert("RGB")
B.contact_shadow(_sb, 400, 1000, 300); B.contact_shadow(_sb, 1080, 1010, 250)
BV.STORY_BG = _sb
OUT_BG = B.cinematic(T.bathroom(W, H, None), blur=2.5, vignette=0.0)
_d = ImageDraw.Draw(OUT_BG); T.sink(_d, 1560, 800, 560)
OUT_BG = OUT_BG.filter(ImageFilter.GaussianBlur(2.0))
B.contact_shadow(OUT_BG, 480, 1000, 300); B.contact_shadow(OUT_BG, 980, 1010, 250)

def closeup_layers(t, bugs_fn=None, sparkle=0.0, tongue_clean=False, open_k=1.0, scale=1.0):
    """face + teeth + bugs as separately shaded layers, composited onto the blurred bathroom."""
    img = PLAIN3D.copy()
    face = blank(); teeth = blank(); bugs = blank()
    T.mouth_closeup(face, CX, CY, S * scale, t, [], None, open_k=open_k, sparkle=sparkle, tongue_clean=tongue_clean, teeth_img=teeth)
    # inner mouth depth: darker towards the back
    face = B.soft3d(face, r=60, light=0.3, amb=0.35, gloss=0.10)
    teeth = B.soft3d(teeth, r=12, light=0.45, amb=0.25, gloss=0.35)
    img.paste(face, (0, 0), face); img.paste(teeth, (0, 0), teeth)
    if bugs_fn:
        bugs_fn(ImageDraw.Draw(bugs), bugs)
        bugs = B.soft3d(bugs, r=10, light=0.45, amb=0.25, gloss=0.3)
        img.paste(bugs, (0, 0), bugs)
    return img

def frame(t):
    # ---------------- story (characters auto-shaded, blurred bg) ----------------
    if t < BV.T_CLOSE:
        return B.cinematic(BV.frame(t))
    # ---------------- sugar bugs close-up before the battle ----------------
    if t < T0:
        tl = t - BV.T_CLOSE
        z = 1.0 + 0.25 * (1 - B.ease(tl / 0.5))
        posz = T.bug_positions(S * 1.0)
        def bugs_fn(d, L):
            for k, (x, y, _) in enumerate(posz): T.bug(d, CX + x, CY + y * (min(1, tl / 0.3) * 0.7 + 0.3), S * 1.05, t, k)
        img = closeup_layers(t, bugs_fn, open_k=min(1, tl / 0.3) * 0.7 + 0.3)
        if z > 1.001: img = B.zoom(img, z, CX, CY)
        d = ImageDraw.Draw(img)
        if tl < 2.4: B.big_text(d, (960, 120), "SUGAR BUGS!", 140, (150, 75, 200), B.pop(tl - 0.2, 0.25))
        elif t < BV.T_YT: B.big_text(d, (960, 120), "EWW! Let's brush them away!", 84, (232, 52, 52), B.pop(tl - 2.4, 0.3))
        else:
            B.big_text(d, (960, 110), "YOUR TURN! Grab your toothbrush!", 76, (60, 185, 80), B.pop(t - BV.T_YT, 0.3))
            B.big_text(d, (960, 200), "2-minute timer", 64, (255, 255, 255), B.pop(t - BV.T_YT - 0.4, 0.3))
        return B.cinematic(img)
    # ---------------- outro ----------------
    if t >= T1:
        te = t - T1
        if te < 3.4:
            img = closeup_layers(t, None, sparkle=1.0, tongue_clean=True)
            d = ImageDraw.Draw(img)
            B.rainbow_text(d, 960, 110, "ALL CLEAN!", 150, B.pop(te, 0.3))
            for j in range(10):
                a = j * 0.628 + te * 1.4
                B.star(d, 960 + 760 * math.cos(a), 560 + 420 * math.sin(a), 26, B.RAINBOW[j % 6])
            return B.cinematic(img)
        img = OUT_BG.copy()
        B.put(img, "papa", 1.0, 480, 1000, arm=150, arm_l=-150, laugh=True)
        B.put(img, "kid", 0.85, 980, 1010 - abs(math.sin(te * 7)) * 30, mirror=True, arm=160, arm_l=-160, laugh=True)
        k = B.ease((te - 3.4) / 0.6); fx = 1980 - 520 * k
        fl = B.frog_img(1.0); img.paste(fl, (int(fx - fl.width / 2), int(820 - abs(math.sin(te * 6)) * 30 - fl.height / 2)), fl)
        bl = blank(); T.toothbrush(bl, fx - 120, 760, 0.35, 25, (60, 185, 80)); bl = B.soft3d(bl, r=6); img.paste(bl, (0, 0), bl)
        d = ImageDraw.Draw(img)
        if te > 4.0: B.bubble(d, 1460, 470, "Froggy has no teeth!", (60, 185, 80), B.pop(te - 4.0, 0.3) * 0.9)
        B.rainbow_text(d, 960, 110, "Great job brushing!", 100, B.pop(te - 3.4, 0.4))
        B.subscribe_button(d, 960, 240, B.pop(te - 5.0, 0.4))
        return B.cinematic(img)
    # ---------------- the battle ----------------
    lv, tl = BB.level_at(t); name, kind, n = BB.LEVELS[lv]
    boss_lv = kind == "boss"
    sparkle = 1.0 if (boss_lv and t >= BB.T_BOSS_GONE) else 0.0
    mine = [(p, k) for (p, l, k) in BB.POPS if l == lv]
    fx_after = []   # flat effects drawn after shading (pops, bubbles)

    def bugs_fn(d, L):
        if not boss_lv:
            for (p, k) in mine:
                x, y = BB.bug_xy(lv, k, t)
                if t < p and tl > 0.8:
                    if kind == "skate": B.sugar_cube(d, CX + x, CY + y + 34 * S, 56 * S, 0.15 * math.sin(t * 6))
                    T.bug(d, CX + x, CY + y, S * 1.05, t, k + lv * 3, scared=(p - t) < 0.5)
                elif t >= p and t - p < 0.5:
                    fx_after.append(("pop", x, y, p))
        else:
            hits = [p for (p, k) in mine]; hp = 1 - sum(1 for p in hits if p <= t) / len(hits)
            hurt = any(0 <= t - p < 0.15 for p in hits)
            if t < BB.T_WAVE + 0.3:
                bx, by = CX, CY - 10
                if tl < 1.6: by += 400 * (1 - B.ease((tl - 0.5) / 1.0))
                BB.boss(d, bx + (16 * math.sin(t * 60) if hurt else 0), by, 1.0, t, max(hp, 0.0), hurt)
                for p in hits:
                    if 0 <= t - p < 0.45: fx_after.append(("hit", bx, by, p))
                if 1.6 < tl < 3.0: fx_after.append(("hoho", bx, by, 0))
            elif t < BB.T_BOSS_GONE + 1.5:
                q = max(0, min(1, (t - BB.T_WAVE - 0.3) / 1.3))
                if q < 1: BB.boss(d, CX + 900 * q, CY - 40 - 200 * math.sin(math.pi * q), 0.7, t, 0.0, False)

    img = closeup_layers(t, bugs_fn, sparkle=sparkle, tongue_clean=lv >= 6)
    d = ImageDraw.Draw(img)
    for kind_, x, y, p in fx_after:
        if kind_ == "pop":
            T.pop_fx(d, CX + x, CY + y, S * 1.2, (t - p) / 0.5)
            B.bubble(d, CX + x + (70 if x < 0 else -70), CY + y - 90, "POP!", (232, 52, 52), B.pop(t - p, 0.15) * 0.6)
        elif kind_ == "hit": B.bubble(d, x + 260, y - 160, "HIT!", (232, 52, 52), B.pop(t - p, 0.15) * 0.9)
        elif kind_ == "hoho": B.bubble(d, x - 300, y - 200, "HO HO HO!", (150, 75, 200), 0.85)
    if not boss_lv:
        if kind == "run" and tl > 2.0 and any(t < p for (p, k) in mine): B.bubble(d, CX, 120, "Come back!", (250, 140, 30), 0.8)
        if kind == "slide" and tl > 2.0 and any(t < p for (p, k) in mine) and (tl % 2.4) < 1.0: B.bubble(d, CX + 260, CY + 60, "Wheee!", (45, 110, 230), 0.7)
        if kind == "dizzy":
            for (p, k) in mine:
                if t < p and tl > 0.8:
                    x, y = BB.bug_xy(lv, k, t)
                    for j in range(3):
                        a = t * 6 + j * 2.1; B.star(d, CX + x + 40 * math.cos(a), CY + y - 50 + 12 * math.sin(a), 9, (255, 230, 120))
    else:
        if BB.T_WAVE <= t < BB.T_WAVE + 1.8:
            wl = blank(); wd = ImageDraw.Draw(wl)
            q = (t - BB.T_WAVE) / 1.8; wx = 200 + 3200 * q; top = CY - 260
            pts = [(wx - 1500, CY + 420)] + [(wx - 1500 + i * 75, top + 60 * math.sin(i * 0.8 + t * 9)) for i in range(21)] + [(wx + 90, top - 20), (wx + 170, top + 90), (wx + 150, top + 260), (wx + 80, CY + 420)]
            wd.polygon(pts, fill=(110, 190, 250)); wd.line(pts[1:-1], fill=(255, 255, 255), width=14)
            wl = B.soft3d(wl, r=40, light=0.4, amb=0.3, gloss=0.35); img.paste(wl, (0, 0), wl); d = ImageDraw.Draw(img)
            rnd = random.Random(int(t * 20))
            for j in range(14):
                x = wx - rnd.uniform(0, 1400); y = top + rnd.uniform(-60, 40); r = rnd.uniform(10, 26)
                d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255))
            B.big_text(d, (CX, 160), "RINSE!", 150, (45, 110, 230), B.pop(t - BB.T_WAVE, 0.25))
        if BB.T_BOSS_GONE - 0.6 < t < BB.T_BOSS_GONE + 1.5:
            B.bubble(d, CX - 380, 160, "Bye bye, sugar bugs!", (60, 185, 80), B.pop(t - BB.T_BOSS_GONE + 0.6, 0.3) * 0.9)
        if t >= BB.T_BOSS_GONE + 1.5: B.rainbow_text(d, CX, 150, "YOU WIN!", 150, B.pop(t - BB.T_BOSS_GONE - 1.5, 0.3))
    # foam + brush (shaded layer)
    hb = BB.brush_head(t, lv, tl) if tl > 1.6 else None
    if hb:
        hx, hy = CX + hb[0], CY + hb[1]
        bl = blank(); bd = ImageDraw.Draw(bl)
        T.foam(bd, hx, hy, S, max(0, min(1, (t - T0) / 25.0)), t, lv)
        BV.brush_between(bl, (hx, hy), (hx + 430, hy + 260), 0.95, paste=False)
        bl = B.soft3d(bl, r=10, light=0.45, amb=0.2, gloss=0.35); img.paste(bl, (0, 0), bl)
        d = ImageDraw.Draw(img)
    # level banner
    if tl < 2.0:
        s_ = B.pop(tl, 0.3) * (1 - B.ease((tl - 1.6) / 0.4))
        if s_ > 0.03:
            pl = blank(); pd = ImageDraw.Draw(pl)
            pd.rounded_rectangle([CX - 560 * s_, 380 - 120 * s_, CX + 560 * s_, 380 + 120 * s_], radius=int(50 * s_ + 1), fill=(255, 255, 255), outline=(118, 104, 135), width=8)
            pl = B.soft3d(pl, r=18, gloss=0.2); img.paste(pl, (0, 0), pl); d = ImageDraw.Draw(img)
            B.big_text(d, (CX, 330), f"LEVEL {lv + 1}", 90, B.RAINBOW[lv % 6], s_)
            B.big_text(d, (CX, 430), name, 64 if len(name) < 14 else 52, (70, 62, 90), s_)
        if tl < 0.15: img = B.flash(img, 1 - tl / 0.15); d = ImageDraw.Draw(img)
    # HUD (shaded pills) — counter, combo, timer, coach, pip, karaoke
    hud = blank(); hd = ImageDraw.Draw(hud)
    hd.rounded_rectangle([40, 30, 560, 110], radius=40, fill=(255, 255, 255), outline=(118, 104, 135), width=5)
    cx_, cy_, r_ = 1790, 120, 90
    hd.ellipse([cx_ - r_, cy_ - r_, cx_ + r_, cy_ + r_], fill=(255, 255, 255), outline=(118, 104, 135), width=6)
    hud = B.soft3d(hud, r=14, gloss=0.25); img.paste(hud, (0, 0), hud); d = ImageDraw.Draw(img)
    B.star(d, 95, 70, 28, (255, 215, 60))
    d.text((330, 70), f"Bugs popped: {BB.popped_count(t)}", font=B.font(48), fill=(150, 75, 200), anchor="mm")
    if BB.combo_at(t): B.big_text(d, (300, 180), "COMBO!", 80, (250, 140, 30), 1.0)
    left = max(0.0, T1 - t); frac = left / 120.0
    col = (60, 185, 80) if frac > 0.5 else ((250, 200, 40) if frac > 0.2 else (232, 52, 52))
    d.arc([cx_ - r_ + 12, cy_ - r_ + 12, cx_ + r_ - 12, cy_ + r_ - 12], -90, -90 + 360 * frac, fill=col, width=18)
    d.text((cx_, cy_), f"{int(left) // 60}:{int(left) % 60:02d}", font=B.font(58), fill=(70, 62, 90), anchor="mm")
    fl = B.frog_img(0.75, 0); fy = 860 - abs(math.sin(t * 5)) * 25
    B.contact_shadow(img, 190, 935, 110, strength=70)
    img.paste(fl, (int(190 - fl.width / 2), int(fy - fl.height / 2)), fl); d = ImageDraw.Draw(img)
    if 4.0 < tl < 6.2 or 10.0 < tl < 12.0:
        B.bubble(d, 260, 700, BB.COACH_LINES[(lv * 2 + (tl > 9)) % len(BB.COACH_LINES)], (60, 185, 80), 0.6)
    BB.pip(img, t, lv, tl); d = ImageDraw.Draw(img)
    notes_v = [n_ for n_ in BV.NOTES if n_["v"] == lv]
    started = [n_ for n_ in notes_v if n_["t"] <= t + 0.1]
    li = started[-1]["line"] if started else 0
    notes = [n_ for n_ in notes_v if n_["line"] == li]
    B.karaoke_line(d, W, 1025, [n_["tok"] for n_ in notes], [n_["t"] for n_ in notes], t, hi=B.RAINBOW[lv % 6], size=50, max_w=1100)
    return B.cinematic(img)

def thumbnail(path):
    img = frame(T0 + BB.BOSS_LV * BB.VLEN + 4.0)
    d = ImageDraw.Draw(img)
    B.rainbow_text(d, CX, 205, "SUGAR BUG BATTLE!", 140)
    img.resize((1280, 720), Image.LANCZOS).save(path, quality=92)

if __name__ == "__main__":
    out, mode = sys.argv[1], sys.argv[2]
    here = os.path.dirname(os.path.abspath(__file__))
    wav = os.path.join(here, "battle_audio2.wav")
    if not os.path.exists(wav + ".mouth.npz"): BB.build_audio(wav)
    m = B.load_mouth(wav); BB.MOUTH.update(m); BV.MOUTH.update(m)
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        ims = [frame(x).resize((640, 360)) for x in ts]
        c = Image.new("RGB", (1280, 360 * ((len(ims) + 1) // 2)), "white")
        for i, im in enumerate(ims): c.paste(im, ((i % 2) * 640, (i // 2) * 360))
        c.save(os.path.join(here, "b3d_prev.jpg"))
    else:
        B.render_video(frame, TOTAL, wav, os.path.join(out, "sugar_bug_battle_3d.mp4"), size=(W, H), tmp_dir=os.path.join(here, ".chunks_b3d"))
        thumbnail(os.path.join(out, "thumbnail_sugar_battle_3d.jpg"))
        print("done", TOTAL)
