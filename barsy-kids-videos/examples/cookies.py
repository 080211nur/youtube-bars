"""Papa's Cookie Mix-Up! (Ollie returns) - 16:9 story cartoon, ~8:05.

Cozy winter-evening KITCHEN (snowy window, mint counter with a stand mixer, flour bag, cookie jar, oven with a glass door,
open doorway to the hall).  Papa wants to bake cookies with Barsy, Froggy, Little Star and OLLIE the owl (visits through
the snowy window).
Tries: 1) mixer on HIGH -> dough flies -> DOUGH PAPA   2) the heavy flour bag + ACHOO -> POOF -> GHOST PAPA (and a SNOWY Ollie)
3) the WHOLE box of baking powder -> the oven bulges, the door pops and a GIANT COOKIE rolls out (HOOK)
4) the sprinkle shaker lid pops -> SPRINKLE PAPA.   Froggy hides in the cookie jar ("I'm a cookie FROG!").
Lesson (Ollie): MEASURE with a cup / mix on LOW / a LITTLE scoop / WAIT for the DING.  Song 2 "Ten Little Cookies".
TWIST: Froggy hops onto the giant cookie, it rolls out the door like a wheel -> CHASE through the house (toy blocks BONK,
rug surf, drying-rack DUCK, pillow HOP, Ollie turns his head all the way round: "THAT way!") -> QUIZ "What shape is a cookie?"
-> Ollie spreads his wings: STOP! -> wobble wobble FLOP -> friend-face cookies -> milk CHEERS -> reprise party -> outro.
Hook (first 5 s): GIANT COOKIE! -> "How did THIS happen?!" -> "Earlier that day..."."""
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
PX, PS = 640, 0.74
BX, KS = 260, 0.62
FX, FS = 440, 0.5
OLX, OS = 1760, 0.41           # Ollie
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); TEAL = (20, 150, 145); PINK = (240, 100, 160); BROWN = (150, 95, 55); GOLD = (255, 200, 40)
MINT = (150, 215, 195); MINT2 = (120, 190, 170); WOOD = (190, 130, 75); WOOD2 = (150, 98, 55)
DOUGH = (240, 210, 150); CK = (222, 165, 85); CK2 = (196, 132, 60); CHIP = (95, 55, 35)
SPR = [(240, 60, 60), (60, 140, 240), (255, 210, 40), (70, 200, 90), (190, 100, 230), (255, 140, 200)]

