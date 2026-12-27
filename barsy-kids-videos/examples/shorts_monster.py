"""Shorts 9:16 teaser of "Camping Night Mystery!" (camp.py): MONSTER?! — the marshmallows are GONE, they vanish one by one
while Papa sleeps on watch, then a two-headed MONSTER shadow appears on the glowing tent and Papa screams ... cliffhanger
"Who is the monster?" -> "Watch the full cartoon on our channel!". HOOK (first 2 s): punch-in on the monster shadow + title slam."""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import camp as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H

T = TK.Teaser(LONG, [(273.6, 276.0, 620, 620), (142.6, 147.4, ("wide", 820), ("wide", 820)), (229.0, 235.4, ("wide", 900), ("wide", 900)),
                     (276.0, 282.6, ("wide", 720), ("wide", 720))],
              "MONSTER?!", (255, 215, 60), bg=((60, 70, 160), (25, 30, 90)), title2="Who took them?",
              question="Who is the monster?", q_col=(232, 52, 52), hook_cx=600, hook_cy=600, chords=("Am", "F", "C", "G"))
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def _monster_tent(img, tx, ty, w, h):
    d = ImageDraw.Draw(img); P = [(tx - w, ty), (tx, ty - h), (tx + w, ty)]
    d.polygon(P, fill=(255, 205, 110), outline=OUTL); d.line(P + P[:1], fill=OUTL, width=12)
    Lm = S.maple_layer(0.95, 0.0, arm=165, arm_l=-165); Lp = S.pip_layer(0.62, 0.0, arm=160, arm_l=-160)
    Wd = max(Lm.width, Lp.width); comb = Image.new("RGBA", (Wd, Lm.height + int(Lp.height * 0.72)), (0, 0, 0, 0))
    comb.paste(Lp, ((Wd - Lp.width) // 2, 0), Lp); comb.paste(Lm, ((Wd - Lm.width) // 2, int(Lp.height * 0.72)), Lm)
    a = np.array(comb); a[:, :, :3] = (40, 25, 50); sil = Image.fromarray(a)
    f = h * 0.9 / sil.height; sil = sil.resize((int(sil.width * f), int(sil.height * f)), Image.BILINEAR)
    mask = Image.new("L", img.size, 0); ImageDraw.Draw(mask).polygon(P, fill=255)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0)); layer.paste(sil, (int(tx - sil.width / 2), int(ty - sil.height)), sil)
    layer.putalpha(Image.fromarray(np.minimum(np.array(layer)[:, :, 3], np.array(mask)))); img.paste(layer, (0, 0), layer)

def _night(cy):
    img = B.rays(W, H, (60, 70, 160), (25, 30, 90), 22, 540, cy).convert("RGB"); d = ImageDraw.Draw(img)
    import random; rnd = random.Random(2)
    for i in range(70):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H * 0.6); r = rnd.choice([3, 4, 6]); d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 220))
    return img

def cover_a(path):
    """The monster shadow on the glowing tent, Papa screaming at the bottom, marshmallows flying."""
    img = _night(1000); d = ImageDraw.Draw(img)
    d.ellipse([-400, 1560, 1480, 2400], fill=(50, 110, 65), outline=OUTL, width=8)
    _monster_tent(img, 540, 1500, 460, 1000); d = ImageDraw.Draw(img)
    S.sticker(img, "papa", 0.85, 760, 2080, 14, arm=175, arm_l=-175, mouth=1.0, brows=1, look=(-30, -10)); d = ImageDraw.Draw(img)
    for (mx, my) in [(120, 640), (960, 560), (880, 900), (170, 980)]: LONG.marsh(d, mx, my, 1.7)
    B.big_text(d, (W / 2, 190), "MONSTER?!", 190, (255, 215, 60))
    B.bubble(d, 330, 1660, "AAAH!", (232, 52, 52), 1.0)
    return TK.cover_save(img, path)

def cover_b(path):
    """Empty marshmallow bag + glowing eyes in the bush, Barsy shocked: WHO TOOK THEM?"""
    img = _night(900); d = ImageDraw.Draw(img)
    d.ellipse([-400, 1300, 1480, 2400], fill=(50, 110, 65), outline=OUTL, width=8)
    LONG.bush(d, 800, 1350, 0)
    for sx in (-1, 1): d.ellipse([800 + sx * 60 - 32, 1210 - 26, 800 + sx * 60 + 32, 1210 + 26], fill=(255, 255, 120), outline=OUTL, width=4)
    d.polygon([(560, 1700), (860, 1700), (820, 1480), (600, 1480)], fill=(232, 80, 150), outline=OUTL); d.line([(560, 1700), (860, 1700), (820, 1480), (600, 1480), (560, 1700)], fill=OUTL, width=8)
    B.big_text(d, (710, 1400), "0", 120, (255, 255, 255))
    S.sticker(img, "kid", 0.9, 280, 2000, 14, mirror=True, mouth=1.0, brows=1, arm=175, arm_l=-175, look=(20, 0)); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "WHO TOOK", 160, (255, 255, 255)); B.big_text(d, (W / 2, 350), "THEM?!", 170, (255, 215, 60))
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_monster.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_monster", (W, H), lufs=-15)
