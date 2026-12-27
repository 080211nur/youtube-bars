"""Shorts 9:16 teaser of "Too Hot! Papa's Splash Day" (hot.py): TOO FAST, PAPA! — Papa tries Pip the Penguin's belly slide ...
he is TOO fast, bounces off the pool and slides out of the yard, down the street (DING! the
mailbox, a gnome hat lands on his head) ... cliffhanger "Where will Papa stop?" -> "Watch the full cartoon on our channel!".
HOOK (first 2 s): punch-in on Papa zooming on his belly + title slam."""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import hot as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H

T = TK.Teaser(LONG, [(339.0, 343.6, 700, 1500), (352.4, 356.4, 1250, 1250), (364.0, 367.6, 1300, 1300), (372.2, 376.0, 1100, 1100)],
              "TOO FAST!", (232, 52, 52), bg=((150, 215, 255), (80, 160, 240)), title2="Papa's belly slide!",
              question="Where will Papa stop?", q_col=(45, 110, 230), hook_cx=760, hook_cy=780, chords=("C", "G", "Am", "F"))
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def _rot_sticker(img, L, x, cy, rot, outline=16):
    L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1)); Wt = Image.new("RGBA", L.size, (255, 255, 255, 0)); Wt.putalpha(m)
    pos = (int(x - L.width / 2), int(cy - L.height / 2)); img.paste(Wt, pos, Wt); img.paste(L, pos, L)

def cover_a(path):
    """Papa zooming head-first on his belly (gnome hat), speed lines; Pip sliding behind."""
    img = B.rays(W, H, (150, 215, 255), (60, 140, 235), 22, 540, 1100).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 1500, W, H], fill=(115, 195, 95)); d.line([(0, 1500), (W, 1500)], fill=OUTL, width=8)
    d.polygon([(0, 1380), (W, 1380), (W, 1560), (0, 1560)], fill=(80, 160, 240), outline=OUTL)
    L = B.char_layer("papa", 1.0, mirror=True, arm=170, arm_l=-170, mouth=1.0, brows=1); _rot_sticker(img, L, 600, 1250, -80)
    d = ImageDraw.Draw(img); LONG.gnome_hat(d, 920, 1230, 1.3, 90)
    for k in range(6): d.line([(20, 1080 + k * 60), (260 - 30 * (k % 2), 1080 + k * 60)], fill=(255, 255, 255), width=16)
    S.pip_sticker(img, 0.55, 240, 1830, 12, tilt=-80, mirror=True, laugh=True, arm=-60, arm_l=60); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 170), "TOO FAST,", 160, (255, 255, 255)); B.big_text(d, (W / 2, 340), "PAPA!", 180, (232, 52, 52))
    B.bubble(d, 760, 720, "WHEEE!", (45, 110, 230), 1.0)
    return TK.cover_save(img, path)

def cover_b(path):
    """Quiz cover: Where will Papa stop? A flowers / B pool / C bushes, sliding Papa on top."""
    img = B.rays(W, H, (255, 215, 70), (255, 160, 40), 22, 540, 800).convert("RGB")
    L = B.char_layer("papa", 0.8, mirror=True, arm=170, arm_l=-170, mouth=1.0, brows=1); _rot_sticker(img, L, 540, 900, -80)
    d = ImageDraw.Draw(img)
    for j, (lab, txt, col) in enumerate([("A", "flowers", (232, 80, 150)), ("B", "pool", (60, 150, 230)), ("C", "bushes", (60, 160, 70))]):
        x = 190 + j * 350; d.rounded_rectangle([x - 150, 1300, x + 150, 1560], radius=26, fill=(255, 255, 255), outline=OUTL, width=8)
        d.ellipse([x - 160, 1270, x - 90, 1340], fill=(232, 52, 52), outline=OUTL, width=5); B.big_text(d, (x - 125, 1305), lab, 48, (255, 255, 255))
        d.ellipse([x - 90, 1360, x + 90, 1460], fill=col, outline=OUTL, width=6); B.big_text(d, (x, 1510), txt, 52, (60, 60, 80))
    B.big_text(d, (W / 2, 170), "WHERE WILL", 130, (255, 255, 255)); B.big_text(d, (W / 2, 320), "PAPA STOP?", 140, (232, 52, 52))
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_too_fast.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_too_fast", (W, H), lufs=-15)