mel = S.mel
SONG1 = [
    mel("Mix the but ~ter, mix the sweet,", "G4 G4 C5 E5 D5 C5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Cook ~ies are a yum ~my treat!", "F5 E5 D5 C5 D5 B4 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Roll the dough and pat it flat,", "A4 A4 C5 F5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Hoo, hoo, Ol ~lie, look at that!", "G5 G5 F5 E5 D5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Chip, chip, chip ~py, in they go,", "G4 G4 C5 E5 D5 C5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("In the ov ~en, nice and slow!", "F5 E5 D5 C5 D5 B4 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Ding, ding, ding, the tim ~er's done,", "E5 E5 E5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Cook ~ie time is so much fun!", "F5 E5 D5 B4 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, cook ~ies on the tray,", "C5 D5 E5 E5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Three and four, hip hip hoo ~ray!", "E5 F5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, round and gold ~en brown,", "C5 D5 E5 E5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Hap ~py cook ~ies all a ~round!", "E5 F5 G5 G5 A5 G5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, sprin ~kles on top,", "A5 A5 G5 F5 E5 F5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, we will not stop!", "G5 G5 F5 E5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Wait for DING, and here they come,", "E5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("TEN lit ~tle cook ~ies, YUM, YUM!", "C6 A5 G5 E5 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Cook ~ies, cook ~ies, for Ol ~lie!", "F5 E5 D5 B4 D5 D5 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 118, 112, 126
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("visit", 15.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 22.0), ("try2", 20.0), ("callresp", 14.0), ("froggy", 18.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 23.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 18.0), ("chase", 48.0),
         ("quiz", 15.0), ("land", 20.0), ("friends", 17.0), ("milk", 15.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
POUR_U, BALL_U, ON_U, GROW_U, BURST_U, STOPC_U = 2.6, 5.0, 6.6, 8.6, 10.2, 12.4      # try3
HOOK_BEAT, HOOK_U = "try3", BURST_U + 0.5
SPEED = 450.0

DLG = [
    ("open", 1.0, "kid", "Papa, look! A cookie book!"), ("open", 4.6, "papa", "Let's bake cookies!"), ("open", 8.4, "kid", "The BIGGEST cookies!"),
    ("plan", 0.6, "papa", "First we mix..."), ("plan", 4.4, "kid", "...then we bake!"), ("plan", 8.4, "star", "And then we EAT!"),
    ("visit", 0.6, "kid", "Tap, tap! Who's that?"), ("visit", 3.4, "kid", "It's OLLIE!"), ("visit", 7.2, "ollie", "Hoo-hoo! I smell cookies!"),
    ("visit", 11.0, "papa", "Come in, Ollie!"),
    ("count", 0.6, "ollie", "Count the chips with me!"), ("count", 9.0, "kid", "FIVE chips!"),
    ("try1", 0.6, "papa", "Butter, sugar, egg..."), ("try1", 4.4, "papa", "Now mix it FAST!"), ("try1", 6.4, "kid", "Papa, too fast!"),
    ("try1", 10.6, "ollie", "DOUGH PAPA! Hoo-hoo!"), ("try1", 15.0, "papa", "Sticky, sticky!"), ("try1", 18.4, "kid", "Silly Papa!"),
    ("try2", 0.6, "papa", "Now the flour!"), ("try2", 3.4, "kid", "Careful, Papa!"), ("try2", 5.0, "papa", "Ah... ah..."),
    ("try2", 9.2, "kid", "A GHOST!"), ("try2", 11.2, "papa", "Boo! It's me!"), ("try2", 13.8, "ollie", "Look! I'm a SNOWY owl!"),
    ("try2", 17.2, "papa", "Shake, shake, shake!"),
    ("callresp", 0.6, "ollie", "Can you STIR like me?"), ("callresp", 4.6, "ollie", "Now ROLL the dough!"), ("callresp", 8.6, "kid", "Pat, pat, PAT!"),
    ("froggy", 1.4, "kid", "Where is Froggy?"), ("froggy", 4.8, "papa", "Froggy? Froggy!"), ("froggy", 8.4, "ollie", "The cookie jar is hopping!"),
    ("froggy", 12.0, "frog", "Ribbit! I'm a cookie FROG!"), ("froggy", 15.0, "kid", "Froggy was in the jar!"),
    ("try3", 0.6, "papa", "Now the baking powder!"), ("try3", 2.6, "papa", "A BIG scoop... ALL of it!"), ("try3", 5.2, "papa", "Into the oven!"),
    ("try3", 7.6, "kid", "The oven is shaking!"), ("try3", 12.8, "kid", "GIANT COOKIE!"), ("try3", 15.4, "ollie", "It's as big as a wheel!"),
    ("try3", 18.4, "papa", "Too much powder..."),
    ("try4", 0.6, "papa", "Sprinkles for the giant cookie!"), ("try4", 3.4, "papa", "Shake, shake... it's stuck!"), ("try4", 5.6, "kid", "Papa, wait!"),
    ("try4", 9.6, "star", "SPRINKLE PAPA!"), ("try4", 12.4, "ollie", "So colorful! Hoo-hoo!"), ("try4", 15.6, "papa", "I'm a party cake!"),
    ("sad", 1.0, "papa", "Our cookies keep going wrong..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "ollie", "Let's bake like a team!"), ("lesson", 3.6, "ollie", "Measure, mix on LOW..."), ("lesson", 7.4, "ollie", "...then WAIT for the DING!"),
    ("lesson", 11.4, "kid", "And help each other!"), ("lesson", 15.0, "papa", "Slow and careful!"), ("lesson", 18.6, "ollie", "Let's try! Hoo-hoo!"),
    ("twist", 0.6, "kid", "Yay! Ten cookies!"), ("twist", 3.0, "frog", "Ribbit! Hop!"), ("twist", 5.6, "kid", "Froggy! The giant cookie!"),
    ("twist", 8.6, "papa", "It's rolling away!"), ("twist", 11.6, "ollie", "Out the door!"), ("twist", 14.0, "ollie", "I'll fly ahead! Follow me!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "ollie", "Toy blocks! Look out!"), ("chase", 12.6, "kid", "Papa has a block hat!"),
    ("chase", 16.6, "ollie", "A slippy rug!"), ("chase", 23.4, "papa", "Wheee! Rug surfing!"), ("chase", 26.0, "kid", "Socks! DUCK!"),
    ("chase", 32.4, "ollie", "Pillows! HOP!"), ("chase", 37.6, "kid", "Where did it go?"), ("chase", 40.6, "ollie", "I can turn my head! THAT way!"),
    ("chase", 44.6, "kid", "It's so fast!"),
    ("land", 0.8, "kid", "Go, Ollie, go!"), ("land", 2.2, "ollie", "STOP, little cookie!"), ("land", 9.4, "frog", "Ribbit! What a ride!"),
    ("land", 12.6, "papa", "Hooray for Ollie!"), ("land", 15.8, "kid", "Thank you, Ollie!"),
    ("friends", 0.6, "kid", "Let's make FRIEND cookies!"), ("friends", 3.4, "papa", "A Barsy cookie!"), ("friends", 5.8, "kid", "A Papa cookie!"),
    ("friends", 8.2, "frog", "A Froggy cookie!"), ("friends", 10.6, "ollie", "An Ollie cookie! Hoo!"), ("friends", 13.4, "star", "And a STAR cookie!"),
    ("milk", 0.6, "papa", "Milk and cookies!"), ("milk", 4.4, "ollie", "Dunk, dunk, DUNK!"), ("milk", 8.0, "kid", "Papa, milk mustache!"),
    ("milk", 10.6, "papa", "Ha! Cheers, friends!"),
]
DLGT = ST.dialogue_times(TL, DLG)
def _clip(D):   # a bubble ends when another speaker's bubble starts (no overlaps)
    D = [list(x) for x in D]
    for i, a in enumerate(D):
        for b in D[i + 1:]:
            if b[0] < a[1] and a[4] == b[4] and a[2] != b[2]: a[1] = b[0] - 0.05
    return [tuple(x) for x in D]
DLGT = _clip(DLGT)

# ---------------- props ----------------
def heart(d, x, y, r, col=RED):
    d.ellipse([x - r, y - r, x, y], fill=col, outline=OUTL, width=3); d.ellipse([x, y - r, x + r, y], fill=col, outline=OUTL, width=3)
    d.polygon([(x - r + 2, y - r * 0.35), (x + r - 2, y - r * 0.35), (x, y + r * 0.9)], fill=col)

def cookie(d, x, y, r, rot=0.0, chips=7, face=None, squash=1.0, bite=False, seed=1):
    """a round chocolate-chip cookie (centre x, y).  rot spins the chips (rolling).  squash<1 = seen edge-on."""
    ry = r * squash
    d.ellipse([x - r, y - ry, x + r, y + ry], fill=CK, outline=OUTL, width=max(3, int(r * 0.05)))
    if r > 40: d.ellipse([x - r * 0.86, y - ry * 0.86, x + r * 0.86, y + ry * 0.86], outline=CK2, width=max(2, int(r * 0.03)))
    rnd = random.Random(seed)
    if face is None:
        for k in range(chips):
            a = rot + k * 2.4 + rnd.uniform(0, 0.5); rr = r * (0.25 + 0.5 * ((k * 0.37) % 1))
            cx, cy = x + rr * math.cos(a), y + rr * math.sin(a) * squash; cr = r * 0.09
            d.ellipse([cx - cr, cy - cr * squash, cx + cr, cy + cr * squash], fill=CHIP)

def icing_face(d, x, y, r, who, t=0.0):
    """friend faces in icing on a cookie."""
    if who == "kid":
        d.ellipse([x - r * 0.72, y - r * 0.7, x + r * 0.72, y + r * 0.72], fill=(250, 250, 255), outline=OUTL, width=3)
        for sx in (-1, 1):
            d.ellipse([x + sx * r * 0.62 - r * 0.2, y - r * 0.9, x + sx * r * 0.62 + r * 0.2, y - r * 0.5], fill=(250, 250, 255), outline=OUTL, width=3)
            d.ellipse([x + sx * r * 0.28 - r * 0.1, y - r * 0.2, x + sx * r * 0.28 + r * 0.1, y], fill=(70, 150, 230))
            d.ellipse([x + sx * r * 0.45 - r * 0.06, y - r * 0.5, x + sx * r * 0.45 + r * 0.06, y - r * 0.38], fill=(120, 120, 140))
        d.arc([x - r * 0.25, y + r * 0.05, x + r * 0.25, y + r * 0.4], 20, 160, fill=OUTL, width=4)
        d.polygon([(x - r * 0.08, y + r * 0.02), (x + r * 0.08, y + r * 0.02), (x, y + r * 0.12)], fill=PINK)
    elif who == "papa":
        d.ellipse([x - r * 0.75, y - r * 0.72, x + r * 0.75, y + r * 0.75], fill=(245, 245, 250), outline=OUTL, width=3)
        for sx in (-1, 1):
            d.ellipse([x + sx * r * 0.64 - r * 0.2, y - r * 0.92, x + sx * r * 0.64 + r * 0.2, y - r * 0.52], fill=(245, 245, 250), outline=OUTL, width=3)
            d.ellipse([x + sx * r * 0.28 - r * 0.09, y - r * 0.22, x + sx * r * 0.28 + r * 0.09, y - r * 0.04], fill=(90, 170, 110))
        d.chord([x - r * 0.36, y + r * 0.1, x, y + r * 0.34], 180, 360, fill=(90, 70, 60)); d.chord([x, y + r * 0.1, x + r * 0.36, y + r * 0.34], 180, 360, fill=(90, 70, 60))
        d.arc([x - r * 0.2, y + r * 0.26, x + r * 0.2, y + r * 0.5], 20, 160, fill=OUTL, width=4)
    elif who == "frog":
        d.ellipse([x - r * 0.75, y - r * 0.45, x + r * 0.75, y + r * 0.7], fill=(110, 200, 90), outline=OUTL, width=3)
        for sx in (-1, 1):
            d.ellipse([x + sx * r * 0.4 - r * 0.24, y - r * 0.75, x + sx * r * 0.4 + r * 0.24, y - r * 0.27], fill=(255, 255, 255), outline=OUTL, width=3)
            d.ellipse([x + sx * r * 0.4 - r * 0.1, y - r * 0.6, x + sx * r * 0.4 + r * 0.1, y - r * 0.4], fill=OUTL)
        d.arc([x - r * 0.45, y - r * 0.05, x + r * 0.45, y + r * 0.45], 15, 165, fill=OUTL, width=5)
    elif who == "ollie":
        d.ellipse([x - r * 0.72, y - r * 0.7, x + r * 0.72, y + r * 0.75], fill=S.OWL_BR, outline=OUTL, width=3)
        for sx in (-1, 1):
            d.polygon([(x + sx * r * 0.35, y - r * 0.6), (x + sx * r * 0.7, y - r * 0.98), (x + sx * r * 0.68, y - r * 0.45)], fill=S.OWL_BR, outline=OUTL)
            d.ellipse([x + sx * r * 0.32 - r * 0.26, y - r * 0.45, x + sx * r * 0.32 + r * 0.26, y + r * 0.07], fill=S.OWL_CR, outline=OUTL, width=3)
            d.ellipse([x + sx * r * 0.32 - r * 0.13, y - r * 0.32, x + sx * r * 0.32 + r * 0.13, y - r * 0.06], fill=S.OWL_AM)
            d.ellipse([x + sx * r * 0.32 - r * 0.06, y - r * 0.25, x + sx * r * 0.32 + r * 0.06, y - r * 0.13], fill=OUTL)
        d.polygon([(x - r * 0.1, y + r * 0.08), (x + r * 0.1, y + r * 0.08), (x, y + r * 0.3)], fill=S.OWL_OR, outline=OUTL)
    elif who == "star":
        B.star(d, x, y + r * 0.05, r * 0.82, YEL)
        for sx in (-1, 1): d.ellipse([x + sx * r * 0.16 - r * 0.06, y - r * 0.1, x + sx * r * 0.16 + r * 0.06, y + r * 0.04], fill=OUTL)
        d.arc([x - r * 0.16, y, x + r * 0.16, y + r * 0.24], 20, 160, fill=OUTL, width=4)
    elif who == "smile":
        for sx in (-1, 1): d.ellipse([x + sx * r * 0.32 - r * 0.1, y - r * 0.36, x + sx * r * 0.32 + r * 0.1, y - r * 0.12], fill=(255, 255, 255), outline=OUTL, width=3)
        d.arc([x - r * 0.5, y - r * 0.2, x + r * 0.5, y + r * 0.55], 20, 160, fill=(255, 255, 255), width=max(6, int(r * 0.07)))

def giant(d, x, y, r=230, rot=0.0, squash=1.0, smile=False, spr=0.0):
    cookie(d, x, y, r, rot, 11, None, squash, seed=5)
    if spr > 0:      # the sprinkles from try 4 stay on it (they roll with it)
        rnd = random.Random(9)
        for k in range(int(70 * spr)):
            a_, r_ = rnd.uniform(0, 6.3) + rot, r * 0.85 * math.sqrt(rnd.random()); x_, y_ = x + r_ * math.cos(a_), y + r_ * math.sin(a_) * squash; an = rnd.uniform(0, 3) + rot
            L = r / 28
            d.line([(x_ - L * math.cos(an), y_ - L * math.sin(an) * squash), (x_ + L * math.cos(an), y_ + L * math.sin(an) * squash)], fill=SPR[k % 6], width=max(3, int(r / 38)))
    if smile and squash > 0.9: icing_face(d, x, y, r * 0.8, "smile")

def mixer(d, x, base, speed=0.0, t=0.0, shake=0.0, dough=0.0, dial=0.0):
    """stand mixer standing on the counter at (x, base).  speed spins the beater; dial 0 LOW .. 1 HIGH."""
    jx = shake * 6 * math.sin(t * 60); jy = shake * 4 * math.cos(t * 47); x = x + jx
    d.rounded_rectangle([x - 120, base - 30, x + 110, base], radius=12, fill=(235, 95, 110), outline=OUTL, width=5)
    d.rounded_rectangle([x + 40, base - 250 + jy, x + 105, base - 20], radius=24, fill=(235, 95, 110), outline=OUTL, width=5)
    d.rounded_rectangle([x - 130, base - 300 + jy, x + 115, base - 200 + jy], radius=46, fill=(235, 95, 110), outline=OUTL, width=5)
    d.ellipse([x + 60, base - 270 + jy, x + 92, base - 238 + jy], fill=(255, 255, 255), outline=OUTL, width=3)
    a = math.radians(-120 + 240 * dial); d.line([(x + 76, base - 254 + jy), (x + 76 + 13 * math.sin(a), base - 254 + jy - 13 * math.cos(a))], fill=OUTL, width=4)
    bx = x - 50
    d.line([(bx, base - 200 + jy), (bx, base - 120)], fill=(170, 175, 190), width=10)
    sp = t * (4 + 40 * speed)
    for k in range(3):
        ox = 26 * math.cos(sp + k * 2.1); d.line([(bx, base - 140), (bx + ox, base - 70)], fill=(180, 185, 200), width=7)
    d.chord([bx - 100, base - 170, bx + 100, base + 10], 0, 180, fill=(205, 215, 230), outline=OUTL, width=5)
    d.line([(bx - 100, base - 80), (bx + 100, base - 80)], fill=OUTL, width=5)
    if dough > 0: d.chord([bx - 86, base - 110 - 30 * dough, bx + 86, base - 50], 180, 360, fill=DOUGH, outline=OUTL, width=3)

def flour_bag(d, x, base, s=1.0, rot=0.0, burst=0.0):
    T = lambda px, py: (x + (px * math.cos(rot) - py * math.sin(rot)) * s, base + (px * math.sin(rot) + py * math.cos(rot)) * s)
    d.polygon([T(-70, 0), T(70, 0), T(78, -170), T(50, -200), T(-50, -200), T(-78, -170)], fill=(245, 240, 225), outline=OUTL)
    d.line([T(-60, -170), T(60, -170)], fill=(200, 190, 170), width=max(2, int(4 * s)))
    cx, cy = T(0, -95); B.big_text(d, (cx, cy), "FLOUR", int(40 * s), BLUE, 1.0)
    if burst > 0:
        for k in range(10):
            a = k * 0.63; r_ = 60 * s + 160 * s * burst; px, py = cx + r_ * math.cos(a), cy + r_ * math.sin(a) * 0.7; rr = 40 * s * (1 + burst)
            d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=(255, 255, 255), outline=(225, 225, 225), width=3)

def powder_box(d, x, base, s=1.0, rot=0.0):
    T = lambda px, py: (x + (px * math.cos(rot) - py * math.sin(rot)) * s, base + (px * math.sin(rot) + py * math.cos(rot)) * s)
    d.polygon([T(-40, 0), T(40, 0), T(40, -110), T(-40, -110)], fill=(255, 225, 90), outline=OUTL)
    d.polygon([T(-40, -110), T(40, -110), T(40, -130), T(-40, -130)], fill=(255, 140, 40), outline=OUTL)
    cx, cy = T(0, -58); B.big_text(d, (cx, cy), "POWDER", int(18 * s), RED, 1.0)

def shaker(d, x, y, s=1.0, rot=0.0, lid=0.0):
    T = lambda px, py: (x + (px * math.cos(rot) - py * math.sin(rot)) * s, y + (px * math.sin(rot) + py * math.cos(rot)) * s)
    d.polygon([T(-32, 60), T(32, 60), T(32, -40), T(-32, -40)], fill=(235, 245, 255), outline=OUTL)
    for k in range(9):
        px, py = T(-20 + (k % 3) * 20, -20 + (k // 3) * 24); d.ellipse([px - 6 * s, py - 4 * s, px + 6 * s, py + 4 * s], fill=SPR[k % 6])
    lx, ly = T(0, -52 - 120 * lid)
    d.rounded_rectangle([lx - 36 * s, ly - 14 * s, lx + 36 * s, ly + 12 * s], radius=int(6 * s), fill=(255, 120, 170), outline=OUTL, width=4)

def jar(d, x, base, lid=0.0, wob=0.0, t=0.0, cookies=3):
    """cookie jar on the counter.  lid 0 closed .. 1 popped up; wob shakes it."""
    jx = 8 * wob * math.sin(t * 30); x = x + jx
    d.rounded_rectangle([x - 70, base - 150, x + 70, base], radius=30, fill=(225, 240, 250), outline=OUTL, width=5)
    for k in range(cookies): cookie(d, x - 34 + 34 * k, base - 40 - 22 * (k % 2), 26, k, 4)
    d.rounded_rectangle([x - 52, base - 120, x + 52, base - 86], radius=10, fill=(255, 250, 235), outline=OUTL, width=3)
    B.big_text(d, (x, base - 103), "COOKIES", 22, BROWN, 1.0)
    ly = base - 150 - 90 * lid; tilt = 0.4 * lid
    d.rounded_rectangle([x - 64, ly - 22, x + 64, ly + 4], radius=12, fill=(255, 140, 170), outline=OUTL, width=5)
    d.ellipse([x - 16, ly - 44, x + 16, ly - 18], fill=(255, 140, 170), outline=OUTL, width=4)

def tray(d, x, y, n, t=0.0, s=1.0, faces=None):
    d.rounded_rectangle([x - 300 * s, y - 120 * s, x + 300 * s, y + 120 * s], radius=int(24 * s), fill=(200, 205, 215), outline=OUTL, width=6)
    d.rounded_rectangle([x - 280 * s, y - 100 * s, x + 280 * s, y + 100 * s], radius=int(18 * s), outline=(170, 175, 190), width=4)
    for k in range(n):
        cx = x - 220 * s + 110 * s * (k % 5); cy = y - 48 * s + 96 * s * (k // 5)
        cookie(d, cx, cy, 42 * s, k * 0.7, 5, None, 1.0, seed=k)

def milk(d, x, y, s=1.0, lvl=1.0):
    d.polygon([(x - 34 * s, y - 70 * s), (x + 34 * s, y - 70 * s), (x + 28 * s, y + 50 * s), (x - 28 * s, y + 50 * s)], fill=(235, 245, 255), outline=OUTL)
    top = y + 50 * s - 112 * s * lvl
    d.polygon([(x - 31 * s + 3 * s * (1 - lvl), top), (x + 31 * s - 3 * s * (1 - lvl), top), (x + 26 * s, y + 46 * s), (x - 26 * s, y + 46 * s)], fill=(255, 255, 255))

def blob(d, x, y, r, col=DOUGH):
    d.ellipse([x - r, y - r * 0.85, x + r, y + r * 0.85], fill=col, outline=OUTL, width=3)
    d.ellipse([x - r * 0.4, y - r * 0.55, x - r * 0.05, y - r * 0.25], fill=(255, 240, 210))

def puffs(d, x, y, q, n=9, R=200, col=(255, 255, 255)):
    for k in range(n):
        a = k * 2 * math.pi / n + 0.3; rr = R * (0.3 + q); px, py = x + rr * math.cos(a), y + rr * math.sin(a) * 0.7; r = 60 * (1 - 0.5 * q) + 20
        d.ellipse([px - r, py - r, px + r, py + r], fill=col, outline=(225, 225, 230), width=3)

# ---------------- kitchen ----------------
WIN = (380, 150, 780, 430)
CX0, CX1, CTOP = 900, 1330, 600
MIXX, FLX, JARX = 1010, 1172, 1272
OV0, OV1, OVTOP = 1350, 1660, 440
DOOR0, DOOR1 = 1700, 1900
def make_kitchen():
    img = Image.new("RGB", (W, H), (255, 240, 215)); d = ImageDraw.Draw(img)
    for x in range(0, W, 80): d.rectangle([x, 0, x + 40, 760], fill=(255, 236, 205))
    # tiled backsplash above the counter
    for j, y in enumerate(range(450, CTOP, 50)):
        for i, x in enumerate(range(CX0 - 25 * (j % 2), CX1, 50)): d.rectangle([x, y, x + 50, y + 50], fill=(235, 250, 245), outline=(200, 225, 218), width=2)
    # floor: blue/white checker
    d.rectangle([0, 760, W, H], fill=(235, 238, 250))
    for j, y in enumerate(range(760, H, 64)):
        for i, x in enumerate(range(-64 * (j % 2), W, 128)): d.rectangle([x, y, x + 64, y + 64], fill=(180, 200, 235))
    d.rectangle([0, 740, W, 764], fill=(255, 255, 255), outline=OUTL, width=4)
    # window with the snowy evening
    x0, y0, x1, y1 = WIN
    sky = B.gradient(x1 - x0, y1 - y0, (40, 60, 130), (120, 120, 200)).convert("RGB"); img.paste(sky, (x0, y0)); d = ImageDraw.Draw(img)
    d.chord([x0 - 100, y1 - 90, x0 + 260, y1 + 90], 180, 360, fill=(240, 245, 255)); d.chord([x0 + 160, y1 - 70, x1 + 80, y1 + 110], 180, 360, fill=(225, 232, 250))
    for (px, py) in ((470, 300), (690, 330)):
        d.polygon([(px - 40, py + 70), (px + 40, py + 70), (px, py - 20)], fill=(40, 120, 80), outline=OUTL); d.polygon([(px - 30, py + 20), (px + 30, py + 20), (px, py - 50)], fill=(50, 140, 90), outline=OUTL)
    d.ellipse([690, 180, 740, 230], fill=(255, 250, 220))
    d.rectangle([x0, y0, x1, y1], outline=OUTL, width=8); d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(255, 255, 255), width=10)
    d.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], fill=(255, 255, 255), width=10)
    d.rectangle([x0 - 30, y1, x1 + 30, y1 + 22], fill=(255, 255, 255), outline=OUTL, width=4)
    d.rounded_rectangle([x0 - 24, y1 - 16, x1 + 24, y1 + 4], radius=8, fill=(250, 252, 255), outline=(210, 220, 240), width=2)
    for sx, xx in ((-1, x0 - 26), (1, x1 + 26)):
        d.polygon([(xx - 50, y0 - 40), (xx + 50, y0 - 40), (xx + 34 * sx + 24, y1 + 50), (xx - 34 + 34 * sx, y1 + 50)], fill=(230, 85, 95), outline=OUTL)
        for j in range(4): d.ellipse([xx - 8 + 6 * j * sx, y0 + 10 + 80 * j, xx + 8 + 6 * j * sx, y0 + 26 + 80 * j], fill=(255, 255, 255))
    d.rectangle([x0 - 90, y0 - 52, x1 + 90, y0 - 34], fill=WOOD2, outline=OUTL, width=3)
    # shelf with jars + clock
    d.rectangle([CX0, 300, CX1, 318], fill=WOOD, outline=OUTL, width=4)
    for k, (col, h) in enumerate([(RED, 80), (YEL, 64), (GREEN, 92), (PURP, 72), (ORANGE, 84)]):
        x = CX0 + 30 + k * 72; d.rounded_rectangle([x, 300 - h, x + 52, 300], radius=12, fill=(235, 245, 255), outline=OUTL, width=4)
        d.rounded_rectangle([x + 6, 300 - h * 0.7, x + 46, 296], radius=10, fill=col); d.rectangle([x + 4, 300 - h - 14, x + 48, 300 - h + 2], fill=WOOD2, outline=OUTL, width=3)
    d.ellipse([1060, 90, 1180, 210], fill=(255, 255, 255), outline=OUTL, width=6); d.line([(1120, 150), (1120, 110)], fill=OUTL, width=5); d.line([(1120, 150), (1150, 162)], fill=OUTL, width=5)
    # counter
    d.rectangle([CX0, CTOP + 26, CX1, 742], fill=MINT, outline=OUTL, width=5)
    for k in range(3):
        x = CX0 + 16 + k * 124; d.rectangle([x, CTOP + 44, x + 110, 728], fill=MINT2, outline=OUTL, width=4); d.ellipse([x + 46, CTOP + 70, x + 64, CTOP + 88], fill=(255, 255, 255), outline=OUTL, width=3)
    d.rounded_rectangle([CX0 - 16, CTOP, CX1 + 16, CTOP + 30], radius=8, fill=WOOD, outline=OUTL, width=5)
    # range hood + oven
    d.polygon([(OV0 + 40, 300), (OV1 - 40, 300), (OV1 - 70, 230), (OV0 + 70, 230)], fill=(205, 210, 222), outline=OUTL)
    d.rectangle([(OV0 + OV1) / 2 - 40, 0, (OV0 + OV1) / 2 + 40, 232], fill=(205, 210, 222), outline=OUTL, width=5)
    d.rectangle([DOOR0 - 14, 236, DOOR1 + 14, 760], fill=WOOD2, outline=OUTL, width=6)
    hall = B.gradient(DOOR1 - DOOR0, 760 - 250, (225, 215, 250), (205, 195, 240)).convert("RGB"); img.paste(hall, (DOOR0, 250)); d = ImageDraw.Draw(img)
    d.rectangle([DOOR0, 660, DOOR1, 760], fill=(190, 135, 90)); d.line([(DOOR0, 660), (DOOR1, 660)], fill=OUTL, width=4)
    d.rectangle([1750, 330, 1850, 420], fill=(255, 250, 235), outline=WOOD2, width=8); heart(d, 1800, 378, 26, PINK)
    return img
KITCHEN = make_kitchen()

def oven(d, k=0.0, door=0.0, bulge=0.0, t=0.0, glow=0.0, inside=None):
    """oven: k on/off glow, door 0 closed .. 1 dropped open, bulge 0..1 = puffing."""
    b = bulge * (14 + 6 * math.sin(t * 22)); jx = bulge * 5 * math.sin(t * 40)
    x0, x1 = OV0 - b + jx, OV1 + b + jx
    d.rectangle([x0 - 10, OVTOP, x1 + 10, OVTOP + 34], fill=(70, 75, 92), outline=OUTL, width=4)
    for j in range(4): d.ellipse([x0 + 20 + j * 72, OVTOP + 6, x0 + 56 + j * 72, OVTOP + 28], fill=(110, 115, 130), outline=OUTL, width=2)
    d.rectangle([x0, OVTOP + 34, x1, 742 + b * 0.3], fill=(230, 232, 240), outline=OUTL, width=6)
    for j in range(3):
        cx = x0 + 60 + j * 95; d.ellipse([cx - 16, OVTOP + 50, cx + 16, OVTOP + 82], fill=(255, 255, 255), outline=OUTL, width=3)
        d.line([(cx, OVTOP + 66), (cx + 10, OVTOP + 56)], fill=OUTL, width=3)
    gx0, gx1, gy0, gy1 = x0 + 40, x1 - 40, 520, 710
    win = (255, 150 + int(60 * k), 60) if k > 0 else (60, 60, 75)
    if door < 0.05:
        d.rounded_rectangle([x0 + 20, 500, x1 - 20, 730], radius=12, fill=(200, 205, 215), outline=OUTL, width=5)
        d.rounded_rectangle([gx0, gy0, gx1, gy1], radius=14, fill=win, outline=OUTL, width=5)
        if inside: inside(d, (gx0 + gx1) / 2, gy1 - 20)
        d.rounded_rectangle([x0 + 50, 506, x1 - 50, 518], radius=6, fill=(170, 175, 190), outline=OUTL, width=3)
    else:
        d.rectangle([gx0 - 20, 500, gx1 + 20, 730], fill=(40, 30, 30) if k == 0 else (255, 160, 70))
        if inside: inside(d, (gx0 + gx1) / 2, gy1 - 20)
        hy = 730; L = 230 * door
        d.polygon([(x0 + 20, hy), (x1 - 20, hy), (x1 - 10, hy + L * 0.6), (x0 + 10, hy + L * 0.6)], fill=(200, 205, 215), outline=OUTL)

def counter_props(d, sc, t):
    if sc.mixer: mixer(d, MIXX, CTOP + 4, sc.mspeed, t, sc.mshake, sc.mdough, sc.mdial)
    if sc.flour: flour_bag(d, FLX, CTOP + 4, 0.6)
    if sc.jar: jar(d, JARX, CTOP + 4, sc.jarlid, sc.jarwob, t, 3 if not sc.jar_frog else 2)

# ---------------- hallway strip for the chase ----------------
WOOD3 = (175, 115, 65)
def wall(d, c0, c1):
    for k in range(0, W, 80): d.rectangle([k, 0, k + 40, 820], fill=c0); d.rectangle([k + 40, 0, k + 80, 820], fill=c1)
def floor(d, y=830, col=(205, 150, 100)):
    d.rectangle([0, y - 22, W, y + 4], fill=(255, 255, 255), outline=OUTL, width=3)
    d.rectangle([0, y + 4, W, H], fill=col); d.line([(0, y + 4), (W, y + 4)], fill=OUTL, width=4)
    for k in range(5): d.line([(0, y + 40 + 52 * k), (W, y + 40 + 52 * k)], fill=tuple(int(v * 0.88) for v in col), width=3)
def snow_window(d, x0, y0, x1, y1):
    d.rectangle([x0 - 14, y0 - 14, x1 + 14, y1 + 14], fill=(255, 255, 255), outline=OUTL, width=5)
    d.rectangle([x0, y0, x1, y1], fill=(60, 75, 150)); d.chord([x0 - 60, y1 - 60, x1 + 60, y1 + 80], 180, 360, fill=(235, 240, 255))
    rnd = random.Random(x0)
    for k in range(10): px, py = rnd.uniform(x0 + 8, x1 - 8), rnd.uniform(y0 + 8, y1 - 50); d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(255, 255, 255))
    d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(255, 255, 255), width=8)
TILE_KIND = ["hall", "living", "laundry", "hall", "living", "hall"]
def make_tile(kind, i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    if kind == "hall":
        wall(d, (230, 225, 250), (220, 214, 244))
        for x in (300, 1100):
            d.rectangle([x - 130, 330, x + 130, 830], fill=WOOD3, outline=OUTL, width=6); d.ellipse([x + 80, 570, x + 104, 594], fill=YEL, outline=OUTL)
            for j in range(2): d.rectangle([x - 100, 360 + 230 * j, x + 100, 550 + 230 * j - 20], outline=WOOD2, width=5)
        d.rectangle([1440, 230, 1660, 400], fill=(255, 250, 235), outline=WOOD2, width=12); B.star(d, 1550, 315, 60, YEL)
        d.rectangle([640, 230, 820, 400], fill=(255, 250, 235), outline=WOOD2, width=12); heart(d, 730, 318, 46, PINK)
        floor(d, 830, (190, 135, 90))
    elif kind == "living":
        wall(d, (255, 238, 210), (247, 224, 192))
        snow_window(d, 300, 200, 700, 520)
        d.rounded_rectangle([1000, 560, 1700, 830], radius=40, fill=(110, 150, 220), outline=OUTL, width=6)
        d.rounded_rectangle([1040, 470, 1660, 640], radius=40, fill=(130, 170, 235), outline=OUTL, width=6)
        for k in range(3): d.rounded_rectangle([1060 + 200 * k, 640, 1240 + 200 * k, 720], radius=20, fill=(150, 185, 240), outline=OUTL, width=4)
        d.rectangle([1250, 200, 1460, 360], fill=(255, 250, 230), outline=WOOD2, width=12); d.ellipse([1320, 240, 1390, 310], fill=YEL, outline=OUTL, width=3)
        floor(d, 830, (205, 150, 100))
    else:
        wall(d, (230, 240, 255), (220, 232, 250))
        for x in (420, 720):
            d.rounded_rectangle([x - 140, 450, x + 140, 830], radius=16, fill=(250, 250, 252), outline=OUTL, width=5)
            d.ellipse([x - 90, 540, x + 90, 720], fill=(170, 210, 240), outline=OUTL, width=6); d.ellipse([x - 60, 570, x + 60, 690], fill=(200, 230, 250))
        snow_window(d, 1200, 200, 1600, 480)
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
LIVING = make_tile("living", 1)

def blocks(d, x, base, k=1.0):
    cols = [RED, BLUE, YEL, GREEN, PURP, ORANGE]
    for j, (dx, lv) in enumerate([(-90, 0), (0, 0), (90, 0), (-45, 1), (45, 1), (0, 2)]):
        if j >= int(6 * k + 0.01): break
        bx, by = x + dx, base - 80 * lv
        d.rectangle([bx - 40, by - 80, bx + 40, by], fill=cols[j], outline=OUTL, width=5)
        B.big_text(d, (bx, by - 40), "ABCDEF"[j], 44, (255, 255, 255), 1.0)
def rug(d, x, base, w=520, slide=0.0):
    d.polygon([(x - w / 2, base), (x + w / 2, base), (x + w / 2 - 50, base - 60), (x - w / 2 + 50, base - 60)], fill=(230, 100, 110), outline=OUTL)
    d.polygon([(x - w / 2 + 40, base - 12), (x + w / 2 - 40, base - 12), (x + w / 2 - 70, base - 48), (x - w / 2 + 70, base - 48)], outline=(255, 220, 120), fill=None)
def rack(d, x, base):
    for sx in (-1, 1): d.line([(x + sx * 180, base), (x + sx * 140, base - 470)], fill=(200, 205, 215), width=14); d.line([(x + sx * 180, base), (x + sx * 140, base - 470)], fill=OUTL, width=2)
    d.line([(x - 150, base - 440), (x + 150, base - 440)], fill=(200, 205, 215), width=12)
    for k in range(5):
        sx_ = x - 120 + 60 * k; col = SPR[k]
        d.polygon([(sx_ - 18, base - 440), (sx_ + 18, base - 440), (sx_ + 18, base - 340), (sx_ + 40, base - 320), (sx_ + 40, base - 296), (sx_ - 18, base - 296)], fill=col, outline=OUTL)
def pillows(d, x, base):
    for (dx, dy, w, h, c) in ((-120, 0, 240, 110, (240, 120, 150)), (110, 0, 230, 110, (120, 170, 240)), (0, -100, 240, 110, (255, 200, 80)), (-40, -190, 180, 90, (140, 210, 140))):
        d.rounded_rectangle([x + dx - w / 2, base + dy - h, x + dx + w / 2, base + dy], radius=40, fill=c, outline=OUTL, width=5)

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def achoo(): return K.word([(0, "a"), (0.6, "a"), (0.75, "u"), (1, "u")], [(0, 300), (0.6, 420), (0.75, 520), (1, 300)], 0.7, 0.8, 11)
def hoot(mix, st, amp=0.22, n=2): S.ollie_hoot_sfx(mix, st, amp, n)
def flap(mix, st, n=3, amp=0.18): S.ollie_flap_sfx(mix, st, n, amp)
def chimes(mix, st, amp=0.12): mix.chime(st, (1046.5, 1318.5, 1568.0, 2093.0), amp)
def ding(mix, st, amp=0.2): mix.tone(st, 1568.0, 1.0, amp, "bell"); mix.tone(st + 0.02, 2093.0, 0.8, amp * 0.6, "bell")
def whirr(mix, st, dur, f0=180, f1=420, amp=0.08):
    n = int(dur * K.SR); tt = np.arange(n) / K.SR; f = np.linspace(f0, f1, n)
    ph = 2 * np.pi * np.cumsum(f) / K.SR; y = (np.sign(np.sin(ph)) * 0.4 + np.sin(ph * 2) * 0.6) * amp
    y *= np.minimum(1, tt / 0.1) * np.minimum(1, (dur - tt) / 0.15); mix.add(st, y.astype(np.float32))
def plop(mix, st, amp=0.3): mix.pop(st, amp); mix.tone(st, 420, 0.08, amp * 0.3, "pluck")
def splat(mix, st, amp=0.6): S.hit(mix, st, amp * 0.6); mix.add(st, S.whoosh(0.3, amp * 0.5, False, seed=31)); mix.thud(st, amp * 0.5)
def poof(mix, st, amp=0.6): mix.add(st, S.whoosh(1.0, amp, False, seed=17)); mix.thud(st, amp * 0.6)
def bonk(mix, st, amp=0.7): S.hit(mix, st, amp); mix.thud(st, amp * 0.7); mix.boing(st + 0.05, amp * 0.5)
def rattle(mix, st, dur, amp=0.1):
    for k in range(int(dur / 0.09)): mix.tone(st + k * 0.09, 260 + 40 * (k % 3), 0.05, amp, "wood")
def sprinkle_sfx(mix, st, dur=1.4, amp=0.05):
    rnd = random.Random(4)
    for k in range(int(dur / 0.04)): mix.tone(st + k * 0.04 + rnd.uniform(0, 0.03), rnd.uniform(1800, 3200), 0.03, amp, "glock")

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
    ST.bed(mix, T, T + 12, "happy", 0.34, 116)
    for k in range(3): mix.tone(T + 1.2 + k * 0.2, NOTE[["C5", "E5", "G5"][k]], 0.12, 0.08, "toy")
    mix.pop(T + 4.4, 0.3); chimes(mix, T + 8.6, 0.14); mix.add(T + 9.4, B.word_wow(), 0.9, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 100)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    ding(mix, T + 10.0, 0.14)
@a
def A_visit(mix, T):
    ST.bed(mix, T, T + 3.4, "sneaky", 0.36)
    for st in (0.4, 0.8, 1.2, 2.2, 2.6): mix.tone(T + st, 1400, 0.05, 0.14, "wood")
    hoot(mix, T + 1.6, 0.2)
    ST.bed(mix, T + 3.4, T + 15, "happy", 0.34, 118); mix.add(T + 3.8, B.word_yay(), 0.9, mouth="kid")
    mix.add(T + 4.6, S.whistle_slide(500, 1100, 0.3, 0.08)); flap(mix, T + 4.8, 4, 0.2); mix.pop(T + 6.2, 0.3)
    for k in range(6): mix.tone(T + 8.6 + k * 0.15, 500 + 70 * k, 0.07, 0.06, "toy")
    hoot(mix, T + 12.8, 0.18)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["ollie"] * 2 + ["all"] * 4, chords=("C", "Am", "F", "G"))
    for L in L1:
        if L["li"] == 3: hoot(mix, L["t0"] + 3.4, 0.14)
        if L["li"] == 6:
            for k in range(3): ding(mix, L["t0"] + 0.05 + k * 60 / BPM1 * 0.5, 0.08)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k, st in enumerate(COUNT_C): flap(mix, T + st - 0.6, 2, 0.08); plop(mix, T + st, 0.25); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
ING_T = [(1.4, "BUTTER", YEL), (2.4, "SUGAR", (255, 255, 255)), (3.4, "EGG", (255, 240, 200))]
DIAL_U, SPLAT_U = 5.2, 8.6
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + DIAL_U, "happy", 0.32, 120); S.banner_sfx(mix, T + 0.2, 0.5)
    for st, _, _ in ING_T: plop(mix, T + st + 0.4, 0.3)
    mix.tone(T + DIAL_U, 900, 0.06, 0.12, "wood"); mix.tone(T + DIAL_U + 0.15, 1100, 0.06, 0.12, "wood")
    whirr(mix, T + DIAL_U, SPLAT_U - DIAL_U + 0.6, 160, 520, 0.08); ST.bed(mix, T + DIAL_U + 0.2, T + SPLAT_U, "chase", 0.32)
    mix.add(T + SPLAT_U - 0.4, S.whistle_slide(500, 1500, 0.4, 0.1)); splat(mix, T + SPLAT_U, 0.8)
    ST.bed(mix, T + SPLAT_U + 0.8, T + 22, "happy", 0.3, 120); hoot(mix, T + 12.4, 0.18); mix.add(T + 12.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.tone(T + 15.4 + k * 0.3, 300 - 30 * k, 0.12, 0.08, "pluck")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
LIFT_U, ACHOO_U, POOF_U, CLEAR_U, SHAKE_U = 1.6, 6.2, 6.4, 8.6, 17.4
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + ACHOO_U - 0.4, "happy", 0.32, 116); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(4): mix.thud(T + LIFT_U + 0.4 + k * 0.5, 0.15); mix.tone(T + LIFT_U + 0.4 + k * 0.5, 200 - 10 * k, 0.12, 0.08, "pluck")
    mix.riser(T + 4.8, 1.4, 0.08); mix.add(T + ACHOO_U - 0.3, achoo(), 1.0, mouth="papa"); poof(mix, T + POOF_U, 0.7)
    ST.bed(mix, T + POOF_U + 0.5, T + CLEAR_U, "sneaky", 0.3); mix.add(T + CLEAR_U, S.whistle_slide(400, 1000, 0.4, 0.08))
    ST.bed(mix, T + CLEAR_U + 0.4, T + 20, "happy", 0.3, 118)
    mix.add(T + 11.6, S.whistle_slide(800, 300, 0.6, 0.1)); hoot(mix, T + 14.0, 0.2); mix.add(T + 15.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(5): poof(mix, T + SHAKE_U + k * 0.3, 0.15)
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.36, 120); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(6): mix.tone(T + 1.6 + k * 0.5, 600 + 80 * (k % 3), 0.08, 0.06, "toy")
    for k in range(6): mix.add(T + 5.6 + k * 0.45, S.whistle_slide(300, 500, 0.3, 0.04))
    for k in range(6): mix.thud(T + 9.6 + k * 0.5, 0.2); mix.tone(T + 9.6 + k * 0.5, 220, 0.08, 0.08, "wood")
    mix.add(T + 12.8, B.word_yay(), 1.0, mouth="kid")
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 18, "sneaky", 0.34, 104); mix.boing(T + 0.8, 0.4); mix.tone(T + 1.6, 1200, 0.08, 0.1, "glock")
    for k in range(4): mix.tone(T + 3.0 + k * 0.4, 500 + 80 * k, 0.08, 0.06, "wood")
    rattle(mix, T + 8.6, 3.0, 0.1)
    mix.pop(T + 11.6, 0.6); chimes(mix, T + 11.8, 0.12); mix.add(T + 15.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + GROW_U, "happy", 0.32, 118); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(10): mix.tone(T + POUR_U + k * 0.15, 2000 + 80 * k, 0.04, 0.04, "glock")
    mix.add(T + POUR_U, S.whoosh(1.4, 0.15, False, seed=5))
    mix.add(T + BALL_U, S.whistle_slide(900, 400, 0.4, 0.08)); mix.thud(T + BALL_U + 0.6, 0.3); mix.tone(T + ON_U, 1000, 0.06, 0.1, "wood")
    rattle(mix, T + GROW_U - 1.0, BURST_U - GROW_U + 1.0, 0.08); mix.riser(T + GROW_U, BURST_U - GROW_U, 0.14)
    mix.pop(T + BURST_U, 0.8); S.hit(mix, T + BURST_U, 0.7); mix.boing(T + BURST_U + 0.1, 0.5)
    ST.bed(mix, T + BURST_U, T + STOPC_U, "chase", 0.36); mix.add(T + BURST_U + 0.2, whoa(), 0.8, mouth="papa")
    for k in range(int((STOPC_U - BURST_U) / 0.25)): mix.thud(T + BURST_U + k * 0.25, 0.12)
    mix.add(T + STOPC_U, S.whistle_slide(800, 1400, 0.3, 0.08))
    for k in range(5): mix.tone(T + STOPC_U + 0.3 + k * 0.25, 300 - 20 * k, 0.1, 0.06, "wood")
    ST.bed(mix, T + STOPC_U + 0.6, T + 22, "happy", 0.3, 120); mix.add(T + 13.6, B.word_wow(), 0.9, mouth="kid"); hoot(mix, T + 16.6, 0.18)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
