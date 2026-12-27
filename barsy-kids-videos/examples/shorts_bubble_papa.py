"""Shorts 9:16 teaser of "Papa's Bubble Bath Mix-Up!" (bath.py): BUBBLE PAPA?! - a whole bottle of bubble soap and the
tub becomes a BUBBLE MOUNTAIN... Papa is gone (hook) -> rewind: "MORE bubbles!" "Not the whole bottle!" -> glug glug, the
foam grows and swallows Papa -> "Where's Papa?!" -> Rory: "Sniff, sniff... FOUND HIM!" -> POP! "I'm here!" -> "Bubble Papa!".
Cliffhanger "Can YOU find Papa?".  HOOK (first 2 s): punch-in on the bubble mountain + title slam."""
import math, os, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import teaser_kit as TK
import bath as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H
AQUA = (40, 170, 220)
T3 = LONG.TL["try3"]; EU = LONG.ENG_U

T = TK.Teaser(LONG, [(T3 + EU + 0.6, T3 + EU + 2.8, 860, 860), (T3 + 0.0, T3 + EU + 0.6, ("wide", 960), ("wide", 960)),
                     (T3 + EU + 2.8, T3 + 19.6, ("wide", 960), ("wide", 960))],
              "BUBBLE PAPA?!", AQUA, bg=((215, 240, 255), AQUA), title2="Where did Papa go?!",
              question="Can YOU find Papa?", q_col=AQUA, hook_cx=860, hook_cy=560, chords=("C", "F", "G", "C"),
              hook_word="POP!", hook_col=AQUA, react_txt="WHERE?!")
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def _bath(c0=(170, 220, 255), c1=(230, 245, 255)):
    img = B.gradient(W, H, c0, c1).convert("RGB")
    rays = B.rays(W, H, (255, 255, 255), (190, 230, 255), 22, 540, 1000).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([-500, 200, 1580, 1800], fill=160); img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(150)))
    d = ImageDraw.Draw(img)
    for y in range(0, 1600, 120):
        for x in range(0, W, 120): d.rectangle([x, y, x + 116, y + 116], outline=(200, 225, 245), width=3)
    d.rectangle([0, 1600, W, H], fill=(235, 240, 250)); d.line([(0, 1600), (W, 1600)], fill=OUTL, width=5)
    return img

def _foam(d, cx, base, w, h, seed=2):
    import random; rnd = random.Random(seed)
    for k in range(70):
        q = rnd.random(); x = cx + rnd.uniform(-w / 2, w / 2) * (1 - 0.6 * q); y = base - h * q; r = rnd.uniform(60, 120) * (1 - 0.4 * q)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255), outline=(190, 215, 240), width=5)
        if rnd.random() < 0.3: d.arc([x - r * 0.6, y - r * 0.6, x + r * 0.2, y + r * 0.2], 200, 260, fill=(170, 220, 255), width=6)

def cover_a(path):
    """a HUGE bubble mountain with only Papa's head + hands poking out the top, Rory sniffing, Barsy shocked."""
    img = _bath(); d = ImageDraw.Draw(img)
    S.sticker(img, "papa", 0.85, 540, 1480, 14, mouth=1.0, brows=1, arm=175, arm_l=-175, look=(0, -20)); d = ImageDraw.Draw(img)
    _foam(d, 540, 1760, 1150, 560)
    for k, (x, y, r) in enumerate(((150, 700, 70), (930, 620, 90), (880, 300, 50), (230, 420, 46))):
        d.ellipse([x - r, y - r, x + r, y + r], outline=(120, 190, 240), width=6); d.arc([x - r * 0.6, y - r * 0.6, x, y], 200, 260, fill=(255, 255, 255), width=8)
    S.rory_sticker(img, 0.5, 900, 1960, 12, t=0.2, sniff=1.0, arm=95, arm_l=-60); d = ImageDraw.Draw(img)
    S.sticker(img, "kid", 0.38, 170, 1960, 10, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(20, -30)); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 170), "BUBBLE", 185, (255, 255, 255)); B.big_text(d, (W / 2, 370), "PAPA?!", 200, AQUA)
    return TK.cover_save(img, path)

def cover_b(path):
    """Papa floating up inside a giant bubble, surprised, Barsy + Rory pointing up."""
    img = _bath((200, 230, 255), (245, 250, 255)); d = ImageDraw.Draw(img)
    S.sticker(img, "papa", 0.7, 540, 1300, 12, mouth=1.0, brows=1, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    d.ellipse([140, 520, 940, 1320], outline=(120, 190, 240), width=12); d.arc([220, 600, 560, 940], 200, 260, fill=(255, 255, 255), width=18)
    S.sticker(img, "kid", 0.38, 170, 1960, 10, laugh=True, arm=170, arm_l=-170)
    S.rory_sticker(img, 0.5, 900, 1960, 12, t=0.2, laugh=True, arm=165, arm_l=-165, tailup=1.0); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 170), "FLOATING", 165, (255, 255, 255)); B.big_text(d, (W / 2, 370), "PAPA!", 210, AQUA)
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_bubble_papa.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_bubble_papa", (W, H), lufs=-15)
