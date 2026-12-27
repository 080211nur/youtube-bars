"""Shorts 9:16 teaser of "Papa's Snow Day! (Meet Clover the Bunny)" (snow.py): WHO'S THAT?! — Clover pops out of the bush
with THUMP THUMP (hook) -> rewind: mystery footprints "Who made these?" -> the bush shakes, ears peek out -> name card
CLOVER + a PERFECT packed snowball -> Papa stomps too hard and sinks "OOPS!". Cliffhanger "Can YOU thump like Clover?".
HOOK (first 2 s): punch-in on Clover's pop-out + title slam."""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import snow as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H

T = TK.Teaser(LONG, [(235.0, 237.4, 1400, 1180), (222.6, 226.6, ("wide", 1000), ("wide", 1000)), (231.0, 234.9, ("wide", 1150), ("wide", 1150)), (237.2, 241.2, ("wide", 1000), ("wide", 1000)),
                     (271.4, 275.0, 820, 820)],
              "WHO'S THAT?!", (110, 85, 210), bg=((220, 200, 255), (110, 85, 210)), title2="Meet Clover!",
              question="Can YOU thump like Clover?", q_col=(110, 85, 210), hook_cx=1420, hook_cy=640, chords=("C", "F", "G", "C"))
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def cover_a(path):
    """Clover HUGE mid-THUMP, snow bursting from her big foot, footprints."""
    img = B.rays(W, H, (220, 200, 255), (110, 85, 210), 22, 540, 1100).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 1700, W, H], fill=LONG.SNOWC); d.line([(0, 1700), (W, 1700)], fill=OUTL, width=8)
    for i in range(4): LONG.footprint(d, 160 + i * 240, 1800 - (i % 2) * 40, 1.3)
    S.clover_sticker(img, 1.35, 540, 1780, 18, mirror=True, arm=150, arm_l=-150, mouth=1.0, thump=0.9); d = ImageDraw.Draw(img)
    LONG.snow_burst(d, 640, 1720, 0.3, 30, 4, 1.3, 40)
    B.big_text(d, (W / 2, 180), "WHO'S", 170, (255, 255, 255)); B.big_text(d, (W / 2, 360), "THAT?!", 190, (255, 215, 60))
    B.bubble(d, 830, 620, "THUMP!", (110, 85, 210), 1.1)
    return TK.cover_save(img, path)

def cover_b(path):
    """Only Clover's ears + eyes peeking over a snowy bush, big question marks."""
    img = B.rays(W, H, (200, 240, 255), (45, 110, 230), 22, 540, 1100).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 1650, W, H], fill=LONG.SNOWC)
    L = S.clover_layer(1.2, 0.0, look=(0, 0), brows=1).transpose(Image.FLIP_LEFT_RIGHT)
    crop = L.crop((0, int(L.height * 0.02), L.width, int(L.height * 0.5))); img.paste(crop, (int(540 - L.width / 2), 700), crop); d = ImageDraw.Draw(img)
    bimg = Image.new("RGBA", (900, 700), (0, 0, 0, 0)); LONG.bush(ImageDraw.Draw(bimg), 450, 600, 0.0, 1.0)
    bimg = bimg.resize((1800, 1400)); img.paste(bimg, (540 - 900, 1700 - 1200), bimg); d = ImageDraw.Draw(img)
    for (x, y, s) in ((170, 820, 150), (910, 760, 130)): B.big_text(d, (x, y), "?", s, (232, 52, 52))
    B.big_text(d, (W / 2, 180), "WHO'S", 170, (255, 255, 255)); B.big_text(d, (W / 2, 360), "THAT?!", 190, (255, 215, 60))
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_meet_clover.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_meet_clover", (W, H), lufs=-15)