TWIST_U, LIDPOP_U = 3.6, 6.4
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 19, "happy", 0.32, 120); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(6): mix.tone(T + 1.8 + k * 0.3, 2400, 0.04, 0.05, "glock")
    for k in range(6): mix.tone(T + TWIST_U + k * 0.4, 400 + 20 * k, 0.08, 0.08, "wood")
    mix.pop(T + LIDPOP_U, 0.7); mix.boing(T + LIDPOP_U + 0.05, 0.4); sprinkle_sfx(mix, T + LIDPOP_U, 1.6, 0.05)
    chimes(mix, T + 8.4, 0.12); mix.add(T + 10.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); hoot(mix, T + 13.4, 0.18)
    mix.riser(T + 15.4, 0.8, 0.06); mix.gong(T + 16.4, 0.08)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("MEASURE with a cup", 1.0, 3.0), ("Mix on LOW", 3.6, 5.0), ("A LITTLE scoop", 5.4, 7.0), ("WAIT for the DING!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    whirr(mix, T + 3.8, 1.2, 120, 140, 0.04); ding(mix, T + 9.4, 0.15)
    for k in range(3): mix.pop(T + 11.6 + k * 0.5, 0.2)
    hoot(mix, T + 19.6, 0.18)
CK_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): CK_T += [_L["t0"], _L["t0"] + 1.0 * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["ollie"] * 2 + ["all"] * 6, chords=("F", "C", "G", "C"))
    for k, ht in enumerate(CK_T): plop(mix, ht, 0.2); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    ding(mix, L2[6]["t0"] + 1.0 * 60 / BPM2, 0.12); chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOP_U, ROLL_U = 3.0, 4.2
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + ROLL_U, "happy", 0.32, 120); ding(mix, T + 0.2, 0.16)
    mix.boing(T + HOP_U, 0.5); mix.pop(T + HOP_U + 0.6, 0.3)
    mix.add(T + ROLL_U, S.whistle_slide(400, 900, 1.6, 0.1)); ST.bed(mix, T + ROLL_U + 0.2, T + 18, "chase", 0.36)
    for k in range(int((11.0 - ROLL_U) / 0.3)): mix.thud(T + ROLL_U + k * 0.3, 0.1)
    flap(mix, T + 13.6, 4, 0.2); hoot(mix, T + 12.8, 0.2)
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 48, "chase", 0.42)
    for k in range(int(48 / 0.3)): mix.thud(T + k * 0.3, 0.04)
    for k in range(int(48 / 2.4)): flap(mix, T + k * 2.4, 2, 0.05)
    bu = BLOCK_U + PAPA_LAG; bonk(mix, T + bu, 0.7); [mix.tone(T + bu + 0.1 + k * 0.12, 500 + 90 * k, 0.08, 0.08, "wood") for k in range(5)]
    ru = RUG_U + PAPA_LAG; mix.add(T + ru, S.whistle_slide(1300, 500, 2.4, 0.12)); mix.add(T + ru + 0.2, whoa(9), 0.7, mouth="papa")
    su = SOCK_U + PAPA_LAG; mix.add(T + su - 0.2, S.whoosh(0.4, 0.25))
    pu = PILLOW_U + PAPA_LAG; mix.boing(T + pu + 0.2, 0.7)
    for k in range(8): mix.tone(T + 41.0 + k * 0.18, 400 + 60 * k, 0.08, 0.08, "wood")
    hoot(mix, T + 42.8, 0.2); mix.riser(T + 44.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
SWOOP_U, STOPL_U, FLOP_U = 1.6, 3.4, 7.2
@a
def A_land(mix, T):
    ST.bed(mix, T, T + STOPL_U, "chase", 0.4)
    flap(mix, T + SWOOP_U - 0.3, 4, 0.25); mix.add(T + SWOOP_U, S.whistle_slide(400, 1700, 0.9, 0.14))
    mix.thud(T + STOPL_U, 0.4); mix.add(T + STOPL_U, S.whoosh(0.4, 0.2)); mix.pop(T + STOPL_U + 0.1, 0.4)
    for k in range(int((FLOP_U - STOPL_U) / 0.3)): mix.tone(T + STOPL_U + 0.3 + k * 0.3 * (1 - k * 0.04), 500 + 30 * k, 0.06, 0.08, "wood")
    mix.thud(T + FLOP_U, 0.6); mix.pop(T + FLOP_U, 0.5); chimes(mix, T + FLOP_U + 0.3, 0.12)
    ST.bed(mix, T + FLOP_U + 0.4, T + 20, "happy", 0.3, 120); mix.add(T + 13.4, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 17.0, (1318.5, 1568.0, 2093.0), 0.1)
FACE_T = [(2.0, "kid"), (4.4, "papa"), (6.8, "frog"), (9.2, "ollie"), (11.6, "star")]
@a
def A_friends(mix, T):
    ST.bed(mix, T, T + 17, "happy", 0.32, 112)
    for k, (st, _) in enumerate(FACE_T): mix.add(T + st, S.whistle_slide(600, 1200, 0.4, 0.06)); mix.tone(T + st + 0.4, NOTE[["C5", "E5", "G5", "A5", "C6"][k]], 0.3, 0.1, "glock")
    chimes(mix, T + 14.0, 0.14); mix.add(T + 14.4, B.word_yay(), 1.0, mouth="kid")
CHEERS_U = 12.6
@a
def A_milk(mix, T):
    ST.bed(mix, T, T + 15, "calm", 0.34, 100)
    for k in range(3): mix.pop(T + 4.8 + k * 0.8, 0.3); mix.tone(T + 4.8 + k * 0.8, 300, 0.1, 0.08, "pluck")
    mix.add(T + 8.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.tone(T + CHEERS_U + k * 0.05, 2000 + 300 * k, 0.4, 0.06, "glock")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "Am", "F", "G"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); hoot(mix, e + 3.0, 0.2, 3); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    hoot(mix, T + 9.0, 0.2, 3)

MOUTH = {}

# ---------------- scene helpers ----------------
def cast(sc, papa=True, kid=True, frog=True, star=True, owl=None):
    t = sc.t; br = math.sin(t * 2.2)
    if owl is None: owl = sc.te >= TL["visit"] + 6.2
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 560 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if owl: sc.actor("ollie", "ollie", OLX, FL, OS, z=3, arm=30 + 8 * br, arm_l=-30, look=(-14, 4), mirror=True)

def hop(u, f=8, amp=40): return FL - abs(math.sin(u * f)) * amp
def hand(a, left=False):
    ang = math.radians(a.get("arm_l" if left else "arm", -28 if left else 25)); sh = (245, 625) if left else (455, 625)
    ln = 130 if left else 140
    lx, ly = sh[0] + ln * math.sin(ang), sh[1] + ln * math.cos(ang)
    if a.get("mirror"): lx = 700 - lx
    return a["x"] - 350 * a["s"] + lx * a["s"], a["feet"] - 900 * a["s"] + ly * a["s"]
def papa_top(a): return a["x"], B.head_y(a["s"], a["feet"]) - 230 * a["s"]
def papa_face(a): return a["x"], B.head_y(a["s"], a["feet"])
def arc(p0, p1, q, h=200):
    q = clamp(q); return p0[0] + (p1[0] - p0[0]) * q, p0[1] + (p1[1] - p0[1]) * q - h * math.sin(math.pi * q)
V = {}
def v(f): V[f.__name__[2:]] = f; return f

def badge_ui(sc, n, label, col=ORANGE, ok=None):
    u = sc.u
    def f(img, d):
        ST.try_badge(d, n, u - 0.2, W - 150, 150, ok)
        if u < 3.2: B.big_text(d, (W / 2, 100), label, 100, col, pop(u - 0.3, 0.3) * (1 - clamp((u - 2.8) / 0.4)))
    sc.ui.append(f)

def owl_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-14, 4), mirror=True); k.update(kw)
    return sc.actor("ollie", "ollie", x, feet, OS, **k)

