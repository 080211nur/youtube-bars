"""Shorts 9:16 teaser of "Shh! Papa's Surprise Birthday Cake" (cake.py): SHH! Don't wake Papa! — Maple's juggled
egg lands SPLAT on sleeping Papa's nose ("Mmm... pancakes..."), the FREEZE game (Papa opens one eye... FREEZE!
Can YOU freeze too?), then Papa SLEEPWALKS into the kitchen right next to the secret cake... cliffhanger
"Will Papa wake up? Watch the full cartoon on our channel!". HOOK (first 2 s): the egg falls on Papa's nose, SPLAT."""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import cake as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H

T = TK.Teaser(LONG, [(137.2, 142.6, 560, 640), (92.3, 101.6, ("wide", 860), ("wide", 860)), (287.9, 297.6, 700, 1250)],
              "SHH!", (45, 110, 230), bg=((255, 175, 215), (240, 110, 175)), title2="Don't wake Papa!", title2_col=(255, 255, 255),
              question="Will Papa wake up?", q_col=(232, 52, 52), hook_cx=330, hook_cy=640, chords=("C", "Am", "F", "G"))
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

# ---------------- covers (2 ideas, keep the strongest) ----------------
def _lying_papa(img, s, hx, hy, **kw):
    L = B.char_layer("papa", s, mirror=True, **kw).rotate(90, expand=True)
    img.paste(L, (int(hx - 390 * s), int(hy - L.height / 2)), L)

def cover_a(path):
    """sleeping Papa with an egg SPLAT on his nose, Barsy SHH! close to camera."""
    img = B.rays(W, H, (255, 175, 215), (240, 110, 175), 22, 540, 900).convert("RGB"); d = ImageDraw.Draw(img)
    d.rounded_rectangle([20, 900, 1060, 1300], radius=60, fill=(232, 90, 110), outline=OUTL, width=10)
    _lying_papa(img, 1.0, 290, 860, blink=True, mouth=0.35); d = ImageDraw.Draw(img)
    d.rounded_rectangle([230, 1010, 1080, 1150], radius=40, fill=(120, 170, 230), outline=OUTL, width=8)
    LONG.yolk(d, 300, 850, 1.25)
    for k, z in enumerate("Zzz"): B.big_text(d, (170 - k * 40, 620 - k * 60), z, 70 - k * 12, (80, 110, 230))
    B.bubble(d, 640, 640, "SPLAT!", (255, 160, 30), 1.1)
    S.sticker(img, "kid", 1.0, 420, 2050, 14, arm=-62, arm_l=62, left_front=True, brows=1, look=(-20, -10), mouth=0.2)
    S.maple_sticker(img, 0.85, 870, 2040, 14, mouth=1.0, shock=True, arm=160, arm_l=-160, look=(-24, -10)); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 170), "SHH!", 220, (255, 255, 255)); B.big_text(d, (W / 2, 360), "DON'T WAKE PAPA!", 92, (45, 110, 230))
    return TK.cover_save(img, path)

def cover_b(path):
    """Papa opens ONE eye: FREEZE! Barsy + Maple frozen in funny poses."""
    img = B.rays(W, H, (170, 225, 255), (90, 170, 245), 22, 540, 900).convert("RGB"); d = ImageDraw.Draw(img)
    d.rounded_rectangle([20, 760, 1060, 1160], radius=60, fill=(232, 90, 110), outline=OUTL, width=10)
    _lying_papa(img, 1.0, 290, 720, look=(30, 0), brows=1); d = ImageDraw.Draw(img)
    d.rounded_rectangle([230, 870, 1080, 1010], radius=40, fill=(120, 170, 230), outline=OUTL, width=8)
    S.sticker(img, "kid", 0.95, 300, 2000, 14, arm=170, arm_l=-40, mouth=0.6, brows=1, tilt=8, mirror=True)
    S.maple_sticker(img, 0.85, 800, 2000, 14, mouth=0.8, shock=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    for x0 in (120, 960):
        for k in range(3): d.line([(x0 - 30 + k * 30, 1260), (x0 - 50 + k * 50, 1200)], fill=(255, 255, 255), width=10)
    B.big_text(d, (W / 2, 190), "FREEZE!", 200, (45, 110, 230)); B.big_text(d, (W / 2, 1300), "Can YOU freeze?", 90, (255, 255, 255))
    return TK.cover_save(img, path)

def thumbnail(path):          # A kept (egg on Papa's nose = funniest at 180x320)
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_dont_wake_papa.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_dont_wake_papa", (W, H), lufs=-15)
