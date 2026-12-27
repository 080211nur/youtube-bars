"""Shorts 9:16 teaser of "Papa's Mini Golf Mix-Up!" (minigolf.py, Dottie the Ladybug is back): WINDMILL PAPA?! - Papa's club
snags the windmill blade and he goes round and round (hook) -> rewind: "The windmill hole! Swing... uh oh!" -> SNAG!
"Round and rouuund!" "WINDMILL PAPA!" -> FLUMP, so dizzy... Cliffhanger "Can YOU spin like a windmill?".
HOOK (first 2 s): punch-in on Windmill Papa + title slam."""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import minigolf as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H
RED = (232, 52, 52)
T4 = LONG.TL["try4"]; SU, DU = LONG.SNAG_U, LONG.DROP_U

T = TK.Teaser(LONG, [(T4 + SU + 2.0, T4 + SU + 4.4, 1240, 1240), (T4 + 0.0, T4 + SU + 2.0, ("wide", 1100), ("wide", 1100)),
                     (T4 + SU + 4.4, T4 + DU + 3.0, ("wide", 1240), ("wide", 1240))],
              "WINDMILL PAPA?!", RED, bg=((215, 240, 255), (60, 150, 230)), title2="Round and round!",
              question="Can YOU spin like a windmill?", q_col=RED, hook_cx=1240, hook_cy=480, chords=("C", "F", "G", "C"),
              hook_word="WHEEE!", hook_col=(255, 140, 40), react_txt="WHAT?!")
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def _sky():
    img = B.rays(W, H, (215, 240, 255), (140, 205, 255), 22, 540, 900).convert("RGB"); return img
def _grass(d):
    d.rectangle([0, 1640, W, H], fill=(110, 200, 100)); d.line([(0, 1640), (W, 1640)], fill=OUTL, width=6)

def cover_a(path):
    """Papa flying on the windmill blade with motion arcs, golf balls flying, Dottie laughing."""
    img = _sky(); d = ImageDraw.Draw(img)
    _grass(d)
    hx, hy = LONG.windmill(d, 470, 1900, -0.9, 1.5)
    a = -0.9; tx, ty = hx + math.cos(a) * 450, hy + math.sin(a) * 450
    S.sticker(img, "papa", 0.85, tx + 40, ty + 760, 14, mirror=True, mouth=1.0, brows=1, arm=178, arm_l=-178); d = ImageDraw.Draw(img)
    for k in range(3): d.arc([tx - 220 - 40 * k, ty + 160 - 40 * k, tx + 320 + 40 * k, ty + 860 + 40 * k], -60, 20, fill=(255, 255, 255), width=14)
    for k in range(4): LONG.ball(d, 140 + 250 * k, 640 + 70 * (k % 2), 40)
    S.dottie_sticker(img, 0.45, 190, 1700, 12, fly=1.0, laugh=True, arm=165, arm_l=-165); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "WINDMILL", 150, (255, 255, 255)); B.big_text(d, (W / 2, 360), "PAPA?!", 190, RED)
    B.bubble(d, 260, 560, "WHEEE!", (255, 140, 40), 1.0)
    return TK.cover_save(img, path)

def cover_b(path):
    """dizzy Papa flat on the grass next to the windmill with spinning stars, Barsy + Dottie laughing."""
    img = _sky(); d = ImageDraw.Draw(img)
    _grass(d)
    LONG.windmill(d, 800, 1700, 0.3, 1.0)
    S.sticker(img, "papa", 1.0, 480, 2000, 14, mirror=True, brows=1, mouth=0.6, arm=60, arm_l=-60); d = ImageDraw.Draw(img)
    P = dict(x=480, feet=2000, s=1.0); px, py = LONG.papa_top(P)
    import story_kit as ST
    ST.dizzy(d, px, py + 30, 0.4, 200, 5)
    S.sticker(img, "kid", 0.45, 900, 1980, 10, mirror=True, laugh=True, arm=170, arm_l=-170)
    S.dottie_sticker(img, 0.4, 880, 1350, 10, fly=1.0, laugh=True, arm=165, arm_l=-165); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "SO...", 170, (255, 255, 255)); B.big_text(d, (W / 2, 360), "DIZZY!", 200, RED)
    B.bubble(d, 260, 600, "FLUMP!", (60, 185, 80), 1.0)
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_windmill_papa.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_windmill_papa", (W, H), lufs=-15)