def dough_face(d, a, t):
    hx, hy = papa_face(a); s = a["s"]
    for (dx, dy, r) in ((-60, -150, 44), (40, -190, 54), (110, -120, 34), (-10, 40, 40), (-120, -40, 30), (90, 10, 26)):
        blob(d, hx + dx * s / 0.74, hy + dy * s / 0.74, r * s / 0.74)
    for k in range(3):
        x = hx - 60 + 60 * k; y = hy + 120 + 20 * ((t * 1.2 + k * 0.4) % 1)
        d.ellipse([x - 8, y - 12, x + 8, y + 12], fill=DOUGH, outline=OUTL, width=2)

PARKX, PARKY, GR = 1460, FL - 200, 200      # where the giant cookie rests after try 3 (leaning by the oven)
def giant_parked(sc):
    return TL["bonk"] <= sc.te < TL["twist"]

# ---------------- beats ----------------
def cookbook(d, x, y, s=1.0, open_=0.0):
    d.rounded_rectangle([x - 110 * s, y - 80 * s, x + 110 * s, y + 70 * s], radius=int(10 * s), fill=(230, 90, 100), outline=OUTL, width=5)
    d.rounded_rectangle([x - 96 * s, y - 66 * s, x + 96 * s, y + 56 * s], radius=int(8 * s), fill=(255, 250, 235), outline=OUTL, width=3)
    cookie(d, x - 40 * s, y - 6 * s, 34 * s, 0, 5); cookie(d, x + 40 * s, y + 4 * s, 30 * s, 1, 4)
    B.big_text(d, (x, y + 44 * s), "COOKIES", int(26 * s), BROWN, 1.0)

@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, owl=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    P.update(x=760, look=(-20, 10))
    if u < 4.4:
        Kd.update(x=BX + 200 * ease(clamp((u - 0.4) / 1.6)), feet=hop(u, 9, 18) if 0.4 < u < 2.0 else FL, arm=110, arm_l=-110, look=(20, 10))
    else:
        Kd.update(x=460, arm=110 if u < 8.4 else 170, arm_l=-110 if u < 8.4 else -170, look=(20, -10), laugh=u > 8.4, feet=hop(u, 7, 40) if u > 8.4 else FL)
    sc.A["frog"].update(x=240)
    hx, hy = hand(Kd)
    if u < 8.4: sc.over.append(lambda img, d: cookbook(d, Kd["x"] + 10, hy - 10, 1.0))
    if 1.0 < u < 2.6: sc.word("COOKIES!", Kd["x"] + 40, 300, 80, BROWN, u - 1.0)
    if 4.6 < u: P.update(arm=150, arm_l=-150 if u > 8.4 else -30, laugh=u > 8.6)
    if u > 8.4:
        def th(img, d):
            k = pop(u - 8.4, 0.4)
            if k <= 0.05: return
            cx, cy = 1280, 300
            for (dx, dy, r) in ((-150, 0, 120), (0, -40, 140), (150, 0, 120), (0, 50, 120)): d.ellipse([cx + (dx - r) * k, cy + (dy - r) * k, cx + (dx + r) * k, cy + (dy + r) * k], fill=(255, 255, 255), outline=OUTL, width=5)
            for (dx, dy, r) in ((-150, 0, 116), (0, -40, 136), (150, 0, 116), (0, 50, 116)): d.ellipse([cx + (dx - r) * k, cy + (dy - r) * k, cx + (dx + r) * k, cy + (dy + r) * k], fill=(255, 255, 255))
            cookie(d, cx, cy, 120 * k, t * 0.5, 9)
            for j in range(3): d.ellipse([1050 - 40 * j - 14, 500 + 40 * j - 14, 1050 - 40 * j + 14, 500 + 40 * j + 14], fill=(255, 255, 255), outline=OUTL, width=3)
        sc.over.append(th)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 300, "Cookie Time!", 130, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc):
    cast(sc, owl=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0: d.chord([cx - 44, cy - 30, cx + 44, cy + 40], 0, 180, fill=(205, 215, 230), outline=OUTL, width=4); d.line([(cx, cy - 40), (cx + 10, cy + 10)], fill=OUTL, width=5)
        elif k == 1: blob(d, cx, cy + 4, 34)
        elif k == 2:
            for j in range(3): cookie(d, cx - 26 + 26 * j, cy + 6 * (j % 2), 20, j, 3)
        elif k == 3:
            d.rounded_rectangle([cx - 44, cy - 34, cx + 44, cy + 36], radius=8, fill=(230, 232, 240), outline=OUTL, width=4); d.rounded_rectangle([cx - 30, cy - 18, cx + 30, cy + 24], radius=6, fill=(255, 170, 70), outline=OUTL, width=3)
        else: cookie(d, cx, cy, 40, 0, 6); heart(d, cx + 34, cy - 34, 16)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        lab = ["MIX", "DOUGH", "SCOOP", "BAKE", "EAT!"][k]
        B.big_text(d, (cx, cy + 100), lab, 44, BLUE if k < 4 else ORANGE, 1.0)

def kitchen_props_default(sc):
    sc.mixer = True; sc.flour = True; sc.jar = True

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, owl=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1360, 300, 1000, 340, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=220)
    if u > 10.0:
        sc.ui.append(lambda img, d: B.big_text(d, (1360, 580), "= YUM!", 110, ORANGE, pop(u - 10.0, 0.3)))
        sc.A["kid"].update(arm=170, arm_l=-170, feet=hop(u), laugh=True)

