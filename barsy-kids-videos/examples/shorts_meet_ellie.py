"""Shorts 9:16 teaser of "Papa's Bouncy Castle! (Meet Ellie the Elephant)" (bounce.py): WHO'S THAT?! — Ellie jumps over
the fence (hook) -> rewind: a blue trunk pokes over the fence "TOOT-TOOT!" -> "Hello! I'm Ellie!" + name card -> 1-2-3 BLOW:
the flat bouncy castle stands up TA-DAA! -> Ellie's SUPER bounce. Cliffhanger "Can YOU go TOOT-TOOT like Ellie?".
HOOK (first 2 s): punch-in on Ellie's jump + title slam."""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import bounce as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H
ELC = (60, 140, 215)

T = TK.Teaser(LONG, [(223.0, 225.4, 1350, 1250), (219.0, 222.4, ("wide", 1100), ("wide", 1100)), (225.6, 230.6, ("wide", 960), ("wide", 960)),
                     (261.4, 268.8, ("wide", 1100), ("wide", 1100)), (284.0, 288.8, 1150, 1150)],
              "WHO'S THAT?!", ELC, bg=((200, 235, 255), ELC), title2="Meet Ellie!",
              question="Can YOU go TOOT-TOOT like Ellie?", q_col=ELC, hook_cx=1350, hook_cy=520, chords=("C", "F", "G", "C"), hook_word="TOOT-TOOT!", hook_col=ELC)
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def cover_a(path):
    """Ellie HUGE, trunk up TOOT-TOOT, ears flapping, music notes."""
    img = B.rays(W, H, (200, 235, 255), ELC, 22, 540, 1100).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 1720, W, H], fill=(115, 195, 95)); d.line([(0, 1720), (W, 1720)], fill=OUTL, width=8)
    S.ellie_sticker(img, 1.25, 560, 1800, 18, trunk=1.0, flap=1.0, arm=150, arm_l=-150, laugh=True); d = ImageDraw.Draw(img)
    for (x, y) in ((160, 760), (930, 860), (200, 1250)): B.big_text(d, (x, y), "♪", 130, (255, 215, 60))
    B.big_text(d, (W / 2, 180), "WHO'S", 170, (255, 255, 255)); B.big_text(d, (W / 2, 360), "THAT?!", 190, (255, 215, 60))
    B.bubble(d, 800, 600, "TOOT-TOOT!", ELC, 1.0)
    return TK.cover_save(img, path)

def cover_b(path):
    """only Ellie's trunk + bow peeking over the white fence, big question marks."""
    img = B.rays(W, H, (255, 230, 120), (255, 150, 60), 22, 540, 1100).convert("RGB"); d = ImageDraw.Draw(img)
    L = S.ellie_layer(1.3, 0.0, trunk=1.0, look=(0, 0), brows=1)
    crop = L.crop((0, 0, L.width, int(L.height * 0.55))); img.paste(crop, (int(540 - L.width / 2), 760), crop); d = ImageDraw.Draw(img)
    d.rectangle([0, 1330, W, H], fill=(115, 195, 95))
    for x in range(-20, W, 110):
        d.polygon([(x, 1360), (x + 45, 1300), (x + 90, 1360), (x + 90, 1700), (x, 1700)], fill=(250, 248, 240), outline=OUTL)
    d.rectangle([0, 1450, W, 1490], fill=(250, 248, 240), outline=OUTL, width=5)
    for (x, y, s) in ((150, 760, 150), (930, 700, 130)): B.big_text(d, (x, y), "?", s, (232, 52, 52))
    B.big_text(d, (W / 2, 180), "WHO'S", 170, (255, 255, 255)); B.big_text(d, (W / 2, 360), "THAT?!", 190, ELC)
    return TK.cover_save(img, path)

def cover_c(path):
    """(used) sky + soft rays, bunting, balloons; Ellie peeking over the fence with TOOT-TOOT notes; Papa + Barsy in front
    looking up surprised, Froggy on the fence, red '?'; 'WHO'S / THAT?!'."""
    import numpy as np
    from PIL import ImageFilter
    def stick(L, x, feet, o=12, rot=0.0):
        if abs(rot) > 0.1: L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
        m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(o * 2 + 1)); W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
        pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)
    img = B.gradient(W, H, (110, 195, 255), (215, 240, 255)).convert("RGB")
    rays = B.rays(W, H, (255, 250, 215), (255, 225, 120), 22, 540, 1000).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([-500, 100, 1580, 1900], fill=150); img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(150)))
    d = ImageDraw.Draw(img)
    for (x, y, s) in [(140, 560, 0.9), (960, 620, 0.8)]: K.cloud(d, x, y, s)
    for j in range(13):   # bunting
        x = -20 + j * 90; y = 520 + 40 * math.sin(j / 12 * math.pi)
        d.polygon([(x, y), (x + 80, y), (x + 40, y + 70)], fill=[(232, 52, 52), (255, 205, 60), (60, 140, 230), (60, 185, 80)][j % 4], outline=OUTL)
    d.line([(-20 + j * 90 + 40 * 0, 520 + 40 * math.sin(j / 12 * math.pi)) for j in range(13)], fill=OUTL, width=5)
    for (x, y, c) in ((110, 900, (232, 52, 52)), (970, 860, (255, 205, 60)), (1010, 1000, (150, 75, 200))): LONG.balloon(d, x, y, 58, c, 0.0, 120)
    L = S.ellie_layer(1.2, 0.0, trunk=1.0, flap=1.0, mouth=0.6, look=(0, 6))
    crop = L.crop((0, 0, L.width, int(L.height * 0.56))); img.paste(crop, (int(540 - L.width / 2), 720), crop); d = ImageDraw.Draw(img)
    tx, ty = S.ellie_tip(540, 720 + L.height, 1.2, 1.0, False, 0.0)
    for j, n in enumerate("♪♫♪"): B.big_text(d, (tx - 140 + 150 * j, ty - 90 - 50 * (j % 2)), n, 100, [(232, 52, 52), (60, 140, 230), (150, 75, 200)][j])
    d.rectangle([0, 1380, W, H], fill=(110, 200, 90)); d.line([(0, 1380), (W, 1380)], fill=OUTL, width=6)
    for x in range(-20, W, 110):
        d.polygon([(x, 1320), (x + 45, 1260), (x + 90, 1320), (x + 90, 1620), (x, 1620)], fill=(252, 250, 242), outline=OUTL)
    d.rectangle([0, 1400, W, 1440], fill=(252, 250, 242), outline=OUTL, width=5)
    K.flowers(d, W, 1640, H - 10, seed=9, n=14)
    S.frog_sticker(img, 900, 1290, 0.5, -10)
    stick(B.char_layer("papa", 0.75, mouth=1.0, brows=1, arm=175, arm_l=-60, look=(0, -26)), 760, 2000, 14)
    stick(B.char_layer("kid", 0.62, mouth=1.0, brows=1, arm=160, arm_l=-160, look=(0, -26)), 290, 1990, 12); d = ImageDraw.Draw(img)
    for (x, y, sz) in ((140, 1180, 140), (960, 1150, 120)): B.big_text(d, (x, y), "?", sz, (232, 52, 52))
    B.big_text(d, (W / 2, 180), "WHO'S", 170, (255, 255, 255)); B.big_text(d, (W / 2, 360), "THAT?!", 190, (60, 140, 230))
    B.bubble(d, 790, 660, "TOOT-TOOT!", (60, 140, 230), 0.9)
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_c(os.path.join(os.path.dirname(path), "cover_shorts_meet_ellie.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_meet_ellie", (W, H), lufs=-15)
