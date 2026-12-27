"""Shorts 9:16 teaser of "Papa's Treasure Hunt! (Meet Kip the Kangaroo)" (treasure.py): WHO'S THAT?! - a kangaroo bursts out
of the bouncing bush mid-hop (hook) -> rewind: "The bush is bouncing! Who's that?!" -> "Hop, hop, HOORAY! I'm Kip!", a magnifying
glass from his pouch -> later the pouch WIGGLES... PEEK-A-BOO, Froggy was hiding inside! Cliffhanger "Can YOU hop like Kip?".
HOOK (first 2 s): punch-in on Kip mid-hop + title slam."""
import math, os, sys, random
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import treasure as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H
KC = (20, 150, 145)
M, F = LONG.TL["meet"], LONG.TL["froggy"]

T = TK.Teaser(LONG, [(M + 4.65, M + 7.05, 1520, 1520), (M + 0.0, M + 4.65, ("wide", 1350), ("wide", 1350)), (M + 7.05, M + 14.0, ("wide", 1250), ("wide", 1250)),
                     (F + 8.0, F + 17.2, ("wide", 1200), ("wide", 1200))],
              "WHO'S THAT?!", KC, bg=((200, 245, 235), KC), title2="Meet Kip the Kangaroo!",
              question="Can YOU hop like Kip?", q_col=KC, hook_cx=1540, hook_cy=520, chords=("C", "F", "G", "C"),
              hook_word="HELLO!", hook_col=KC, react_txt="WHO?!")
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def _sky(c0=(110, 195, 255), c1=(215, 240, 255)):
    img = B.gradient(W, H, c0, c1).convert("RGB")
    rays = B.rays(W, H, (255, 250, 215), (255, 225, 120), 22, 540, 1000).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([-500, 100, 1580, 1900], fill=150); img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(150)))
    return img

def _grass(d):
    d.rectangle([0, 1640, W, H], fill=(110, 200, 90)); d.line([(0, 1640), (W, 1640)], fill=OUTL, width=6)
    K.flowers(d, W, 1700, H - 10, seed=4, n=12)

def cover_a(path):
    """Kip HUGE mid-hop out of the bush with BOING lines, Papa + Barsy tiny and amazed, Froggy flying."""
    img = _sky(); d = ImageDraw.Draw(img)
    for (x, y, s) in [(160, 620, 0.9), (950, 700, 0.8)]: K.cloud(d, x, y, s)
    _grass(d)
    LONG.bush(d, 560, 1760, 2.0, 0.6)
    S.kip_sticker(img, 1.0, 560, 1560, 16, mirror=True, laugh=True, arm=160, arm_l=-160, tilt=-6); d = ImageDraw.Draw(img)
    for k in range(4): d.arc([560 - 330 - 40 * k, 1500 - 40 * k, 560 + 330 + 40 * k, 1700 + 40 * k], 20, 160, fill=(255, 255, 255), width=12)
    S.sticker(img, "kid", 0.42, 170, 1900, 10, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(10, -30))
    S.sticker(img, "papa", 0.45, 930, 1930, 10, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-60, look=(-10, -30))
    S.frog_sticker(img, 940, 1150, 0.45, 12); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "WHO'S", 170, (255, 255, 255)); B.big_text(d, (W / 2, 360), "THAT?!", 190, KC)
    B.bubble(d, 260, 560, "BOING!", (232, 52, 52), 1.0)
    return TK.cover_save(img, path)

def cover_b(path):
    """Kip close-up with Froggy popping out of his pouch: PEEK-A-BOO! Barsy amazed."""
    img = B.rays(W, H, (220, 250, 240), (120, 215, 200), 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    _grass(d)
    S.kip_sticker(img, 1.15, 600, 2050, 16, mirror=True, laugh=True, arm=150, arm_l=-60, pouch=1.0); d = ImageDraw.Draw(img)
    px, py = S.kip_pouch(600, 2050, 1.15, 0.0, True)
    S.frog_sticker(img, px, py + 30, 0.8, -6); d = ImageDraw.Draw(img)
    S.sticker(img, "kid", 0.5, 200, 1950, 12, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(20, -20)); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "PEEK-A-", 170, (255, 255, 255)); B.big_text(d, (W / 2, 360), "BOO!", 200, (40, 150, 60))
    B.bubble(d, 820, 600, "POUCH!", (232, 52, 52), 1.0)
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_meet_kip.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_meet_kip", (W, H), lufs=-15)