@v
def V_visit(sc):
    u, t = sc.u, sc.t; cast(sc, owl=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    for nm in ("kid", "papa"): sc.A[nm].update(look=(-10, -30))
    wx, wy = (WIN[0] + WIN[2]) / 2, WIN[3]
    if u < 4.4:
        # Ollie's face at the window, tapping with his wing
        q = clamp(u / 0.6)
        def face(img, d):
            S.ollie(img, wx + 60, wy + 40 + 140 * (1 - q), 0.3, t, arm=150 if (u % 0.8) < 0.4 else 120, arm_l=-30, look=(0, 10), laugh=u > 3.0)
        sc.under.insert(0, face)
        for st in (0.4, 2.2):
            if st < u < st + 1.0: sc.word("TAP TAP!", wx + 330, wy - 200, 80, BROWN, u - st)
        Kd.update(arm=150 if u > 0.6 else 30, arm_l=-40)
        if u > 3.4: Kd.update(laugh=True, feet=hop(u, 7, 30), arm=170, arm_l=-170)
    else:
        q = u - 4.4
        if q < 1.8:
            x, f = arc((wx + 60, wy + 40), (OLX - 60, FL), q / 1.8, 260); O = owl_at(sc, x, f, fly=1.0, arm=150, arm_l=-150, z=6)
            sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 160, f - 200, 1, 3, 110))
            if q < 1.2: sc.word("FLAP FLAP!", 1150, 300, 90, BROWN, q)
            sc.over.append(lambda img, d: flakes_in(d, wx, wy - 100, q))
        else:
            kw = dict(laugh=6.4 < u < 7.0 or u > 10.0, arm=160 if 6.2 < u < 9.0 else 30, arm_l=-160 if 6.2 < u < 9.0 else -30, look=(-20, 0))
            if 7.2 < u < 9.6: kw.update(turn=0.0, look=(-30, -10))
            O = owl_at(sc, OLX - 60, hop(u - 6.2, 7, 30) if 6.2 < u < 7.2 else FL, **kw)
            if 8.2 < u < 9.6: sc.over.append(lambda img, d: [d.arc([O["x"] - 220 + 30 * k, 360 - 20 * k + 10 * math.sin(t * 4 + k), O["x"] - 160 + 30 * k, 420 - 20 * k + 10 * math.sin(t * 4 + k)], 200, 340, fill=(200, 170, 140), width=6) for k in range(3)])
        if 4.6 < u < 8.0: Kd.update(arm=170, arm_l=-170, feet=hop(u), laugh=u > 4.8)
        if u > 11.0: P.update(arm=150, arm_l=-150, laugh=True)
    if u > 6.4 and u < 9.6: sc.ui.append(lambda img, d: ST.name_card(d, 1100, 190, "OLLIE", "is back!", u - 6.4, BROWN))

def flakes_in(d, x, y, q):
    for k in range(10):
        a = k * 0.6; r = 40 + 260 * q
        px, py = x + r * math.cos(a) * 0.8 + 200 * q, y + r * math.sin(a) * 0.4 + 200 * q
        if q < 1.6: d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=(255, 255, 255), outline=(200, 210, 240), width=2)

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, base in (("kid", 0), ("papa", 1)):
        A_ = sc.A[nm]; A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi + base)) * 26, tilt=6 * sw * (1 if nm == "kid" else -1))
    O = sc.A["ollie"]; O.update(x=1500, feet=FL - abs(math.sin(ph * math.pi)) * 40, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, laugh=True)
    if li == 3:
        q = t - L["t0"]; O.update(x=W / 2 + 560 * math.cos(q * 2.0), feet=640 + 160 * math.sin(q * 2.0), fly=1.0, laugh=False)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, O["x"], O["feet"] - 200, 1 if math.sin(q * 2.0) > 0 else -1, 3, 100))
    sc.mspeed = 0.3 if li in (0, 1) else 0.0; sc.mdough = 1.0 if li >= 2 else 0.4
    sc.oven_k = 1.0 if li in (5, 6, 7) else 0.0
    def deco(img, d):
        if li in (0, 1, 7):
            for k in range(7): cookie(d, 260 + 230 * k, 150 + 30 * math.sin(t * 3 + k), 46, t * 2 + k, 5)
        if li in (2, 3): [blob(d, 300 + 260 * k, 170 + 24 * math.sin(t * 4 + k), 40) for k in range(6)]
        if li in (4, 5):
            for k in range(12): x = 200 + 140 * k; y = 120 + ((t * 300 + k * 90) % 300); d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=CHIP, outline=OUTL, width=2)
        if li == 6:
            for k in range(3): S.ring(d, OV0 + 150, 450, 80 + 60 * (((t - L["t0"]) * 2 + k / 3) % 1), YEL, 6)
        if li == 7:
            for k in range(5): heart(d, 500 + 230 * k, 300 - 30 * math.sin(t * 3 + k), 28)
    sc.over.append(deco)
    if li == 6: sc.word("DING!", OV0 + 150, 400, 90, ORANGE, t - L["t0"])

CNT_X = [1040, 1100, 1160, 1220, 1280]
@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); O = sc.A["ollie"]
    sc.A["papa"].update(x=640, look=(30, -10)); sc.A["kid"].update(look=(30, -10))
    # Ollie flies over the big bowl (on the floor-front, a big mixing bowl on a stool) dropping chips
    BX0, BY0 = 1060, 760
    ts = [0.0, 1.0]; xs = [OLX, CNT_X[0]]
    for k, st in enumerate(COUNT_C): ts += [st - 0.7, st - 0.3]; xs += [CNT_X[k], CNT_X[k]]
    ts += [8.0]; xs += [1500]
    ox = float(np.interp(u, ts, xs)); O.update(x=ox, feet=FL - 380 + 14 * math.sin(t * 4), fly=1.0, look=(0, 20), arm=150, arm_l=-150)
    def bowl(img, d):
        d.rectangle([BX0 - 120, BY0 + 10, BX0 + 120, FL], fill=WOOD, outline=OUTL, width=5)
        d.chord([BX0 - 190, BY0 - 150, BX0 + 190, BY0 + 30], 0, 180, fill=(120, 190, 240), outline=OUTL, width=6)
        d.chord([BX0 - 170, BY0 - 90, BX0 + 170, BY0 - 30], 180, 360, fill=DOUGH, outline=OUTL, width=3)
        n = sum(1 for st in COUNT_C if u >= st)
        for k in range(n): d.ellipse([BX0 - 110 + 55 * k - 14, BY0 - 74 - 12, BX0 - 110 + 55 * k + 14, BY0 - 74 + 12], fill=CHIP, outline=OUTL, width=2)
        for k, st in enumerate(COUNT_C):
            if st - 0.4 < u < st:
                q = (u - st + 0.4) / 0.4; x = CNT_X[k]; y = (FL - 380 - 140) + (BY0 - 74 - (FL - 520)) * q
                d.ellipse([x - 16, y - 14, x + 16, y + 14], fill=CHIP, outline=OUTL, width=2)
    sc.under.append(bowl)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), CNT_X[k] + (k - 2) * 60, 400, 90, [RED, BLUE, YEL, GREEN, PURP][k], u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    def ui(img, d):
        n = sum(1 for st in COUNT_C if u >= st)
        for k in range(5):
            x = 100 + k * 110
            if k < n: cookie(d, x, 100, 42, k, 0); d.ellipse([x - 18, 100 - 18, x + 18, 100 + 18], fill=CHIP, outline=OUTL, width=3); B.big_text(d, (x, 100), str(k + 1), 34, (255, 255, 255), 1.0)
            else: d.ellipse([x - 40, 60, x + 40, 140], fill=(225, 225, 225), outline=OUTL, width=5)
        if u > 8.6: B.big_text(d, (W / 2, 240), "5 chips!", 100, BROWN, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        O.update(laugh=True, arm=160, arm_l=-160)

# ---------------- TRY 1: mixer on HIGH -> DOUGH PAPA ----------------
P1X = 690
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["ollie"]
    badge_ui(sc, 1, "THE MIXER!", ORANGE, None if u < 19.0 else False)
    P.update(x=P1X, look=(40, -10), arm=120, arm_l=-40); Kd.update(x=300)
    sc.mdough = clamp((u - 1.4) / 3.0) * 0.8
    for (st, lab, col) in ING_T:
        if st < u < st + 0.6:
            q = (u - st) / 0.6; hx, hy = hand(P); x, y = arc((hx, hy), (MIXX - 50, CTOP - 120), q, 120)
            sc.mid.append(lambda img, d, x=x, y=y, lab=lab, col=col: (d.ellipse([x - 30, y - 24, x + 30, y + 24], fill=col, outline=OUTL, width=4)))
            sc.word(lab + "!", MIXX - 50, 300, 70, BROWN, u - st)
        if st - 0.4 < u < st + 0.3: P.update(arm=140, arm_l=-40)
    if u > DIAL_U - 0.4:
        P.update(arm=110, arm_l=-40)
        sc.mdial = clamp((u - DIAL_U) / 0.3) if u < SPLAT_U + 0.6 else 1.0 - clamp((u - SPLAT_U - 0.6) / 0.4)
        sp = clamp((u - DIAL_U) / 1.6) if u < SPLAT_U + 0.6 else 0.0
        sc.mspeed = sp; sc.mshake = sp
        if DIAL_U < u < DIAL_U + 1.2: sc.word("HIGH!", MIXX + 100, 260, 100, RED, u - DIAL_U)
        if DIAL_U + 1.2 < u < SPLAT_U: sc.word("WHIRRR!", MIXX, 300, 100, ORANGE, u - DIAL_U - 1.2); sc.shake = 4
        if DIAL_U + 1.0 < u < SPLAT_U:
            sc.over.append(lambda img, d: [blob(d, MIXX - 50 + 160 * math.cos(t * 9 + k * 2), CTOP - 140 - 60 * abs(math.sin(t * 7 + k)), 16) for k in range(4)])
            P.update(brows=1, mouth=0.6, look=(40, -20))
    if SPLAT_U - 0.4 < u < SPLAT_U:
        q = (u - SPLAT_U + 0.4) / 0.4; fx, fy = papa_face(P); x, y = arc((MIXX - 50, CTOP - 120), (fx, fy - 40), q, 160)
        sc.over.append(lambda img, d: blob(d, x, y, 50 + 30 * q))
    if u > SPLAT_U:
        q = u - SPLAT_U
        P.update(tint=(DOUGH, 0.3), brows=1 if q < 2 else 0, laugh=6.0 < q < 8.0, arm=150 if q < 3 else 120, arm_l=-150 if q < 3 else -40)
        sc.over.append(lambda img, d: dough_face(d, P, t))
        if q < 1.0: sc.shake = 12 * (1 - q); sc.word("SPLAT!", P1X + 300, 340, 130, ORANGE, q)
        if 0.4 < q < 3.0: sc.word("DOUGH PAPA!", 1250, 200, 110, BROWN, q - 0.4)
        if 3.6 < q: Kd.update(laugh=True, feet=hop(u, 6, 30) if q < 5.0 else FL, arm=170, arm_l=-170)
        if 3.6 < q: O.update(laugh=True, arm=160, arm_l=-160)
        if 6.4 < q < 9.0:   # sticky fingers: Papa tries to wipe, the hand sticks
            P.update(arm=170 - 20 * math.sin(q * 8), arm_l=-40, laugh=False, mouth=0.4)
        if q > 9.4: P.update(tint=(DOUGH, 0.3 * (1 - clamp((q - 9.4) / 1.4))))

# ---------------- TRY 2: flour bag + ACHOO -> GHOST PAPA ----------------
P2X = 900
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["ollie"]
    badge_ui(sc, 2, "THE FLOUR!", BLUE, None if u < 18.4 else False)
    P.update(x=P2X, look=(30, -10)); Kd.update(x=300); sc.flour = False
    bag = None
    if u < LIFT_U: bag = (FLX, CTOP + 4, 0.7, 0.0)
    elif u < POOF_U:
        q = clamp((u - LIFT_U) / 0.8); hx, hy = hand(P)
        wob = 0.25 * math.sin(u * 6) if u > LIFT_U + 0.8 else 0.0
        bag = (FLX + (P2X + 20 - FLX) * q, CTOP + 4 + (330 - CTOP) * ease(q) * 0.0 + (hy + 60 - CTOP - 4) * ease(q), 0.9, wob)
        P.update(arm=170, arm_l=-170, brows=1, tilt=8 * math.sin(u * 6) if u > LIFT_U + 0.8 else 0, feet=FL)
        if LIFT_U + 0.8 < u < 4.4: sc.word("HEAVY...", P2X + 280, 300, 80, BROWN, u - LIFT_U - 0.8)
        if 5.0 < u < ACHOO_U:
            P.update(mouth=0.3 + 0.5 * clamp((u - 5.0) / 1.0), look=(0, -40), brows=1, tilt=-6 * clamp((u - 5.0) / 1.0))
    if bag:
        x_, y_, s_, r_ = bag; sc.over.append(lambda img, d: flour_bag(d, x_, y_, s_, r_))
    if ACHOO_U < u < ACHOO_U + 1.0: sc.word("ACHOO!", P2X, 260, 140, RED, u - ACHOO_U); P.update(mouth=1.0, tilt=12)
    if u > POOF_U:
        q = u - POOF_U
        if q < CLEAR_U - POOF_U + 0.6:
            k = 1.0 - clamp((q - 1.2) / (CLEAR_U - POOF_U - 0.6))
            sc.over.append(lambda img, d: puffs(d, P2X, 560, min(1.0, q * 1.5), 12, 520))
            sc.veil = 0.85 * k
            if q < 1.0: sc.word("POOF!", P2X + 120, 700, 160, BLUE, q)
            if sc.veil > 0.3: sc.bubbles = False
        white = (252, 252, 255)
        fade = 1.0 - clamp((u - SHAKE_U) / 1.2)
        P.update(tint=(white, 0.8 * fade), arm=150 if u < 11.0 else 160, arm_l=-150 if u < 11.0 else -160)
        if u > CLEAR_U and u < 11.0: P.update(look=(0, 0), brows=1)
        if 11.0 < u < 12.6: P.update(mouth=1.0, arm=170, arm_l=-170); sc.word("BOO!", P2X + 280, 330, 140, PURP, u - 11.0)
        O.update(tint=(white, 0.75 * (1 - clamp((u - 16.4) / 1.0))))
        sc.A["frog"].update(tint=(white, 0.6 * (1 - clamp((u - 16.4) / 1.0))))
        if CLEAR_U < u < CLEAR_U + 2.4: sc.word("GHOST PAPA?!", 1250, 200, 110, (150, 150, 170), u - CLEAR_U)
        if 9.2 < u < 11.0: Kd.update(brows=1, arm=170, arm_l=-170, mouth=0.9)
        if u > 12.6: Kd.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 6, 30) if u < 14.0 else FL)
        if 13.8 < u < 16.4: O.update(arm=160, arm_l=-160, laugh=u > 15.0, look=(-20, -20)); sc.word("SNOWY OWL!", OLX - 420, 560, 90, (120, 160, 220), u - 13.8)
        if u > SHAKE_U:
            P.update(tilt=12 * math.sin(u * 22), arm=150, arm_l=-150, laugh=True)
            if u < SHAKE_U + 1.4: sc.over.append(lambda img, d: puffs(d, P2X, 520, (u - SHAKE_U) / 1.4, 8, 300))

