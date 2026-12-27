"""Papa's Pillow Fort Mix-Up! — 16:9 STORY cartoon, ~8.1 min (2026-12-17, second long video of the day).
DOTTIE THE LADYBUG comes back (tap-tap on the rainy window, "Dot, dot, ZOOM!").
Setting: a cozy American LIVING ROOM on a rainy day (rainy window, bookshelf, floor lamp, two dining chairs, a big blanket),
a scrolling chase through the house (kitchen, hallway, laundry room).
Story: rainy day, Barsy is bored -> "Let's build a PILLOW FORT!" -> PLAN: pillows, chairs, blanket, flag -> tap tap on the
window: DOTTIE is back -> SONG 1 "Pillow Fort" -> COUNT 5 pillows -> TRY 1 the blanket is too short: TUG! Papa wraps himself
up (BURRITO PAPA) -> TRY 2 the rolling chair: Papa surfs across the room, BONK into the bookshelf, a book lands on his head
(BOOK HAT) -> call & response (STACK, say COZY, freeze like a pillow) -> FROGGY hides in a pillowcase: a HOPPING PILLOW ->
TRY 3 the tallest pillow tower ever... wobble... AVALANCHE! (PILLOW PAPA, hook) -> sub BONK -> TRY 4 a fan to puff up the
roof: the blanket flies onto the floor lamp: "A GHOOOST!" -> sad -> Dottie: "BIG pillows at the bottom, small on top, CLIP the
corners!" -> SONG 2 "Ten Pillows" (count 1..10) -> TWIST: the robot vacuum grabs the blanket and drives off with sleeping
Froggy -> CHASE through the house (toy cars WHOOPS, coat rack hat + scarf, laundry basket hop, Dottie misses the button) ->
QUIZ "Who can stop the robot?" -> Dottie lands on the button: CLICK, OFF! Froggy slept the whole time -> the perfect fort with
twinkle lights -> flashlight SHADOW PUPPETS (bunny, bird, ladybug, heart) -> reprise party -> outro.
Hook (first 5 s): PILLOW PAPA -> "How did THIS happen?!" -> "Earlier that morning..."."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE

W, H = 1920, 1080
FL = 950
PX, PS = 700, 0.74
BX, KS = 300, 0.62
FX, FS = 480, 0.5
DOTX, DS = 1560, 0.36
CH1, CH2 = 1060, 1460            # the two chairs (fort)
FCX = (CH1 + CH2) / 2
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); TEAL = (20, 150, 145); DRED = (215, 35, 50); PINK = (240, 100, 160)
BLK = (70, 160, 205); BLK2 = (50, 130, 180); WOOD = (175, 115, 65); WOOD2 = (140, 88, 48)
PCOL = [(240, 120, 150), (120, 170, 240), (255, 200, 80), (140, 210, 140), (190, 140, 230), (255, 160, 110)]
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]

mel = S.mel
SONG1 = [
    mel("Rain ~y day, let's play in ~side,", "G4 C5 C5 E5 D5 C5 A4", ".5 .5 .5 .5 1 1 4"),
    mel("Build a fort, so big and wide!", "A4 C5 D5 E5 G5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Pil ~lows here and pil ~lows there,", "E5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Dot, dot, ZOOM! Up in the air!", "C5 C5 C5 E5 G5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Blan ~ket roof and chairs so strong,", "G4 C5 C5 E5 D5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Snug ~gle in and sing a song!", "A4 C5 D5 E5 G5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Pil ~low fort, our co ~zy place,", "E5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Big ~gest smile on ev ~ery face!", "G5 E5 D5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, pil ~lows, big and high!", "C5 D5 E5 C5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Big ones at the bot ~tom, try!", "D5 E5 F5 D5 A5 G5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, five, all in a row,", "E5 F5 G5 E5 C6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Six and sev ~en, nice and slow!", "G5 G5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Eight and nine, the small ones go,", "C5 D5 E5 C5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("TEN on top! Our fort can grow!", "D5 E5 F5 D5 A5 G5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Clip the blan ~ket, cor ~ners four,", "E5 E5 F5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Pil ~low fort! Let's play some more!", "G5 E5 G5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Thank you, Dot ~tie, Dot, dot, ZOOM!", "G5 E5 D5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 118, 112, 126
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 13.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 22.0), ("try2", 20.0), ("callresp", 14.0), ("froggy", 18.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 20.0), ("sad", 9.0), ("lesson", 23.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 18.0), ("chase", 48.0),
         ("quiz", 15.0), ("land", 22.0), ("reveal", 13.0), ("shadows", 19.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
AVAL_U, POP_U = 6.6, 15.0          # try3: the pillow tower falls / Papa pops out
HOOK_BEAT, HOOK_U = "try3", AVAL_U + 1.2
SPEED = 450.0

DLG = [
    ("open", 2.6, "kid", "It's raining... no park today."), ("open", 4.6, "papa", "Let's build a PILLOW FORT!"), ("open", 8.6, "kid", "YAY! A fort!"),
    ("plan", 0.6, "papa", "Pillows and chairs..."), ("plan", 4.4, "kid", "...and a blanket roof!"), ("plan", 8.4, "star", "And a flag on top!"),
    ("meet", 0.6, "kid", "Tap, tap? Who's there?"), ("meet", 3.6, "dottie", "It's me, Dottie!"), ("meet", 6.6, "dottie", "Dot, dot, ZOOM! Brrr!"),
    ("meet", 9.6, "kid", "Build a fort with us!"),
    ("count", 0.6, "papa", "Count the pillows!"), ("count", 9.0, "kid", "FIVE pillows!"),
    ("try1", 2.4, "papa", "This blanket is the roof!"), ("try1", 4.4, "papa", "Too short... TUG!"), ("try1", 9.0, "kid", "Papa is a BURRITO!"),
    ("try1", 12.6, "dottie", "A blanket burrito!"), ("try1", 15.6, "papa", "Help! I can't move!"), ("try1", 18.6, "kid", "Spin, Papa, spin!"),
    ("try2", 2.2, "papa", "I'll stand up here..."), ("try2", 3.8, "papa", "Whoa! It has WHEELS!"), ("try2", 8.8, "kid", "Papa, the bookshelf!"),
    ("try2", 12.6, "dottie", "Papa has a BOOK hat!"), ("try2", 16.2, "papa", "Once upon a time... ow."),
    ("callresp", 0.6, "dottie", "Can you STACK like me?"), ("callresp", 4.6, "dottie", "Now say COZY!"), ("callresp", 8.6, "kid", "Freeze like a pillow!"),
    ("froggy", 1.4, "kid", "Where is Froggy?"), ("froggy", 4.8, "papa", "Froggy? Froggy!"), ("froggy", 8.4, "dottie", "A HOPPING pillow!"),
    ("froggy", 12.0, "frog", "Ribbit! Peek-a-boo!"), ("froggy", 14.6, "kid", "He was in the pillowcase!"),
    ("try3", 2.4, "papa", "The TALLEST fort ever!"), ("try3", 4.0, "papa", "One more pillow..."), ("try3", 5.4, "kid", "Papa, it's wobbling!"),
    ("try3", 10.0, "kid", "Papa is a PILLOW MOUNTAIN!"), ("try3", 13.2, "dottie", "Peek-a-boo, Papa!"), ("try3", 17.6, "papa", "Feathers... ACHOO!"),
    ("try4", 2.2, "papa", "A fan will puff it up!"), ("try4", 3.8, "papa", "Fan on HIGH!"), ("try4", 7.6, "papa", "A GHOOOST!"),
    ("try4", 11.4, "kid", "It's the lamp, Papa!"), ("try4", 14.2, "dottie", "Boo! Ha ha!"), ("try4", 17.0, "papa", "I knew that..."),
    ("sad", 1.0, "papa", "Our fort keeps falling..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "dottie", "BIG pillows at the bottom!"), ("lesson", 3.6, "dottie", "Small pillows on top!"), ("lesson", 7.4, "dottie", "Then CLIP the corners!"),
    ("lesson", 11.4, "kid", "I have clips!"), ("lesson", 15.0, "papa", "Slow and steady!"), ("lesson", 18.6, "dottie", "Let's build! ZOOM!"),
    ("twist", 0.6, "kid", "Our fort is perfect!"), ("twist", 3.0, "frog", "Zzz..."), ("twist", 5.4, "kid", "The robot vacuum!"),
    ("twist", 9.4, "papa", "It's taking our blanket!"), ("twist", 13.0, "dottie", "And Froggy! ZOOM!"),
    ("chase", 3.4, "papa", "Stop, robot!"), ("chase", 9.4, "kid", "Look out! Toy cars!"), ("chase", 16.0, "papa", "Whoops-a-daisy!"),
    ("chase", 19.6, "kid", "The coat rack!"), ("chase", 23.8, "papa", "Who turned off the lights?"), ("chase", 29.6, "kid", "The laundry basket!"),
    ("chase", 34.0, "papa", "Hop!"), ("chase", 40.6, "dottie", "I'll press the button!"), ("chase", 44.4, "kid", "It turned! Oh no!"),
    ("land", 0.8, "kid", "Go, Dottie, go!"), ("land", 2.2, "dottie", "Dot, dot, ZOOM!"), ("land", 4.4, "dottie", "Click! OFF!"),
    ("land", 7.0, "frog", "Ribbit? Is it morning?"), ("land", 11.0, "kid", "He slept the whole time!"), ("land", 14.4, "papa", "Hooray for Dottie!"),
    ("land", 18.0, "kid", "Thank you, Dottie!"),
    ("reveal", 4.2, "papa", "Big on the bottom..."), ("reveal", 6.4, "dottie", "...small on top!"), ("reveal", 8.8, "kid", "Our fort is the BEST!"),
    ("shadows", 0.6, "kid", "Flashlight time!"), ("shadows", 3.2, "kid", "A bunny!"), ("shadows", 7.2, "papa", "A bird! Tweet!"),
    ("shadows", 11.2, "dottie", "That's ME! Dot, dot!"), ("shadows", 15.2, "kid", "A big heart!"),
]
DLGT = ST.dialogue_times(TL, DLG)
DLGT[0] = (DLGT[0][0], min(DLGT[0][1], DLGT[1][0]),) + DLGT[0][2:]   # the first rainy-day bubble ends when Papa's starts (no overlap)

# ---------------- props ----------------
def Tf(x, y, s, rot):
    ca, sa = math.cos(rot), math.sin(rot)
    return lambda px, py: (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)

def heart(d, x, y, r, col=RED):
    d.ellipse([x - r, y - r * 0.8, x, y + r * 0.2], fill=col); d.ellipse([x, y - r * 0.8, x + r, y + r * 0.2], fill=col)
    d.polygon([(x - r * 0.95, y - r * 0.2), (x + r * 0.95, y - r * 0.2), (x, y + r)], fill=col)

def pillow(d, cx, cy, w, h, col, rot=0.0, open_=False):
    """a puffy pillow (superellipse) centred at (cx, cy)."""
    if w < 6 or h < 4: return
    T = Tf(cx, cy, 1.0, rot)
    pts = []
    for a in np.linspace(0, 2 * math.pi, 40, endpoint=False):
        c, s_ = math.cos(a), math.sin(a)
        px = w / 2 * math.copysign(abs(c) ** 0.55, c); py = h / 2 * math.copysign(abs(s_) ** 0.55, s_)
        pts.append(T(px, py))
    d.polygon(pts, fill=col, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=4)
    for sx in (-1, 1):
        for sy in (-1, 1):
            a = T(sx * w * 0.42, sy * h * 0.36); d.line([a, T(sx * w * 0.32, sy * h * 0.22)], fill=tuple(int(v * 0.82) for v in col), width=3)
    d.line([T(-w * 0.3, -h * 0.05), T(w * 0.3, -h * 0.05)], fill=tuple(min(255, int(v * 1.12)) for v in col), width=4)
    if open_:
        a, b = T(w / 2 - 6, -h * 0.38), T(w / 2 - 6, h * 0.38); d.line([a, b], fill=OUTL, width=5)

def chair(d, x, base, side=-1, s=1.0):
    """a wooden dining chair; the backrest is on `side` (-1 left, +1 right)."""
    sy = base - 230 * s; bx = x + side * 85 * s
    for lx in (x - 85 * s + 10, x + 85 * s - 10): d.rectangle([lx - 10 * s, sy, lx + 10 * s, base], fill=WOOD2, outline=OUTL, width=4)
    d.rectangle([bx - 12 * s, base - 520 * s, bx + 12 * s, sy], fill=WOOD, outline=OUTL, width=4)
    d.rounded_rectangle([x - 100 * s, sy - 22 * s, x + 100 * s, sy + 12 * s], radius=10, fill=WOOD, outline=OUTL, width=5)
    for k in range(3):
        yy = base - (500 - 70 * k) * s; d.rectangle([bx - 14 * s, yy - 10 * s, bx + 14 * s, yy + 10 * s], fill=WOOD2, outline=OUTL, width=3)
    return bx, base - 520 * s

def roof(d, x0, y0, x1, y1, sag=40, hang=0.0, col=BLK, t=0.0, tail=0, arch=0.0):
    """the blanket from (x0, y0) to (x1, y1), drooping sag; hang = how far it hangs down; arch = doorway cut in the middle; tail = extra on the floor (right)."""
    qs = np.linspace(0, 1, 16)
    top = [(x0 + (x1 - x0) * q, y0 + (y1 - y0) * q + sag * math.sin(math.pi * q)) for q in qs]
    if tail > 0:
        pts = [(x0 - 20, y0 + hang)] + top + [(x1 + 20, FL - 10), (x1 + 20 + tail, FL - 10), (x1 + 20 + tail, FL + 30), (x1 - 10, FL + 30)]
    else:
        hem = [(x + 10 * math.sin(q * 14 + t * 2) * (hang > 60), y + hang - arch * math.sin(math.pi * q) ** 0.7 + 8 * math.sin(q * 17)) for (x, y), q in zip(top, qs)]
        pts = top + hem[::-1]
    d.polygon(pts, fill=col, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=5)
    rnd = random.Random(4)
    for k in range(9):
        q = (k + 0.5) / 9; px, py = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q + sag * math.sin(math.pi * q) + 22 + rnd.uniform(0, max(1, (hang - arch * math.sin(math.pi * q)) * 0.6))
        B.star(d, px, py, 11, (255, 225, 90))
    for k in range(6):
        q = (k + 0.5) / 6; px = x0 + (x1 - x0) * q; d.line([(px, y0 + (y1 - y0) * q + sag * math.sin(math.pi * q) + 4), (px - 10, y0 + (y1 - y0) * q + sag * math.sin(math.pi * q) + 36)], fill=BLK2, width=3)

def clip(d, x, y, col=ORANGE, s=1.0):
    d.polygon([(x - 12 * s, y - 34 * s), (x + 12 * s, y - 34 * s), (x + 8 * s, y + 26 * s), (x - 8 * s, y + 26 * s)], fill=col, outline=OUTL)
    d.ellipse([x - 7 * s, y - 10 * s, x + 7 * s, y + 4 * s], fill=(200, 200, 210), outline=OUTL, width=2)

def flag(d, x, y, t=0.0, s=1.0):
    d.line([(x, y), (x, y - 160 * s)], fill=OUTL, width=int(8 * s))
    w = 8 * math.sin(t * 6)
    d.polygon([(x, y - 160 * s), (x + 100 * s, y - 140 * s + w), (x, y - 110 * s)], fill=RED, outline=OUTL)
    B.star(d, x + 32 * s, y - 136 * s, 12 * s, YEL)

def lights(d, x0, x1, y, t, sag=40):
    pts = [(x0 + (x1 - x0) * q, y + sag * math.sin(math.pi * q)) for q in np.linspace(0, 1, 30)]
    d.line(pts, fill=(80, 90, 80), width=3)
    for k in range(13):
        q = (k + 0.5) / 13; px, py = x0 + (x1 - x0) * q, y + sag * math.sin(math.pi * q) + 10
        on = 0.6 + 0.4 * math.sin(t * 4 + k * 1.7); c = RC[k % 6]; c = tuple(int(255 - (255 - v) * on) for v in c)
        d.ellipse([px - 11, py - 4, px + 11, py + 22], fill=c, outline=OUTL, width=2)

def fort(d, t, n=10, roof_k=1.0, clips=4, flagk=1.0, lit=False, flap=False, ch=True):
    """the finished pillow fort (lesson way): chairs, 10 pillows, blanket roof with a doorway, clips, flag, twinkle lights."""
    tx0, tx1, ty = CH1 - 85, CH2 + 85, FL - 520
    if ch: chair(d, CH1, FL - 4, -1); chair(d, CH2, FL - 4, 1)
    if roof_k > 0: roof(d, tx0, ty, tx1, ty, 30, 470 * roof_k, t=t, arch=0 if flap else 330 * roof_k)
    for k, (x, y, w, h) in enumerate(PSPOTS[:n]): pillow(d, x, y, w, h, PCOL[k % 6])
    if roof_k > 0:
        for k, (x, y) in enumerate([(tx0 - 6, ty + 30), (tx1 + 6, ty + 30), (tx0 - 6, ty + 120), (tx1 + 6, ty + 120)][:clips]): clip(d, x, y, RC[k])
    if flagk > 0: flag(d, FCX, ty + 30, t, flagk)
    if lit: lights(d, tx0, tx1, ty + 6, t)
PSPOTS = [(CH1 - 30, FL - 48, 210, 100), (CH2 + 30, FL - 48, 210, 100), (CH1 - 30, FL - 145, 200, 96), (CH2 + 30, FL - 145, 200, 96),
          (CH1 - 30, FL - 232, 160, 80), (CH2 + 30, FL - 232, 160, 80), (CH1 - 30, FL - 304, 126, 66), (CH2 + 30, FL - 304, 126, 66),
          (FCX - 70, FL - 548, 120, 60), (FCX + 70, FL - 548, 120, 60)]

def book(d, x, y, s=1.0, col=(200, 70, 70), rot=0.0, open_=False):
    T = Tf(x, y, s, rot)
    if open_:
        for sx in (-1, 1):
            pts = [T(0, 0), T(sx * 70, -14), T(sx * 70, 30), T(0, 40)]
            d.polygon(pts, fill=(255, 250, 235), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=4)
            for j in range(3): d.line([T(sx * 14, 6 + 9 * j), T(sx * 56, -6 + 9 * j)], fill=(170, 170, 180), width=2)
        pts = [T(-74, -16), T(0, -4), T(74, -16), T(74, -8), T(0, 4), T(-74, -8)]
        d.polygon([T(-74, -16), T(74, -16), T(74, -22), T(-74, -22)], fill=col, outline=OUTL)
        return
    pts = [T(-22, -60), T(22, -60), T(22, 60), T(-22, 60)]
    d.polygon(pts, fill=col, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=4)
    d.line([T(-22, -40), T(22, -40)], fill=(255, 230, 120), width=4)

def rolly(d, x, base, s=1.0, spin=0.0):
    """an office chair on wheels (seat at base - 250)."""
    sy = base - 250 * s
    for k in range(5):
        a = spin + k * 2 * math.pi / 5; ex = x + 90 * s * math.cos(a); ey = base - 30 * s + 14 * s * math.sin(a)
        d.line([(x, base - 50 * s), (ex, ey)], fill=OUTL, width=int(12 * s)); d.ellipse([ex - 16 * s, ey - 6 * s, ex + 16 * s, ey + 22 * s], fill=(60, 60, 70), outline=OUTL, width=3)
    d.rectangle([x - 10 * s, sy, x + 10 * s, base - 50 * s], fill=(150, 150, 160), outline=OUTL, width=3)
    d.rounded_rectangle([x - 110 * s, sy - 30 * s, x + 110 * s, sy + 10 * s], radius=16, fill=(60, 110, 200), outline=OUTL, width=5)

def fan(d, x, base, t, speed=0.0, s=1.0):
    """a floor fan facing right; speed 0..1 spins the blades."""
    cx, cy = x, base - 420 * s
    d.rectangle([x - 12 * s, cy, x + 12 * s, base - 20 * s], fill=(200, 205, 215), outline=OUTL, width=4)
    d.ellipse([x - 90 * s, base - 30 * s, x + 90 * s, base + 10 * s], fill=(200, 205, 215), outline=OUTL, width=4)
    d.ellipse([cx - 40 * s, cy - 130 * s, cx + 40 * s, cy + 130 * s], fill=(230, 235, 245), outline=OUTL, width=6)
    ang = t * 40 * speed
    for k in range(3):
        a = ang + k * 2.094; d.ellipse([cx + 4 * s - 18 * s, cy + 90 * s * math.sin(a) - 40 * s, cx + 4 * s + 18 * s, cy + 90 * s * math.sin(a) + 40 * s] if abs(math.sin(a)) > 0.1 else [cx - 10 * s, cy - 40 * s, cx + 10 * s, cy + 40 * s], fill=(90, 170, 230), outline=OUTL, width=3)
    d.ellipse([cx - 16 * s, cy - 16 * s, cx + 16 * s, cy + 16 * s], fill=(255, 205, 60), outline=OUTL, width=3)
    for k in range(5): d.line([(cx - 36 * s, cy - 110 * s + 55 * k * s), (cx + 36 * s, cy - 110 * s + 55 * k * s)], fill=(160, 165, 175), width=2)

LAMPX = 1750
def lamp(d, x, base, on=True, ghost=0.0, t=0.0):
    if on:
        g = Image.new("L", (1, 1))
        r = 150; d.ellipse([x - r, base - 560 - r * 0.7, x + r, base - 560 + r * 0.7], fill=(255, 246, 200))
    d.ellipse([x - 70, base - 20, x + 70, base + 14], fill=(90, 90, 100), outline=OUTL, width=4)
    d.rectangle([x - 8, base - 520, x + 8, base - 10], fill=(120, 120, 130), outline=OUTL, width=3)
    if ghost <= 0:
        d.polygon([(x - 60, base - 620), (x + 60, base - 620), (x + 95, base - 500), (x - 95, base - 500)], fill=(255, 220, 130) if on else (240, 210, 150), outline=OUTL)
        d.line([(x - 60, base - 620), (x + 60, base - 620), (x + 95, base - 500), (x - 95, base - 500), (x - 60, base - 620)], fill=OUTL, width=5)
    else:
        top = base - 660; bot = base - 300 + 60 * (1 - ghost)
        pts = [(x - 160, bot)] + [(x - 160 + 320 * q, bot - 22 * math.sin(q * 11 + t * 5)) for q in np.linspace(0, 1, 9)] + [(x + 160, bot)]
        pts += [(x + 160 - 20 * q, top + 120 - 120 * math.sin(math.pi / 2 * q)) for q in np.linspace(0, 1, 4)]
        pts += [(x + 140 * math.cos(a), top + 120 - 120 * math.sin(a)) for a in np.linspace(0, math.pi, 10)]
        pts += [(x - 140 - 20 * q, top + 120 * q) for q in np.linspace(0, 1, 4)]
        d.polygon(pts, fill=(170, 225, 250), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=5)
        for sx in (-1, 1): d.ellipse([x + sx * 44 - 18, top + 110, x + sx * 44 + 18, top + 160], fill=(40, 70, 110))
        d.ellipse([x - 24, top + 190, x + 24, top + 236], fill=(40, 70, 110))
        for k in range(4): B.star(d, x - 100 + 66 * k, top + 280 + 20 * (k % 2), 11, (255, 225, 90))

def robo(d, x, base, t, on=True, s=1.0, mirror=False, spin=0.0):
    """a round robot vacuum with LED eyes and a big button on top."""
    w, h = 140 * s, 46 * s
    d.ellipse([x - w, base - 20 * s, x + w, base + 14 * s], fill=(70, 75, 90), outline=OUTL, width=4)
    d.rectangle([x - w, base - h - 4 * s, x + w, base - 4 * s], fill=(70, 75, 90))
    d.line([(x - w, base - h - 4 * s), (x - w, base - 4 * s)], fill=OUTL, width=4); d.line([(x + w, base - h - 4 * s), (x + w, base - 4 * s)], fill=OUTL, width=4)
    d.ellipse([x - w, base - h - 30 * s, x + w, base - h + 22 * s], fill=(200, 205, 220), outline=OUTL, width=4)
    bc = (80, 210, 110) if on else (230, 60, 60)
    d.ellipse([x - 30 * s, base - h - 18 * s, x + 30 * s, base - h + 8 * s], fill=bc, outline=OUTL, width=3)
    fx = x + (-1 if mirror else 1) * (w * 0.55) * math.cos(spin)
    for k in (-1, 1):
        ex = fx + k * 22 * s; c = (90, 230, 255) if on and (t * 2) % 3 > 0.15 else (60, 90, 110)
        d.rounded_rectangle([ex - 9 * s, base - 34 * s, ex + 9 * s, base - 18 * s], radius=4, fill=c)
    for k in range(3):
        a = t * 20 * on + k * 2.1; bx = x + (-1 if mirror else 1) * (w - 10 * s); d.line([(bx, base + 4 * s), (bx + 26 * s * math.cos(a), base + 4 * s + 8 * s * math.sin(a))], fill=OUTL, width=3)
    return x, base - h - 5 * s

def toycar(d, x, base, col=RED, s=1.0):
    d.rounded_rectangle([x - 40 * s, base - 30 * s, x + 40 * s, base - 8 * s], radius=8, fill=col, outline=OUTL, width=3)
    d.rounded_rectangle([x - 20 * s, base - 48 * s, x + 18 * s, base - 28 * s], radius=6, fill=(200, 230, 255), outline=OUTL, width=3)
    for wx in (x - 24 * s, x + 24 * s): d.ellipse([wx - 11 * s, base - 18 * s, wx + 11 * s, base + 4 * s], fill=(50, 50, 60), outline=OUTL, width=2)

def coatrack(d, x, base, items=True):
    d.rectangle([x - 10, base - 640, x + 10, base], fill=WOOD2, outline=OUTL, width=4)
    d.polygon([(x - 80, base), (x + 80, base), (x + 10, base - 40), (x - 10, base - 40)], fill=WOOD2, outline=OUTL)
    for sx in (-1, 1): d.line([(x, base - 600), (x + sx * 60, base - 640)], fill=OUTL, width=10)
    if items:
        d.polygon([(x - 120, base - 590), (x - 20, base - 590), (x - 10, base - 320), (x - 140, base - 320)], fill=(180, 70, 60), outline=OUTL)
        winter_hat(d, x + 70, base - 610, 0.8)

def winter_hat(d, x, y, s=1.0):
    """a knitted hat whose bottom edge sits at (x, y)."""
    d.chord([x - 110 * s, y - 150 * s, x + 110 * s, y + 70 * s], 180, 360, fill=(80, 160, 230), outline=OUTL, width=5)
    d.rounded_rectangle([x - 120 * s, y - 30 * s, x + 120 * s, y + 14 * s], radius=12, fill=(255, 255, 255), outline=OUTL, width=4)
    for k in range(5): d.line([(x - 80 * s + 40 * k * s, y - 30 * s), (x - 80 * s + 40 * k * s, y - 120 * s + 20 * abs(k - 2) * s)], fill=(60, 130, 200), width=3)
    d.ellipse([x - 34 * s, y - 190 * s, x + 34 * s, y - 122 * s], fill=(255, 255, 255), outline=OUTL, width=4)

def basket(d, x, base):
    d.polygon([(x - 150, base - 180), (x + 150, base - 180), (x + 120, base), (x - 120, base)], fill=(240, 230, 210), outline=OUTL)
    d.line([(x - 150, base - 180), (x + 150, base - 180), (x + 120, base), (x - 120, base), (x - 150, base - 180)], fill=OUTL, width=5)
    for k in range(6): d.line([(x - 125 + 50 * k, base - 170), (x - 105 + 42 * k, base - 10)], fill=(200, 185, 160), width=4)
    for k, c in enumerate((RED, BLUE, YEL)): d.ellipse([x - 120 + 80 * k, base - 230, x - 40 + 80 * k, base - 170], fill=c, outline=OUTL, width=3)

def feather(d, x, y, rot=0.0, s=1.0):
    T = Tf(x, y, s, rot)
    pts = [T(0, -24), T(8, -8), T(6, 14), T(0, 24), T(-6, 14), T(-8, -8)]
    d.polygon(pts, fill=(255, 255, 255), outline=(150, 150, 160)); d.line([T(0, -22), T(0, 26)], fill=(180, 180, 190), width=2)

def zzz(d, x, y, t, n=3):
    for k in range(n):
        q = (t * 0.7 + k / n) % 1.0; B.big_text(d, (x + 30 * q + 20 * k, y - 120 * q), "z", int(34 + 22 * q), (110, 120, 200), 1.0)

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0: pillow(d, cx, cy + 8, 80, 44, PCOL[0]); pillow(d, cx, cy - 26, 60, 34, PCOL[1])
        elif k == 1: chair(d, cx, cy + 42, -1, 0.16)
        elif k == 2: d.polygon([(cx - 44, cy - 20), (cx + 44, cy - 20), (cx + 40, cy + 26), (cx - 40, cy + 26)], fill=BLK, outline=OUTL); B.star(d, cx, cy + 2, 10, YEL)
        elif k == 3: flag(d, cx - 12, cy + 44, 0.0, 0.5)
        else:
            d.polygon([(cx - 46, cy + 34), (cx - 46, cy - 6), (cx, cy - 40), (cx + 46, cy - 6), (cx + 46, cy + 34)], fill=BLK, outline=OUTL)
            d.chord([cx - 18, cy - 2, cx + 18, cy + 64], 180, 360, fill=(40, 60, 90))
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        lab = ["PILLOWS", "CHAIRS", "BLANKET", "FLAG", "FORT!"][k]
        B.big_text(d, (cx, cy + 100), lab, 46, BLUE if k < 4 else ORANGE, 1.0)

# ---------------- backgrounds ----------------
WIN = (380, 170, 760, 520)
def wall(d, c0=(255, 238, 210), c1=(247, 224, 192)):
    for k in range(0, W, 80): d.rectangle([k, 0, k + 40, 820], fill=c0); d.rectangle([k + 40, 0, k + 80, 820], fill=c1)
def floor(d, y=830, col=(205, 150, 100)):
    d.rectangle([0, y - 22, W, y + 4], fill=(255, 255, 255), outline=OUTL, width=3)
    d.rectangle([0, y + 4, W, H], fill=col); d.line([(0, y + 4), (W, y + 4)], fill=OUTL, width=4)
    for k in range(5): d.line([(0, y + 40 + 52 * k), (W, y + 40 + 52 * k)], fill=tuple(int(v * 0.88) for v in col), width=3)
    for k in range(14): d.line([(k * 150 + 75 * (k % 2), y + 40), (k * 150 + 75 * (k % 2), H)], fill=tuple(int(v * 0.9) for v in col), width=2)
def bookshelf(d, x0, x1, y0, y1):
    d.rectangle([x0, y0, x1, y1], fill=WOOD2, outline=OUTL, width=6)
    rows = 4; hh = (y1 - y0) / rows; rnd = random.Random(2)
    for r in range(rows):
        ys = y0 + hh * (r + 1); d.rectangle([x0 + 12, ys - 10, x1 - 12, ys], fill=WOOD, outline=OUTL, width=2)
        x = x0 + 18
        while x < x1 - 40:
            bw = rnd.randint(18, 30); bh = rnd.randint(int(hh * 0.55), int(hh * 0.8))
            d.rectangle([x, ys - 10 - bh, x + bw, ys - 10], fill=RC[rnd.randint(0, 5)], outline=OUTL, width=2); x += bw + 3
def make_room():
    img = Image.new("RGB", (W, H), (255, 238, 210)); d = ImageDraw.Draw(img); wall(d)
    x0, y0, x1, y1 = WIN
    d.rectangle([x0 - 16, y0 - 16, x1 + 16, y1 + 16], fill=(255, 255, 255), outline=OUTL, width=5)
    d.rectangle([x0, y0, x1, y1], fill=(150, 170, 195))
    for (cx, cy, s) in ((470, 230, 0.5), (680, 260, 0.45)): K.cloud(d, cx, cy, s, (210, 215, 225))
    d.rectangle([x0, y1 - 90, x1, y1], fill=(110, 160, 110))
    d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(255, 255, 255), width=10); d.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], fill=(255, 255, 255), width=10)
    d.rectangle([x0 - 40, y1 + 10, x1 + 40, y1 + 34], fill=(255, 255, 255), outline=OUTL, width=4)
    for sx, xx in ((-1, x0 - 30), (1, x1 + 30)):
        d.polygon([(xx - 60, y0 - 50), (xx + 60, y0 - 50), (xx + 40 * sx + 30, y1 + 70), (xx - 40 + 40 * sx, y1 + 70)], fill=(225, 90, 90), outline=OUTL)
    d.rectangle([x0 - 120, y0 - 60, x1 + 120, y0 - 40], fill=WOOD2, outline=OUTL, width=3)
    bookshelf(d, 10, 240, 300, 812)
    d.rectangle([1150, 120, 1370, 290], fill=(255, 250, 230), outline=WOOD2, width=14)
    d.ellipse([1230, 150, 1290, 210], fill=YEL, outline=OUTL, width=3); d.polygon([(1165, 275), (1240, 200), (1300, 255), (1330, 225), (1355, 275)], fill=(110, 190, 110), outline=OUTL)
    floor(d)
    d.ellipse([700, 915, 1820, 1065], fill=(230, 120, 110), outline=OUTL, width=5); d.ellipse([780, 935, 1740, 1045], fill=(250, 200, 130))
    return img
def rain(d, t):
    x0, y0, x1, y1 = WIN
    for k in range(26):
        x = x0 + (k * 53) % (x1 - x0); y = y0 + ((t * 700 + k * 97) % (y1 - y0 - 30))
        d.line([(x, y), (x - 6, y + 26)], fill=(220, 235, 255), width=3)
TILE_KIND = ["kitchen", "hall", "laundry", "hall", "kitchen", "hall"]
def make_tile(kind, i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    if kind == "kitchen":
        wall(d, (235, 245, 235), (225, 238, 228))
        d.rectangle([0, 560, W, 830], fill=(250, 250, 245), outline=OUTL, width=4); d.rectangle([0, 540, W, 566], fill=(170, 130, 90), outline=OUTL, width=3)
        for k in range(8): d.rectangle([20 + 240 * k, 590, 230 + 240 * k, 800], fill=(140, 200, 190), outline=OUTL, width=4); d.ellipse([200 + 240 * k, 690, 214 + 240 * k, 704], fill=OUTL)
        for k in range(4): d.rectangle([60 + 480 * k, 120, 360 + 480 * k, 330], fill=(140, 200, 190), outline=OUTL, width=4); d.line([(210 + 480 * k, 120), (210 + 480 * k, 330)], fill=OUTL, width=3)
        d.rectangle([1500, 300, 1700, 830], fill=(245, 245, 250), outline=OUTL, width=5); d.line([(1500, 500), (1700, 500)], fill=OUTL, width=4)
        for k, c in enumerate((RED, YEL, BLUE)): d.ellipse([1530 + 50 * k, 360, 1560 + 50 * k, 390], fill=c, outline=OUTL, width=2)
        floor(d, 830, (225, 225, 235))
        for k in range(14): d.line([(k * 150, 834), (k * 150, H)], fill=(200, 200, 212), width=3)
    elif kind == "hall":
        wall(d, (230, 225, 250), (220, 214, 244))
        for k, x in enumerate((300, 1100)):
            d.rectangle([x - 130, 330, x + 130, 830], fill=WOOD, outline=OUTL, width=6); d.ellipse([x + 80, 570, x + 104, 594], fill=YEL, outline=OUTL)
            for j in range(2): d.rectangle([x - 100, 360 + 230 * j, x + 100, 550 + 230 * j - 20], outline=WOOD2, width=5)
        for k, x in enumerate((700, 1550)):
            d.rectangle([x - 110, 230, x + 110, 400], fill=(255, 250, 235), outline=WOOD2, width=12)
            if k == 0: heart(d, x, 300, 50, PINK)
            else: B.star(d, x, 315, 60, YEL)
        floor(d, 830, (190, 135, 90))
        d.rectangle([0, 960, W, 1040], fill=(110, 140, 210)); d.line([(0, 960), (W, 960)], fill=OUTL, width=3)
    else:
        wall(d, (230, 240, 255), (220, 232, 250))
        for k, x in enumerate((420, 720)):
            d.rounded_rectangle([x - 140, 450, x + 140, 830], radius=16, fill=(250, 250, 252), outline=OUTL, width=5)
            d.ellipse([x - 90, 540, x + 90, 720], fill=(170, 210, 240), outline=OUTL, width=6); d.ellipse([x - 60, 570, x + 60, 690], fill=(200, 230, 250))
            d.rectangle([x - 120, 466, x - 40, 494], fill=(200, 205, 215), outline=OUTL, width=2)
        d.rectangle([1150, 250, 1750, 280], fill=WOOD2, outline=OUTL, width=3)
        for k in range(6): d.rectangle([1180 + 95 * k, 180, 1250 + 95 * k, 250], fill=RC[k], outline=OUTL, width=3)
        floor(d, 830, (225, 225, 235))
    return img
_TILES = {}
def tile(i):
    key = i % len(TILE_KIND)
    if key not in _TILES: _TILES[key] = make_tile(TILE_KIND[key], key)
    return _TILES[key]
def strip_bg(scroll):
    i0 = int(scroll // W); off = scroll - i0 * W
    img = Image.new("RGB", (W, H)); img.paste(tile(i0), (int(-off), 0)); img.paste(tile(i0 + 1), (int(W - off), 0))
    return img
ROOM = make_room(); HALL = make_tile("hall", 1)

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def buzz(mix, st, dur=0.6, amp=0.1): mix.add(st, S.dottie_buzz(dur, amp))
def puff(mix, st, amp=0.25): mix.add(st, S.whoosh(0.25, amp, False, seed=int(st * 11) % 97)); mix.thud(st + 0.05, amp * 0.4)
def bonk(mix, st, amp=0.7): S.hit(mix, st, amp); mix.thud(st, amp * 0.7); mix.boing(st + 0.05, amp * 0.5)
def beep(mix, st, amp=0.1, n=2):
    for k in range(n): mix.tone(st + k * 0.16, 1320.0 + 220 * (k % 2), 0.09, amp, "toy")
def chimes(mix, st, amp=0.12): mix.chime(st, (1046.5, 1318.5, 1568.0, 2093.0), amp)
def rainsfx(mix, a, b, amp=0.05):
    k = 0
    while a + k * 0.9 < b: mix.add(a + k * 0.9, S.whoosh(0.9, amp, False, seed=50 + k % 9)); k += 1

def build_audio(path):
    mix = B.Mixer(TOTAL); T = TL.start
    hm = B.Mixer(3.3); A[HOOK_BEAT](hm, -HOOK_U); ST.dialogue_audio(hm, TL, DLG, only=HOOK_BEAT, shift=-TL[HOOK_BEAT] - HOOK_U)
    S.hit(hm, 0.0, 0.9); hm.add(0.0, S.whoosh(0.5, 0.5))
    seg = hm.out[:int(3.3 * K.SR)].copy(); seg[-int(0.25 * K.SR):] *= np.linspace(1, 0, int(0.25 * K.SR)); mix.add(0.0, seg)
    for ch, e in hm.mouth.items():
        env = mix.mouth.setdefault(ch, np.zeros(int(TOTAL * 30) + 10)); env[:len(e)] = np.maximum(env[:len(e)], e[:len(env)])
    ST.hook_sfx(mix)
    for n in TL.names:
        if n != "hook" and n in A: A[n](mix, T[n])
    ST.dialogue_audio(mix, TL, DLG)
    return mix.save(path)

A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    rainsfx(mix, T, T + 4.6, 0.08); ST.bed(mix, T, T + 4.4, "sad", 0.28, 80)
    ST.bed(mix, T + 4.4, T + 12, "happy", 0.34, 116); mix.chime(T + 4.6, (523.25, 659.25, 783.99, 1046.5), 0.1); puff(mix, T + 6.0, 0.2)
    mix.add(T + 8.8, B.word_yay(), 1.0, mouth="kid"); chimes(mix, T + 9.0, 0.12)
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 100)
    for k, st in enumerate((2.0, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
@a
def A_meet(mix, T):
    rainsfx(mix, T, T + 6.0, 0.06); ST.bed(mix, T, T + 3.6, "sneaky", 0.36)
    for k in range(3): mix.tone(T + 0.3 + k * 0.35, 900, 0.06, 0.18, "wood"); mix.tone(T + 2.0 + k * 0.35, 900, 0.06, 0.18, "wood")
    mix.add(T + 4.6, S.whoosh(0.4, 0.15)); S.dottie_zoom_sfx(mix, T + 5.4, 0.35); chimes(mix, T + 6.2, 0.12)
    for k in range(4): mix.add(T + 7.4 + k * 0.12, S.whistle_slide(900, 1100, 0.08, 0.05))
    ST.bed(mix, T + 6.0, T + 13, "happy", 0.34, 118); mix.add(T + 10.8, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["dottie"] * 2 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 3: S.dottie_zoom_sfx(mix, L["t0"] + 1.0, 0.18)
        if L["li"] == 2:
            for k in range(4): puff(mix, L["t0"] + 0.4 + k * 0.5, 0.1)
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 13, "happy", 0.32, 112)
    for k, st in enumerate(PIL_C): mix.add(T + st - 0.5, S.whistle_slide(500, 900, 0.4, 0.06)); puff(mix, T + st, 0.25); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + 2.4, "happy", 0.34, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    ST.bed(mix, T + 2.4, T + TUG_U, "sneaky", 0.34, 120)
    for k in range(6): mix.add(T + 2.6 + k * 0.7, S.whoosh(0.3, 0.12, seed=k)); mix.tone(T + 2.6 + k * 0.7, 300 + 60 * (k % 2), 0.1, 0.08, "pluck")
    mix.add(T + TUG_U, S.whistle_slide(300, 1200, 0.4, 0.12)); mix.add(T + TUG_U + 0.2, S.whoosh(0.8, 0.35)); mix.thud(T + BURR_U, 0.4)
    ST.bed(mix, T + BURR_U, T + 22, "happy", 0.3, 120); mix.add(T + 9.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(6): mix.boing(T + BURR_U + 0.8 + k * 0.9, 0.12)
    for k in range(10): mix.add(T + SPIN_U + k * 0.15, S.whoosh(0.15, 0.1, seed=20 + k))
    mix.add(T + SPIN_U + 1.4, S.whistle_slide(1400, 400, 0.8, 0.08))
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + 2.4, "sneaky", 0.34, 110); S.banner_sfx(mix, T + 0.2, 0.5); mix.thud(T + 2.2, 0.3)
    ST.bed(mix, T + 2.4, T + CRASH_U, "chase", 0.36)
    for k in range(int((CRASH_U - 3.0) / 0.25)): mix.tone(T + 3.0 + k * 0.25, 160 + 10 * (k % 3), 0.08, 0.05, "wood")
    mix.add(T + 4.4, whoa(), 0.8, mouth="papa"); mix.add(T + CRASH_U - 0.5, S.whistle_slide(400, 1200, 0.5, 0.1))
    bonk(mix, T + CRASH_U, 0.8)
    for k in range(6): mix.tone(T + CRASH_U + 0.3 + k * 0.18, 260 - 10 * k, 0.12, 0.12, "wood")
    mix.pop(T + CRASH_U + 1.6, 0.5)
    ST.bed(mix, T + CRASH_U + 1.0, T + 20, "happy", 0.3, 120); mix.add(T + 10.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.36, 120); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(6): puff(mix, T + 1.6 + k * 0.5, 0.12)
    mix.add(T + 5.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 5.4, (523.25, 659.25, 783.99), 0.1)
    mix.tone(T + 9.6, 880, 0.12, 0.15, "toy"); mix.gong(T + 9.6, 0.15)
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 18, "sneaky", 0.34, 104); mix.boing(T + 0.8, 0.4); puff(mix, T + 1.6, 0.3)
    for k in range(8): mix.boing(T + 6.0 + k * 0.5, 0.15); puff(mix, T + 6.2 + k * 0.5, 0.08)
    buzz(mix, T + 8.0, 0.6, 0.1)
    mix.pop(T + 11.6, 0.6); chimes(mix, T + 11.8, 0.12); mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + AVAL_U, "happy", 0.34, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(8): puff(mix, T + TOWER_T[k], 0.14); mix.tone(T + TOWER_T[k], NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6"][k]], 0.12, 0.08, "glock")
    for k in range(6): mix.tone(T + 4.8 + k * 0.3, 200 + 30 * (k % 2), 0.15, 0.1, "wood")
    mix.add(T + AVAL_U - 0.4, S.whistle_slide(1200, 300, 0.4, 0.12)); S.hit(mix, T + AVAL_U, 0.9)
    for k in range(10): puff(mix, T + AVAL_U + k * 0.07, 0.2)
    ST.bed(mix, T + AVAL_U + 0.6, T + 22, "party", 0.3, 120); mix.add(T + 10.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    buzz(mix, T + 12.6, 0.6, 0.1); mix.add(T + POP_U, S.whistle_slide(300, 1200, 0.5, 0.15)); mix.pop(T + POP_U + 0.1, 0.7)
    mix.add(T + 18.6, S.whistle_slide(500, 900, 0.2, 0.1)); S.hit(mix, T + 19.0, 0.4)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 2.4, "happy", 0.32, 116); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.tone(T + 2.4, 700, 0.06, 0.15, "wood"); mix.add(T + 2.4, S.whoosh(3.0, 0.1, True, seed=3)); mix.add(T + 3.6, S.whoosh(1.6, 0.25, True, seed=4))
    mix.add(T + BLOW_U, S.whoosh(1.2, 0.4)); mix.add(T + BLOW_U, S.whistle_slide(400, 900, 1.0, 0.08)); mix.thud(T + BLOW_U + 1.0, 0.2)
    ST.bed(mix, T + BLOW_U + 1.0, T + 11.0, "sneaky", 0.36, 96)
    mix.add(T + 7.4, S.whistle_slide(400, 1400, 0.5, 0.14)); mix.add(T + 7.9, whoa(7), 0.8, mouth="papa")
    ST.bed(mix, T + 11.0, T + 20, "happy", 0.3, 120); mix.add(T + 12.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    buzz(mix, T + 14.0, 0.6, 0.1); mix.pop(T + 14.8, 0.5); chimes(mix, T + 15.0, 0.1)
@a
def A_sad(mix, T):
    rainsfx(mix, T, T + 9, 0.05); ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 23, "calm", 0.34, 100)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    for k in range(4): mix.tone(T + 11.8 + k * 0.4, 1200, 0.05, 0.08, "wood")
    S.dottie_zoom_sfx(mix, T + 18.8, 0.25)
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["dottie"] * 2 + ["all"] * 6, chords=("C", "G", "Am", "F"))
    for k, ht in enumerate(PIL_T): puff(mix, ht, 0.14); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    for k, ct in enumerate(CLIP_T): mix.tone(ct, 1300, 0.05, 0.1, "wood")
    chimes(mix, CLIP_T[-1] + 0.4, 0.14)
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + 3.0, "calm", 0.3, 100)
    for k in range(3): mix.tone(T + 3.0 + k * 0.6, 300, 0.4, 0.04, "flute")
    ST.bed(mix, T + 4.4, T + 9.0, "sneaky", 0.36, 112)
    for k in range(int((TW_GRAB - 4.2) / 0.5)): mix.tone(T + 4.2 + k * 0.5, 120, 0.4, 0.06, "bass")
    beep(mix, T + 5.0, 0.1, 3); mix.add(T + TW_GRAB, S.whistle_slide(800, 300, 0.4, 0.1)); beep(mix, T + TW_GRAB + 0.6, 0.12, 4)
    mix.add(T + TW_GO, S.whoosh(1.2, 0.3)); ST.bed(mix, T + TW_GO, T + 18, "chase", 0.4)
    S.dottie_zoom_sfx(mix, T + 13.4, 0.3)
    for k in range(10): mix.thud(T + 15.0 + k * 0.3, 0.08)
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 48, "chase", 0.42)
    for k in range(int(48 / 0.3)): mix.thud(T + k * 0.3, 0.04)
    for k in range(int(48 / 0.8)): mix.tone(T + k * 0.8, 110, 0.5, 0.04, "bass")
    for k in range(int(48 / 3.0)): beep(mix, T + 1.0 + k * 3.0, 0.06, 2)
    tu = TOYS_U + PAPA_LAG; mix.add(T + tu, S.whistle_slide(400, 1400, 0.6, 0.1)); mix.add(T + tu + 0.6, whoa(4), 0.7, mouth="papa")
    for k in range(5): mix.tone(T + tu + k * 0.1, 1800 - 100 * k, 0.05, 0.05, "glock")
    cu = COAT_U + PAPA_LAG; mix.add(T + cu, S.whoosh(0.4, 0.3)); mix.thud(T + cu + 0.2, 0.3)
    bu = BASK_U + PAPA_LAG; mix.boing(T + bu + 0.2, 0.7)
    S.dottie_zoom_sfx(mix, T + 40.8, 0.3); beep(mix, T + 41.6, 0.12, 3); mix.add(T + 41.8, S.whoosh(0.4, 0.3)); bonk(mix, T + 42.4, 0.5)
    mix.riser(T + 44.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
@a
def A_land(mix, T):
    ST.bed(mix, T, T + CLICK_U, "chase", 0.4)
    for k in range(int(CLICK_U / 0.5)): mix.tone(T + k * 0.5, 120, 0.4, 0.06, "bass")
    buzz(mix, T + 1.4, 0.9, 0.12); S.dottie_zoom_sfx(mix, T + ZIP_U - 0.3, 0.4)
    mix.tone(T + CLICK_U, 1500, 0.04, 0.2, "wood"); mix.tone(T + CLICK_U + 0.05, 1000, 0.04, 0.15, "wood")
    mix.add(T + CLICK_U + 0.2, S.whistle_slide(900, 200, 0.8, 0.1)); chimes(mix, T + CLICK_U + 0.8, 0.12)
    ST.bed(mix, T + CLICK_U + 0.6, T + 22, "happy", 0.32, 116)
    mix.add(T + 7.0, S.whistle_slide(500, 900, 0.3, 0.06)); mix.add(T + 8.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.add(T + 14.4, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 18.4, (1318.5, 1568.0, 2093.0), 0.1)
@a
def A_reveal(mix, T):
    ST.bed(mix, T, T + 13, "happy", 0.34, 120); mix.riser(T, 1.2, 0.1); chimes(mix, T + 1.2, 0.16)
    for k in range(13): mix.tone(T + 1.6 + k * 0.12, NOTE[["C6", "E6", "G6"][k % 3]], 0.08, 0.04, "glock")
    mix.add(T + 2.2, B.word_wow(), 0.9, mouth="kid"); mix.add(T + 8.2, B.word_yay(), 1.0, mouth="kid")
@a
def A_shadows(mix, T):
    ST.bed(mix, T, T + 19, "calm", 0.36, 96); mix.tone(T + 1.4, 1400, 0.04, 0.15, "wood")
    for k, (kind, st) in enumerate(SHAD): mix.pop(T + st, 0.3); mix.chime(T + st + 0.1, (1046.5, 1318.5, 1568.0), 0.08)
    for k in range(4): mix.add(T + 7.6 + k * 0.4, S.whistle_slide(2300, 3100, 0.07, 0.06))
    S.dottie_zoom_sfx(mix, T + 10.6, 0.2); mix.add(T + 16.0, B.word_wow(), 0.9, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); S.dottie_zoom_sfx(mix, e + 3.0, 0.25); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    S.dottie_zoom_sfx(mix, T + 9.0, 0.25)

MOUTH = {}

# ---------------- scene helpers ----------------
def dot_hover(t): return FL - 240 + 18 * math.sin(t * 2.6)
def cast(sc, papa=True, kid=True, frog=True, star=True, dot=None):
    t = sc.t; br = math.sin(t * 2.2)
    if dot is None: dot = sc.te >= TL["meet"] + 5.4
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 620 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if dot: sc.actor("dottie", "dottie", DOTX + 30 * math.sin(t * 0.8), dot_hover(t), DS, z=4, fly=1.0, arm=30 + 10 * br, arm_l=-30, look=(-12, 4))
def hop(u, f=8, amp=40): return FL - abs(math.sin(u * f)) * amp
def hand(a, left=False):
    ang = math.radians(a.get("arm_l" if left else "arm", -28 if left else 25)); sh = (245, 625) if left else (455, 625)
    ln = 130 if left else 140
    lx, ly = sh[0] + ln * math.sin(ang), sh[1] + ln * math.cos(ang)
    if a.get("mirror"): lx = 700 - lx
    return a["x"] - 350 * a["s"] + lx * a["s"], a["feet"] - 900 * a["s"] + ly * a["s"]
def papa_top(a): return a["x"], B.head_y(a["s"], a["feet"]) - 230 * a["s"]
def arc(p0, p1, q, h=200):
    q = clamp(q); return p0[0] + (p1[0] - p0[0]) * q, p0[1] + (p1[1] - p0[1]) * q - h * math.sin(math.pi * q)
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def badge_ui(sc, n, label, col=ORANGE, ok=None):
    u = sc.u
    def f(img, d):
        ST.try_badge(d, n, u - 0.2, W - 150, 150, ok)
        if u < 2.6: B.big_text(d, (W / 2, 100), label, 100, col, pop(u - 0.3, 0.3) * (1 - clamp((u - 2.2) / 0.4)))
    sc.ui.append(f)
def dot_at(sc, x, feet, s=DS, **kw):
    k = dict(z=4, fly=1.0, arm=30, arm_l=-30, look=(-12, 4)); k.update(kw)
    return sc.actor("dottie", "dottie", x, feet, s, **k)
def chairs(sc, x1=CH1, x2=CH2):
    sc.back.append(lambda img, d: (chair(d, x1, FL - 4, -1), chair(d, x2, FL - 4, 1)))

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, dot=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    if u < 4.4:
        Kd.update(x=560, mirror=False, look=(-10, -30), brows=2, arm=10, arm_l=-10); P.update(x=1000)
        sc.over.append(lambda img, d: B.big_text(d, (570, 120), "drip... drop...", 60, (110, 130, 180), pop(u - 0.4, 0.3)) if u > 0.4 else None)
    else:
        Kd.update(x=520, laugh=u > 8.6, arm=170 if u > 8.4 else 40, arm_l=-170 if u > 8.4 else -30, feet=hop(u, 7, 40) if u > 8.6 else FL)
        P.update(x=860, arm=160, arm_l=-160 if u > 5.6 else -30, look=(-20, -10), laugh=5.6 < u < 7.4)
        hx, hy = hand(P); lx, ly = hand(P, True)
        sc.over.append(lambda img, d: pillow(d, hx + 20, hy - 50, 190, 100, PCOL[1], 0.2 * math.sin(t * 3)))
        if u > 5.6: sc.over.append(lambda img, d: pillow(d, lx - 20, ly - 50, 170, 90, PCOL[0], -0.2 * math.sin(t * 3)))
        if u > 8.6: sc.word("FORT!", 1350, 300, 140, ORANGE, u - 8.6)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 300, "Pillow Fort Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc):
    cast(sc, dot=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, dot=False)
    step = -1 if u < 1.6 else (0 if u < 3.0 else (1 if u < 4.4 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1240, 330, 1040, 340, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40)
    if u > 10.0:
        sc.ui.append(lambda img, d: B.big_text(d, (1240, 610), "= PILLOW FORT!", 100, RED, pop(u - 10.0, 0.3)))
        sc.A["kid"].update(arm=170, arm_l=-170, feet=hop(u), laugh=True)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, dot=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    P.update(x=960, look=(-30, -30)); Kd.update(x=560, mirror=False, look=(-10, -40), brows=1 if u < 3.4 else 0)
    wx, wy = 570, 460
    if u < 3.6:
        for k, st in enumerate((0.3, 2.0)):
            if st < u < st + 1.2: sc.word("TAP! TAP!", 570, 120, 70, PURP, u - st)
    if u < 4.6: dot_at(sc, wx + 10 * math.sin(t * 3), wy, 0.2, z=0, laugh=3.6 < u < 4.6, arm=150 if u < 2.6 else 160, arm_l=-30 if u < 2.6 else -160, look=(10, 10))
    elif u < 5.6:
        q = (u - 4.6) / 1.0; x, f = arc((wx, wy), (1300, dot_hover(t)), q, 200)
        dot_at(sc, x, f, 0.2 + (DS - 0.2) * ease(q), z=6, arm=160, arm_l=-160, ant=1.0)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 170, f - 100, 1, 3, 110))
    else:
        q = u - 5.6; shake = 7.0 < u < 8.6
        Dt = dot_at(sc, 1300 + (14 * math.sin(u * 40) if shake else 0), dot_hover(t), laugh=u > 8.6 or 5.6 < u < 6.6, arm=160 if u > 9.0 else 30, arm_l=-160 if u > 9.0 else -30, ant=1.0 if u < 8.6 else 0.0)
        if shake: sc.over.append(lambda img, d: [d.ellipse([1300 + 180 * math.cos(k * 1.1 + u * 6) - 8, 560 + 120 * math.sin(k * 1.1 + u * 6) - 11, 1300 + 180 * math.cos(k * 1.1 + u * 6) + 8, 560 + 120 * math.sin(k * 1.1 + u * 6) + 11], fill=(120, 190, 245), outline=(40, 110, 200), width=2) for k in range(8)]); sc.word("BRRR!", 1690, 500, 90, BLUE, u - 7.0)
        if q < 1.2: sc.word("ZOOM!", 1100, 220, 110, DRED, q)
    if u > 4.4: Kd.update(mirror=True, look=(30, -10), laugh=u > 9.6, arm=170 if u > 9.6 else 40, arm_l=-170 if u > 9.6 else -30, feet=hop(u, 6, 30) if u > 10.0 else FL)
    sc.window_open = 4.0 < u < 5.8
    if 5.8 < u < 8.6: sc.ui.append(lambda img, d: ST.name_card(d, 600, 190, "DOTTIE", "is back!", u - 5.8, DRED))

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, base in (("kid", 0), ("papa", 1)):
        A_ = sc.A[nm]; A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi + base)) * 26, tilt=6 * sw * (1 if nm == "kid" else -1))
    Dt = sc.A["dottie"]; Dt.update(x=1450 + 140 * math.sin(ph * math.pi / 4), feet=FL - 260 - 50 * abs(math.sin(ph * math.pi / 2)), arm=140 + 20 * sw, arm_l=-140 - 20 * sw, laugh=True)
    if li == 3:
        q = t - L["t0"]; Dt.update(x=W / 2 + 560 * math.cos(q * 2.4), feet=640 + 180 * math.sin(q * 2.4), ant=1.0)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, Dt["x"], Dt["feet"] - 150, 1 if math.sin(q * 2.4) > 0 else -1, 3, 100))
    if li == 2:
        q = t - L["t0"]; sc.over.append(lambda img, d: [pillow(d, -200 + ((q * 700 + 520 * k) % 2300), 260 + 70 * math.sin(q * 3 + k), 150, 80, PCOL[k], q * 2 + k) for k in range(4)])
    if li in (4, 5): sc.under.append(lambda img, d: fort(d, t, 6, 1.0, 0, 0.0))
    if li in (6, 7): sc.under.append(lambda img, d: fort(d, t, 10, 1.0, 4, 1.0, lit=True))
    if li == 7: sc.over.append(lambda img, d: [heart(d, 500 + 230 * k, 240 - 30 * math.sin(t * 3 + k), 28) for k in range(5)])
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    sc.A["star"].update(rot=ph * 0.8)
    if L is not None: sc.karaoke = L
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG!", sc.u + 0.5, RED, y=300))

PIL_C = (2.0, 3.2, 4.4, 5.6, 6.8)
STACKX = 1260
def stack_y(k): return FL - 46 - 88 * k
@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]
    P.update(x=640, look=(20, -10))
    def pls(img, d):
        for k, st in enumerate(PIL_C):
            if u < st - 0.6: continue
            if u < st: x, y = arc((P["x"] + 120, 600), (STACKX, stack_y(k)), (u - st + 0.6) / 0.6, 260); pillow(d, x, y, 200, 96, PCOL[k], (u - st) * 6)
            else: pillow(d, STACKX + 8 * math.sin(k * 2), stack_y(k), 200, 96, PCOL[k])
    sc.under.append(pls)
    for k, st in enumerate(PIL_C):
        if st - 0.8 < u < st - 0.4: P.update(arm=160, arm_l=-40, look=(30, -20))
        if st < u < st + 1.4: sc.word(str(k + 1), STACKX + 220, stack_y(k), 90, RC[k], u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30)); sc.word("FLUMP!", STACKX - 260, stack_y(k) - 60, 60, PURP, u - st)
    sc.A["dottie"].update(x=1600, look=(-20, 10))
    def ui(img, d):
        n = sum(1 for st in PIL_C if u >= st)
        for k in range(5):
            c = RC[k] if k < n else (220, 220, 220); d.ellipse([W / 2 - 250 + k * 110, 80, W / 2 - 170 + k * 110, 160], fill=c, outline=OUTL, width=5)
            if k < n: B.big_text(d, (W / 2 - 210 + k * 110, 120), str(k + 1), 50, (255, 255, 255), 1.0)
        if u > 8.6: B.big_text(d, (W / 2, 240), "5 pillows!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        sc.A["dottie"].update(laugh=True, arm=160, arm_l=-160)
    sc.pillows_left = False

# ---------------- TRY 1: the blanket is too short -> BURRITO PAPA ----------------
TUG_U, BURR_U, SPIN_U = 7.0, 7.8, 18.8
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Dt = sc.A["dottie"]; Kd = sc.A["kid"]
    if not sc.hook: badge_ui(sc, 1, "BLANKET ROOF!")
    chairs(sc); P.update(x=1720, look=(-30, -30))
    Dt.update(x=760, feet=FL - 420 + 18 * math.sin(t * 2.6), look=(20, 4))
    tx0, tx1, ty = CH1 + 85, CH2 - 85, FL - 520
    if u < 2.4:
        P.update(x=1720 - 300 * clamp(1 - u / 1.0), arm=150, arm_l=-150); hx, hy = hand(P)
        sc.over.append(lambda img, d: pillow(d, hx - 70, hy - 50, 200, 120, BLK))
    elif u < TUG_U:
        q = u - 2.4; sh = 80 + 80 * math.sin(q * 2.0 - 1.57)
        sc.under.append(lambda img, d: roof(d, CH1 - 85 + sh, FL - 526, CH1 - 85 + sh + 430, FL - 526, 16, 100, t=t))
        P.update(arm=170, arm_l=-170 if sh < 0 else -40, tilt=8 * math.sin(q * 2.0), brows=1, mouth=0.5)
        if 3.4 < u < 5.4: sc.word("TOO SHORT!", 1180, 300, 100, ORANGE, u - 3.4)
    elif u < BURR_U:
        q = (u - TUG_U) / (BURR_U - TUG_U)
        P.update(mirror=int(q * 6) % 2 == 0, arm=170, arm_l=-170, mouth=0.9)
        sc.over.append(lambda img, d: roof(d, 1300 + 300 * q, ty + 200 * q, 1730 + 60 * q, ty + 200 * q, 30, 100 + 150 * q, t=t))
        sc.word("TUG!", 1200, 280, 130, RED, u - TUG_U)
    else:
        q = u - BURR_U
        if u < SPIN_U:
            sc.burrito = True
            P.update(arm=5, arm_l=-5, feet=FL - abs(math.sin(q * 3.5)) * 40 if 0.8 < q else FL, x=1720 - 60 * q if q < 6 else 1360, tilt=6 * math.sin(q * 3.5), mouth=0.6 if q < 1.5 or u > 15.6 else None, brows=1, laugh=8.0 < q < 7.6 + 3)
            if q < 1.4 and not sc.hook: sc.word("BURRITO PAPA!", 1000, 250, 110, ORANGE, q)
        else:
            qq = u - SPIN_U
            if qq < 1.4: sc.burrito = True; P.update(arm=5, arm_l=-5, mirror=int(qq * 10) % 2 == 0, tilt=10 * math.sin(qq * 20), x=1360, mouth=0.9)
            else: P.update(x=1360, brows=1, arm=60, arm_l=-60, tilt=6 * math.sin(qq * 4)); px_, py_ = papa_top(P); sc.over.append(lambda img, d: ST.dizzy(d, px_, py_ - 40, t, 120, 4))
            if qq < 1.4:
                sc.word("SPIN!", 1000, 300, 110, PURP, qq)
                sc.over.append(lambda img, d: roof(d, 1400, FL - 500, 1950 - 250 * qq, FL - 120, 40, 60, t=t))
            else: sc.under.append(lambda img, d: roof(d, 1500, FL - 80, 1880, FL - 50, 10, 50, t=t))
        if P.get("mouth") is None: P.pop("mouth", None)
        if u > 9.0: Kd.update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 12.0 else FL)
        if 12.6 < u < 15.6: Dt.update(laugh=True, arm=150, arm_l=-150)
        if 17.6 < u < SPIN_U + 0.4:
            Kd.update(x=BX + 300 * ease(clamp((u - 17.6) / 0.8)), arm=100, arm_l=-100, brows=1); Dt.update(x=1100, feet=FL - 380, arm=100, arm_l=-100)
    if P.get("mouth") is None: P.pop("mouth", None)

def burrito(d, a, t):
    hx, hy = papa_top(a); s = a["s"] / PS
    top = B.head_y(a["s"], a["feet"]) + 150 * s; bot = a["feet"] + 10
    d.rounded_rectangle([a["x"] - 170 * s, top, a["x"] + 170 * s, bot], radius=int(90 * s), fill=BLK, outline=OUTL, width=6)
    for k in range(4):
        y = top + (bot - top) * (k + 0.6) / 4.6; d.arc([a["x"] - 170 * s, y - 40, a["x"] + 170 * s, y + 40], 10, 170, fill=BLK2, width=5)
    for k in range(5): B.star(d, a["x"] - 110 * s + 55 * k * s, top + 60 + 70 * (k % 3), 13, (255, 225, 90))
    d.polygon([(a["x"] + 120 * s, top + 30), (a["x"] + 220 * s, top - 20), (a["x"] + 170 * s, top + 120)], fill=BLK, outline=OUTL)

# ---------------- TRY 2: the rolling chair -> BOOK HAT ----------------
CRASH_U = 7.6
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Dt = sc.A["dottie"]; Kd = sc.A["kid"]
    if not sc.hook: badge_ui(sc, 2, "ROLLING CHAIR!")
    chairs(sc); Kd.update(x=560)
    sc.A["frog"].update(x=760); sc.A["star"].update(x=900)
    if u < 2.4:
        rx = 1260; P.update(x=rx - 220 + 220 * ease(clamp((u - 0.8) / 1.0)), feet=FL - 250 * ease(clamp((u - 1.4) / 0.6)), arm=150, arm_l=-150 if u > 2.0 else -30, look=(0, -30))
        spin = 0.0
    elif u < CRASH_U:
        q = u - 2.4; rx = 1260 - (1260 - 300) * (q / (CRASH_U - 2.4)) ** 1.6; spin = q * 3
        P.update(x=rx, feet=FL - 250 + 10 * math.sin(q * 14), arm=170, arm_l=-170 + 30 * math.sin(q * 10), mouth=0.8, brows=1, tilt=10 * math.sin(q * 7), noshadow=True)
        if 3.2 < u < 4.6: sc.word("WHEELS?!", rx + 320, 600, 100, PURP, u - 3.2)
        if u > 4.6: sc.word("WHEEE!", rx + 320, 600, 110, ORANGE, u - 4.6)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, rx + 200, FL - 300, 1, 3, 140))
        if 4.0 < u < 6.0: Kd.update(x=560 + 200 * ease(clamp((u - 4.0) / 0.6)), feet=hop(u, 8, 40), brows=1)
        if u > 6.0: Kd.update(x=760 + 120 * ease(clamp((u - 6.0) / 0.8)))
    else:
        q = u - CRASH_U; rx = 300 + 140 * ease(clamp(q / 0.5)); spin = 0.0
        Kd.update(x=880); sc.A["frog"].update(x=1000)
        if q < 0.7: x, f = arc((300, FL - 250), (360, FL), q / 0.7, 120); P.update(x=x, feet=f, rot=-60 * math.sin(math.pi * q / 0.7), arm=170, arm_l=-170, mouth=0.9, noshadow=True)
        else: P.update(x=380, feet=FL, brows=1, look=(0, -20), mouth=0.4 if q < 3 else None)
        if q < 1.0: sc.word("BONK!", 500, 260, 150, RED, q); sc.shake = 12 * max(0, 1 - q / 0.5)
        hx, hy = papa_top(dict(P, rot=0))
        def books(img, d):
            for k in range(6):
                bq = q - 0.3 - k * 0.18
                if bq < 0: continue
                bx = 80 + 30 * k; by = 380 + 90 * (k % 4)
                if k < 5:
                    y = by + 900 * bq * bq; x = bx + 180 * bq
                    if y < FL + 20: book(d, x, y, 1.0, RC[k], bq * 8)
                    else: book(d, x + 0, FL + 10, 1.0, RC[k], 1.57)
        sc.over.append(books)
        if q > 1.5: sc.bookhat = True
        elif q > 0.8:
            bq = (q - 0.8) / 0.7; bx, by = arc((150, 300), (hx, hy + 20), bq, 120); sc.over.append(lambda img, d: book(d, bx, by, 1.4, (60, 150, 90), bq * 6, open_=True))
        if 1.5 < q < 2.6: sc.word("BOOK HAT!", 700, 330, 100, GREEN, q - 1.5)
        if P.get("mouth") is None: P.pop("mouth", None)
        if u > 9.6: Kd.update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 13 else FL)
        if 12.6 < u < 15.6: Dt.update(laugh=True, arm=150, arm_l=-150, x=1250, feet=FL - 380)
        if u > 16.2: P.update(arm=150, arm_l=-40, look=(10, -40))
    sc.over.insert(0, lambda img, d: rolly(d, rx, FL, 1.0, spin)) if u < CRASH_U + 0.5 else sc.under.append(lambda img, d: rolly(d, 520, FL, 1.0, 0.4))
    if u < CRASH_U: sc.over_actor_papa_last = True

# ---------------- call & response ----------------
@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 150), "STACK! STACK!", 130, PURP, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.rainbow_text(d, W / 2, 150, "COZY!", 150, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.big_text(d, (W / 2, 150), "FREEZE!", 140, BLUE, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "DO IT WITH US!", u + 0.6, PURP, y=300))
    if 1.4 < u < 4.4:
        ph = (u - 1.4) * 5
        for k, nm in enumerate(("kid", "papa")):
            up = (ph + k) % 2 < 1
            sc.A[nm].update(arm=170 if up else 90, arm_l=-90 if up else -170, look=(0, -20))
        sc.A["dottie"].update(arm=170, arm_l=-170, feet=dot_hover(t) - 40 * abs(math.sin(ph)))
        n = min(6, int((u - 1.4) * 2) + 1)
        sc.under.append(lambda img, d: [pillow(d, 1150, FL - 46 - 80 * k, 180, 86, PCOL[k]) for k in range(n)])
    if 5.4 < u < 8.4:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=150, arm_l=-150, laugh=True, tilt=8 * math.sin(u * 3))
        sc.A["dottie"].update(arm=160, arm_l=-160, laugh=True)
        sc.over.append(lambda img, d: [heart(d, 500 + 300 * k, 330 - 30 * math.sin(u * 3 + k), 32) for k in range(4)])
    if 9.6 < u < 13.4:
        for nm, (a1, a2) in (("kid", (10, -10)), ("papa", (20, -20))): sc.A[nm].update(arm=a1, arm_l=a2, blink=True, mouth=0.0, look=(0, 0))
        sc.A["dottie"].update(arm=10, arm_l=-10, fly=0.0, feet=FL, x=1500, mouth=0.0, blink=True)
        sc.A["papa"].update(feet=FL, tilt=10)
        if 12.0 < u: sc.A["papa"].update(tilt=10 + 30 * clamp((u - 12.0) / 0.8), brows=1, blink=False)
        if 12.6 < u: sc.word("WOBBLE!", 760, 300, 90, ORANGE, u - 12.6)

# ---------------- Froggy hides in a pillowcase ----------------
PCX = 1300
def pc_pos(u):
    """the hopping pillowcase (x, y-centre)."""
    if u < 6.0: return PCX, FL - 50
    if u < 11.6:
        q = u - 6.0; x = PCX + 220 * math.sin(q * 1.1); y = FL - 50 - abs(math.sin(q * 6)) * 130
        return x, y
    return PCX + 220 * math.sin(5.6 * 1.1), FL - 50
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; Dt = sc.A["dottie"]
    cx, cy = pc_pos(u)
    if u < 0.8: pass
    elif u < 1.6: fx, fy = arc((FX, FL + 5), (cx + 110, cy + 20), (u - 0.8) / 0.8, 380); F.update(x=fx, feet=fy, z=5, noshadow=True)
    else: F.update(nodraw=True)
    if 1.6 < u < 2.2: sc.word("FLUMP!", cx, cy - 200, 80, GREEN, u - 1.6)
    sc.under.append(lambda img, d: pillow(d, cx, cy, 230, 110, (255, 250, 240), 0.15 * math.sin(u * 12) if 6.0 < u < 11.6 else 0.0, open_=True))
    if 4.0 < u < 8.4:
        sc.A["papa"].update(look=(-30 if (u * 0.8) % 2 < 1 else 30, 10), x=PX - 60 * math.sin((u - 4.0) * 1.2), brows=1)
        sc.A["kid"].update(look=(30, 10) if (u * 0.6) % 2 < 1 else (-30, 10))
        if u > 5.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Where is Froggy?", 110, GREEN, pop(u - 5.0, 0.3)))
    if 6.0 < u < 11.6 and (u * 2) % 1 < 0.5: sc.word("BOING!", cx, cy - 220, 70, ORANGE, ((u * 2) % 1))
    if 8.0 < u < 8.8: x, f = arc((DOTX, dot_hover(t)), (cx, cy - 70), (u - 8.0) / 0.8, 200); Dt.update(x=x, feet=f, z=6)
    elif u >= 8.8: Dt.update(x=cx - 20, feet=cy - 50, fly=0.0 if u > 11.6 else 0.5, z=6, look=(10, 20), brows=1 if u < 11.6 else 0, laugh=u > 12.4, arm=150 if u > 12.4 else 100, arm_l=-150 if u > 12.4 else -100)
    if u > 11.6:
        q = u - 11.6; F.update(nodraw=False, x=cx + 125 + 30 * ease(clamp(q / 0.3)), feet=cy + 50, z=5, noshadow=True)
        if q < 1.2: sc.word("PEEK-A-BOO!", cx + 300, cy - 300, 90, GREEN, q)
        if u > 14.0: sc.A["kid"].update(laugh=True, feet=hop(u, 6, 30), arm=170, arm_l=-170)

# ---------------- TRY 3: the tallest pillow tower -> PILLOW PAPA ----------------
TWX = 1180
TOWER_T = [0.8 + 0.5 * k for k in range(8)]
def tower_y(k): return FL - 44 - 82 * k
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Dt = sc.A["dottie"]
    if not sc.hook: badge_ui(sc, 3, "TALLEST FORT!")
    P.update(x=TWX - 280)
    if u < AVAL_U:
        n = sum(1 for x in TOWER_T if u >= x); wob = 0.0 if u < 4.6 else (u - 4.6) / 2.0
        P.update(arm=170 if (u * 2) % 1 < 0.5 else 120, arm_l=-60, look=(20, -40), brows=1 if u > 4.6 else 0, mouth=0.6 if u > 4.6 else None, laugh=u < 4.0)
        def tw(img, d):
            for k in range(n):
                sw = wob * 20 * math.sin(u * 9) * (k / 7) ** 1.5 * 3
                pillow(d, TWX + sw, tower_y(k), 200 - 8 * k, 92 - 3 * k, PCOL[k % 6], 0.04 * sw / 20)
            for k, st in enumerate(TOWER_T):
                if st - 0.4 < u < st: x, y = arc((P["x"] + 100, 520), (TWX, tower_y(k)), (u - st + 0.4) / 0.4, 200); pillow(d, x, y, 200 - 8 * k, 92 - 3 * k, PCOL[k % 6], u * 5)
        sc.over.append(tw)
        if 4.6 < u: sc.word("WOBBLE...", TWX + 340, 300, 90, ORANGE, u - 4.6)
        if P.get("mouth") is None: P.pop("mouth", None)
    else:
        q = u - AVAL_U
        def fall(img, d):
            for k in range(8):
                kq = clamp((q - 0.04 * (7 - k)) / 0.6)
                x0, y0 = TWX, tower_y(k); x1, y1 = P["x"] - 200 + 60 * k, FL - 60 - 50 * (k % 3)
                x, y = arc((x0, y0), (x1, y1), kq, 60); pillow(d, x, y, 200 - 8 * k, 92 - 3 * k, PCOL[k % 6], kq * (2 + k * 0.4))
        if q < 0.7: sc.over.append(fall); sc.shake = 14 * (q / 0.7)
        if q < 1.2 and not sc.hook: sc.word("FLUMP!", 1300, 260, 140, PURP, q)
        if u < POP_U:
            sc.pillowpapa = q > 0.6; P.update(arm=170, arm_l=-170, brows=1, mouth=0.8 if q < 2.4 else None, laugh=q > 4.0, look=(0, -10))
        else:
            qq = u - POP_U
            if qq < 0.8: x, f = arc((TWX - 280, FL), (TWX - 380, FL), qq / 0.8, 300); P.update(x=x, feet=f, rot=-200 * qq / 0.8 if qq < 0.8 else 0, arm=170, arm_l=-170, mouth=0.9, noshadow=True)
            else: P.update(x=TWX - 380, feet=FL, rot=0, brows=1, mouth=None)
            if qq < 1.0: sc.word("POP!", TWX - 280, 300, 120, TEAL, qq)
            sc.under.append(lambda img, d: [pillow(d, TWX - 480 + 70 * k, FL - 40 - 40 * (k % 3), 190, 88, PCOL[k % 6], 0.3 * math.sin(k)) for k in range(8)])
            if qq < 3.0: sc.over.append(lambda img, d: [feather(d, TWX - 280 + 300 * math.cos(k * 0.8) * clamp(qq), 600 - 300 * clamp(qq) + 200 * qq * 0.4 * (k % 3) + 20 * math.sin(qq * 3 + k), math.sin(qq * 3 + k), 1.6) for k in range(10)])
            if qq > 0.8: sc.feathers = True
            if u > 18.6: P.update(look=(0, -10), brows=1, mouth=0.9 if u < 19.4 else None)
            if 19.0 < u < 20.2: sc.word("ACHOO!", TWX + 120, 560, 120, ORANGE, u - 19.0)
        if P.get("mouth") is None: P.pop("mouth", None)
        if u > 9.6: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 13.0 else FL)
        if 12.6 < u < POP_U:
            hx, hy = papa_top(P); Dt.update(x=hx + 200, feet=hy + 150, z=6, arm=170, arm_l=-170, look=(-30, 10))
            if u > 13.2: sc.over.append(lambda img, d: pillow(d, hx + 40, hy - 70 - 60 * clamp((u - 13.2) / 0.5), 180, 84, PCOL[3], 0.2))
        if u > POP_U + 1.0: Dt.update(laugh=True, arm=160, arm_l=-160)

def pillow_papa(d, a, t):
    hx, hy = papa_top(a); x, f = a["x"], a["feet"]
    spots = [(-220, 60, 0), (-80, 70, 1), (70, 60, 2), (210, 70, 3), (-160, -40, 4), (0, -50, 5), (150, -40, 0), (-90, -140, 1), (90, -140, 2), (-200, -170, 3), (200, -160, 4)]
    for k, (dx, dy, c) in enumerate(spots): pillow(d, x + dx, f - 40 + dy, 210, 100, PCOL[c], 0.25 * math.sin(k * 1.7))
    pillow(d, hx + 10, hy + 6, 190, 90, PCOL[5], 0.15 * math.sin(t * 3))

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]; sc.feathers = True
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 200))

# ---------------- TRY 4: the fan -> the blanket flies onto the lamp: A GHOOOST! ----------------
FANX = 880
BLOW_U = 5.0
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Dt = sc.A["dottie"]; Kd = sc.A["kid"]
    if not sc.hook: badge_ui(sc, 4, "FAN TIME!")
    chairs(sc); sc.feathers = u < 1.0
    sp = 0.0 if u < 2.4 else (0.5 if u < 3.6 else 1.0)
    sc.back.append(lambda img, d: fan(d, FANX, FL - 4, t, sp))
    P.update(x=FANX - 220, look=(20, 0))
    tx0, tx1, ty = CH1 - 85, CH2 + 85, FL - 520
    if u < BLOW_U:
        sc.under.append(lambda img, d: roof(d, tx0, ty, tx1, ty, 40 - 30 * clamp((u - 2.4) / 2.0) * (1 + 0.3 * math.sin(u * 20)), 100, t=t))
        if 2.2 < u < 2.6: P.update(arm=100, arm_l=-30)
        if 3.4 < u < 4.6: sc.word("HIGH!", FANX, 300, 110, BLUE, u - 3.4)
    elif u < BLOW_U + 1.2:
        q = (u - BLOW_U) / 1.2; x, y = arc((FCX, ty), (LAMPX, FL - 660), q, 300)
        sc.over.append(lambda img, d: roof(d, x - 230 + 60 * q, y - 20 * math.sin(q * 9), x + 230 - 60 * q, y + 20 * math.sin(q * 9), 40, 80, t=t))
        sc.word("FWOOSH!", FCX, 260, 120, BLUE, u - BLOW_U)
    else: sc.ghost = clamp((u - BLOW_U - 1.2) / 0.3) if u < 14.6 else 0.0
    if sp > 0: sc.over.append(lambda img, d: [ST.whoosh_lines(d, FANX + 160 + 200 * ((u * 2 + k * 0.3) % 1.5), 450 + 60 * k, 1, 2, 140) for k in range(3)])
    if 2.4 < u < 9.0: sc.A["star"].update(x=620 + 400 * clamp((u - 3.6) / 1.0), rot=u * 6)
    if 7.4 < u < 11.0:
        q = u - 7.4; P.update(feet=FL - 260 * math.sin(math.pi * clamp(q / 0.8)) if q < 0.8 else FL, arm=170, arm_l=-170, brows=1, mouth=0.9, look=(40, -20), mirror=True)
        if q < 1.4: sc.word("A GHOOOST?!", 1200, 260, 120, PURP, q)
        if q > 0.8: P.update(x=FANX - 220 + 10 * math.sin(u * 30))
    if P.get("mouth") is None: P.pop("mouth", None)
    if u > 11.0: Kd.update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 14 else FL)
    if u <= 13.6: Dt.update(x=1300)
    if 13.6 < u:
        if u < 14.6: x, f = arc((1300, dot_hover(t)), (LAMPX - 40, FL - 560), (u - 13.6) / 1.0, 40); Dt.update(x=x, feet=f, z=6)
        else:
            Dt.update(x=LAMPX - 40 - 300 * clamp((u - 14.6) / 0.8), feet=FL - 560 + 120 * clamp((u - 14.6) / 0.8), z=6, arm=170, arm_l=-170, laugh=True)
            qq = clamp((u - 14.6) / 0.8); dx, dy = Dt["x"], Dt["feet"]
            sc.over.append(lambda img, d: roof(d, dx - 170, dy - 220, dx + 170, dy - 220, 30, 140 - 60 * qq, t=t))
            if u < 15.8: sc.word("TA-DA!", LAMPX - 200, 260, 100, PINK, u - 14.6)
    if u > 17.0: P.update(arm=150, arm_l=-40, look=(20, -30), tilt=-6)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); chairs(sc, CH1 - 60, CH2 + 80)
    sc.under.append(lambda img, d: ([pillow(d, 900 + 140 * k + 30 * math.sin(k), FL - 30 - 20 * (k % 2), 190, 90, PCOL[k % 6], 0.5 * math.sin(k * 2)) for k in range(6)], roof(d, 1350, FL - 120, 1750, FL - 60, 10, 40, t=t)))
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=640)
    sc.A["dottie"].update(look=(-10, 20), brows=2, x=1560)
    sc.A["kid"].update(brows=2, look=(20, 10), x=400, arm=120, arm_l=-30)

# ---------------- lesson ----------------
STEPS = [("BIG pillows down", 1.0, 3.0), ("SMALL pillows up", 3.6, 5.4), ("Blanket roof", 5.8, 7.2), ("CLIP the corners", 7.6, 9.6)]
@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); Dt = sc.A["dottie"]; P = sc.A["papa"]
    Dt.update(x=1260, feet=FL - 380 + 12 * math.sin(t * 3), arm=150, arm_l=-40, look=(-10, 30))
    P.update(x=560, look=(30, 10))
    def steps(img, d):
        if u > 11.2: return
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 90 + k * 78; kk = pop(u - st, 0.3) * (1 - clamp((u - 10.8) / 0.4))
            if kk < 0.05: continue
            d.rounded_rectangle([30, y - 34, 30 + 600 * kk, y + 34], radius=28, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (80, y), str(k + 1), 52, ORANGE, kk); B.big_text(d, (325, y), lab, 44, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(568, y), (585, y + 18 * c), (613, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    def demo(img, d):
        n = 0 if u < 1.0 else (2 if u < 3.6 else (4 if u < 4.4 else 8))
        rk = clamp((u - 5.8) / 0.8); cl = 0 if u < 7.6 else min(4, int((u - 7.6) / 0.4) + 1)
        fort(d, t, n, rk, cl, 0.0)
    sc.under.append(demo)
    if 11.4 < u < 15.0:
        sc.A["kid"].update(arm=170, arm_l=-170, laugh=True); hx, hy = hand(sc.A["kid"])
        sc.over.append(lambda img, d: [clip(d, hx - 30 + 30 * k, hy - 40, RC[k], 1.3) for k in range(3)])
    if 15.0 < u < 18.4: P.update(arm=150, arm_l=-40, look=(20, 10))
    if u > 18.6:
        q = u - 18.6; Dt.update(x=1260 + 360 * math.sin(q * 3), feet=FL - 380 - 160 * abs(math.sin(q * 3)), laugh=True, arm=170, arm_l=-170, ant=1.0)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, Dt["x"] - 160, Dt["feet"] - 150, 1, 3, 100))

PIL_T = []
for li, offs in ((0, (0.0, 0.5)), (2, (0.0, 0.5, 1.0)), (3, (0.0, 1.0)), (4, (0.0, 1.0)), (5, (0.0,))):
    for o in offs: PIL_T.append(L2[li]["t0"] + o * 60 / BPM2)
PIL_T.sort()
CLIP_T = [L2[6]["t0"] + o * 60 / BPM2 for o in (0.0, 1.0, 2.0, 3.0)]
@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L2, t)
    n = sum(1 for x in PIL_T if t >= x); nc = sum(1 for x in CLIP_T if t >= x)
    sc.A["papa"].update(x=560, arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 26)
    sc.A["kid"].update(x=300, arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 26)
    sc.A["frog"].update(x=150, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80); sc.A["star"].update(x=420)
    tx, ty = PSPOTS[min(n, 9)][:2]; sc.A["dottie"].update(x=tx + 30 * math.sin(t * 3), feet=min(FL - 300, ty - 60) + 20 * math.sin(t * 4), arm=150, arm_l=-150, laugh=n >= 10, look=(0, 20), z=6)
    rk = 1.0 if n >= 10 else 0.0
    def ft(img, d):
        fort(d, t, n, rk, nc, 1.0 if t > L2[7]["t0"] else 0.0)
        for k, ht in enumerate(PIL_T):
            if ht - 0.35 < t < ht:
                x, y = arc((300, 300), PSPOTS[k][:2], (t - ht + 0.35) / 0.35, 120); pillow(d, x, y, PSPOTS[k][2], PSPOTS[k][3], PCOL[k % 6], t * 6)
    sc.under.append(ft)
    def ui(img, d):
        for k in range(10):
            c = RC[k % 6] if k < n else (225, 225, 225); x = W / 2 - 450 + k * 100
            d.ellipse([x - 38, 90, x + 38, 166], fill=c, outline=OUTL, width=5)
            if k < n: B.big_text(d, (x, 128), str(k + 1), 44, (255, 255, 255), 1.0)
    sc.ui.append(ui)
    for i, ht in enumerate(PIL_T):
        if ht < t < ht + 1.0: sc.word(str(i + 1), PSPOTS[i][0] + (180 if PSPOTS[i][0] > FCX else -180), PSPOTS[i][1], 80, RC[i % 6], t - ht)
    if n >= 10:
        sc.A["kid"].update(laugh=True, arm=165, arm_l=-165); sc.A["papa"].update(laugh=True)
    if L is not None: sc.karaoke = L
    if u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "COUNT THE PILLOWS!", u + 0.5, PURP, y=380))

# ---------------- twist: the robot vacuum takes the blanket (and sleeping Froggy) ----------------
TW_GRAB, TW_GO = 7.6, 8.6
TAILX = CH2 + 105
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; Dt = sc.A["dottie"]
    Dt.update(x=1700, feet=FL - 420)
    tx0, tx1, ty = CH1 - 85, CH2 + 85, FL - 520
    if u < TW_GO:
        sc.under.append(lambda img, d: (chair(d, CH1, FL - 4, -1), chair(d, CH2, FL - 4, 1), roof(d, tx0, ty, tx1, ty, 40, 100, t=t, tail=200 - (60 if u > TW_GRAB else 0) * math.sin(u * 20)), fort(d, t, 10, 0.0, 0, 1.0, ch=False)))
        F.update(x=TAILX + 120, feet=FL - 8, z=5); sc.over.append(lambda img, d: zzz(d, TAILX + 160, FL - 160, t))
        if u < 4.0: P.update(arm=150, arm_l=-150, laugh=u < 2.4); Kd.update(arm=170, arm_l=-170, laugh=u < 2.4)
        rx = W + 200 - (W + 200 - (TAILX + 260)) * ease(clamp((u - 4.2) / 3.2))
        sc.mid.append(lambda img, d: robo(d, rx, FL + 10, t, True, 1.0, True))
        if 5.0 < u < 6.4: sc.word("BEEP BOOP!", rx, 640, 80, TEAL, u - 5.0)
        if TW_GRAB < u < TW_GO: sc.word("SLURP!", TAILX + 260, 600, 100, PURP, u - TW_GRAB)
    else:
        q = u - TW_GO; rx = TAILX + 260 + 260 * q + 80 * q * q
        sc.under.append(lambda img, d: fort(d, t, 8, 0.0, 0, 0.0))
        bx0 = rx - 140 - 560
        if bx0 < W + 100:
            sc.under.append(lambda img, d: (roof(d, bx0, FL - 20, rx - 120, FL - 30, 6, 40, t=t), robo(d, rx, FL + 10, t, True, 1.0, False)))
            F.update(x=bx0 + 260, feet=FL - 26, z=5); sc.over.append(lambda img, d: zzz(d, bx0 + 300, FL - 180, t))
        else: F.update(nodraw=True)
        if q < 1.2: sc.word("VROOM!", min(rx, 1700), 600, 110, TEAL, q)
        P.update(arm=170, arm_l=-60, look=(40, 0), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, 0))
        if 1.0 < q < 2.6: sc.ui.append(lambda img, d: S.banner(d, W, "The robot took the roof!", q - 1.0 + 0.3, TEAL, y=300))
    if 13.0 < u:
        q = u - 13.4
        if q < 0: Dt.update(ant=1.0, arm=160, arm_l=-160)
        else: Dt.update(x=1700 + 1000 * ease(clamp(q / 1.2)), ant=1.0); sc.over.append(lambda img, d: ST.whoosh_lines(d, Dt["x"] - 170, Dt["feet"] - 150, 1, 3, 120))
        if 13.4 < u < 14.6: sc.word("ZOOM!", 1300, 420, 110, DRED, u - 13.4)
    if u > 15.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), feet=hop(u, 9, 20), arm=170, arm_l=-170)
        Kd.update(x=BX + 1600 * ease(clamp((u - 15.2) / 2.0)), feet=hop(u, 9, 24), arm=170, arm_l=-170)
        sc.A["star"].update(x=620 + 1700 * ease(clamp((u - 15.4) / 2.0)))

# ---------------- chase through the house ----------------
WX = 1440
PXC, KXC = 720, 400
TOYS_U, COAT_U, BASK_U = 9.0, 21.0, 30.0
PAPA_LAG = (WX - PXC) / SPEED
def chase_robo(u):
    x = WX + 30 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.5))
    return x
def robo_ride(sc, rx, t, z=0, spin=0.0):
    bx0 = rx - 140 - 520
    sc.back.append(lambda img, d: (roof(d, bx0, FL - 20, rx - 120, FL - 30, 6 + 6 * math.sin(t * 6), 40, t=t), robo(d, rx, FL + 10, t, True, 1.0, False, spin)))
    sc.actor("frog", "frog", bx0 + 260, FL - 26, FS, z=z, noshadow=True)
    sc.over.append(lambda img, d: zzz(d, bx0 + 300, FL - 180, t))
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=150 + 25 * math.sin(u * 9), arm_l=-150 + 25 * math.sin(u * 9), brows=1, look=(30, -6), tilt=5 * math.sin(u * 9)); p.update(kw)
    return sc.actor("papa", "papa", PXC, hop(u, 9, 22), PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=150 + 25 * math.sin(u * 9 + 1), arm_l=-150 + 25 * math.sin(u * 9 + 1), look=(30, -10)); k.update(kw)
    return sc.actor("kid", "kid", KXC, hop(u + 0.2, 9, 26), KS, **k)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    rx = chase_robo(u); spin = 0.0
    if 41.4 < u < 42.6: spin = (u - 41.4) * 8
    robo_ride(sc, rx, t, spin=spin)
    P = papa_runner(sc, u, mouth=0.9 if u < 4 else None)
    if P.get("mouth") is None: P.pop("mouth", None)
    kid_runner(sc, u)
    # toy cars
    tu = TOYS_U + PAPA_LAG; xt = PXC + SPEED * tu - sc.scroll
    if -500 < xt < W + 500: sc.mid.append(lambda img, d: [toycar(d, xt - 200 + 140 * k, FL + 30 + 14 * (k % 2), RC[k], 1.7) for k in range(4)])
    if tu < u < tu + 1.6:
        q = (u - tu) / 1.6; P.update(rot=-40 * math.sin(math.pi * q), feet=FL - 120 * math.sin(math.pi * q), mouth=0.9, arm=170, arm_l=-170, noshadow=True)
        sc.word("WHOOPS!", PXC + 100, 240, 120, ORANGE, u - tu)
    # coat rack -> hat + scarf
    cu = COAT_U + PAPA_LAG; xc = PXC + SPEED * cu - sc.scroll
    if -500 < xc < W + 500: sc.mid.append(lambda img, d: coatrack(d, xc, FL + 10, items=u < cu))
    if cu < u < cu + 4.0:
        sc.coat = True; P.update(arm=170, arm_l=-170, mouth=0.6)
        if u - cu < 1.2: sc.word("FLOMP!", PXC, 230, 110, (180, 70, 60), u - cu)
        sc.A["kid"].update(laugh=True)
    if u > cu + 4.0: sc.hat = True
    if cu + 4.0 < u < cu + 5.2:
        q = u - cu - 4.0; sx, sy = arc((PXC, 560), (PXC - 900, 160), q / 1.2, 200)
        sc.over.append(lambda img, d: d.polygon([(sx - 100, sy), (sx + 100, sy - 20), (sx + 120, sy + 260), (sx - 120, sy + 270)], fill=(180, 70, 60), outline=OUTL))
    # laundry basket
    bu = BASK_U + PAPA_LAG; xb = PXC + 180 + SPEED * bu - sc.scroll
    if -500 < xb < W + 500: sc.back.append(lambda img, d: basket(d, xb, FL + 10))
    if bu < u < bu + 1.2:
        q = (u - bu) / 1.2; P.update(feet=FL - 340 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True)
        sc.word("HOP!", PXC, 200, 120, TEAL, u - bu)
    kq = u - bu - 0.25
    if 0 < kq < 1.2: sc.A["kid"].update(feet=FL - 300 * math.sin(math.pi * kq / 1.2), noshadow=True)
    # Dottie tries to press the button - the robot turns, she misses
    dx, df = rx - 120 + 30 * math.sin(u * 2), FL - 430 + 30 * math.sin(u * 3)
    dkw = dict(arm=150, arm_l=-150, look=(20, 20), ant=1.0)
    if 40.8 < u < 44.6:
        q = u - 40.8
        if q < 0.8: dx, df = arc((rx - 120, FL - 430), (rx + 20, FL - 80), q / 0.8, -40)
        elif q < 1.6:
            qq = (q - 0.8) / 0.8; dx, df = rx + 20 + 160 * qq, FL - 80 + 60 * qq; dkw.update(tilt=-90 * qq, brows=1, mouth=0.8)
            if qq < 0.8: sc.word("MISSED!", rx + 120, 560, 100, RED, q - 0.8)
        else:
            qq = (q - 1.6) / 2.2; dx, df = rx + 180 - 300 * ease(qq), FL - 20 - 410 * ease(qq); dkw.update(brows=1, tilt=-90 * (1 - ease(qq)))
            if qq < 0.6: sc.over.append(lambda img, d: ST.dizzy(d, dx, df - 300, t, 80, 3))
    dot_at(sc, dx, df, z=3, **dkw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 160, 620, 1, 3, 120))
    if u < 3.0: sc.ui.append(lambda img, d: S.banner(d, W, "STOP THAT ROBOT!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    robo_ride(sc, min(chase_robo(u + 2.0), WX + 300), t)
    papa_runner(sc, u); kid_runner(sc, u); sc.hat = True
    dot_at(sc, 1100, 500 + 20 * math.sin(t * 3), arm=150, arm_l=-150)
    sc.veil = 0.55; sc.bubbles = False
    sc_img = []
    def icon(d, i, cx, cy, s):
        if i == 0: B.put(sc_img[0], "papa", 0.3 * s, cx, cy + 120 * s, arm=165, arm_l=-165)
        elif i == 1: S.dottie(sc_img[0], cx, cy + 120 * s, 0.26 * s, t, fly=1.0, arm=160, arm_l=-160, laugh=True)
        else: B.star(ImageDraw.Draw(sc_img[0]), cx, cy, 90 * s, YEL)
    def q(img, d):
        sc_img.clear(); sc_img.append(img)
        B.big_text(d, (W / 2, 120), "Who can stop the robot?", 100, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Papa"), ("B", "Dottie: press OFF"), ("C", "Little Star")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "Let's see!", 120, GREEN, pop((u - 8.0) % 1, 0.25)))

# ---------------- land: Dottie presses OFF ----------------
ZIP_U, CLICK_U = 2.6, 3.6
RSTOP = 1240
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "hall"
    rx = -300 + (RSTOP + 300) * clamp(u / CLICK_U) if u < CLICK_U else RSTOP + 30 * ease(clamp((u - CLICK_U) / 0.6))
    on = u < CLICK_U
    bx0 = rx - 140 - 520
    sc.back.append(lambda img, d: (roof(d, bx0, FL - 20, rx - 120, FL - 30, 6, 40, t=t), robo(d, rx, FL + 10, t, on, 1.0, False)))
    awake = u > 6.6
    F = sc.actor("frog", "frog", bx0 + 260, FL - 26 - (abs(math.sin((u - 6.6) * 5)) * 40 if 6.6 < u < 8.0 else 0), FS, z=2, noshadow=True)
    if not awake: sc.over.append(lambda img, d: zzz(d, bx0 + 300, FL - 180, t))
    bx, by = RSTOP + 30, FL + 10 - 46 - 5
    if u < ZIP_U: Dt = dot_at(sc, 1300, dot_hover(t) - 140, ant=1.0, arm=150, arm_l=-150 if u > 1.0 else -30, look=(-30, 20), brows=1)
    elif u < CLICK_U:
        q = (u - ZIP_U) / (CLICK_U - ZIP_U); x, f = arc((1300, dot_hover(t) - 140), (rx, by), q, 160); Dt = dot_at(sc, x, f, arm=170, arm_l=-170, ant=1.0, z=6)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x + 170, f - 150, -1, 3, 120))
    else: Dt = dot_at(sc, rx, by - (abs(math.sin((u - CLICK_U) * 6)) * 30 if u < CLICK_U + 1.0 else 0), fly=0.0, z=6, laugh=u > CLICK_U + 1.0, arm=160 if u > CLICK_U + 0.6 else 10, arm_l=-160 if u > CLICK_U + 0.6 else -10)
    if ZIP_U < u < CLICK_U + 0.2: sc.word("ZOOM!", 1000, 300, 120, DRED, u - ZIP_U)
    if CLICK_U < u < CLICK_U + 1.2: sc.word("CLICK!", rx + 240, 600, 110, GREEN, u - CLICK_U); sc.shake = 4 if u < CLICK_U + 0.3 else 0
    if CLICK_U + 0.6 < u < CLICK_U + 2.4: sc.word("OFF!", 960, 400, 140, RED, u - CLICK_U - 0.6)
    if 6.6 < u < 7.6: sc.word("?!", bx0 + 260, FL - 260, 100, GREEN, u - 6.6)
    pin = clamp((u - 0.6) / 2.6)
    P = sc.actor("papa", "papa", -200 + 640 * ease(pin), hop(u, 9, 22) if u < 3.2 else (hop(u, 6, 30) if 12.4 < u < 15 else FL), PS, z=4, mirror=True, arm=170, arm_l=-170 if u > CLICK_U else -40,
                 brows=1 if u < CLICK_U + 0.5 else 0, laugh=u > 8.4, look=(30, -10))
    sc.actor("kid", "kid", -400 + 580 * ease(clamp((u - 0.8) / 2.6)), hop(u, 9, 26) if u < 3.4 else (hop(u, 7, 40) if 8.4 < u < 15.0 else FL), KS, z=3, mirror=True, arm=170, arm_l=-170 if u > CLICK_U else -40, laugh=u > 8.4, look=(30, -10))
    sc.hat = True
    sc.actor("star", "star", 760 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 16.0: sc.over.append(lambda img, d: [heart(d, 1000 + 90 * k, 200 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 2.0: sc.ui.append(lambda img, d: S.banner(d, W, "GO, DOTTIE, GO!", u + 0.4, DRED, y=300))

# ---------------- the perfect fort + shadow puppets ----------------
@v
def V_reveal(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.under.append(lambda img, d: fort(d, t, 10, 1.0, 4, 1.0, lit=u > 1.2))
    sc.A["papa"].update(x=560); sc.A["kid"].update(x=260); sc.A["frog"].update(x=400); sc.A["dottie"].update(x=900, feet=FL - 330 + 14 * math.sin(t * 3), look=(20, 0))
    if 1.2 < u < 4.0: sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 140, "OUR PILLOW FORT!", 120, pop(u - 1.2, 0.3)))
    if u > 1.6:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=u < 4.0 or u > 8.0)
    if u > 8.0: sc.A["kid"].update(feet=hop(u, 6, 30)); sc.A["dottie"].update(laugh=True, arm=160, arm_l=-160)

SHAD = [("bunny", 2.0), ("bird", 6.0), ("ladybug", 10.0), ("heart", 14.0)]
SCR = (CH1 - 60, FL - 480, CH2 + 60, FL - 40)
def shadow_shape(d, kind, cx, cy, t, k=1.0):
    c = (60, 50, 80); s = k
    if kind == "bunny":
        d.ellipse([cx - 80 * s, cy - 40 * s, cx + 80 * s, cy + 80 * s], fill=c)
        for sx in (-1, 1): d.ellipse([cx + sx * 40 * s - 22 * s, cy - 190 * s + 10 * math.sin(t * 4 + sx), cx + sx * 40 * s + 22 * s, cy - 20 * s], fill=c)
    elif kind == "bird":
        fl = 50 * math.sin(t * 6)
        d.ellipse([cx - 90 * s, cy - 30 * s, cx + 70 * s, cy + 40 * s], fill=c)
        d.polygon([(cx - 20 * s, cy), (cx - 150 * s, cy - 90 * s - fl), (cx + 40 * s, cy - 10 * s)], fill=c)
        d.polygon([(cx + 60 * s, cy - 10 * s), (cx + 120 * s, cy), (cx + 60 * s, cy + 14 * s)], fill=c)
    elif kind == "ladybug":
        d.ellipse([cx - 90 * s, cy - 60 * s, cx + 90 * s, cy + 90 * s], fill=c); d.ellipse([cx - 50 * s, cy - 120 * s, cx + 50 * s, cy - 30 * s], fill=c)
        for sx in (-1, 1): d.line([(cx + sx * 20 * s, cy - 110 * s), (cx + sx * 60 * s, cy - 180 * s)], fill=c, width=int(10 * s)); d.ellipse([cx + sx * 60 * s - 16 * s, cy - 196 * s, cx + sx * 60 * s + 16 * s, cy - 164 * s], fill=c)
    else: heart(d, cx, cy, 110 * s, c)
@v
def V_shadows(sc):
    u, t = sc.u, sc.t; cast(sc); sc.dark = 0.0 if u < 1.4 else 0.5
    sc.under.append(lambda img, d: fort(d, t, 10, 1.0, 4, 1.0, lit=True, flap=True))
    Kd = sc.A["kid"]; Kd.update(x=640, arm=100, arm_l=-30, look=(30, -20)); sc.A["papa"].update(x=380, laugh=True); sc.A["frog"].update(x=820)
    sc.A["dottie"].update(x=1640, feet=FL - 330 + 14 * math.sin(t * 3), look=(-20, 0), laugh=10.0 < u < 14.0, arm=160 if 10.0 < u < 14.0 else 30, arm_l=-160 if 10.0 < u < 14.0 else -30)
    if u > 1.4:
        hx, hy = hand(Kd); cx, cy = FCX, FL - 300
        def beam(img, d):
            ov = Image.new("L", img.size, 0); od = ImageDraw.Draw(ov)
            od.polygon([(hx + 20, hy - 10), (cx - 200, cy - 170), (cx + 200, cy + 170)], fill=70)
            od.ellipse([cx - 220, cy - 180, cx + 220, cy + 180], fill=200)
            img.paste((255, 245, 190), (0, 0), ov.filter(ImageFilter.GaussianBlur(10)))
            d2 = ImageDraw.Draw(img)
            for kind, st in SHAD:
                if st <= u < st + 4.0: shadow_shape(d2, kind, cx, cy + 20, t, pop(u - st, 0.3))
            d2.rounded_rectangle([hx - 10, hy - 22, hx + 50, hy + 10], radius=6, fill=(220, 60, 60), outline=OUTL, width=3)
        sc.over.append(beam)
    for kind, st in SHAD:
        if st < u < st + 1.0: sc.word(kind.upper() + "!", FCX, 220, 100, (255, 230, 120), u - st)
    if u > 16.0:
        for nm in ("kid", "papa"): sc.A[nm].update(laugh=True, arm=160, arm_l=-160)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc)
    sc.under.append(lambda img, d: fort(d, t, 10, 1.0, 4, 1.0, lit=True))
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 260), ("papa", 620)):
        a_ = sc.A[nm]; a_.update(x=x, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 40, laugh=True, tilt=8 * sw)
    sc.A["dottie"].update(x=FCX + 300 * math.sin(ph * math.pi / 8), feet=FL - 540 - 50 * abs(math.sin(ph * math.pi / 2)), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True, ant=1.0)
    sc.A["frog"].update(x=840, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=200)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 50, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "FORT PARTY!", u + 0.4, PURP, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.under.append(lambda img, d: fort(d, t, 10, 1.0, 4, 1.0, lit=True))
    sc.A["papa"].update(x=620); sc.A["kid"].update(x=260); sc.A["frog"].update(x=840)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["dottie"].update(x=1700, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Dottie will be back! Dot, dot, ZOOM!", 76, DRED, pop(u - 9.0, 0.3)))
    if 9.0 < u < 12.0: sc.A["dottie"].update(x=1700 + 150 * math.sin((u - 9.0) * 4), feet=dot_hover(t) - 150 * abs(math.sin((u - 9.0) * 2)), ant=1.0)

# ---------------- render ----------------
def book_hat(d, a, t):
    hx, hy = papa_top(a); book(d, hx, hy + 40, 1.4, (60, 150, 90), 0.1 * math.sin(t * 2), open_=True)
def feather_bits(d, a, t):
    hx, hy = papa_top(a)
    for k, (dx, dy) in enumerate(((-70, 40), (60, 30), (0, 10), (-90, 260), (80, 330), (20, 440))): feather(d, hx + dx, hy + dy, k + 0.3 * math.sin(t * 3 + k), 1.3)
def hat_on(d, a, t):
    hx, hy = papa_top(a); winter_hat(d, hx, hy + 70, 0.9)
def coat_over(d, a, t):
    hx, hy = papa_top(a); top = hy - 10; bot = a["feet"] - 40
    pts = [(hx - 170, bot), (hx + 170, bot), (hx + 150, top + 140)] + [(hx + 140 * math.cos(q), top + 140 - 150 * math.sin(q)) for q in np.linspace(0, math.pi, 10)] + [(hx - 150, top + 140)]
    d.polygon(pts, fill=(180, 70, 60), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=5)
    for k in range(4): d.ellipse([hx - 9, top + 200 + 70 * k, hx + 9, top + 218 + 70 * k], fill=(255, 220, 120), outline=OUTL)

def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = te = TL[beat] + u
    sc.bg = "room"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0; sc.dark = 0.0; sc.window_open = False
    sc.burrito = False; sc.bookhat = False; sc.pillowpapa = False; sc.feathers = False; sc.ghost = 0.0; sc.hat = False; sc.coat = False
    V[beat](sc)
    if sc.bg == "room": img = ROOM.copy()
    elif sc.bg == "hall": img = HALL.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    if sc.bg == "room":
        if TL["shadows"] > te: rain(d, t)
        if sc.window_open:
            x0, y0, x1, y1 = WIN; d.rectangle([x0 + 6, (y0 + y1) / 2 + 6, x1 - 6, y1 - 4], fill=(175, 195, 215)); d.rectangle([x0, (y0 + y1) / 2 - 90, x1, (y0 + y1) / 2 - 76], fill=(255, 255, 255))
        lamp(d, LAMPX, FL - 4, on=True, ghost=sc.ghost, t=t)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and not a.get("nodraw") and not a.get("noshadow"):
            ST.shadow(d, a, FL + 4, (150, 100, 60))
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.feathers: feather_bits(d, a, t)
            if sc.burrito: burrito(d, a, t)
            if sc.bookhat: book_hat(d, a, t)
            if sc.pillowpapa: pillow_papa(d, a, t)
            if sc.coat: coat_over(d, a, t)
            elif sc.hat: hat_on(d, a, t)
    for f in sc.mid: f(img, d); d = ImageDraw.Draw(img)
    if sc.dark > 0:
        img = Image.blend(img, Image.new("RGB", img.size, (20, 20, 60)), sc.dark); d = ImageDraw.Draw(img)
        if beat == "shadows": fort_lights_only(d, t)
    for f in sc.over: f(img, d); d = ImageDraw.Draw(img)
    if sc.veil > 0:
        img = Image.blend(img, Image.new("RGB", img.size, (255, 255, 255)), sc.veil); d = ImageDraw.Draw(img)
    for (txt, x, y, sz, col, tt, stp) in sc.words:
        B.big_text(d, (x, y), txt, sz, col, pop(tt, 0.25) * (1 + 0.04 * math.sin(tt * 10)))
    img, cmap = ST.cam_apply(img, sc); d = ImageDraw.Draw(img)
    if sc.bubbles:
        for (t0, t1, who, txt, b) in DLGT:
            if t0 <= t < t1 and b == beat:
                a_ = sc.A.get(who if who != "all" else "kid")
                if a_ is None or a_.get("hide"): continue
                hx, hy = ST.head_top(a_); hx, hy = cmap(hx, hy)
                if who == "papa" and (sc.bookhat or sc.hat or sc.pillowpapa or sc.coat): hy -= 90
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img
def fort_lights_only(d, t): lights(d, CH1 - 85, CH2 + 85, FL - 514, t)

HOOK_CX, HOOK_CY = 900, 640
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "PILLOW PAPA!", PURP)
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- covers ----------------
def _stick(img, L, x, feet, outline=14, rot=0.0):
    if abs(rot) > 0.1: L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox()
    if bb: L = L.crop((0, bb[1], L.width, L.height))
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)
def _glow_bg(c0, c1, cx, cy, ray=(255, 245, 210)):
    img = B.gradient(W, H, c0, c1).convert("RGB")
    rays = B.rays(W, H, (255, 255, 255), ray, 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 1100, cy - 900, cx + 1100, cy + 900], fill=140)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(160))); return img
def _floor(d, y): floor(d, y)

def thumb_a(path):
    """PILLOW PAPA?! - Papa buried in a mountain of pillows, pillows + feathers flying, Dottie and Barsy laughing."""
    img = _glow_bg((255, 215, 170), (255, 245, 225), 900, 480, (255, 230, 170)); d = ImageDraw.Draw(img)
    _floor(d, 900)
    P = dict(x=900, feet=1180, s=1.0, mirror=True)
    _stick(img, B.char_layer("papa", 1.0, mirror=True, mouth=1.0, brows=1, arm=172, arm_l=-172), 900, 1180, 14); d = ImageDraw.Draw(img)
    hx, hy = papa_top(P)
    for k, (dx, dy, c) in enumerate([(-420, 120, 0), (-150, 130, 1), (150, 120, 2), (430, 120, 3), (-330, 10, 4), (-60, 20, 5), (220, 10, 0), (470, -10, 1),
                                      (-260, -100, 2), (0, -110, 3), (260, -100, 4), (-380, -190, 5), (380, -200, 0)]):
        pillow(d, 900 + dx, 1010 + dy, 320, 150, PCOL[c], 0.25 * math.sin(k * 1.7))
    pillow(d, hx + 10, hy + 30, 280, 130, PCOL[5], 0.15)
    for k in range(5): pillow(d, 300 + 330 * k + 60 * (k % 2), 200 + 120 * (k % 2), 190, 90, PCOL[k], 0.6 * math.sin(k * 2))
    for k in range(14): feather(d, 250 + 110 * k, 420 + 80 * math.sin(k * 1.3), k, 2.2)
    S.dottie_sticker(img, 0.6, 1650, 980, 14, fly=1.0, laugh=True, arm=165, arm_l=-165, ant=1.0, tilt=-10); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["PILLOW", "PAPA?!"], 400, 30, [140, 175], [(255, 255, 255), PURP])
    B.bubble(d, 1690, 90, "FLUMP!", RED, 1.2)
    return S.thumb_save(img, path)

def thumb_b(path):
    """BURRITO PAPA! - Papa wrapped in the star blanket, Barsy and Dottie pulling the end, pillows flying."""
    img = _glow_bg((170, 210, 255), (235, 245, 255), 960, 420); d = ImageDraw.Draw(img)
    _floor(d, 920)
    P = dict(x=960, feet=1130, s=0.92, mirror=True)
    _stick(img, B.char_layer("papa", 0.92, mirror=True, mouth=1.0, brows=1, arm=10, arm_l=-10), 960, 1130, 14); d = ImageDraw.Draw(img)
    burrito(d, P, 0.3)
    for k in range(4): pillow(d, 300 + 450 * k, 180 + 90 * (k % 2), 200, 96, PCOL[k + 1], 0.5 * math.sin(k))
    S.dottie_sticker(img, 0.6, 1600, 1000, 14, fly=1.0, laugh=True, arm=165, arm_l=-165); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BURRITO", "PAPA?!"], 420, 30, [140, 175], [(255, 255, 255), ORANGE])
    B.bubble(d, 1690, 90, "TUG!", RED, 1.3)
    return S.thumb_save(img, path)

def thumb_c(path):
    """A GHOST?! - the glowing blanket ghost lamp, Papa jumping scared, Barsy + Dottie laughing."""
    img = Image.new("RGB", (W, H), (60, 50, 110)); d = ImageDraw.Draw(img)
    rays = B.rays(W, H, (90, 80, 150), (140, 120, 200), 20, 1400, 500).convert("RGB"); img.paste(rays)
    d = ImageDraw.Draw(img); floor(d, 920)
    d.ellipse([1100, 140, 1700, 700], fill=(255, 245, 190))
    lamp(d, 1400, 1100, on=False, ghost=1.0, t=0.2)
    _stick(img, B.char_layer("papa", 0.9, mirror=True, mouth=1.0, brows=1, arm=175, arm_l=-175, look=(30, -20)), 620, 1000, 14, rot=8); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.55, mirror=True, laugh=True, arm=170, arm_l=-170), 200, 1120, 12); d = ImageDraw.Draw(img)
    S.dottie_sticker(img, 0.5, 1760, 1060, 12, fly=1.0, laugh=True, arm=165, arm_l=-165); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["A", "GHOST?!"], 400, 30, [150, 185], [(255, 255, 255), (150, 220, 255)])
    B.bubble(d, 1690, 90, "BOO!", PURP, 1.3)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_a(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_pillow_fort", (W, H))
