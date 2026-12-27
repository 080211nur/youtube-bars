"""Shorts 9:16 teaser of "Papa's Library Mix-Up!" (library.py, Rory the Raccoon is back): DINO PAPA?! - Papa opens a
giant pop-up book and a paper dinosaur springs up and lifts him high (hook) -> rewind: "The BIG pop-up book!" "Open it, Papa!"
-> BOING! ROAR! -> "Help! It's so high!" -> Rory: "I'll close the book!" -> down he comes: "Phew! Thank you!" "Dino Papa!".
Cliffhanger "Can YOU roar like a dino?".  HOOK (first 2 s): punch-in on Dino Papa + title slam."""
import math, os, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import teaser_kit as TK
import library as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H
GREEN = (60, 185, 80)
T3 = LONG.TL["try3"]; SU = LONG.SPRING_U

T = TK.Teaser(LONG, [(T3 + SU + 0.2, T3 + SU + 2.4, 1260, 1260), (T3 + 0.0, T3 + SU + 0.2, ("wide", 1100), ("wide", 1100)),
                     (T3 + SU + 2.4, T3 + 20.2, ("wide", 1150), ("wide", 1150))],
              "DINO PAPA?!", GREEN, bg=((225, 250, 215), GREEN), title2="Pop-up surprise!",
              question="Can YOU roar like a dino?", q_col=GREEN, hook_cx=1260, hook_cy=520, chords=("C", "F", "G", "C"),
              hook_word="ROAR!", hook_col=GREEN, react_txt="WHAT?!")
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def _lib(c0=(255, 240, 210), c1=(255, 250, 235)):
    img = B.gradient(W, H, c0, c1).convert("RGB"); d = ImageDraw.Draw(img)
    LONG.shelf_unit(d, 20, 1060, 560, 1600, 7)
    img = img.filter(ImageFilter.GaussianBlur(3))
    rays = B.rays(W, H, (255, 250, 230), (255, 215, 140), 22, 540, 900).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([-500, 100, 1580, 1700], fill=150); img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(150)))
    d = ImageDraw.Draw(img); d.rectangle([0, 1600, W, H], fill=(200, 140, 90)); d.line([(0, 1600), (W, 1600)], fill=OUTL, width=5)
    return img

def cover_a(path):
    """a giant green pop-up dinosaur rising from a book, holding Papa up high by his shirt, Rory + Barsy amazed."""
    img = _lib(); d = ImageDraw.Draw(img)
    f = 1.1; ox, oy = -330, 1700 - 900 * f
    big = Image.new("RGBA", (1100, 900), (0, 0, 0, 0)); LONG.popup_dino(ImageDraw.Draw(big), 450, 860, 1.0, 0.3)
    big = big.resize((int(1100 * f), int(900 * f)), Image.LANCZOS); img.paste(big, (int(ox), int(oy)), big); d = ImageDraw.Draw(img)
    my = 860 - 40 - 520 * 0.76
    LONG._stick(img, B.char_layer("papa", 0.8, mouth=1.0, brows=1, arm=95, arm_l=-60, mirror=True), ox + 750 * f, oy + my * f + 290 * 0.8 / 0.74, 14, rot=6); d = ImageDraw.Draw(img)
    LONG.dino_jaw(d, 450, my, f, ox, oy)
    S.rory_sticker(img, 0.45, 920, 1960, 12, t=0.2, mouth=1.0, shock=True, arm=165, arm_l=-60); d = ImageDraw.Draw(img)
    S.sticker(img, "kid", 0.36, 150, 1960, 10, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(20, -30)); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 170), "DINO", 200, (255, 255, 255)); B.big_text(d, (W / 2, 380), "PAPA?!", 200, GREEN)
    B.bubble(d, 260, 640, "ROAR!", (255, 140, 40), 1.0)
    return TK.cover_save(img, path)

def cover_b(path):
    """Papa with a wobbly tower of books on his head (BOOK PAPA), books raining, Barsy laughing."""
    img = _lib((230, 240, 255), (250, 250, 255)); d = ImageDraw.Draw(img)
    S.sticker(img, "papa", 0.9, 540, 1830, 14, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(0, -30)); d = ImageDraw.Draw(img)
    LONG.book_stack(d, 540, 1830 - 900 * 0.9 * 0.86, 6, 1.5, 1.0, 0.4)
    for k in range(6): LONG.book(d, 140 + 160 * k, 600 + 90 * math.sin(k * 2.3), 0.7, LONG.SPINES[k % 8], k * 0.7)
    S.sticker(img, "kid", 0.36, 150, 1960, 10, laugh=True, arm=170, arm_l=-170)
    S.rory_sticker(img, 0.45, 930, 1960, 12, t=0.2, laugh=True, arm=165, arm_l=-165, tailup=1.0); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 170), "BOOK", 200, (255, 255, 255)); B.big_text(d, (W / 2, 380), "PAPA?!", 200, (45, 110, 230))
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_dino_papa.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_dino_papa", (W, H), lufs=-15)