# ---------------- call & response ----------------
@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); O = sc.A["ollie"]; O.update(x=1300)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 150), "STIR!", 140, ORANGE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 150), "ROLL!", 150, BROWN, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 150, "PAT, PAT, PAT!", 130, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "DO IT WITH US!", u + 0.6, PURP, y=300))
    if 1.4 < u < 4.4:
        ph = (u - 1.4) * 7
        for k, nm in enumerate(("kid", "papa", "ollie")): sc.A[nm].update(arm=90 + 40 * math.sin(ph + k), arm_l=-90 + 40 * math.cos(ph + k), look=(0, 30))
        def spoons(img, d):
            for nm in ("kid", "papa"):
                hx, hy = hand(sc.A[nm]); d.line([(hx, hy), (hx + 30 * math.cos(ph * 1.0), hy + 60)], fill=WOOD2, width=10); d.ellipse([hx + 30 * math.cos(ph) - 16, hy + 50, hx + 30 * math.cos(ph) + 16, hy + 80], fill=WOOD2, outline=OUTL, width=2)
        sc.over.append(spoons)
    if 5.4 < u < 8.4:
        ph = (u - 5.4) * 6
        for nm in ("kid", "papa", "ollie"): sc.A[nm].update(arm=110 + 30 * math.sin(ph), arm_l=-110 - 30 * math.sin(ph), tilt=5 * math.sin(ph))
        def pins(img, d):
            for nm in ("kid", "papa"):
                hx, hy = hand(sc.A[nm]); hx2, hy2 = hand(sc.A[nm], True)
                d.line([(hx2 - 20, hy2 + 10), (hx + 20, hy + 10)], fill=WOOD, width=26); d.line([(hx2 - 20, hy2 + 10), (hx + 20, hy + 10)], fill=OUTL, width=2)
        sc.over.append(pins)
    if 9.4 < u < 13.4:
        ph = (u - 9.4) * 9
        for nm in ("kid", "papa", "ollie"): sc.A[nm].update(arm=60 + 40 * abs(math.sin(ph)), arm_l=-60 - 40 * abs(math.sin(ph)), laugh=True)
        sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph)) * 60)
        if (u * 2) % 1 < 0.5: sc.word("PAT!", 300 + 600 * ((int(u * 2)) % 3), 420, 80, BLUE, (u * 2) % 1)

# ---------------- Froggy hides in the cookie jar ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; O = sc.A["ollie"]
    sc.jar_frog = u > 1.6
    sc.jarwob = 1.0 if 8.4 < u < 11.6 else 0.0; sc.jarlid = ease(clamp((u - 11.6) / 0.3)) if u > 11.6 else 0.0
    if u < 0.8: pass
    elif u < 1.6: fx, fy = arc((FX, FL + 5), (JARX, CTOP - 100), (u - 0.8) / 0.8, 420); F.update(x=fx, feet=fy, z=5, noshadow=True)
    else: F.update(nodraw=True)
    if 1.6 < u < 2.2: sc.word("PLOP!", JARX, 360, 80, GREEN, u - 1.6)
    if 3.0 < u < 5.0: O.update(turn=ease((u - 3.0) / 2.0), look=(0, 0))
    if 4.0 < u < 8.4:
        sc.A["papa"].update(look=(-30 if (u * 0.8) % 2 < 1 else 30, 10), x=PX - 60 * math.sin((u - 4.0) * 1.2), brows=1)
        sc.A["kid"].update(look=(30, 10) if (u * 0.6) % 2 < 1 else (-30, 10))
        if u > 5.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Where is Froggy?", 110, GREEN, pop(u - 5.0, 0.3)))
    if 7.4 < u < 8.2: x, f = arc((OLX, FL), (JARX + 260, FL), (u - 7.4) / 0.8, 160); O.update(x=x, feet=f, fly=1.0)
    elif u >= 8.2: O.update(x=JARX + 260, look=(-40, -20), brows=1 if u < 11.6 else 0, laugh=u > 12.4, arm=150 if u > 12.4 else 30, arm_l=-150 if u > 12.4 else -30)
    if 8.4 < u < 11.6: sc.over.append(lambda img, d: S.ring(d, JARX, CTOP - 90, 130 + 8 * math.sin(u * 8), YEL, 10))
    if u > 11.6:
        q = u - 11.6; F.update(nodraw=False, x=JARX, feet=CTOP - 90 - 50 * ease(clamp(q / 0.3)), z=0, noshadow=True, s=0.4)
        def crumbs(img, d):
            hx, hy = ST.head_top(F)
            for k in range(5): d.ellipse([hx - 50 + 25 * k - 7, hy + 40 + 10 * (k % 2) - 6, hx - 50 + 25 * k + 7, hy + 40 + 10 * (k % 2) + 6], fill=CK, outline=OUTL, width=2)
            cookie(d, hx + 46, hy + 70, 26, 0, 4)
        sc.mid.append(crumbs)
        if q < 1.2: sc.word("PEEK-A-BOO!", JARX - 420, 320, 90, GREEN, q)
        if u > 15.0: sc.A["kid"].update(laugh=True, feet=hop(u, 6, 30), arm=170, arm_l=-170)

# ---------------- TRY 3: all the baking powder -> GIANT COOKIE (hook) ----------------
P3X = 1000
def gc_path(u):
    """giant cookie (x, cy, r, rot) after the burst."""
    if u < BURST_U: return None
    q = clamp((u - BURST_U) / (STOPC_U - BURST_U))
    x = 1505 - (1505 - 760) * ease(q) if u < STOPC_U else 760
    r = 120 + (GR - 120) * clamp((u - BURST_U) / 0.6)
    rot = -(1505 - x) / r
    if u > STOPC_U:   # wobble to a stop, then Papa pushes it to lean by the oven
        w = u - STOPC_U
        if w < 2.6: x = 760 + 20 * math.sin(w * 8) * (1 - w / 2.6)
        else: x = 760 + (PARKX - 760) * ease(clamp((w - 2.6) / 2.4)); rot = -(1505 - 760) / GR + (x - 760) / GR
    return x, FL - r, r, rot
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["ollie"]
    badge_ui(sc, 3, "THE BAKING POWDER!", RED, None if u < 19.2 else False)
    sc.oven_k = 1.0 if u > ON_U else 0.0
    gp = gc_path(u)
    if u < BALL_U:
        P.update(x=P3X, look=(40, -10), arm=150, arm_l=-40)
        hx, hy = hand(P)
        rot = -1.8 * clamp((u - POUR_U) / 0.4) if u > POUR_U else 0.0
        sc.over.append(lambda img, d: powder_box(d, hx + 10, hy + 20, 1.0, rot))
        if POUR_U < u < BALL_U - 0.4:
            sc.over.append(lambda img, d: [d.ellipse([hx - 40 + 12 * math.sin(k * 3.1 + t * 20) - 6, hy + 40 + 30 * k - 6, hx - 40 + 12 * math.sin(k * 3.1 + t * 20) + 6, hy + 40 + 30 * k + 6], fill=(255, 255, 255), outline=(200, 200, 210)) for k in range(7)])
            sc.word("ALL OF IT!", P3X + 300, 300, 90, RED, u - POUR_U)
            Kd.update(mouth=0.9, brows=1, arm=150, arm_l=-150)
    elif u < ON_U:
        q = clamp((u - BALL_U) / 0.8)
        P.update(x=P3X + 200 * q, look=(40, 0), arm=100, arm_l=-100)
        sc.oven_door = 1.0 if u < ON_U - 0.4 else 1.0 - clamp((u - ON_U + 0.4) / 0.3)
        bx, by = arc((P3X + 120, 700), (1505, 660), q, 80)
        sc.over.append(lambda img, d: blob(d, bx, by, 46)) if q < 1 else None
        sc.oven_inside = lambda d, x, y: blob(d, x, y - 30, 46)
    else:
        P.update(x=P3X + 200 - 260 * clamp((u - ON_U) / 1.0), look=(40, -10))
        g = clamp((u - ON_U) / (BURST_U - ON_U))
        if u < BURST_U:
            sc.oven_inside = lambda d, x, y: blob(d, x, y - 40 - 40 * g, 46 + 70 * g * g)
            if u > GROW_U: sc.oven_bulge = clamp((u - GROW_U) / 0.8); sc.shake = 4 * sc.oven_bulge
            if 7.0 < u < 8.6: sc.word("BAKE, BAKE!", 1505, 320, 80, ORANGE, u - 7.0)
            if GROW_U < u: sc.word("RUMBLE...", 1505, 330, 90, RED, u - GROW_U); P.update(brows=1, mouth=0.5); Kd.update(brows=1, **({"mouth": 0.9} if u > 9.4 else {}))
        else:
            sc.oven_door = 1.0; sc.oven_inside = None
            q = u - BURST_U
            if q < 0.8: sc.flash = 0.4 * (1 - q / 0.8); sc.shake = 14 * (1 - q / 0.8)
            if q < 1.2 and not sc.hook: sc.word("POP!", 1505, 300, 160, ORANGE, q)
    if gp:
        x, cy, r, rot = gp
        sc.mid.append(lambda img, d: giant(d, x, cy, r, rot))
        if u < STOPC_U:
            sc.over.append(lambda img, d: ST.whoosh_lines(d, x + r + 40, cy, -1, 3, 140))
            # Papa hops out of the way
            P.update(x=P3X - 60 + 300 * clamp((u - BURST_U - 0.3) / 0.6), feet=FL - 260 * math.sin(math.pi * clamp((u - BURST_U - 0.3) / 0.9)), arm=170, arm_l=-170, mouth=0.9, brows=1)
            Kd.update(x=300 - 80 * clamp((u - BURST_U) / 0.8), mouth=0.9, brows=1, arm=170, arm_l=-170)
        else:
            w = u - STOPC_U
            P.update(x=1180, look=(-40, 10))
            if w < 2.4 and not sc.hook: sc.word("WOBBLE...", 760, 400, 90, BROWN, w)
            if 0.4 < w < 3.0: sc.word("GIANT COOKIE!", 760, 140, 120, ORANGE, w - 0.4)
            if w > 0.4: Kd.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 6, 30) if w < 2.4 else FL, x=240)
            if w > 2.6:
                P.update(x=x - r - 110, arm=90, arm_l=-90, look=(40, 0), brows=1, feet=FL)
                if w < 5.0: sc.word("PUSH!", x - r - 100, 380, 80, BLUE, w - 2.6)
            if w > 5.2: P.update(x=PARKX - GR - 260, arm=30, arm_l=-30, brows=2 if u > 18.0 else 0, look=(30, 10))
            O.update(laugh=w > 3.4 and w < 6.0, arm=160 if w > 3.0 else 30, arm_l=-160 if w > 3.0 else -30)

# ---------------- TRY 4: sprinkles -> SPRINKLE PAPA ----------------
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["ollie"]
    badge_ui(sc, 4, "THE SPRINKLES!", PINK, None if u < 17.0 else False)
    P.update(x=1060, look=(40, -10), arm=150, arm_l=-60)
    hx, hy = hand(P)
    if u < LIDPOP_U:
        rot = 2.8 if u > 1.6 else 0.0
        if 1.6 < u < TWIST_U:
            rot = 2.8 + 0.3 * math.sin(u * 14); P.update(arm=150 + 15 * math.sin(u * 14))
            if u < 3.2: sc.word("SHAKE, SHAKE!", 1060, 300, 80, PINK, u - 1.6)
        if TWIST_U < u:
            P.update(brows=1, tilt=6 * math.sin(u * 10), arm=120, arm_l=-120, mouth=0.5)
            rot = 0.0; sc.word("TWIST...", 640, 560, 90, BLUE, u - TWIST_U)
        sc.over.append(lambda img, d: shaker(d, hx, hy - 40, 1.4, rot, 0.0))
    else:
        q = u - LIDPOP_U
        sc.over.append(lambda img, d: shaker(d, hx, hy - 40, 1.4, 0.0, min(3.0, q * 4)))
        if q < 1.8:
            def rain(img, d):
                rnd = random.Random(7)
                for k in range(90):
                    a = rnd.uniform(-2.6, -0.5); sp = rnd.uniform(300, 700); x = hx + math.cos(a) * sp * q; y = hy - 80 + math.sin(a) * sp * q + 500 * q * q
                    ang = rnd.uniform(0, math.pi); d.line([(x - 9 * math.cos(ang), y - 9 * math.sin(ang)), (x + 9 * math.cos(ang), y + 9 * math.sin(ang))], fill=SPR[k % 6], width=6)
            sc.over.append(rain)
        if q < 1.0: sc.word("POP!", 1060, 260, 150, PINK, q); sc.shake = 8 * (1 - q)
        n = int(60 + 200 * clamp(q / 1.0))
        P.update(dots=(n, 3, 9), brows=1 if q < 1.6 else 0, laugh=q > 9.0, arm=150, arm_l=-150 if q > 1.6 else -60, look=(0, 0) if q > 1.6 else (40, -10))
        if 1.0 < q < 4.0: sc.word("SPRINKLE PAPA!", 1200, 160, 110, PINK, q - 1.0)
        if q > 3.6: Kd.update(laugh=True, feet=hop(u, 6, 30) if q < 5.6 else FL, arm=170, arm_l=-170)
        if q > 5.6: O.update(laugh=True, arm=160, arm_l=-160)
        if q > 9.0: P.update(feet=hop(u, 5, 20), arm=165 + 10 * math.sin(u * 6), arm_l=-165)
        sc.giant_sprinkles = clamp(q / 1.2)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 200))

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760, dots=(260, 3, 9))
    sc.A["ollie"].update(look=(-10, 20), brows=2)
    sc.A["kid"].update(brows=2, look=(20, 10), x=440, arm=120, arm_l=-30)
    sc.A["frog"].update(x=230)
    sc.mess = True

