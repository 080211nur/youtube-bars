"""Shorts 9:16 teaser of "Papa's Pizza Party Mix-Up!" (pizza.py, Ellie the Elephant is back): PIZZA FACE?! — the spinning
dough lands SPLAT on Papa's face (hook) -> rewind: "Spin the dough! FASTER!" -> SPLAT, "Who turned off the lights?", Ellie's
trunk SHLOOPS it off -> the sauce bottle SPLURT: "Papa is a TOMATO!", Ellie washes him SPLOOSH -> a CHEESE SNOW STORM,
Papa the cheese snowman. Cliffhanger "Will Papa make the pizza?". HOOK (first 2 s): punch-in on the SPLAT + title slam."""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import pizza as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H

T = TK.Teaser(LONG, [(105.4, 107.8, 860, 900), (99.6, 105.4, 880, 880), (107.8, 111.0, ("wide", 1100), ("wide", 1100)),
                     (125.6, 131.6, ("wide", 1100), ("wide", 1100)), (176.0, 182.2, ("wide", 960), ("wide", 960))],
              "PIZZA FACE?!", (232, 52, 52), bg=((255, 220, 120), (232, 90, 60)), title2="Splat! Splurt! Whoosh!",
              question="Will Papa make the pizza?", q_col=(232, 52, 52), hook_cx=860, hook_cy=540, chords=("C", "F", "G", "C"), hook_word="OH NO!", hook_col=(232, 52, 52), react_txt="EWW!")
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def cover_a(path):
    """Papa HUGE with the dough SPLAT on his face + chef hat, toppings flying, Ellie laughing."""
    img = B.rays(W, H, (255, 220, 120), (232, 90, 60), 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 1760, W, H], fill=(200, 185, 165)); d.line([(0, 1760), (W, 1760)], fill=OUTL, width=8)
    S.sticker(img, "papa", 1.0, 600, 1900, 14, arm=150, arm_l=-150, brows=1); d = ImageDraw.Draw(img)
    hx, hy = 600, B.head_y(1.0, 1900); r = 250
    d.ellipse([hx - r - 8, hy - r * 0.92 - 8, hx + r + 8, hy + r * 0.85 + 8], fill=OUTL); d.ellipse([hx - r, hy - r * 0.92, hx + r, hy + r * 0.85], fill=LONG.DOUGH)
    for j in range(3): a = j * 2.1 + 0.4; d.arc([hx - r * 0.7, hy - r * 0.6, hx + r * 0.7, hy + r * 0.6], math.degrees(a), math.degrees(a) + 40, fill=LONG.CRUST, width=9)
    LONG.chef_hat(d, hx - 10, hy - r * 0.85 + 10, 1.0)
    for (x, y, k) in ((140, 900, "tom"), (960, 1000, "mush"), (930, 1450, "olive"), (150, 1350, "pep")): LONG.topping(d, x, y, 2.4, k)
    S.ellie_sticker(img, 0.5, 900, 1900, 12, mirror=True, trunk=1.0, flap=1.0, laugh=True, arm=150, arm_l=-150); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "PIZZA", 180, (255, 255, 255)); B.big_text(d, (W / 2, 360), "FACE?!", 190, (232, 52, 52))
    B.bubble(d, 820, 580, "SPLAT!", (255, 140, 40), 1.1)
    return TK.cover_save(img, path)

def cover_b(path):
    """Papa covered in red sauce SPLURT, the sauce bottle aimed at him."""
    img = B.rays(W, H, (255, 230, 150), (232, 52, 52), 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 1760, W, H], fill=(200, 185, 165)); d.line([(0, 1760), (W, 1760)], fill=OUTL, width=8)
    S.sticker(img, "papa", 1.0, 560, 1900, 14, arm=160, arm_l=-160, brows=1, mouth=1.0); d = ImageDraw.Draw(img)
    hx, hy = 560, B.head_y(1.0, 1900); rnd = random.Random(3)
    for j in range(9):
        a = rnd.uniform(0, 6.28); rr = rnd.uniform(0, 160); cs = rnd.uniform(40, 80)
        cx, cy = hx + rr * math.cos(a), hy + 20 + rr * math.sin(a) * 0.8; d.ellipse([cx - cs, cy - cs, cx + cs, cy + cs], fill=LONG.SAUCE)
    LONG.chef_hat(d, hx, hy - 220, 1.0)
    LONG.sauce_bottle(d, 900, 1500, 1.6, -0.6)
    B.big_text(d, (W / 2, 180), "TOMATO", 170, (255, 255, 255)); B.big_text(d, (W / 2, 360), "PAPA?!", 190, (232, 52, 52))
    B.bubble(d, 820, 600, "SPLURT!", (232, 52, 52), 1.1)
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_pizza_face.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_pizza_face", (W, H), lufs=-15)
