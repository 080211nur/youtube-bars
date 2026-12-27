"""Shorts 9:16 teaser of "Papa's Snow Day! (Meet Clover the Bunny)" (snow.py): SNOWBALL PAPA! — the giant snowball with
Papa inside lands BOOM (hook) -> rewind: the huge snowball rolls down the hill, Papa runs, GULP -> the team hops on the sled
-> the snowman family gives Papa a CARROT NOSE -> birds ride on top -> spinning on the frozen pond WHEEE.
Cliffhanger "Where will Papa stop?". HOOK (first 2 s): punch-in on the BOOM landing + title slam."""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import snow as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H

T = TK.Teaser(LONG, [(407.3, 409.7, 1460, 1460), (331.8, 334.6, 1000, 560), (345.1, 348.1, 700, 800), (358.1, 361.1, 1180, 1180),
                     (365.6, 368.2, 1180, 1180), (371.6, 377.0, 1180, 1180)],
              "SNOWBALL PAPA!", (45, 110, 230), bg=((200, 235, 255), (45, 110, 230)), title2="Roll, roll, roll!",
              question="Where will Papa stop?", q_col=(232, 52, 52), hook_cx=1460, hook_cy=600, chords=("C", "F", "G", "C"))
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def cover_a(path):
    """the giant snowball with Papa's shocked face rolling straight at us, carrot nose + birds."""
    img = B.rays(W, H, (200, 235, 255), (45, 110, 230), 22, 540, 1100).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 1720, W, H], fill=LONG.SNOWC); d.line([(0, 1720), (W, 1720)], fill=OUTL, width=8)
    LONG.papa_ball(img, 540, 1200, 470, 0.6, 0.2, True, True, mouth=1.0); d = ImageDraw.Draw(img)
    LONG.snow_burst(d, 540, 1700, 0.25, 34, 4, 1.2, 44)
    B.big_text(d, (W / 2, 180), "SNOWBALL", 150, (255, 255, 255)); B.big_text(d, (W / 2, 350), "PAPA!", 190, (255, 215, 60))
    B.bubble(d, 830, 560, "HELP!", (232, 52, 52), 1.1)
    return TK.cover_save(img, path)

def cover_b(path):
    """Papa spinning on the frozen pond inside the snowball, dizzy stars, Clover on the sled."""
    img = B.rays(W, H, (255, 230, 120), (45, 110, 230), 22, 540, 1100).convert("RGB"); d = ImageDraw.Draw(img)
    d.ellipse([-200, 1500, 1280, 1960], fill=LONG.ICE, outline=(150, 200, 240), width=10)
    LONG.papa_ball(img, 540, 1250, 420, 2.2, 0.2, True, False, mouth=1.0); d = ImageDraw.Draw(img)
    import story_kit as ST
    ST.dizzy(d, 540, 760, 0.3, 200)
    S.clover_sticker(img, 0.6, 170, 1900, 14, arm=150, arm_l=-150, mouth=1.0); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "WHEEE!", 190, (255, 255, 255)); B.big_text(d, (W / 2, 360), "SPIN PAPA!", 140, (232, 52, 52))
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_snowball_papa.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_snowball_papa", (W, H), lufs=-15)