def mess(d):
    for (x, y, r) in ((1000, 960, 60), (1120, 990, 44), (900, 1010, 36)): d.ellipse([x - r * 1.6, y - r * 0.4, x + r * 1.6, y + r * 0.4], fill=(255, 255, 255), outline=(220, 220, 230), width=2)
    blob(d, 1240, 975, 30); blob(d, 840, 1000, 24)
    rnd = random.Random(5)
    for k in range(40):
        x, y = rnd.uniform(700, 1500), rnd.uniform(960, 1060); a = rnd.uniform(0, 3)
        d.line([(x - 8 * math.cos(a), y - 4 * math.sin(a)), (x + 8 * math.cos(a), y + 4 * math.sin(a))], fill=SPR[k % 6], width=6)

# ---------------- lesson ----------------
@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); O = sc.A["ollie"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    O.update(x=1190, arm=150, arm_l=-40, look=(-10, 30))
    P.update(x=620, look=(30, 10)); sc.mess = u < 11.0
    def steps(img, d):
        if u > 10.6: return
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 260 + k * 92; kk = pop(u - st, 0.3)
            d.rounded_rectangle([30, y - 40, 30 + 640 * kk, y + 40], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (80, y), str(k + 1), 58, ORANGE, kk); B.big_text(d, (345, y), lab, 46, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(608, y), (625, y + 18 * c), (653, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    if u < 3.6:
        q = clamp((u - 1.0) / 2.0)
        def cup(img, d):
            x, y = 1100, 420; d.rounded_rectangle([x - 50, y - 60, x + 50, y + 60], radius=10, fill=(235, 245, 255), outline=OUTL, width=5)
            d.rounded_rectangle([x - 44, y + 54 - 100 * q, x + 44, y + 54], radius=8, fill=(255, 255, 255))
            for j in range(3): d.line([(x + 50, y - 30 + 30 * j), (x + 30, y - 30 + 30 * j)], fill=OUTL, width=3)
            d.arc([x + 40, y - 30, x + 90, y + 30], 270, 90, fill=OUTL, width=8)
        sc.over.append(cup)
    elif u < 5.4: sc.mdial = 0.0; sc.mspeed = 0.15; sc.mdough = 0.8; sc.word("LOW", MIXX + 100, 300, 80, GREEN, u - 3.6)
    elif u < 7.4:
        def spoon(img, d):
            x, y = 1120, 430; d.line([(x - 90, y - 60), (x, y)], fill=(170, 175, 190), width=12); d.ellipse([x - 20, y - 16, x + 34, y + 20], fill=(190, 195, 210), outline=OUTL, width=4)
            d.chord([x - 14, y - 10, x + 28, y + 16], 180, 360, fill=(255, 255, 255))
        sc.over.append(spoon)
    elif u < 10.6:
        sc.oven_k = 1.0
        if u > 9.4: sc.word("DING!", (OV0 + OV1) / 2, 360, 120, ORANGE, u - 9.4); sc.over.append(lambda img, d: S.ring(d, (OV0 + OV1) / 2, 600, 160 + 60 * ((u - 9.4) % 1), YEL, 8))
    if u > 11.0:
        Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 5, 30) if u < 14.0 else FL)
        P.update(arm=150, arm_l=-150, laugh=u > 15.6, x=620)
    if u > 18.6: O.update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30))

# ---------------- song 2: Ten Little Cookies ----------------
@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L2, t)
    n = sum(1 for x in CK_T if t >= x)
    for nm, base in (("kid", 0), ("papa", 1)):
        A_ = sc.A[nm]; A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi + base)) * 26, look=(0, -30))
    sc.A["ollie"].update(x=1190, feet=FL - abs(math.sin(ph * math.pi)) * 40, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, laugh=True)
    sc.oven_k = 1.0
    for k, ht in enumerate(CK_T):
        if ht < t < ht + 1.2: sc.word(str(k + 1), 1100, 330, 100, SPR[k % 6], t - ht)
    def ui(img, d):
        for k in range(10):
            x = W / 2 - 405 + k * 90
            if k < n: cookie(d, x, 94, 36, k, 4)
            else: d.ellipse([x - 34, 60, x + 34, 128], fill=(225, 225, 225), outline=OUTL, width=5)
            if k < n: B.big_text(d, (x, 94), str(k + 1), 34, (255, 255, 255), 1.0)
    sc.ui.append(ui)
    sc.under.append(lambda img, d: tray(d, 1120, 520, n, t, 0.62))
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy rolls away on the giant cookie ----------------
def roll_x(u): return PARKX + (0 if u < ROLL_U else 60 * (u - ROLL_U) ** 2 + 80 * (u - ROLL_U))
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; O = sc.A["ollie"]
    O.update(x=1200)
    sc.under.append(lambda img, d: tray(d, 1000, 560, 10, t, 0.5))
    x = roll_x(u); rot = (x - PARKX) / GR
    if u < HOP_U:
        Kd.update(arm=170, arm_l=-170, laugh=u < 2.0, feet=hop(u, 6, 30) if u < 2.0 else FL)
    elif u < HOP_U + 0.9:
        fx, fy = arc((FX, FL + 5), (PARKX, PARKY - GR + 10), (u - HOP_U) / 0.9, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    if x < W + 400:
        sc.mid.append(lambda img, d: giant(d, x, PARKY, GR, rot + 0.4, smile=False, spr=1.0))
        if u > HOP_U + 0.9: F.update(x=x, feet=PARKY - GR + 10 + 6 * math.sin(t * 9), z=6, noshadow=True, arm=150, arm_l=-150, laugh=True)
    else: F.update(nodraw=True)
    if ROLL_U < u < ROLL_U + 1.6: sc.word("ROLL!", x - 100, 300, 110, BROWN, u - ROLL_U)
    if u > 5.4: P.update(arm=170, arm_l=-60, look=(40, -10), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -10), laugh=False)
    if 11.0 < u < 13.6: O.update(turn=ease(clamp((u - 11.0) / 1.2)) if u < 12.2 else 1.0 - ease(clamp((u - 12.4) / 1.0)), arm=90, arm_l=-90)
    if u > 14.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), feet=hop(u, 9, 20), arm=170, arm_l=-170)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), feet=hop(u, 9, 24), arm=170, arm_l=-170)
        sc.A["star"].update(x=560 + 1700 * ease(clamp((u - 15.4) / 2.0)))
        O.update(x=1200 + 900 * ease(clamp((u - 14.6) / 1.6)), fly=1.0, feet=FL - 300 * clamp((u - 14.0) / 0.6), arm=150, arm_l=-150)

# ---------------- chase through the house ----------------
WX = 1380                                   # the rolling cookie ahead
CR = 160                                    # its radius in the chase
PXC, KXC = 860, 520
BLOCK_U, RUG_U, SOCK_U, PILLOW_U = 8.0, 18.0, 27.0, 33.0
PAPA_LAG = (WX - PXC) / SPEED
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_cookie(u):
    x = WX + 40 * math.sin(u * 0.7)
    if 37.0 < u < 42.6: x += 1000 * math.sin(math.pi * clamp((u - 37.0) / 5.6)) ** 0.7
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.5))
    return x
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=150 + 25 * math.sin(u * 9), arm_l=-150 + 25 * math.sin(u * 9), brows=1, look=(30, -20), tilt=5 * math.sin(u * 9)); p.update(kw)
    return sc.actor("papa", "papa", PXC, hop(u, 9, 22), PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=150 + 25 * math.sin(u * 9 + 1), arm_l=-150 + 25 * math.sin(u * 9 + 1), look=(30, -20)); k.update(kw)
    return sc.actor("kid", "kid", KXC, hop(u + 0.2, 9, 26), KS, **k)
def frog_cookie(sc, x, t, roll, z=0):
    cy = FL - CR
    sc.mid.append(lambda img, d: giant(d, x, cy, CR, roll, spr=1.0))
    return sc.actor("frog", "frog", x, cy - CR + 8 + 5 * math.sin(t * 12), FS * 0.9, z=6, noshadow=True, arm=150, arm_l=-150, laugh=True)
def block_hat(d, a, t):
    hx, hy = papa_top(a)
    for j, (dx, col) in enumerate(((-30, RED), (30, BLUE))): d.rectangle([hx + dx - 36, hy - 50 - 60 * j + 30 * j, hx + dx + 36, hy + 14 - 60 * j + 30 * j], fill=col, outline=OUTL, width=4)
    d.rectangle([hx - 36, hy - 110, hx + 36, hy - 40], fill=YEL, outline=OUTL, width=4); B.big_text(d, (hx, hy - 75), "C", 40, (255, 255, 255), 1.0)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    sx = chase_cookie(u); frog_cookie(sc, sx, t, sc.scroll / CR)
    P = papa_runner(sc, u)
    kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(BLOCK_U)
    bu = BLOCK_U + PAPA_LAG
    if -400 < xb < W + 400: sc.mid.append(lambda img, d: blocks(d, xb + 150, FL + 10, 1.0 if u < bu else 0.5))
    if bu < u < bu + 1.2:
        P.update(feet=FL, mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("BONK!", PXC + 100, 260, 120, ORANGE, u - bu)
        sc.over.append(lambda img, d: ST.dizzy(d, PXC, 300, t, 110, 5))
    if u > bu + 0.3: sc.block_hat = True
    xr = at(RUG_U)
    ru = RUG_U + PAPA_LAG
    if -500 < xr < W + 500 and u < ru: sc.back.append(lambda img, d: rug(d, xr + 200, FL + 20, 520))
    if ru < u < ru + 2.6:
        q = (u - ru) / 2.6; P.update(feet=FL - 30, x=PXC + 80 * math.sin(q * math.pi), arm=170, arm_l=-170, mouth=0.9, tilt=-10, noshadow=True)
        sc.under.append(lambda img, d: rug(d, P["x"], FL + 20, 420))
        sc.word("RUG SURF!", PXC + 200, 380, 110, PINK, u - ru)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, PXC - 340, FL - 120, 1, 3, 160))
    xs_ = at(SOCK_U)
    if -400 < xs_ < W + 400: sc.mid.append(lambda img, d: rack(d, xs_ + 80, FL + 10))
    su = SOCK_U + PAPA_LAG
    if su - 0.5 < u < su + 0.6:
        P.update(feet=FL + 0, tilt=-25, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 300, 120, RED, u - su + 0.5)
    if u > su + 0.2: sc.sock = True
    xp = at(PILLOW_U)
    if -500 < xp < W + 500: sc.back.append(lambda img, d: pillows(d, xp + 180, FL + 20))
    pu = PILLOW_U + PAPA_LAG
    if pu < u < pu + 1.2:
        q = (u - pu) / 1.2; P.update(feet=FL - 340 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True)
        sc.word("HOP!", PXC, 200, 120, TEAL, u - pu)
    kq = u - pu - 0.25
    if 0 < kq < 1.2: sc.A["kid"].update(feet=FL - 300 * math.sin(math.pi * kq / 1.2), noshadow=True)
    # Ollie flies along; around 37 s the cookie zips ahead and Ollie turns his head all the way round
    ox, oy = sx - 330 + 30 * math.sin(u * 2), FL - 440 + 30 * math.sin(u * 3)
    okw = dict(fly=1.0, arm=150, arm_l=-150, look=(30, 20))
    if 37.0 < u < 45.0:
        okw.update(fly=0.6)
        if 40.2 < u < 42.4: okw.update(turn=ease(clamp((u - 40.2) / 0.9)) if u < 41.4 else 1.0 - ease(clamp((u - 41.6) / 0.8)))
        if 40.2 < u < 41.6: sc.word("ALL THE WAY ROUND!", 1250, 640, 80, BROWN, u - 40.2)
        if 41.6 < u < 43.6: sc.word("THAT WAY!", 1450, 540, 110, GREEN, u - 41.6)
    if 36.0 < u < 46.0: ox = min(ox, 1250 + 30 * math.sin(u * 2))
    O = owl_at(sc, ox, oy, z=3, **okw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT COOKIE!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    sx = min(chase_cookie(u + 2.0), WX + 300); frog_cookie(sc, sx, t, sc.scroll / CR)
    papa_runner(sc, u); kid_runner(sc, u); sc.block_hat = True; sc.sock = True
    owl_at(sc, 600, 560 + 20 * math.sin(t * 3), fly=1.0, arm=150, arm_l=-150)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0: d.rectangle([cx - 80 * s, cy - 80 * s, cx + 80 * s, cy + 80 * s], fill=CK, outline=OUTL, width=6)
        elif i == 1: cookie(d, cx, cy, 90 * s, 0, 7)
        else: d.polygon([(cx - 90 * s, cy + 75 * s), (cx + 90 * s, cy + 75 * s), (cx, cy - 90 * s)], fill=CK, outline=OUTL)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What shape is a cookie?", 100, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Square"), ("B", "Circle"), ("C", "Triangle")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "A CIRCLE! Let's see!", 110, GREEN, pop((u - 8.0) % 1, 0.25)))

# ---------------- land: Ollie spreads his wings - STOP! ----------------
LCX = 1180
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "living"
    if u < STOPL_U: cx = -200 + (LCX + 200) * clamp(u / STOPL_U); roll = cx / CR
    else: cx = LCX; roll = LCX / CR
    sq = 1.0
    if STOPL_U < u < FLOP_U:
        w = (u - STOPL_U) / (FLOP_U - STOPL_U); sq = 0.3 + 0.7 * abs(math.cos(w * math.pi * 3.5 * (1 + w)))
    elif u >= FLOP_U: sq = 0.22
    cy = FL - CR * sq if u < FLOP_U else FL - 30
    sc.mid.append(lambda img, d: giant(d, cx, cy, CR, roll, sq, smile=False, spr=1.0))
    F = sc.actor("frog", "frog", cx, cy - CR * sq + 8 if u < FLOP_U else FL - 60, FS * 0.9, z=6, noshadow=True, arm=150, arm_l=-150,
                 laugh=u > FLOP_U + 0.6, rot=(18 * math.sin(u * 9) if STOPL_U < u < FLOP_U else 0))
    if u < SWOOP_U: O = owl_at(sc, 1700, 500 + 20 * math.sin(t * 3), fly=1.0, arm=150, arm_l=-150, look=(-30, 20), brows=1)
    elif u < STOPL_U:
        q = (u - SWOOP_U) / (STOPL_U - SWOOP_U); x, f = arc((1700, 500), (LCX + CR + 130, FL), q, -120); O = owl_at(sc, x, f, fly=1.0, arm=170, arm_l=-170, look=(-30, 10))
    else:
        O = owl_at(sc, LCX + CR + 130, FL, arm=100 if u < FLOP_U + 1.0 else 160, arm_l=-100 if u < FLOP_U + 1.0 else -160, look=(-30, 10), shock=STOPL_U < u < STOPL_U + 1.0, laugh=u > FLOP_U + 0.8)
    if STOPL_U - 0.6 < u < STOPL_U + 1.4: sc.word("STOP!", LCX + CR + 160, 360, 140, RED, u - STOPL_U + 0.6)
    if STOPL_U + 1.3 < u < FLOP_U: sc.word("WOBBLE... WOBBLE...", LCX - 100, 260, 90, BROWN, u - STOPL_U - 1.3)
    if FLOP_U < u < FLOP_U + 1.4: sc.word("FLOP!", LCX, 300, 140, ORANGE, u - FLOP_U); sc.shake = 6 * (1 - (u - FLOP_U) / 1.4)
    if FLOP_U + 1.0 < u < FLOP_U + 3.4: sc.word("GOOD CATCH!", LCX - 200, 180, 100, GREEN, u - FLOP_U - 1.0)
    px = -300 + 740 * clamp((u - 6.0) / 2.0); kx = -500 + 660 * clamp((u - 6.4) / 2.0)
    sc.actor("papa", "papa", px, hop(u, 9, 22) if u < 8.4 else (hop(u, 6, 30) if 11.8 < u < 14 else FL), PS, z=4, mirror=True, arm=170, arm_l=-170, laugh=u > 11.6, look=(30, -10), brows=1 if u < 9.0 else 0)
    sc.block_hat = u < 12.0; sc.sock = u < 12.0
    sc.actor("kid", "kid", kx, hop(u, 9, 24) if u < 8.8 else (hop(u, 7, 40) if 11.8 < u < 15 else FL), KS, z=3, mirror=True, arm=170, arm_l=-170, laugh=u > 11.6, look=(30, -20))
    sc.actor("star", "star", 700 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 15.0: sc.over.append(lambda img, d: [heart(d, 1000 + 90 * k, 200 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "GO, OLLIE, GO!", u + 0.4, BROWN, y=300))

# ---------------- friend cookies ----------------
@v
def V_friends(sc):
    u, t = sc.u, sc.t; cast(sc); sc.oven_k = 0.0
    sc.A["papa"].update(x=440, look=(30, -20)); sc.A["kid"].update(x=170, look=(30, -20)); sc.A["frog"].update(x=690, z=5)
    sc.A["ollie"].update(x=1760, look=(-20, -20)); sc.giant_flat = True
    def board(img, d):
        k = pop(u - 0.3, 0.4)
        if k <= 0.02: return
        cx, cy = 1200, 470; w, h = 900 * k, 380 * k
        d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=40, fill=(200, 205, 215), outline=OUTL, width=6)
        d.rounded_rectangle([cx - w / 2 + 20, cy - h / 2 + 20, cx + w / 2 - 20, cy + h / 2 - 20], radius=30, outline=(170, 175, 190), width=4)
        for j, (st, who) in enumerate(FACE_T):
            x = cx + (-344 + 172 * j) * k; y = cy - 30 * k
            cookie(d, x, y, 76 * k, j, 0 if u > st else 5, None)
            if u > st:
                kk = pop(u - st, 0.3); icing_face(d, x, y, 68 * k * kk, who, t)
                B.big_text(d, (x, y + 118 * k), ["Barsy", "Papa", "Froggy", "Ollie", "Star"][j], int(36 * k), [BLUE, BLUE, GREEN, BROWN, ORANGE][j], kk)
    sc.under.append(board)
    for j, (st, who) in enumerate(FACE_T):
        if st < u < st + 1.0:
            nm = {"kid": "kid", "papa": "papa", "frog": "frog", "ollie": "ollie"}.get(who)
            if nm: sc.A[nm].update(laugh=True, arm=170, arm_l=-170)
    if u > 13.6:
        sc.ui.append(lambda img, d: B.rainbow_text(d, 1200, 740, "Friend cookies!", 110, pop(u - 13.6, 0.3)))
        for nm in ("kid", "papa", "ollie"): sc.A[nm].update(laugh=True, arm=170, arm_l=-170)
        sc.A["kid"].update(feet=hop(u, 6, 30))

@v
def V_milk(sc):
    u, t = sc.u, sc.t; cast(sc)
    P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["ollie"]
    P.update(x=700, arm=120, arm_l=-40, look=(20, 10)); Kd.update(x=330, arm=120, arm_l=-40, look=(20, 10)); O.update(x=1250, arm=100, arm_l=-30)
    cheers = u > CHEERS_U
    if cheers:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=150, arm_l=-40, laugh=True)
        O.update(arm=150, arm_l=-30, laugh=True)
    def mugs(img, d):
        for nm, s in (("kid", 0.8), ("papa", 1.0)):
            hx, hy = hand(sc.A[nm]); lvl = 1.0 - 0.15 * clamp((u - 6.0) / 2.0)
            x = (900 + (0 if nm == "kid" else 80)) if cheers else hx + 10
            y = 520 if cheers else hy - 20
            milk(d, x, y, s, lvl)
            if 4.4 < u < 8.0 and nm == "kid":
                k = int((u - 4.4) / 1.2); dk = ((u - 4.4) % 1.2) / 1.2
                cookie(d, x, y - 90 + 70 * math.sin(dk * math.pi), 26, 0, 4)
        ox, oy = S.ollie_head(O["x"], O["feet"], O["s"])
        milk(d, 1010 if cheers else ox + 110, 540 if cheers else oy + 160, 0.6, 1.0)
        if cheers:
            for k in range(6): a = k * 1.05 + u * 2; d.line([(980 + 70 * math.cos(a), 430 + 70 * math.sin(a)), (980 + 110 * math.cos(a), 430 + 110 * math.sin(a))], fill=YEL, width=6)
    sc.over.append(mugs)
    if u > 7.0:   # milk mustache on Papa
        def mm(img, d):
            hx, hy = papa_face(P)
            for k in range(4): d.ellipse([hx - 84 + 42 * k, hy + 58 + 6 * (k % 2), hx - 40 + 42 * k, hy + 88 + 6 * (k % 2)], fill=(255, 255, 255), outline=(215, 215, 225), width=2)
        sc.over.append(mm)
        if 8.0 < u < 10.4: Kd.update(laugh=True, feet=hop(u, 6, 30)); sc.word("MILK MUSTACHE!", 1200, 240, 90, BLUE, u - 8.0)
    if 4.4 < u < 8.0: sc.word("DUNK!", 600, 380, 80, BROWN, (u - 4.4) % 1.2)
    if cheers: sc.word("CHEERS!", 960, 300, 130, ORANGE, u - CHEERS_U)
    if u > CHEERS_U + 0.6: sc.over.append(lambda img, d: [heart(d, 760 + 200 * k, 200 - 20 * math.sin(u * 3 + k), 24) for k in range(3)])

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc); sc.giant_smile = True
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 260), ("papa", 620)):
        a_ = sc.A[nm]; a_.update(x=x, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 40, laugh=True, tilt=8 * sw)
    sc.A["ollie"].update(x=1000 + 80 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 60, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True, turn=(ph / 8) % 1.0 if int(ph / 8) % 4 == 3 else 0.0)
    sc.A["frog"].update(x=820, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "COOKIE PARTY!", u + 0.4, PINK, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); sc.giant_smile = True
    sc.A["papa"].update(x=620); sc.A["kid"].update(x=260); sc.A["frog"].update(x=820)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["ollie"].update(x=1000, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Ollie will be back! Hoo-hoo-HOORAY!", 76, BROWN, pop(u - 9.0, 0.3)))
    if 9.0 < u < 12.0: sc.A["ollie"].update(turn=ease(clamp((u - 9.4) / 1.6)), laugh=False)

# ---------------- render ----------------
def sock(d, a):
    hx, hy = papa_top(a)
    d.polygon([(hx + 40, hy + 10), (hx + 90, hy - 10), (hx + 140, hy + 80), (hx + 170, hy + 100), (hx + 160, hy + 130), (hx + 110, hy + 110)], fill=PURP, outline=OUTL)
    d.line([(hx + 52, hy + 30), (hx + 96, hy + 12)], fill=(255, 255, 255), width=6)

def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = te = TL[beat] + u
    sc.bg = "kitchen"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.mixer = True; sc.flour = True; sc.jar = True; sc.mspeed = 0.0; sc.mshake = 0.0; sc.mdough = 0.0; sc.mdial = 0.0
    sc.jarlid = 0.0; sc.jarwob = 0.0; sc.jar_frog = False
    sc.oven_k = 0.0; sc.oven_door = 0.0; sc.oven_bulge = 0.0; sc.oven_inside = None
    sc.giant_sprinkles = 1.0 if te > TL["try4"] + LIDPOP_U + 1.2 else 0.0; sc.giant_smile = False; sc.giant_flat = False
    sc.mess = False; sc.block_hat = False; sc.sock = False
    V[beat](sc)
    if sc.bg == "kitchen": img = KITCHEN.copy()
    elif sc.bg == "living": img = LIVING.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    if sc.bg == "kitchen":
        oven(d, sc.oven_k, sc.oven_door, sc.oven_bulge, t, inside=sc.oven_inside)
        counter_props(d, sc, t)
        if giant_parked(sc) or sc.giant_smile:
            giant(d, PARKX, PARKY, GR, 0.4, 1.0, smile=sc.giant_smile, spr=sc.giant_sprinkles)
        if sc.mess: mess(d)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and not a.get("nodraw") and not a.get("noshadow"):
            ST.shadow(d, a, FL + 4, (170, 180, 210))
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.block_hat: block_hat(d, a, t)
            if sc.sock: sock(d, a)
    for f in sc.mid: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.over: f(img, d); d = ImageDraw.Draw(img)
    if sc.flash > 0:
        img = Image.blend(img, Image.new("RGB", img.size, (255, 255, 230)), clamp(sc.flash)); d = ImageDraw.Draw(img)
    if sc.veil > 0:
        img = Image.blend(img, Image.new("RGB", img.size, (255, 255, 255)), clamp(sc.veil)); d = ImageDraw.Draw(img)
    for (txt, x, y, sz, col, tt, stp) in sc.words:
        B.big_text(d, (x, y), txt, sz, col, pop(tt, 0.25) * (1 + 0.04 * math.sin(tt * 10)))
    img, cmap = ST.cam_apply(img, sc); d = ImageDraw.Draw(img)
    if sc.bubbles:
        for (t0, t1, who, txt, b) in DLGT:
            if t0 <= t < t1 and b == beat:
                a_ = sc.A.get(who if who != "all" else "kid")
                if a_ is None or a_.get("hide"): continue
                if a_.get("nodraw") and who == "frog": hx, hy = JARX, CTOP - 160
                else: hx, hy = ST.head_top(a_)
                hx, hy = cmap(hx, hy)
                if who == "papa" and (sc.block_hat): hy -= 110
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 1150, 620
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "GIANT COOKIE!", ORANGE, rw_txt="Earlier that day...")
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
def _tint(L, col, k):
    arr = np.array(L).astype(np.float32); arr[..., :3] = arr[..., :3] * (1 - k) + np.array(col, np.float32) * k
    return Image.fromarray(arr.astype(np.uint8), "RGBA")
def _sprinkled(L, n=320, seed=3, sz=11):
    C = L.copy(); DL = Image.new("RGBA", C.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(DL); rnd = random.Random(seed)
    for k in range(n):
        x, y = rnd.uniform(0, C.width), rnd.uniform(0, C.height); a = rnd.uniform(0, 3.1)
        dd.line([(x - sz * math.cos(a), y - sz * math.sin(a)), (x + sz * math.cos(a), y + sz * math.sin(a))], fill=SPR[k % 6] + (255,), width=int(sz * 0.8))
    m = np.minimum(np.array(DL)[..., 3], (np.array(C)[..., 3] > 200).astype(np.uint8) * 255); DL.putalpha(Image.fromarray(m)); C.alpha_composite(DL); return C
def _kitchen_bg(cx, cy):
    img = KITCHEN.copy().filter(ImageFilter.GaussianBlur(3))
    rays = B.rays(W, H, (255, 240, 200), (255, 200, 120), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=150)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img

def thumb_a(path):
    """GIANT COOKIE?! - the huge cookie bursting out of the oven with Froggy riding on top, Papa leaping, Barsy laughing, Ollie flying."""
    img = _kitchen_bg(1150, 560); d = ImageDraw.Draw(img)
    d.rectangle([1400, 360, 1920, 1080], fill=(230, 232, 240), outline=OUTL, width=8); d.rectangle([1440, 420, 1920, 760], fill=(255, 160, 70), outline=OUTL, width=6)
    d.polygon([(1440, 760), (1920, 760), (1920, 1080), (1420, 1080)], fill=(200, 205, 215), outline=OUTL)
    giant(d, 1150, 680, 330, 0.5)
    ST.whoosh_lines(d, 1560, 560, -1, 3, 200); ST.whoosh_lines(d, 1560, 760, -1, 3, 200)
    S.frog_sticker(img, 1150, 385, 0.62, -8, 14); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.95, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(30, -10)), 600, 1180, 14, rot=-10); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 220, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.ollie_sticker(img, 0.5, 1700, 560, 14, t=0.2, fly=1.0, shock=True, arm=165, arm_l=-165, tilt=-8); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["GIANT", "COOKIE?!"], 420, 30, [150, 165], [(255, 255, 255), ORANGE])
    B.bubble(d, 1690, 90, "ROLL!", BROWN, 1.2)
    return S.thumb_save(img, path)

def thumb_b(path):
    """GHOST PAPA?! - Papa all white from the flour cloud saying BOO, Barsy shocked, snowy Ollie."""
    img = Image.blend(KITCHEN.copy().filter(ImageFilter.GaussianBlur(3)), Image.new("RGB", (W, H), (40, 50, 110)), 0.55)
    rays = B.rays(W, H, (120, 130, 220), (70, 80, 170), 24, 960, 520).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([60, -180, 1860, 1220], fill=140); img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    d = ImageDraw.Draw(img)
    for k in range(14):
        a = k * 0.45; px, py = 960 + 620 * math.cos(a), 560 + 380 * math.sin(a); r = 46 + 20 * (k % 3)
        d.ellipse([px - r, py - r, px + r, py + r], fill=(255, 255, 255), outline=(200, 205, 230), width=3)
    L = _tint(B.char_layer("papa", 1.05, mirror=True, mouth=1.0, arm=170, arm_l=-170, look=(0, 0)), (252, 252, 255), 0.72)
    _stick(img, L, 960, 1240, 10); d = ImageDraw.Draw(img)
    flour_bag(d, 1330, 1060, 1.3, 0.6, 0.0)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, brows=1, mouth=1.0, arm=170, arm_l=-170), 280, 1120, 12, rot=-6); d = ImageDraw.Draw(img)
    S.ollie_sticker(img, 0.55, 1650, 1060, 14, t=0.2, laugh=True, arm=165, arm_l=-165); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["GHOST", "PAPA?!"], 380, 30, [160, 185], [(255, 255, 255), (180, 200, 255)])
    B.bubble(d, 1700, 90, "BOO!", PURP, 1.25)
    return S.thumb_save(img, path)

def thumb_c(path):
    """SPRINKLE PAPA?! - Papa covered in rainbow sprinkles, the shaker lid flying, sprinkles raining."""
    img = _kitchen_bg(960, 480); d = ImageDraw.Draw(img)
    rnd = random.Random(2)
    for k in range(160):
        x, y = rnd.uniform(500, 1500), rnd.uniform(150, 900); a = rnd.uniform(0, 3)
        d.line([(x - 12 * math.cos(a), y - 12 * math.sin(a)), (x + 12 * math.cos(a), y + 12 * math.sin(a))], fill=SPR[k % 6], width=8)
    L = _sprinkled(B.char_layer("papa", 1.05, mirror=True, laugh=True, arm=170, arm_l=-170, look=(0, -10)))
    _stick(img, L, 960, 1240, 14); d = ImageDraw.Draw(img)
    shaker(d, 1330, 330, 2.0, -0.6, 0.6)
    giant(d, 1640, 900, 230, 0.3)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.ollie_sticker(img, 0.5, 1650, 700, 14, t=0.2, fly=1.0, laugh=True, arm=165, arm_l=-165); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SPRINKLE", "PAPA?!"], 460, 30, [140, 175], [(255, 255, 255), PINK])
    B.bubble(d, 1700, 90, "POP!", RED, 1.25)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_a(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_cookie_mix_up", (W, H))
