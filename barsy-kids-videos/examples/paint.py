"""Papa's Painting Mix-Up! — 16:9 STORY cartoon, ~8.1 min (2026-12-16, second long video of the day). KIP THE KANGAROO returns.
Setting: Barsy's BEDROOM (a big empty wall with blue tape around it, window, door on the right), a scrolling chase through the
house (hall / living room / kitchen / play room) and the play room with a pillow mountain.
Story: Papa: "Let's paint a picture on your wall!" -> only 3 cans: RED, YELLOW, BLUE -> ding-dong! KIP hops in with brushes in
his pouch -> SONG 1 "Paint It Bright" -> COUNT 5 brushes out of Kip's pouch -> TRY 1 the long roller springs back: SPLAT, RED
NOSE PAPA -> TRY 2 the wobbly ladder walks across the room, the blue can flips: BUCKET HAT -> call & response (paint up HIGH,
paint down LOW, WIGGLE, freeze) -> FROGGY hops in the yellow tray: yellow froggy footprints everywhere (he's on the lamp!) ->
TRY 3 two brushes, super fast spin: paint flies everywhere - RAINBOW PAPA (hook) -> sub BONK -> TRY 4 the hair dryer blows the
drips: POLKA-DOT KIP -> sad (the wall is one big mess) -> Kip: "MIX the colors!" blue+yellow=GREEN, red+yellow=ORANGE,
red+blue=PURPLE -> SONG 2 "Mix, Mix, Mix" (a rainbow appears stripe by stripe, count 1..7) -> TWIST: Froggy jumps on the paint
roller and it rolls out of the door leaving a paint trail -> CHASE through the house (toy car WHOOSH, laundry basket, ducky
SQUEAK, Kip's big hop misses into the toy box) -> QUIZ "Blue + yellow make...?" -> the roller hits the pillow mountain, Froggy
flies, Kip's SUPER HOP catches him in the pouch -> HANDPRINTS on the rainbow (count 5) -> the finished picture + photo ->
reprise party -> outro.
Hook (first 5 s): RAINBOW PAPA -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
FLOOR_Y = 870
PX, PS = 560, 0.74
BX, KS = 220, 0.62
FX, FS = 390, 0.5
KX, KPS = 1560, 0.55
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); TEAL = (20, 150, 145); PINK = (255, 120, 180)
RAIN = [(235, 60, 60), (255, 145, 40), (255, 210, 50), (70, 190, 80), (60, 140, 235), (90, 80, 200), (170, 90, 210)]
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]
CV = (720, 140, 1420, 640)            # the painting wall (inside the tape)
RB_C = (1070, 640)                    # rainbow centre

mel = S.mel
SONG1 = [
    mel("Dip the brush, it's red, red, red!", "E5 G5 G5 E5 C5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Paint a heart like Pa ~pa said!", "D5 F5 F5 D5 B4 C5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Yel ~low sun and blue, blue sky,", "C5 E5 G5 A5 G5 E5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Swish and swish and swoosh up high!", "A5 G5 A5 G5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Green for grass and pur ~ple, too,", "E5 G5 G5 E5 C5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Or ~ange, pink, and ba ~by blue!", "D5 F5 F5 D5 B4 C5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Col ~ors, col ~ors, shi ~ny bright,", "C5 E5 G5 C6 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Paint the wall and make it bright!", "D5 E5 F5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("Blue and yel ~low, mix, mix, mix!", "G4 A4 C5 C5 E5 E5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Green like Frog ~gy, look at this!", "A4 C5 D5 D5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Red and yel ~low, swirl a ~round,", "G4 A4 C5 C5 E5 E5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Or ~ange like the sun we found!", "A5 G5 E5 D5 C5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Red and blue, now stir it slow,", "G4 A4 C5 C5 E5 E5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Pur ~ple! Now a rain ~bow glow!", "A4 C5 D5 D5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Se ~ven col ~ors, look, it's true!", "E5 F5 G5 A5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Rain ~bow made by me and you!", "D5 E5 G5 E5 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Thank you, Kip! Hop, hop, hoo ~ray!", "D5 E5 F5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 120, 110, 126
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 14.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 14.0), ("try1", 22.0), ("try2", 20.0), ("callresp", 14.0), ("froggy", 18.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 18.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 16.0), ("chase", 48.0),
         ("quiz", 15.0), ("land", 20.0), ("hands", 15.0), ("reveal", 20.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
SPIN_U = 5.0                       # u in try3 when the spin starts
SPLAT3_U = 8.0                     # Papa fully rainbow
HOOK_BEAT, HOOK_U = "try3", SPLAT3_U + 0.4
SPEED = 450.0

DLG = [
    ("open", 1.0, "papa", "Barsy, look at your wall!"), ("open", 4.2, "kid", "It's so empty..."), ("open", 7.4, "papa", "Let's PAINT a picture on it!"),
    ("open", 10.4, "kid", "Yay!"),
    ("plan", 0.6, "papa", "Red... yellow... blue!"), ("plan", 4.4, "kid", "Only THREE colors?"), ("plan", 8.0, "star", "We need more colors!"),
    ("meet", 1.6, "kid", "Who's at the door?"), ("meet", 5.2, "kip", "Hop, hop, HOORAY! It's Kip!"), ("meet", 9.0, "kip", "I brought paint brushes!"),
    ("meet", 12.0, "papa", "Welcome, Kip!"),
    ("count", 0.6, "kip", "Count the brushes!"), ("count", 10.8, "kid", "FIVE brushes!"),
    ("try1", 0.6, "papa", "I'll use the big roller!"), ("try1", 4.2, "papa", "Roll, roll, roll..."), ("try1", 8.8, "kid", "Papa, your NOSE!"),
    ("try1", 12.2, "kip", "Papa has a red nose!"), ("try1", 16.0, "papa", "I'm a clown now!"),
    ("try2", 0.6, "papa", "I'll paint up high!"), ("try2", 4.2, "papa", "Whoa, the ladder is walking!"), ("try2", 9.4, "kid", "The blue paint!"),
    ("try2", 12.8, "kip", "A bucket hat!"), ("try2", 16.0, "papa", "Blub... it's raining blue!"),
    ("callresp", 0.6, "kip", "Paint up HIGH!"), ("callresp", 4.4, "kid", "Paint down LOW!"), ("callresp", 8.4, "kip", "Now WIGGLE! And... freeze!"),
    ("froggy", 1.4, "frog", "Ribbit! Splash!"), ("froggy", 4.4, "kid", "Yellow footprints!"), ("froggy", 8.0, "kip", "Let's follow them!"),
    ("froggy", 12.4, "kid", "Froggy is on the LAMP!"), ("froggy", 15.4, "frog", "Ribbit! I'm a sun!"),
    ("try3", 0.6, "papa", "Two brushes! Super fast!"), ("try3", 3.0, "papa", "Swish, swish, SWISH!"), ("try3", 5.4, "kid", "Papa, slow down!"),
    ("try3", 10.0, "kid", "RAINBOW PAPA!"), ("try3", 13.6, "kip", "Every color is on YOU!"), ("try3", 17.4, "papa", "I'm so... colorful!"),
    ("try4", 0.6, "papa", "The drips! My hair dryer!"), ("try4", 4.4, "papa", "Whoooosh!"), ("try4", 8.4, "kid", "Look at Kip!"),
    ("try4", 11.6, "kip", "I'm POLKA-DOT Kip!"), ("try4", 15.0, "papa", "Oops! Sorry, Kip!"),
    ("sad", 1.0, "papa", "The wall is a big mess..."), ("sad", 5.0, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "kip", "We can MIX the colors!"), ("lesson", 3.4, "kip", "Blue and yellow..."), ("lesson", 6.0, "kid", "GREEN!"),
    ("lesson", 8.4, "kip", "Red and yellow..."), ("lesson", 11.0, "papa", "ORANGE!"), ("lesson", 13.4, "kip", "Red and blue..."),
    ("lesson", 16.0, "kid", "PURPLE!"), ("lesson", 18.6, "papa", "Now we can paint a RAINBOW!"),
    ("twist", 0.6, "papa", "What a beautiful rainbow!"), ("twist", 4.0, "frog", "Ribbit! A ride!"), ("twist", 6.6, "kid", "The roller is rolling!"),
    ("twist", 9.6, "papa", "Out the door!"), ("twist", 12.4, "kip", "Hop on, Barsy! BOING-BOING!"),
    ("chase", 2.4, "papa", "Come back, roller!"), ("chase", 9.4, "kid", "Look out! A toy car!"), ("chase", 16.0, "papa", "Whoooa!"),
    ("chase", 19.6, "kid", "The laundry basket!"), ("chase", 24.2, "papa", "I'm stuck!"), ("chase", 29.6, "kid", "A rubber ducky!"),
    ("chase", 33.6, "papa", "Squeak, squeak!"), ("chase", 40.6, "kip", "I can hop to it!"), ("chase", 44.4, "kid", "Oh no, the toy box!"),
    ("land", 0.8, "kid", "The pillow mountain!"), ("land", 3.6, "frog", "Wheeee!"), ("land", 5.4, "kip", "SUPER HOP!"),
    ("land", 9.2, "frog", "Ribbit! Pouch ride!"), ("land", 13.0, "papa", "Hop, hop, HOORAY!"), ("land", 16.6, "kid", "Thank you, Kip!"),
    ("hands", 0.6, "kip", "Let's add our HANDS!"), ("hands", 11.4, "kid", "Five handprints!"),
    ("reveal", 0.6, "papa", "Step back, everyone..."), ("reveal", 4.6, "kid", "Our rainbow wall!"), ("reveal", 8.6, "kip", "Say CHEESE!"),
    ("reveal", 13.6, "papa", "Best painting EVER!"),
]
DLGT = ST.dialogue_times(TL, DLG)

# ---------------- small helpers ----------------
def arc(p0, p1, q, h=200):
    q = clamp(q); return p0[0] + (p1[0] - p0[0]) * q, p0[1] + (p1[1] - p0[1]) * q - h * math.sin(math.pi * q)
def kip_hop(u, period=0.6, amp=120):
    ph = (u / period) % 1.0
    if ph < 0.18: return 0.0, ph / 0.18 * 0.6
    if ph < 0.25: return 0.0, 0.6 * (1 - (ph - 0.18) / 0.07)
    q = (ph - 0.25) / 0.75; return amp * math.sin(math.pi * q), 0.0
def hop(u, f=8, amp=40): return FL - abs(math.sin(u * f)) * amp
def papa_top(a): return a["x"], B.head_y(a["s"], a["feet"]) - 230 * a["s"]
def heart(d, x, y, r, col=RED):
    d.ellipse([x - r, y - r * 0.8, x, y + r * 0.2], fill=col); d.ellipse([x, y - r * 0.8, x + r, y + r * 0.2], fill=col)
    d.polygon([(x - r * 0.95, y - r * 0.2), (x + r * 0.95, y - r * 0.2), (x, y + r)], fill=col)
def blob(d, x, y, r, col, seed=0):
    rnd = random.Random(seed)
    pts = [(x + r * (0.8 + 0.3 * rnd.random()) * math.cos(a), y + r * (0.8 + 0.3 * rnd.random()) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 14, endpoint=False)]
    d.polygon(pts, fill=col)
    for k in range(3):
        a = rnd.uniform(0, 2 * math.pi); rr = r * rnd.uniform(0.2, 0.35); dd = r * rnd.uniform(1.2, 1.6)
        d.ellipse([x + dd * math.cos(a) - rr, y + dd * math.sin(a) - rr, x + dd * math.cos(a) + rr, y + dd * math.sin(a) + rr], fill=col)
def drip(d, x, y, ln, col, w=16):
    d.rectangle([x - w / 2, y, x + w / 2, y + ln], fill=col); d.ellipse([x - w * 0.75, y + ln - w * 0.6, x + w * 0.75, y + ln + w * 0.9], fill=col)
def kid_on_back(sc, kx, kfeet, t, **kw):
    a = dict(z=1, mirror=True, arm=150, arm_l=-150, look=(30, -20), noshadow=True); a.update(kw)
    return sc.actor("kid", "kid", kx - 185, kfeet - 290, KS - 0.12, **a)

# ---------------- props ----------------
def can(d, x, base, col, s=1.0, rot=0.0, lid=True, full=1.0):
    ca, sa = math.cos(rot), math.sin(rot)
    def T(px, py): return (x + (px * ca - py * sa) * s, base + (px * sa + py * ca) * s)
    body = [T(-60, 0), T(60, 0), T(60, -130), T(-60, -130)]
    d.polygon(body, fill=(205, 210, 220), outline=OUTL); d.line(body + body[:1], fill=OUTL, width=max(2, int(5 * s)))
    lab = [T(-60, -30), T(60, -30), T(60, -100), T(-60, -100)]; d.polygon(lab, fill=col, outline=OUTL)
    c = T(0, -130); rx, ry = 60 * s, 16 * s
    d.ellipse([c[0] - rx, c[1] - ry, c[0] + rx, c[1] + ry], fill=(185, 190, 200) if lid else col, outline=OUTL, width=max(2, int(4 * s)))
    hb = [T(-56, -126), T(0, -190), T(56, -126)]; d.line(hb, fill=OUTL, width=max(2, int(5 * s)))
def tray(d, x, base, col, s=1.0, splash=0.0):
    d.polygon([(x - 120 * s, base - 40 * s), (x + 120 * s, base - 40 * s), (x + 100 * s, base), (x - 100 * s, base)], fill=(205, 210, 220), outline=OUTL)
    d.line([(x - 120 * s, base - 40 * s), (x + 120 * s, base - 40 * s), (x + 100 * s, base), (x - 100 * s, base), (x - 120 * s, base - 40 * s)], fill=OUTL, width=4)
    d.ellipse([x - 100 * s, base - 46 * s, x + 100 * s, base - 22 * s], fill=col, outline=OUTL, width=3)
    if splash > 0:
        for k in range(8):
            a = -math.pi * (0.1 + 0.8 * k / 7); r = 160 * splash
            d.ellipse([x + r * math.cos(a) - 14, base - 40 + r * math.sin(a) * 1.2 - 14, x + r * math.cos(a) + 14, base - 40 + r * math.sin(a) * 1.2 + 14], fill=col)
def brush(d, x, y, ang, col, s=1.0):
    ca, sa = math.cos(ang), math.sin(ang)
    def T(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    d.line([T(0, 0), T(0, -150)], fill=OUTL, width=int(18 * s)); d.line([T(0, 0), T(0, -150)], fill=(200, 140, 80), width=int(10 * s))
    fer = [T(-18, 0), T(18, 0), T(18, 30), T(-18, 30)]; d.polygon(fer, fill=(200, 205, 215), outline=OUTL)
    tip = [T(-22, 30), T(22, 30), T(14, 80), T(0, 96), T(-14, 80)]; d.polygon(tip, fill=col, outline=OUTL)
def roller(d, x, y, ang, col, s=1.0, spin=0.0, handle=True):
    """paint roller: (x, y) = centre of the drum; the handle points along ang (radians, 0 = up)."""
    ca, sa = math.sin(ang), -math.cos(ang)
    if handle:
        hx, hy = x + 300 * s * ca, y + 300 * s * sa
        d.line([(x, y), (x + 60 * s * ca, y + 60 * s * sa), (hx, hy)], fill=OUTL, width=int(16 * s)); d.line([(x, y), (hx, hy)], fill=(170, 175, 190), width=int(8 * s))
        d.line([(hx - 4 * s * ca, hy - 4 * s * sa), (hx + 70 * s * ca, hy + 70 * s * sa)], fill=OUTL, width=int(26 * s)); d.line([(hx, hy), (hx + 66 * s * ca, hy + 66 * s * sa)], fill=RED, width=int(18 * s))
    r = 46 * s; d.rounded_rectangle([x - 110 * s, y - r, x + 110 * s, y + r], radius=int(r), fill=col, outline=OUTL, width=max(3, int(6 * s)))
    for k in range(4):
        px = x - 80 * s + ((spin * 60 + k * 55) % 220) * s
        if px < x + 100 * s: d.line([(px, y - r + 8 * s), (px, y + r - 8 * s)], fill=tuple(min(255, v + 50) for v in col), width=max(2, int(5 * s)))
def ladder(d, x, base, s=1.0, tilt=0.0):
    ca, sa = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    def T(px, py): return (x + px * ca - py * sa, base + px * sa + py * ca)
    for sx in (-1, 1): d.line([T(sx * 90 * s, 0), T(sx * 60 * s, -560 * s)], fill=OUTL, width=int(22 * s)); d.line([T(sx * 90 * s, 0), T(sx * 60 * s, -560 * s)], fill=(250, 200, 80), width=int(12 * s))
    for k in range(1, 6):
        yy = -k * 95 * s; w = (90 - 30 * k / 6) * s; d.line([T(-w, yy), T(w, yy)], fill=OUTL, width=int(16 * s)); d.line([T(-w, yy), T(w, yy)], fill=(250, 200, 80), width=int(8 * s))
    d.rectangle([T(-70 * s, -570 * s)[0], T(0, -590 * s)[1], T(70 * s, -570 * s)[0], T(0, -560 * s)[1]], fill=(250, 200, 80), outline=OUTL, width=4)
def dryer(d, x, y, s=1.0, on=0.0):
    d.rounded_rectangle([x - 110 * s, y - 50 * s, x + 60 * s, y + 50 * s], radius=int(50 * s), fill=PINK, outline=OUTL, width=5)
    d.polygon([(x + 50 * s, y - 36 * s), (x + 120 * s, y - 44 * s), (x + 120 * s, y + 44 * s), (x + 50 * s, y + 36 * s)], fill=(235, 100, 160), outline=OUTL)
    d.rounded_rectangle([x - 70 * s, y + 30 * s, x - 20 * s, y + 160 * s], radius=int(20 * s), fill=PINK, outline=OUTL, width=5)
    if on > 0:
        for k in range(4): yy = y - 40 * s + k * 26 * s; d.line([(x + 140 * s, yy), (x + (200 + 80 * on) * s, yy + (k - 1.5) * 16 * s)], fill=(255, 255, 255), width=6)
def bowl(d, x, y, col, s=1.0, swirl=0.0, col2=None):
    d.chord([x - 90 * s, y - 60 * s, x + 90 * s, y + 60 * s], 0, 180, fill=(255, 255, 255), outline=OUTL, width=5)
    d.ellipse([x - 90 * s, y - 20 * s, x + 90 * s, y + 20 * s], fill=col, outline=OUTL, width=4)
    if col2 is not None and swirl < 1:
        d.arc([x - 60 * s, y - 12 * s, x + 60 * s, y + 12 * s], 360 * swirl, 360 * swirl + 160, fill=col2, width=int(10 * s))
def toy_car(d, x, base, s=1.0):
    d.rounded_rectangle([x - 70 * s, base - 60 * s, x + 70 * s, base - 20 * s], radius=int(14 * s), fill=RED, outline=OUTL, width=4)
    d.rounded_rectangle([x - 36 * s, base - 90 * s, x + 30 * s, base - 56 * s], radius=int(10 * s), fill=(160, 210, 250), outline=OUTL, width=4)
    for sx in (-1, 1): d.ellipse([x + sx * 44 * s - 18 * s, base - 36 * s, x + sx * 44 * s + 18 * s, base], fill=OUTL)
def basket(d, x, base, s=1.0, front=False):
    if not front:
        d.polygon([(x - 130 * s, base - 170 * s), (x + 130 * s, base - 170 * s), (x + 110 * s, base), (x - 110 * s, base)], fill=(225, 185, 120), outline=OUTL)
        for k in range(4): d.line([(x - 120 * s, base - 150 * s + k * 40 * s), (x + 120 * s, base - 150 * s + k * 40 * s)], fill=(190, 145, 85), width=6)
        d.ellipse([x - 40 * s, base - 200 * s, x + 20 * s, base - 160 * s], fill=(120, 200, 240), outline=OUTL, width=3)
    else:
        d.polygon([(x - 130 * s, base - 170 * s), (x + 130 * s, base - 170 * s), (x + 110 * s, base), (x - 110 * s, base)], fill=(225, 185, 120), outline=OUTL)
        for k in range(4): d.line([(x - 120 * s, base - 150 * s + k * 40 * s), (x + 120 * s, base - 150 * s + k * 40 * s)], fill=(190, 145, 85), width=6)
def ducky(d, x, base, s=1.0, sq=0.0):
    k = 1 - 0.25 * sq
    d.ellipse([x - 50 * s, base - 60 * s * k, x + 50 * s, base], fill=YEL, outline=OUTL, width=4)
    d.ellipse([x + 4 * s, base - 110 * s * k, x + 56 * s, base - 50 * s * k], fill=YEL, outline=OUTL, width=4)
    d.polygon([(x + 50 * s, base - 84 * s * k), (x + 82 * s, base - 76 * s * k), (x + 50 * s, base - 68 * s * k)], fill=ORANGE, outline=OUTL)
    d.ellipse([x + 28 * s, base - 94 * s * k, x + 38 * s, base - 84 * s * k], fill=OUTL)
def toy_box(d, x, base, s=1.0, front=True):
    d.rectangle([x - 170 * s, base - 200 * s, x + 170 * s, base], fill=(90, 160, 230), outline=OUTL, width=6)
    d.rectangle([x - 170 * s, base - 120 * s, x + 170 * s, base - 90 * s], fill=YEL, outline=OUTL, width=4)
    for k, c in enumerate((RED, GREEN, ORANGE)): B.star(d, x - 100 * s + k * 100 * s, base - 50 * s, 22 * s, c)
def pillows(d, x, base, s=1.0, squash=0.0):
    cols = [(255, 160, 190), (150, 210, 250), (255, 220, 120), (170, 230, 170), (210, 180, 250), (255, 190, 140)]
    pos = [(-180, 0, 150), (0, 0, 160), (180, 0, 150), (-90, -120, 140), (90, -120, 140), (0, -230, 130)]
    for k, (dx, dy, w) in enumerate(pos):
        yy = base + dy * s * (1 - 0.2 * squash) - 50 * s
        d.rounded_rectangle([x + (dx - w) * s, yy - 60 * s, x + (dx + w) * s, yy + 50 * s], radius=int(40 * s), fill=cols[k], outline=OUTL, width=5)
def hand_print(d, x, y, col, s=1.0, rot=0.0):
    d.ellipse([x - 40 * s, y - 34 * s, x + 40 * s, y + 40 * s], fill=col)
    for k in range(5):
        a = -math.pi / 2 + (k - 2) * 0.42 + rot - (0.5 if k == 0 else 0); ln = (70 if k in (1, 2, 3) else 56) * s
        d.line([(x, y), (x + ln * math.cos(a), y + ln * math.sin(a))], fill=col, width=int(26 * s))
        d.ellipse([x + ln * math.cos(a) - 13 * s, y + ln * math.sin(a) - 13 * s, x + ln * math.cos(a) + 13 * s, y + ln * math.sin(a) + 13 * s], fill=col)
def footprint(d, x, y, s=1.0, col=YEL):
    d.ellipse([x - 20 * s, y - 12 * s, x + 20 * s, y + 12 * s], fill=col)
    for k in range(3): d.ellipse([x - 26 * s + k * 22 * s, y - 30 * s, x - 14 * s + k * 22 * s, y - 18 * s], fill=col)
def camera(d, x, y, s=1.0, flash=0.0):
    if flash > 0: d.ellipse([x - 300 * flash, y - 300 * flash, x + 300 * flash, y + 300 * flash], fill=(255, 255, 230))
    d.rounded_rectangle([x - 80 * s, y - 50 * s, x + 80 * s, y + 50 * s], radius=int(14 * s), fill=(70, 70, 80), outline=OUTL, width=4)
    d.ellipse([x - 34 * s, y - 34 * s, x + 34 * s, y + 34 * s], fill=(160, 200, 240), outline=OUTL, width=6)
    d.rectangle([x + 40 * s, y - 70 * s, x + 70 * s, y - 50 * s], fill=(70, 70, 80), outline=OUTL, width=3)
def pouch_item(d, kind, x, y, s=1.0, rot=0.0, col=None):
    if kind == "brush": brush(d, x, y + 40 * s, rot, col or RED, 0.9 * s)
    elif kind == "hat":
        d.polygon([(x - 50 * s, y + 30 * s), (x + 50 * s, y + 30 * s), (x, y - 70 * s)], fill=PURP, outline=OUTL)
        d.ellipse([x - 14 * s, y - 84 * s, x + 14 * s, y - 56 * s], fill=YEL, outline=OUTL, width=3)
    elif kind == "camera": camera(d, x, y, s * 0.9)

# ---------------- the painting wall ----------------
MESS = []
_r = random.Random(7)
for k in range(26): MESS.append((_r.uniform(CV[0] + 60, CV[2] - 60), _r.uniform(CV[1] + 50, CV[3] - 60), _r.uniform(26, 60), RC[_r.randrange(6)] if k % 3 else PINK, k))
def wall_mess(d, level):
    n = int(len(MESS) * clamp(level))
    for (x, y, r, c, k) in MESS[:n]: blob(d, x, y, r, c, k)
    for (x, y, r, c, k) in MESS[:n]:
        if k % 2 == 0: drip(d, x, y + r * 0.5, 40 + (k * 13) % 70, c, 12)
def rainbow(d, n, part=1.0):
    """n full stripes + the next one `part` done."""
    cx, cy = RB_C
    for i in range(min(7, n + (1 if part > 0 and n < 7 else 0))):
        r = 330 - i * 34; k = 1.0 if i < n else part
        d.arc([cx - r, cy - r, cx + r, cy + r], 180, 180 + 180 * k, fill=RAIN[i], width=36)
def clouds_sun(d, k):
    if k <= 0: return
    for (x, y) in ((RB_C[0] - 330, RB_C[1] - 20), (RB_C[0] + 330, RB_C[1] - 20)):
        r = 70 * k; d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.5], fill=(255, 255, 255), outline=OUTL, width=4)
        d.ellipse([x - r * 1.5, y - r * 0.3, x - r * 0.2, y + r * 0.5], fill=(255, 255, 255), outline=OUTL, width=4)
        d.ellipse([x + r * 0.2, y - r * 0.3, x + r * 1.5, y + r * 0.5], fill=(255, 255, 255), outline=OUTL, width=4)
        d.rectangle([x - r * 1.4, y - r * 0.1, x + r * 1.4, y + r * 0.45], fill=(255, 255, 255))
    r = 60 * k; sx, sy = CV[0] + 110, CV[1] + 100
    for a in range(8): aa = a * math.pi / 4; d.line([(sx, sy), (sx + 1.7 * r * math.cos(aa), sy + 1.7 * r * math.sin(aa))], fill=YEL, width=10)
    d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=YEL, outline=OUTL, width=4)
    d.arc([sx - r * 0.5, sy - r * 0.3, sx + r * 0.5, sy + r * 0.5], 20, 160, fill=OUTL, width=5)
HANDS = [(CV[0] + 120, CV[3] - 90, RAIN[0]), (CV[0] + 260, CV[3] - 60, RAIN[4]), (CV[2] - 260, CV[3] - 60, RAIN[3]), (CV[2] - 120, CV[3] - 90, RAIN[6]), (RB_C[0], CV[3] - 50, RAIN[1])]
def hands(d, n):
    for k, (x, y, c) in enumerate(HANDS[:n]): hand_print(d, x, y, c, 0.9, 0.2 * (k - 2))
def painted_wall(d, te):
    """what is on the wall at story time te."""
    if te < TL["try1"]: return
    if te < TL["try1"] + 5.0: return
    if te < TL["try3"]: lv = 0.15 if te < TL["try2"] else 0.3
    elif te < TL["try3"] + SPIN_U: lv = 0.3
    elif te < TL["try4"]: lv = 0.3 + 0.5 * clamp((te - TL["try3"] - SPIN_U) / 3.0)
    elif te < TL["song2"]: lv = 0.8 + 0.2 * clamp((te - TL["try4"] - 4.0) / 3.0)
    else: lv = 0.0
    if te < TL["song2"]: wall_mess(d, lv)

# ---------------- backgrounds ----------------
DOOR = (1680, 200, 1880, FLOOR_Y)
def _floor(d, y=FLOOR_Y, c0=(235, 205, 160), c1=(220, 185, 140), tiles=True):
    d.rectangle([0, y, W, H], fill=c0); d.line([(0, y), (W, y)], fill=OUTL, width=5)
    if tiles:
        for k in range(-6, 26):
            x0 = k * 110; d.line([(x0 + 40, y), (x0 - 120, H)], fill=c1, width=4)
        for yy in (y + 60, y + 140): d.line([(0, yy), (W, yy)], fill=c1, width=4)
def _window(d, x0, y0, x1, y1, curtain=(255, 150, 170)):
    d.rectangle([x0 - 16, y0 - 16, x1 + 16, y1 + 16], fill=(255, 255, 255), outline=OUTL, width=5)
    sky = B.gradient(int(x1 - x0), int(y1 - y0), (120, 195, 255), (210, 240, 255)).convert("RGB")
    d._image.paste(sky, (int(x0), int(y0)))
    d.ellipse([x1 - 110, y0 + 30, x1 - 40, y0 + 100], fill=(255, 225, 110))
    K.cloud(d, x0 + 100, y0 + 90, 0.45)
    d.rectangle([x0, y1 - 70, x1, y1], fill=(120, 200, 95))
    d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(255, 255, 255), width=12); d.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], fill=(255, 255, 255), width=12)
    d.rectangle([x0, y0, x1, y1], outline=OUTL, width=4)
    for sx, xx in ((1, x0 - 40), (-1, x1 + 40)):
        pts = [(xx, y0 - 30), (xx + sx * 90, y0 - 30), (xx + sx * 50, (y0 + y1) / 2), (xx + sx * 80, y1 + 30), (xx, y1 + 30)]
        d.polygon(pts, fill=curtain, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=4)
    d.rectangle([x0 - 70, y0 - 44, x1 + 70, y0 - 28], fill=(190, 140, 90), outline=OUTL, width=3)
def lamp(d, x, base):
    d.line([(x, base), (x, base - 420)], fill=OUTL, width=10); d.ellipse([x - 60, base - 20, x + 60, base + 6], fill=(120, 90, 70), outline=OUTL, width=4)
    d.polygon([(x - 90, base - 400), (x + 90, base - 400), (x + 60, base - 520), (x - 60, base - 520)], fill=(255, 225, 130), outline=OUTL)
    d.line([(x - 90, base - 400), (x + 90, base - 400), (x + 60, base - 520), (x - 60, base - 520), (x - 90, base - 400)], fill=OUTL, width=5)
def frame_pic(d, x, y, kind=0, w=150, h=120):
    d.rectangle([x - w / 2 - 12, y - h / 2 - 12, x + w / 2 + 12, y + h / 2 + 12], fill=(200, 150, 90), outline=OUTL, width=4)
    d.rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], fill=(255, 250, 235))
    if kind == 0: B.star(d, x, y, 40, YEL)
    elif kind == 1: heart(d, x, y - 4, 38)
    else:
        d.polygon([(x - 60, y + 50), (x - 10, y - 20), (x + 30, y + 50)], fill=(120, 190, 120)); d.ellipse([x + 20, y - 40, x + 55, y - 5], fill=(255, 205, 60))
LAMPX = 1560
def make_room():
    img = B.gradient(W, H, (250, 246, 235), (240, 234, 220)).convert("RGB"); d = ImageDraw.Draw(img)
    for x in range(0, W, 110): d.line([(x, 0), (x, FLOOR_Y)], fill=(244, 238, 224), width=40)
    _floor(d, FLOOR_Y, (205, 150, 100), (185, 130, 85))
    _window(d, 120, 170, 420, 450, (150, 210, 250))
    # the painting wall: white with blue tape + a drop cloth on the floor
    d.rectangle([CV[0] - 18, CV[1] - 18, CV[2] + 18, CV[3] + 18], fill=(120, 175, 240))
    d.rectangle([CV[0], CV[1], CV[2], CV[3]], fill=(255, 255, 255))
    d.rectangle([CV[0] - 18, CV[1] - 18, CV[2] + 18, CV[3] + 18], outline=OUTL, width=3)
    d.polygon([(CV[0] - 60, FLOOR_Y + 10), (CV[2] + 60, FLOOR_Y + 10), (CV[2] + 140, FLOOR_Y + 120), (CV[0] - 140, FLOOR_Y + 120)], fill=(235, 235, 240), outline=OUTL)
    x0, y0, x1, y1 = DOOR
    d.rectangle([x0 - 18, y0 - 18, x1 + 18, y1], fill=(255, 255, 255), outline=OUTL, width=5)
    d.rectangle([x0, y0, x1, y1], fill=(170, 200, 235)); d.rectangle([x0, y0, x1, y1], outline=OUTL, width=4)
    return img
ROOM = make_room()
def door_panel(d, k):
    x0, y0, x1, y1 = DOOR; w = (x1 - x0) * (1 - 0.82 * ease(clamp(k)))
    d.rectangle([x0, y0, x0 + w, y1], fill=(240, 110, 80), outline=OUTL, width=5)
    if w > 80:
        for (a, b) in ((0.12, 0.42), (0.55, 0.88)): d.rectangle([x0 + w * 0.18, y0 + (y1 - y0) * a, x0 + w * 0.82, y0 + (y1 - y0) * b], outline=(200, 80, 60), width=5)
        d.ellipse([x0 + w * 0.82 - 14, (y0 + y1) / 2 - 14, x0 + w * 0.82 + 14, (y0 + y1) / 2 + 14], fill=(255, 210, 80), outline=OUTL, width=3)

TILE_KIND = ["hall", "living", "hall", "kitchen", "kitchen", "hall", "play", "play", "hall", "living", "hall", "play"]
def make_tile(kind, i):
    wall = {"hall": ((210, 235, 255), (190, 225, 250)), "living": ((255, 236, 200), (255, 222, 175)), "kitchen": ((225, 250, 215), (205, 240, 195)), "play": ((255, 225, 240), (250, 205, 230))}[kind]
    img = B.gradient(W, H, wall[0], wall[1]).convert("RGB"); d = ImageDraw.Draw(img)
    if kind == "hall":
        for k, x in enumerate((300, 960, 1620)): frame_pic(d, x, 300, (i + k) % 3)
        d.rectangle([560, 300, 760, FLOOR_Y], fill=(240, 110, 80), outline=OUTL, width=5); d.ellipse([720, 590, 744, 614], fill=(255, 210, 80), outline=OUTL, width=3)
    elif kind == "living":
        _window(d, 200, 200, 520, 480, (120, 200, 240)); lamp(d, 1500, FLOOR_Y - 40); frame_pic(d, 1000, 300, i % 3)
    elif kind == "kitchen":
        d.rectangle([0, 600, W, FLOOR_Y], fill=(255, 255, 255)); d.line([(0, 600), (W, 600)], fill=OUTL, width=5)
        for x in range(0, W, 240): d.rectangle([x + 20, 630, x + 220, FLOOR_Y - 20], outline=(200, 205, 215), width=4); d.ellipse([x + 110, 680, x + 130, 700], fill=OUTL)
        d.rectangle([0, 560, W, 600], fill=(190, 140, 90), outline=OUTL, width=4)
        for x in range(60, W, 300): d.rounded_rectangle([x, 150, x + 220, 330], radius=10, fill=(255, 250, 240), outline=OUTL, width=4)
        for k, x in enumerate((300, 900, 1500)): d.ellipse([x - 40, 500, x + 40, 560], fill=((255, 90, 90), (255, 205, 60), (90, 200, 90))[k], outline=OUTL, width=3)
    else:
        for k in range(10): B.star(d, 100 + k * 190, 120 + 60 * (k % 2), 22, (255, 255, 255))
        d.rectangle([150, 420, 750, 440], fill=(190, 140, 90), outline=OUTL, width=4); d.rectangle([1150, 420, 1750, 440], fill=(190, 140, 90), outline=OUTL, width=4)
        for k, x in enumerate(range(200, 700, 120)): d.ellipse([x, 340, x + 80, 420], fill=RC[k % 6], outline=OUTL, width=3)
        for k, x in enumerate(range(1200, 1700, 120)): d.rectangle([x, 350, x + 70, 420], fill=RC[(k + 2) % 6], outline=OUTL, width=3)
    _floor(d, FLOOR_Y, (205, 150, 100) if kind != "kitchen" else (240, 235, 225), (185, 130, 85) if kind != "kitchen" else (210, 205, 200))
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
PLAY = make_tile("play", 7)

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def ding_dong(mix, st): mix.tone(st, 784.0, 0.7, 0.2, "bell"); mix.tone(st + 0.5, 622.25, 0.9, 0.2, "bell")
def squeak(mix, st, amp=0.15): mix.add(st, S.whistle_slide(1200, 1700, 0.12, amp)); mix.add(st + 0.15, S.whistle_slide(1700, 1100, 0.12, amp))
def swish(mix, st, amp=0.12): mix.add(st, S.whoosh(0.22, amp, seed=int(st * 17) % 97))
def blow(mix, st, dur, amp=0.1):
    for k in range(int(dur / 0.2)): mix.add(st + k * 0.2, S.whoosh(0.3, amp, seed=40 + k % 7))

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
    ST.bed(mix, T, T + 12, "happy", 0.34, 116); mix.chime(T + 0.4, (523.25, 659.25, 783.99, 1046.5), 0.1)
    mix.chime(T + 7.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.14); mix.add(T + 10.4, B.word_yay(), 0.9, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 104)
    for k, st in enumerate((0.6, 1.8, 3.0)): mix.thud(T + st, 0.25); mix.tone(T + st, NOTE[["C5", "E5", "G5"][k]], 0.25, 0.12, "glock")
    mix.add(T + 8.0, S.whistle_slide(800, 500, 0.4, 0.08))
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 2.0, "calm", 0.3); ding_dong(mix, T + 0.4)
    mix.add(T + 3.4, S.whoosh(0.4, 0.2)); S.kip_boing_sfx(mix, T + 3.8, 0.3, 3); mix.chime(T + 5.0, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
    ST.bed(mix, T + 4.0, T + 14, "happy", 0.34, 118); mix.pop(T + 8.6, 0.5); mix.add(T + 6.8, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["papa"] * 2 + ["kip"] * 2 + ["all"] * 2, chords=("C", "G", "F", "C"))
    for L in L1:
        if L["li"] == 3:
            for k in range(3): swish(mix, L["t0"] + k * 0.5, 0.1)
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.32, 112)
    for k, st in enumerate(BR_T): mix.pop(T + st, 0.4); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    mix.chime(T + 10.4, (1046.5, 1318.5, 1568.0, 2093.0), 0.12); mix.add(T + 11.6, B.word_yay(), 0.9, mouth="kid")
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + R1_U, "happy", 0.34, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(5): mix.add(T + 3.0 + k * 0.6, S.whoosh(0.3, 0.08, seed=k))
    mix.add(T + R1_U - 0.6, S.whistle_slide(300, 1200, 0.5, 0.12)); mix.boing(T + R1_U - 0.1, 0.5); mix.add(T + R1_U, S.splat(0.5, seed=11)); S.hit(mix, T + R1_U, 0.6)
    ST.bed(mix, T + R1_U + 0.6, T + 22, "happy", 0.3, 120); mix.add(T + 9.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(3): mix.tone(T + 16.6 + k * 0.3, 900 + 200 * k, 0.12, 0.12, "toy")
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + 9.0, "sneaky", 0.34, 118); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(8): mix.thud(T + 4.6 + k * 0.45, 0.2); mix.tone(T + 4.6 + k * 0.45, 300 + 40 * (k % 2), 0.1, 0.08, "wood")
    mix.add(T + CAN_U - 0.5, S.whistle_slide(1000, 300, 0.5, 0.12)); mix.tone(T + CAN_U, 220, 0.5, 0.2, "bell"); mix.add(T + CAN_U + 0.05, S.splat(0.6, seed=13)); S.hit(mix, T + CAN_U, 0.5)
    ST.bed(mix, T + 10.0, T + 20, "happy", 0.3, 120); mix.add(T + 13.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(10): mix.tone(T + 15.0 + k * 0.25, 1600 - 60 * k, 0.06, 0.05, "glock")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.36, 120); S.banner_sfx(mix, T + 0.1, 0.4)
    mix.add(T + 1.2, S.whistle_slide(500, 1500, 0.6, 0.1)); mix.add(T + 5.0, S.whistle_slide(1500, 400, 0.6, 0.1))
    for k in range(6): mix.tone(T + 8.6 + k * 0.2, 700 + 100 * (k % 2), 0.1, 0.1, "toy")
    mix.tone(T + 10.6, 880, 0.12, 0.15, "toy"); mix.gong(T + 10.6, 0.15)
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 18, "sneaky", 0.34, 104)
    mix.boing(T + 0.6, 0.4); mix.add(T + 1.2, S.splat(0.4, seed=7))
    for k in range(10): mix.tone(T + 2.0 + k * 0.4, 500 + 40 * (k % 3), 0.06, 0.05, "wood")
    mix.chime(T + 12.0, (1046.5, 1318.5, 1568.0, 2093.0), 0.12); mix.add(T + 13.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + SPIN_U, "chase", 0.36); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(int((SPIN_U - 2.6) / 0.25)): swish(mix, T + 2.6 + k * 0.25, 0.1)
    mix.add(T + SPIN_U, S.whistle_slide(300, 1500, 1.2, 0.12))
    for k in range(12): mix.add(T + SPIN_U + 0.2 + k * 0.22, S.splat(0.12, seed=50 + k))
    S.hit(mix, T + SPLAT3_U, 0.8); mix.chime(T + SPLAT3_U + 0.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.14)
    ST.bed(mix, T + SPLAT3_U + 0.4, T + 22, "party", 0.3, 120); mix.add(T + 10.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.32, 118); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.tone(T + 3.8, 1320, 0.1, 0.12, "toy"); blow(mix, T + 4.0, 4.0, 0.12)
    for k in range(10): mix.add(T + 4.6 + k * 0.3, S.splat(0.08, seed=60 + k))
    mix.add(T + 9.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.chime(T + 11.6, (1318.5, 1568.0, 2093.0), 0.1)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100)
    for st in MIX_T:
        for k in range(4): mix.add(T + st + 0.4 + k * 0.25, S.whoosh(0.15, 0.05, seed=k))
        mix.chime(T + st + 2.0, (1046.5, 1318.5, 1568.0), 0.1)
    S.kip_boing_sfx(mix, T + 19.6, 0.2, 2)
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["kip"] * 2 + ["kid"] * 2 + ["papa"] * 2 + ["all"] * 2, chords=("C", "Am", "F", "G"))
    for k, L in enumerate(L2[:7]): swish(mix, L["t0"], 0.1); mix.tone(L["t0"], NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5"][k]], 0.2, 0.08, "glock")
    mix.chime(L2[6]["t1"], (1046.5, 1318.5, 1568.0, 2093.0), 0.14)
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + 3.6, "happy", 0.32, 120)
    mix.boing(T + 3.8, 0.5); ST.bed(mix, T + 4.2, T + 7.0, "sneaky", 0.36)
    for k in range(14): mix.tone(T + 5.0 + k * 0.25, 200 + 10 * k, 0.08, 0.06, "wood")
    ST.bed(mix, T + 7.0, T + 16, "chase", 0.4); S.kip_boing_sfx(mix, T + 12.6, 0.25, 2)
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 48, "chase", 0.42)
    for k in range(int(48 / 0.3)): mix.thud(T + k * 0.3, 0.04)
    for k in range(int(48 / 0.55)): mix.add(T + k * 0.55, S.kip_boing(0.05))
    mix.add(T + CAR_U + PAPA_LAG, S.whistle_slide(400, 1400, 0.8, 0.12)); mix.add(T + CAR_U + PAPA_LAG, S.whoosh(0.8, 0.2))
    mix.thud(T + BASK_U + PAPA_LAG, 0.5); mix.boing(T + BASK_U + PAPA_LAG + 0.1, 0.5)
    squeak(mix, T + DUCK_U + PAPA_LAG, 0.2); squeak(mix, T + DUCK_U + PAPA_LAG + 0.5, 0.2)
    S.kip_boing_sfx(mix, T + 41.0, 0.3, 1); mix.add(T + 41.3, S.whistle_slide(400, 1400, 0.6, 0.12)); mix.thud(T + 42.4, 0.6); mix.boing(T + 42.5, 0.6)
    mix.riser(T + 44.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.chime(T + 11.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.14); mix.add(T + 11.6, B.word_yay(), 0.9, mouth="kid")
@a
def A_land(mix, T):
    ST.bed(mix, T, T + FLY_U, "chase", 0.4)
    mix.thud(T + FLY_U, 0.5); mix.boing(T + FLY_U, 0.7); mix.add(T + FLY_U + 0.1, S.whistle_slide(400, 1600, 1.0, 0.12))
    S.kip_boing_sfx(mix, T + HOP_U, 0.35, 1); mix.add(T + HOP_U + 0.1, S.whistle_slide(300, 1500, 0.8, 0.12))
    mix.pop(T + CATCH_U, 0.6); mix.chime(T + CATCH_U + 0.1, (1046.5, 1318.5, 1568.0, 2093.0), 0.14)
    ST.bed(mix, T + CATCH_U + 0.4, T + 20, "happy", 0.34, 120)
    mix.add(T + 13.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 16.6, (1318.5, 1568.0, 2093.0), 0.1)
@a
def A_hands(mix, T):
    ST.bed(mix, T, T + 15, "happy", 0.32, 112)
    for k, st in enumerate(HAND_T): mix.add(T + st, S.splat(0.25, seed=70 + k)); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    mix.chime(T + 11.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
@a
def A_reveal(mix, T):
    ST.bed(mix, T, T + 20, "calm", 0.34, 100); mix.riser(T + 2.4, 1.6, 0.12); mix.chime(T + 4.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.16)
    mix.add(T + 5.0, B.word_wow(), 0.9, mouth="kid"); mix.pop(T + 7.6, 0.4)
    mix.tone(T + FLASH_U, 2400, 0.06, 0.2, "toy"); mix.add(T + FLASH_U, S.whoosh(0.2, 0.2)); mix.add(T + 12.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "G", "F", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    for k in range(int(TL.dur["party"] / 1.6)): mix.add(T + 2.0 + k * 1.6, S.kip_boing(0.06))
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); S.kip_boing_sfx(mix, e + 3.0, 0.25, 2); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    S.kip_boing_sfx(mix, T + 9.0, 0.25, 3)

MOUTH = {}

# ---------------- scene helpers ----------------
def cast(sc, papa=True, kid=True, frog=True, star=True, kip=None):
    t = sc.t; br = math.sin(t * 2.2)
    if kip is None: kip = sc.te >= TL["meet"] + 4.0
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 640 + 30 * math.sin(t * 0.9), 230 + 20 * math.sin(t * 1.7), 50, z=4, rot=0.2 * math.sin(t * 2))
    if kip: sc.actor("kip", "kip", KX, FL, KPS, z=2, mirror=True, arm=30 + 10 * br, arm_l=-30, look=(-10, 4))
def hand(a, left=False):
    ang = math.radians(a.get("arm_l" if left else "arm", -28 if left else 25)); sh = (245, 625) if left else (455, 625)
    ln = 130 if left else 140
    lx, ly = sh[0] + ln * math.sin(ang), sh[1] + ln * math.cos(ang)
    if a.get("mirror"): lx = 700 - lx
    return a["x"] - 350 * a["s"] + lx * a["s"], a["feet"] - 900 * a["s"] + ly * a["s"]
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def badge_ui(sc, n, label, col=ORANGE, ok=None):
    u = sc.u
    def f(img, d):
        ST.try_badge(d, n, u - 0.2, W - 150, 150, ok)
        if u < 3.2: B.big_text(d, (W / 2, 100), label, 100, col, pop(u - 0.3, 0.3) * (1 - clamp((u - 2.8) / 0.4)))
    sc.ui.append(f)
def pop_out(sc, kind, u0, u, K_, s=1.0, to=None, col=None):
    if u < u0: return
    px, py = S.kip_pouch(K_["x"], K_["feet"], K_["s"], K_.get("crouch", 0.0))
    q = u - u0; side = 190 if K_.get("mirror") else -190; hx, hy = px - side, py - 150
    if q < 0.5: x, y = arc((px, py), (hx, hy), q / 0.5, 200)
    elif to is None: x, y = hx, hy + 14 * math.sin((q - 0.5) * 3)
    else: x, y = arc((hx, hy), to, (q - 0.5) / 0.6, 160)
    sc.over.append(lambda img, d: pouch_item(d, kind, x, y, s, 0.2 * math.sin(q * 3), col))

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, kip=False)
    sc.A["papa"].update(arm=150 if 0.8 < u < 3.6 or u > 7.2 else 30, look=(30, -20))
    if 4.0 < u < 7.0: sc.A["kid"].update(brows=2, look=(40, -30))
    if u > 10.2: sc.A["kid"].update(arm=170, arm_l=-170, feet=hop(u, 7, 40), laugh=True)
    if 1.2 < u < 4.0: sc.over.append(lambda img, d: S.ring(d, (CV[0] + CV[2]) / 2, (CV[1] + CV[3]) / 2, 380 + 10 * math.sin(u * 6), YEL, 10))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 300, "Let's PAINT!", 130, pop(u - 7.6, 0.4) * (1 - clamp((u - 10.0) / 0.4))) if 7.6 < u < 10.4 else None)

@v
def V_sub(sc):
    cast(sc, kip=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

CANS = [(920, RED), (1070, YEL), (1220, BLUE)]
def cans_at(sc, u0=-1, lids=True, skip=()):
    for k, (x, c) in enumerate(CANS):
        if k in skip: continue
        if sc.u >= u0 + k * 1.2: sc.under.append(lambda img, d, x=x, c=c: can(d, x, FL - 10, c, 0.9, 0, lids))
@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, kip=False); P = sc.A["papa"]
    cans_at(sc, 0.4, lids=False)
    for k, (x, c) in enumerate(CANS):
        if 0.4 + k * 1.2 < u < 1.6 + k * 1.2: sc.word(["RED", "YELLOW", "BLUE"][k], x, 640, 70, c, u - 0.4 - k * 1.2)
    P.update(arm=120, look=(30, 20))
    if 4.4 < u < 8.0: sc.A["kid"].update(brows=2, arm=150, arm_l=-40)
    if u > 6.8: sc.ui.append(lambda img, d: B.big_text(d, (1070, 720), "Only 3 colors?!", 100, PURP, pop(u - 6.8, 0.3)))

@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, kip=False); cans_at(sc, lids=False)
    dk = clamp((u - 2.8) / 0.6) if u < 12.6 else 1.0
    sc.back.append(lambda img, d: door_panel(d, dk))
    if 0.4 < u < 2.0: sc.word("DING-DONG!", 1600, 140, 80, PURP, u - 0.4)
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -10), brows=1 if u < 3.6 else 0)
    if u > 3.2:
        q = u - 3.2
        if q < 1.6:
            n = q / 0.55; i = int(n); f = n - i
            x0 = 1800 - 80 * i; kx, kf = arc((x0, FL), (x0 - 80, FL), f, 140)
        else: kx, kf = KX, FL
        if q >= 1.6: kx = 1700 - 140 * ease(clamp((q - 1.6) / 0.4))
        K_ = sc.actor("kip", "kip", kx, kf, KPS, z=2, mirror=True, arm=150 if 4.8 < u < 7.6 else 30, arm_l=-150 if 4.8 < u < 7.6 else -30,
                      look=(-14, 4), laugh=4.6 < u < 6.0 or u > 11.4, noshadow=kf < FL - 20)
        if q < 1.6: sc.word("BOING!", kx, 200, 90, TEAL, (q % 0.55))
        if u > 8.6:
            K_.update(pouch=1.0 if u < 9.4 else 0.3, arm=60 + 100 * clamp((u - 9.4) / 0.4))
            pop_out(sc, "brush", 8.8, u, K_, 1.0, col=RED)
        if 6.4 < u < 8.6: sc.A["kid"].update(arm=170, arm_l=-170, feet=hop(u), laugh=True)
    if 4.8 < u < 8.0: sc.ui.append(lambda img, d: ST.name_card(d, 960, 190, "KIP", "is back!", u - 4.8, TEAL))

@v
def V_song1(sc):
    t = sc.t; cast(sc); cans_at(sc, lids=False); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, base in (("kid", 0), ("papa", 1)):
        A_ = sc.A[nm]; A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi + base)) * 26, tilt=6 * sw * (1 if nm == "kid" else -1))
    lift, cr = kip_hop(t, 2 * b, 80); sc.A["kip"].update(feet=FL - lift, crouch=cr, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, laugh=True)
    if L is not None:
        q = t - L["t0"]
        if li in (0, 1): sc.over.append(lambda img, d: heart(d, 1070, 360, 150 + 10 * math.sin(q * 6), RED))
        if li in (2, 3): sc.over.append(lambda img, d: (d.rectangle([CV[0], CV[1], CV[2], 470], fill=(150, 205, 250)), d.ellipse([820, 180, 1040, 400], fill=YEL, outline=OUTL, width=5), [d.line([(930, 290), (930 + 170 * math.cos(k * 0.785 + q), 290 + 170 * math.sin(k * 0.785 + q))], fill=YEL, width=12) for k in range(8)]))
        if li in (4, 5): sc.over.append(lambda img, d: [blob(d, 820 + 140 * k, 400 + 40 * math.sin(q * 3 + k), 70, [GREEN, PURP, ORANGE, PINK, (120, 190, 250)][k], k) for k in range(5)])
        if li == 6: sc.over.append(lambda img, d: [B.star(d, 800 + 120 * k, 380 + 80 * math.sin(q * 2 + k), 44 + 10 * abs(math.sin(q * 5 + k)), RAIN[k]) for k in range(6)])
        if li == 7: sc.over.append(lambda img, d: rainbow(d, 7))
        sc.karaoke = L
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    sc.A["star"].update(rot=ph * 0.8)
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG!", sc.u + 0.5, RED, y=300))

BR_T = (2.0, 3.6, 5.2, 6.8, 8.4)
BR_C = [RED, YEL, BLUE, GREEN, PURP]
@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); cans_at(sc, lids=False); K_ = sc.A["kip"]
    K_.update(pouch=0.5 + 0.5 * abs(math.sin(u * 4)) if 1.6 < u < 9.0 else 0.2, arm=110, arm_l=-40, look=(0, 20))
    def brushes(img, d):
        for k, st in enumerate(BR_T):
            if u < st: continue
            px, py = S.kip_pouch(K_["x"], K_["feet"], K_["s"])
            q = u - st; to = (1280 + 40 * k - 80, 470 + 20 * (k % 2))
            x, y = arc((px, py), to, q / 0.6, 260) if q < 0.6 else to
            brush(d, x, y, -0.25 + 0.12 * k, BR_C[k], 0.9)
    sc.over.append(brushes)
    for k, st in enumerate(BR_T):
        if st < u < st + 1.2: sc.word(str(k + 1), 1200 + 40 * k, 330, 90, RC[k], u - st)
    def ui(img, d):
        n = sum(1 for st in BR_T if u >= st)
        for k in range(5):
            c = BR_C[k] if k < n else (220, 220, 220); d.ellipse([W / 2 - 250 + k * 110, 80, W / 2 - 170 + k * 110, 160], fill=c, outline=OUTL, width=5)
            if k < n: B.big_text(d, (W / 2 - 210 + k * 110, 120), str(k + 1), 50, (255, 255, 255), 1.0)
        if u > 10.4: B.big_text(d, (W / 2, 240), "5 paint brushes!", 100, ORANGE, pop(u - 10.4, 0.3))
    sc.ui.append(ui)
    if u > 10.6:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)

# ---------------- TRY 1: the long roller springs back -> RED NOSE ----------------
R1_U = 6.2
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; cans_at(sc, lids=False, skip=(0,))
    if not sc.hook: badge_ui(sc, 1, "BIG ROLLER!")
    P.update(x=620, arm=150, arm_l=-150, look=(30, -20))
    sc.under.append(lambda img, d: tray(d, 900, FL + 20, RED, 0.9))
    if u < R1_U:
        q = clamp((u - 2.4) / (R1_U - 2.6)); push = 0.6 * math.sin(clamp((u - 2.4) / 3.0) * math.pi * 3)
        # roller against the wall, the long handle bends
        ry = 560 - 300 * abs(math.sin(clamp((u - 2.4) / 3.6) * math.pi * 1.5)); rx = 1080
        if u > R1_U - 0.6: rx = 1080 - 440 * ease((u - R1_U + 0.6) / 0.6); ry = ry + (420 - ry) * ease((u - R1_U + 0.6) / 0.6)
        sc.over.append(lambda img, d: roller(d, rx, ry, -1.25 + 0.15 * math.sin(u * 3), RED, 0.95, u))
        if u > 2.6: sc.paint_stroke = (1080, ry)
    else:
        q = u - R1_U; hx, hy = papa_top(P)
        sc.rednose = True
        if q < 1.2: sc.word("SPLAT!", 880, 260, 140, RED, q); sc.shake = 10 * max(0, 1 - q / 0.4)
        if q < 0.6: P.update(rot=-12 * (1 - q / 0.6), brows=1)
        sc.over.append(lambda img, d: roller(d, 860 - 40 * min(q, 1), FL - 30, -1.4, RED, 0.9, 0) if q > 0.3 else roller(d, 640, 420, -1.2, RED, 0.95, 0))
        P.update(arm=40, arm_l=-40, brows=1 if q < 3 else 0, look=(0, 10))
        if u > 8.6: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 11.6 else FL)
        if 12.2 < u < 15.0: sc.A["kip"].update(laugh=True, arm=150, arm_l=-150)
        if u > 16.0: P.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 5, 20) if u < 18 else FL)

# ---------------- TRY 2: the walking ladder -> BLUE BUCKET HAT ----------------
CAN_U = 9.0
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; cans_at(sc, lids=False, skip=(2,))
    if not sc.hook: badge_ui(sc, 2, "UP THE LADDER!")
    sc.rednose = u < 1.0
    lx = 1000 + (0 if u < 4.4 else 330 * ease(clamp((u - 4.4) / 4.0)) + 30 * math.sin(u * 7) * (4.4 < u < 8.4))
    tilt = 0 if u < 4.4 else 8 * math.sin(u * 7) if u < 8.4 else 0
    sc.back.append(lambda img, d: ladder(d, lx, FL - 10, 1.0, tilt))
    if u < 2.0: P.update(x=780, arm=150, arm_l=-40, look=(30, -20))
    elif u < 3.6:
        q = (u - 2.0) / 1.6; P.update(x=780 + (lx - 780) * q, feet=FL - 260 * q, arm=170, arm_l=-170, noshadow=True)
    else:
        P.update(x=lx, feet=FL - 260, arm=170 if u < CAN_U else 40, arm_l=-170 if u < CAN_U else -40, noshadow=True, rot=tilt * 0.8, brows=1 if u > 4.4 else 0, mouth=0.8 if 4.4 < u < 8.4 else None)
        if 4.4 < u < 8.4: sc.word("WOBBLE!", lx + 220, 200, 90, ORANGE, (u - 4.4) % 1.4)
    if P.get("mouth") is None: P.pop("mouth", None)
    # the blue can sits on the ladder top, falls at CAN_U - 0.6
    ty = FL - 10 - 590
    if u < CAN_U - 0.6: sc.over.append(lambda img, d: can(d, lx + 40, ty, BLUE, 0.7, math.radians(tilt), lid=False))
    elif u < CAN_U:
        q = (u - CAN_U + 0.6) / 0.6; hx, hy = papa_top(P)
        cx, cy = arc((lx + 40, ty), (hx, hy + 70), q, 160); rot = math.pi * q
        sc.over.append(lambda img, d: can(d, cx, cy, BLUE, 0.85, rot, lid=False))
    else: sc.buckethat = True
    if CAN_U < u < CAN_U + 1.2: sc.word("CLONK!", P["x"] - 300, 200, 120, BLUE, u - CAN_U); sc.shake = 10 * max(0, 1 - (u - CAN_U) / 0.4)
    if u > CAN_U + 2.0:
        q = clamp((u - CAN_U - 2.0) / 1.2); P.update(feet=FL - 260 * (1 - ease(q)), x=lx - 200 * ease(q))
    if u > 12.2: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 15 else FL); sc.A["kip"].update(laugh=True, arm=150, arm_l=-150)

# ---------------- call & response ----------------
@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); cans_at(sc, lids=False)
    def f(img, d):
        if 1.0 < u < 4.2: B.big_text(d, (W / 2, 150), "Paint up HIGH!", 120, RED, pop(u - 1.0, 0.3))
        if 4.8 < u < 8.0: B.big_text(d, (W / 2, 150), "Paint down LOW!", 120, BLUE, pop(u - 4.8, 0.3))
        if 8.4 < u < 10.4: B.rainbow_text(d, W / 2, 150, "WIGGLE!", 140, pop(u - 8.4, 0.3))
        if 10.6 < u < 13.6: B.big_text(d, (W / 2, 150), "FREEZE!", 140, TEAL, pop(u - 10.6, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "DO IT WITH US!", u + 0.6, PURP, y=300))
    nms = ("kid", "papa", "kip")
    if 1.0 < u < 4.4:
        sw = math.sin(u * 5)
        for nm in nms: sc.A[nm].update(arm=165 + 10 * sw, arm_l=-165 + 10 * sw, look=(0, -30))
        sc.A["kip"].update(feet=FL - 40 - 20 * sw)
    if 4.8 < u < 8.2:
        for nm in nms: sc.A[nm].update(arm=10 + 10 * math.sin(u * 5), arm_l=-10, look=(0, 30))
        sc.A["kip"].update(crouch=0.8); sc.A["papa"].update(feet=FL); sc.A["kid"].update(feet=FL)
    if 8.4 < u < 10.6:
        for nm in nms: sc.A[nm].update(tilt=14 * math.sin(u * 12), arm=120 + 40 * math.sin(u * 12), arm_l=-120 - 40 * math.sin(u * 12), laugh=True)
        sc.A["frog"].update(rot=20 * math.sin(u * 12))
    if 10.6 < u < 13.6:
        for nm, (a1, a2) in (("kid", (170, -40)), ("papa", (60, -160)), ("kip", (150, -150))): sc.A[nm].update(arm=a1, arm_l=a2, blink=False, mouth=0.0, look=(0, 0))
        sc.A["papa"].update(tilt=10)
        if 12.2 < u: sc.A["papa"].update(tilt=10 + 30 * clamp((u - 12.2) / 0.8), brows=1)
        if 12.8 < u: sc.word("WOBBLE!", PX + 200, 300, 90, ORANGE, u - 12.8)

# ---------------- Froggy's yellow footprints ----------------
TRAY_X = 1000
FP = [(1000 + 70 * k, FL + 50 - (k % 2) * 30) for k in range(1, 8)] + [(LAMPX - 40, FL - 60), (LAMPX - 30, FL - 160), (LAMPX - 50, FL - 260), (LAMPX - 30, FL - 360)]
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); cans_at(sc, lids=False); F = sc.A["frog"]
    sc.back.append(lambda img, d: lamp(d, LAMPX, FL - 20))
    sc.under.append(lambda img, d: tray(d, TRAY_X, FL + 20, YEL, 0.9, splash=clamp((u - 1.2) / 0.4) * (1 - clamp((u - 2.0) / 0.4))))
    sc.A["kip"].update(x=1760)
    nfp = int(clamp((u - 1.6) / 8.0) * len(FP)) if u > 1.6 else 0
    sc.under.append(lambda img, d: [footprint(d, x, y, 0.9) for (x, y) in FP[:nfp]])
    if u < 0.6: pass
    elif u < 1.2: fx, fy = arc((FX, FL + 5), (TRAY_X, FL - 10), (u - 0.6) / 0.6, 260); F.update(x=fx, feet=fy, z=5, noshadow=True)
    elif u < 1.6: F.update(x=TRAY_X, feet=FL - 10, z=5)
    else:
        F.update(nodraw=u < 11.6, x=LAMPX, feet=FL - 20 - 520 + 10, z=6, noshadow=True, s=FS * 0.9)
        sc.yfrog = True
    if 1.2 < u < 2.4: sc.word("SPLISH!", TRAY_X, 560, 100, YEL, u - 1.2)
    if 4.0 < u < 11.0:
        for nm in ("kid", "papa"): sc.A[nm].update(look=(40, 30))
        if u > 8.0:
            sc.A["kid"].update(x=BX + 700 * ease(clamp((u - 8.0) / 2.6)), feet=hop(u, 8, 20))
            sc.A["papa"].update(x=PX + 600 * ease(clamp((u - 8.4) / 2.6)), feet=hop(u, 7, 16))
    if u >= 11.0:
        sc.A["kid"].update(x=BX + 700, look=(40, -40), arm=170 if u > 12.2 else 40); sc.A["papa"].update(x=PX + 600, look=(40, -40))
        sc.over.append(lambda img, d: S.ring(d, LAMPX, FL - 600, 120 + 10 * math.sin(u * 6), YEL, 10))
        if u > 14.0: sc.A["kid"].update(laugh=True, arm=170, arm_l=-170)
    if 11.6 <= u:
        F.update(nodraw=False, feet=FL - 20 - 520 + 10 - abs(math.sin(u * 4)) * 30)
        if u < 12.8: sc.word("PEEK-A-BOO!", LAMPX - 300, 280, 80, GREEN, u - 11.6)

# ---------------- TRY 3: two brushes, super spin -> RAINBOW PAPA ----------------
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; cans_at(sc, lids=False)
    if not sc.hook: badge_ui(sc, 3, "SUPER FAST!")
    P.update(x=860)
    if u < 2.4: P.update(arm=150, arm_l=-150, look=(30, -20))
    elif u < SPIN_U:
        ph = (u - 2.4) * 10; P.update(arm=110 + 60 * math.sin(ph), arm_l=-110 - 60 * math.cos(ph), brows=1, mouth=0.8, tilt=6 * math.sin(ph))
        sc.over.append(lambda img, d: [blob(d, 900 + 300 * math.sin(k * 2.1 + ph), 300 + 200 * math.cos(k * 1.3 + ph), 20, RC[k], k) for k in range(3)])
    elif u < SPLAT3_U:
        q = u - SPIN_U; sp = q * (8 + 6 * q)
        P.update(mirror=(int(sp / math.pi) % 2 == 0), arm=170, arm_l=-170, rot=10 * math.sin(sp), feet=FL - 20 * abs(math.sin(sp)), mouth=0.9, brows=1)
        sc.over.append(lambda img, d: [blob(d, 860 + (120 + 500 * ((q * 1.5 + k * 0.13) % 1)) * math.cos(k * 0.9 + sp * 0.3),
                                              560 + (80 + 380 * ((q * 1.5 + k * 0.13) % 1)) * math.sin(k * 0.9 + sp * 0.3), 22, RC[k % 6], k) for k in range(14)])
        if not sc.hook: sc.word("SWISH! SWISH!", 860, 200, 100, PURP, q % 1.2)
        sc.rainbowpapa = clamp(q / (SPLAT3_U - SPIN_U))
        sc.shake = 3
    else:
        sc.rainbowpapa = 1.0; q = u - SPLAT3_U
        P.update(mirror=True, rot=0, brows=1, mouth=0.6 if q < 1.8 else None, arm=60, arm_l=-60, look=(0, 0) if q < 2 else (10, 4))
        sc.over.append(lambda img, d: ST.dizzy(d, papa_top(P)[0], papa_top(P)[1] - 30, t, 130, 5) if q < 2.6 else None)
        if q < 0.6: sc.shake = 14 * (1 - q / 0.6)
        if u > 9.8: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 13.0 else FL)
        if u > 13.4: sc.A["kip"].update(laugh=True, arm=150, arm_l=-150)
        if u > 17.0: P.update(laugh=True, arm=170, arm_l=-170)
    if P.get("mouth") is None: P.pop("mouth", None)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]; sc.rainbowpapa = 1.0; cans_at(sc, lids=False)
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 200))

# ---------------- TRY 4: hair dryer -> POLKA-DOT KIP ----------------
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; K_ = sc.A["kip"]; cans_at(sc, lids=False)
    if not sc.hook: badge_ui(sc, 4, "HAIR DRYER!")
    sc.rainbowpapa = 1.0 if u < 2.0 else 0.0
    P.update(x=860, arm=30, arm_l=-95, look=(30, -10)); K_.update(x=1560)
    hx, hy = hand(P, left=True); on = clamp((u - 3.8) / 0.3) * (1 - clamp((u - 8.0) / 0.3))
    sc.over.append(lambda img, d: dryer(d, hx + 60, hy - 20, 0.9, on))
    if 4.4 < u < 6.0: sc.word("WHOOOSH!", hx + 260, hy - 160, 100, PINK, u - 4.4)
    if on > 0:
        sc.over.append(lambda img, d: [blob(d, hx + 200 + ((u * 700 + k * 120) % 600), hy - 60 + 40 * math.sin(k * 1.7 + u * 3), 14, RC[k % 6], k) for k in range(8)])
        K_.update(brows=1, look=(-20, 0), ears=0.6 * on, tilt=-6 * on)
    sc.kipdots = clamp((u - 4.6) / 3.0)
    if u > 8.4: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160)
    if 11.6 < u: K_.update(laugh=True, arm=150, arm_l=-150, feet=FL - kip_hop(u, 0.6, 60)[0] if u < 14 else FL)
    if u > 15.0: P.update(brows=2, arm=30)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); cans_at(sc, lids=False); sc.kipdots = 1.0
    sc.A["papa"].update(brows=2, look=(30, -20), arm=10, arm_l=-10)
    sc.A["kip"].update(look=(-10, 20), ears=0.8, brows=2)
    sc.A["kid"].update(brows=2, look=(20, -10), arm=120, arm_l=-30)

# ---------------- lesson: mix the colors ----------------
MIX_T = (3.4, 8.4, 13.4)
MIXES = [(BLUE, YEL, GREEN, "GREEN!"), (RED, YEL, ORANGE, "ORANGE!"), (RED, BLUE, PURP, "PURPLE!")]
@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); K_ = sc.A["kip"]; sc.kipdots = 1.0 - clamp(u / 1.0)
    K_.update(arm=150, arm_l=-40, look=(-20, 10))
    def ui(img, d):
        for k, (c1, c2, c3, lab) in enumerate(MIXES):
            st = MIX_T[k]
            if u < st: continue
            y = 250; x = 380 + 400 * k; kk = pop(u - st, 0.3)
            d.rounded_rectangle([x - 200 * kk, y - 130, x + 200 * kk, y + 150], radius=30, fill=(255, 255, 255), outline=OUTL, width=6)
            if kk < 0.9: continue
            for j, c in enumerate((c1, c2)): blob(d, x - 140 + 120 * j, y - 50, 38, c, j)
            B.big_text(d, (x - 80, y - 50), "+", 60, OUTL, 1.0); B.big_text(d, (x + 50, y - 50), "=", 60, OUTL, 1.0)
            sw = clamp((u - st - 0.6) / 1.6)
            bowl(d, x + 130, y - 40, c3 if sw >= 1 else c1, 0.6, sw, c2)
            if u > st + 2.2: B.big_text(d, (x, y + 90), lab, 64, c3, pop(u - st - 2.2, 0.3))
    sc.over.append(ui)
    for k, st in enumerate(MIX_T):
        if st + 2.2 < u < st + 3.4: sc.A["kid" if k != 1 else "papa"].update(arm=170, arm_l=-170, laugh=True)
    if u > 18.6:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        lift, cr = kip_hop(u - 18.6, 0.6, 90); K_.update(feet=FL - lift, crouch=cr, arm=160, arm_l=-160, laugh=True)

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); P = sc.A["papa"]; K_ = sc.A["kip"]; b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L2, t)
    n = sum(1 for L_ in L2[:7] if t >= L_["t0"] + 2.0); part = 0.0
    for L_ in L2[:7]:
        if L_["t0"] <= t < L_["t0"] + 2.0: part = clamp((t - L_["t0"]) / 2.0)
    sc.rainbow = (n, part)
    # whoever paints moves a brush along the stripe
    if part > 0 and n < 7:
        r = 330 - n * 34; a = math.pi + math.pi * part; bx, by = RB_C[0] + r * math.cos(a), RB_C[1] + r * math.sin(a)
        painter = ("kip", "kid", "papa")[n % 3]
        sc.over.append(lambda img, d: brush(d, bx + 10, by - 10, -0.6, RAIN[n], 1.0))
        sc.A[painter].update(arm=165, arm_l=-60, look=(0, -30))
    for nm, base in (("kid", 0), ("papa", 1)):
        A_ = sc.A[nm]; A_.update(feet=FL - abs(math.sin(ph * math.pi + base)) * 22)
        if "arm" not in A_ or A_["arm"] < 160: A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw)
    def ui(img, d):
        for k in range(7):
            c = RAIN[k] if k < n else (225, 225, 225); x = W / 2 - 330 + k * 110
            d.ellipse([x - 40, 70, x + 40, 150], fill=c, outline=OUTL, width=5)
            if k < n: B.big_text(d, (x, 110), str(k + 1), 46, (255, 255, 255), 1.0)
    sc.ui.append(ui)
    for i, L_ in enumerate(L2[:7]):
        if L_["t0"] < t < L_["t0"] + 1.0: sc.word(str(i + 1), RB_C[0], 330, 100, RAIN[i], t - L_["t0"])
    if n >= 7:
        for nm in ("kid", "papa", "kip"): sc.A[nm].update(laugh=True, arm=165, arm_l=-165)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    if L is not None: sc.karaoke = L
    if u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "MIX THE COLORS!", u + 0.5, ORANGE, y=380))

# ---------------- twist: Froggy rides the roller out of the door ----------------
ROLL0 = (800, FL - 30)
def twist_roller(u):
    if u < 4.6: return ROLL0[0], ROLL0[1]
    q = u - 4.6; return ROLL0[0] + 140 * q + 70 * q * q, ROLL0[1]
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; K_ = sc.A["kip"]; F = sc.A["frog"]; sc.rainbow = (7, 0.0)
    sc.back.append(lambda img, d: door_panel(d, 1.0))
    rx, ry = twist_roller(u); spin = max(0, u - 4.6) * 6
    sc.under.append(lambda img, d: d.rectangle([ROLL0[0], FL + 10, rx, FL + 50], fill=RAIN[4]) if rx > ROLL0[0] else None)
    sc.under.append(lambda img, d: roller(d, rx, ry, -1.3, RAIN[4], 0.8, spin))
    if u < 3.6:
        for nm in ("kid", "papa", "kip"): sc.A[nm].update(laugh=True, arm=150, arm_l=-150, look=(20, -30))
    if 3.0 < u < 3.8: fx, fy = arc((FX, FL + 5), (rx, ry - 40), (u - 3.0) / 0.8, 260); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u >= 3.8: F.update(x=rx, feet=ry - 40 - abs(math.sin(u * 9)) * 8, z=6, noshadow=True, laugh=True)
    if 4.6 < u < 6.4: sc.word("ROLL!", min(rx, 1700), 500, 100, BLUE, u - 4.6)
    if rx > 1780: F.update(nodraw=True)
    if 6.0 < u < 12.0: P.update(arm=170, arm_l=-60, look=(40, 0), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, laugh=False, feet=FL)
    if 8.4 < u < 10.0: sc.ui.append(lambda img, d: S.banner(d, W, "OUT THE DOOR!", u - 8.4 + 0.3, RED, y=300))
    if 12.0 < u:
        kx = KX + (2300 - KX) * ease(clamp((u - 13.6) / 2.0)); lift, cr = kip_hop(u, 0.55, 100) if u > 13.6 else (0.0, 0.3)
        K_.update(x=kx, feet=FL - lift, crouch=cr, arm=60, arm_l=-60, mirror=False)
        if u < 12.8: kx2, ky2 = arc((BX, FL), (kx - 70, FL - 230), (u - 12.0) / 0.8, 260); Kd.update(x=kx2, feet=ky2, z=1, arm=150, arm_l=-150, noshadow=True)
        else: Kd.update(nodraw=True); kid_on_back(sc, kx, FL - lift, t)
    if u > 13.2: P.update(x=PX + 1600 * ease(clamp((u - 13.2) / 2.4)), feet=hop(u, 9, 20), arm=170, arm_l=-170)
    if u > 13.4: sc.A["star"].update(x=640 + 1600 * ease(clamp((u - 13.6) / 2.0)))

# ---------------- chase through the house ----------------
WX = 1330
PXC = 860
CAR_U, BASK_U, DUCK_U = 9.0, 21.0, 30.0
PAPA_LAG = (WX - PXC) / SPEED
def chase_roller(u):
    x = WX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.5))
    return x, FL - 30
def kip_runner(sc, x, u, t, **kw):
    lift, cr = kip_hop(u, 0.55, 110)
    k = dict(z=2, mirror=False, arm=60, arm_l=-60, look=(20, -6), crouch=cr); k.update(kw)
    K_ = sc.actor("kip", "kip", x, FL - lift, KPS, noshadow=lift > 30, **k)
    kid_on_back(sc, x, FL - lift, t)
    return K_
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=150 + 25 * math.sin(u * 9), arm_l=-150 + 25 * math.sin(u * 9), brows=1, look=(30, -6), tilt=5 * math.sin(u * 9)); p.update(kw)
    return sc.actor("papa", "papa", PXC, hop(u, 9, 22), PS, **p)
def roller_rider(sc, x, y, u, t):
    sc.under.append(lambda img, d: d.rectangle([-10, FL + 10, x, FL + 50], fill=RAIN[4]))
    sc.under.append(lambda img, d: roller(d, x, y, -1.3, RAIN[4], 0.8, u * 6))
    sc.actor("frog", "frog", x, y - 40 - abs(math.sin(u * 9)) * 8, FS * 0.9, z=0, noshadow=True, laugh=True)

@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    x, y = chase_roller(u); roller_rider(sc, x, y, u, t)
    P = papa_runner(sc, u, mouth=0.9 if u < 4 else None)
    if P.get("mouth") is None: P.pop("mouth", None)
    # toy car
    cu = CAR_U + PAPA_LAG; xc = PXC + SPEED * cu - sc.scroll
    if xc > -400 and u < cu: sc.back.append(lambda img, d: toy_car(d, xc, FL + 20, 1.0))
    if cu < u < cu + 1.8:
        q = (u - cu) / 1.8; P.update(x=PXC + 260 * math.sin(math.pi * q), rot=-30 * math.sin(math.pi * q), mouth=0.9, arm=170, arm_l=-170, feet=FL)
        sc.over.append(lambda img, d: toy_car(d, PXC + 260 * math.sin(math.pi * q), FL + 20, 1.0))
        sc.word("WHOOSH!", PXC + 100, 240, 120, RED, u - cu)
    # laundry basket
    bu = BASK_U + PAPA_LAG; xb = PXC + SPEED * bu - sc.scroll
    if -400 < xb < W + 400 and u < bu: sc.back.append(lambda img, d: basket(d, xb, FL + 20, 1.0))
    if u >= bu:
        q = u - bu
        if q < 3.2:
            P.update(feet=hop(u, 9, 10) + 40, brows=1, mouth=0.8)
            sc.mid.append(lambda img, d: basket(d, P["x"], P["feet"] + 10 - 40, 1.25, True))
            if q < 1.2: sc.word("PLOP!", PXC, 230, 120, ORANGE, q)
        else:
            sc.sockhat = True
    # rubber ducky
    du = DUCK_U + PAPA_LAG; xd = PXC + 80 + SPEED * du - sc.scroll
    if -300 < xd < W + 300: sq = 1.0 if du < u < du + 0.8 else 0.0; sc.back.append(lambda img, d: ducky(d, xd, FL + 20, 1.2, sq))
    if du < u < du + 1.6:
        q = (u - du) / 1.6; P.update(feet=FL - 300 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True)
        sc.word("SQUEAK!", PXC + 80, 200, 110, YEL, u - du)
    # Kip's big hop misses -> into the toy box
    tb = WX - 140
    kx = 420
    if 40.8 < u < 44.6:
        q = u - 40.8
        sc.back.append(lambda img, d: toy_box(d, tb, FL + 20, 1.1))
        if q < 1.6:
            hx, hy = arc((420, FL), (tb, FL - 120), q / 1.6, 260)
            sc.actor("kip", "kip", hx, hy, KPS, z=0, mirror=False, arm=170, arm_l=-170, look=(30, 20), noshadow=True); kid_on_back(sc, hx, hy, t)
        else:
            q2 = q - 1.6
            if q2 < 1.4:
                sc.actor("kip", "kip", tb, FL + 40, KPS, z=0, mirror=False, brows=1, mouth=0.8, arm=170, arm_l=-170, noshadow=True); kid_on_back(sc, tb, FL + 40, t)
                sc.front.append(lambda img, d: toy_box(d, tb, FL + 20, 1.1))
                if q2 < 1.2: sc.word("BOING!", tb, 300, 130, TEAL, q2)
                sc.over.append(lambda img, d: [B.star(d, tb - 150 + 70 * k, FL - 300 - 120 * math.sin(q2 * 3 + k), 20, RC[k]) for k in range(5)])
            else:
                hx, hy = arc((tb, FL - 100), (420, FL), (q2 - 1.4) / 0.8, 200)
                sc.actor("kip", "kip", hx, hy, KPS, z=0, mirror=True, arm=170, arm_l=-170, noshadow=True); kid_on_back(sc, hx, hy, t)
    else:
        kip_runner(sc, kx + (200 * clamp((u - 44.6) / 3) if u > 44.6 else 0), u, t)
    sc.actor("star", "star", 900 + 30 * math.sin(u * 2), 170 + 30 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 600, 1, 3, 120))
    if u < 3.0: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT ROLLER!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    x, y = chase_roller(u + 2.0); roller_rider(sc, min(x, WX + 300), y, u, t)
    papa_runner(sc, u); sc.sockhat = True; kip_runner(sc, 420, u, t)
    sc.veil = 0.55; sc.bubbles = False
    pick = 0 if u > 11.0 else None
    def icon(d, i, cx, cy, s): blob(d, cx, cy, 70 * s, (GREEN, RED, PINK)[i], i)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "Blue + yellow make...?", 96, BLUE, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Green"), ("B", "Red"), ("C", "Pink")], u - 1.0, pick, icon, cw=380)
    sc.ui.append(q)
    if 8.0 < u < 11.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))), 120, GREEN, pop((u - 8.0) % 1, 0.25)))
    if u > 11.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), "GREEN! Like Froggy!", 110, GREEN, pop(u - 11.0, 0.3)))

# ---------------- land: the pillow mountain + Kip's super hop ----------------
PILX = 1300
FLY_U, HOP_U, CATCH_U = 3.0, 4.6, 6.0
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "play"; sc.sockhat = u < 12.0
    squash = clamp((u - FLY_U) / 0.2) * (1 - clamp((u - FLY_U - 0.3) / 0.4))
    sc.back.append(lambda img, d: pillows(d, PILX, FL + 20, 1.0, squash))
    # roller arrives and stops at the pillows
    rx = 300 + (PILX - 260 - 300) * ease(clamp(u / FLY_U)) if u < 9 else PILX - 260
    sc.under.append(lambda img, d: roller(d, rx, FL - 30, -1.3, RAIN[4], 0.8, min(u, FLY_U) * 6))
    sc.under.append(lambda img, d: d.rectangle([-10, FL + 10, rx, FL + 50], fill=RAIN[4]))
    # Froggy: rides, flies high, Kip catches him
    if u < FLY_U: fx, fy = rx, FL - 70
    elif u < CATCH_U:
        q = (u - FLY_U) / (CATCH_U - FLY_U); fx, fy = arc((rx, FL - 70), (KCX, 460), q, 380)
    else: fx = fy = None
    if fx is not None: sc.actor("frog", "frog", fx, fy, FS * 0.9, z=5, noshadow=True, laugh=u > FLY_U, rot=(u - FLY_U) * 400 if u > FLY_U else 0)
    if FLY_U < u < FLY_U + 1.4: sc.word("BOING!", PILX, 300, 120, PINK, u - FLY_U)
    if u < HOP_U: K_ = sc.actor("kip", "kip", 640, FL, KPS, z=2, mirror=False, crouch=clamp((u - 3.4) / 1.0), arm=60, arm_l=-60, look=(30, -30), brows=1)
    elif u < CATCH_U:
        q = (u - HOP_U) / (CATCH_U - HOP_U); kx, kf = arc((640, FL), (KCX, 760), q, 150)
        K_ = sc.actor("kip", "kip", kx, kf, KPS, z=2, mirror=False, arm=170, arm_l=-170, look=(30, -30), noshadow=True)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, kx - 200, kf - 300, 1, 2, 80))
    else:
        q = u - CATCH_U
        if q < 0.9: kx, kf = arc((KCX, 760), (1000, FL), q / 0.9, 60); K_ = sc.actor("kip", "kip", kx, kf, KPS, z=2, mirror=False, arm=120, arm_l=-120, noshadow=True, pouch=1.0)
        else: K_ = sc.actor("kip", "kip", 1000, FL - (kip_hop(u, 0.6, 60)[0] if 12.0 < u < 15.0 else 0), KPS, z=2, mirror=True, arm=160, arm_l=-160, laugh=True, pouch=0.6)
        px, py = S.kip_pouch(K_["x"], K_["feet"], K_["s"], K_.get("crouch", 0.0), K_.get("mirror", False))
        sc.actor("frog", "frog", px, py + 20, FS * 0.7, z=5, noshadow=True, laugh=True)
        if q < 1.2: sc.word("GOT HIM!", 1000, 260, 120, GREEN, q)
        if 3.0 < q < 4.4: sc.word("POUCH RIDE!", 1000, 300, 90, GREEN, q - 3.0)
    if HOP_U - 0.1 < u < HOP_U + 1.2: sc.word("SUPER HOP!", 700, 200, 120, TEAL, u - HOP_U)
    sc.actor("papa", "papa", 350, hop(u, 6, 30) if 12.4 < u < 15 else FL, PS, z=4, mirror=True, arm=170, arm_l=-170 if u > CATCH_U else -40,
             brows=1 if u < CATCH_U + 0.5 else 0, laugh=u > 12.0, look=(30, -30))
    sc.actor("kid", "kid", 110, hop(u, 7, 40) if 12.0 < u < 15.0 else FL, KS, z=3, mirror=True, arm=170, arm_l=-170 if u > CATCH_U else -40, laugh=u > 12.0, look=(30, -20))
    sc.actor("star", "star", 700 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 15.0: sc.over.append(lambda img, d: [heart(d, 900 + 90 * k, 200 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 2.0: sc.ui.append(lambda img, d: S.banner(d, W, "GO, KIP, GO!", u + 0.4, TEAL, y=300))
KCX = 1080

# ---------------- handprints ----------------
HAND_T = (2.0, 3.8, 5.6, 7.4, 9.2)
HAND_WHO = ["kid", "papa", "kip", "frog", "kid"]
@v
def V_hands(sc):
    u, t = sc.u, sc.t; cast(sc); sc.rainbow = (7, 0.0)
    n = sum(1 for st in HAND_T if u >= st); sc.handsn = n
    for k, st in enumerate(HAND_T):
        if st - 0.6 < u < st + 0.4:
            who = HAND_WHO[k]
            if who in ("kid", "papa", "kip"): sc.A[who].update(arm=150, look=(30, -20))
        if st < u < st + 1.2: sc.word(str(k + 1), HANDS[k][0], HANDS[k][1] - 140, 90, HANDS[k][2], u - st)
    if 3.4 < u < 9.6 and HAND_WHO[min(4, max(0, sum(1 for st in HAND_T if u >= st - 0.6) - 1))] == "frog":
        sc.A["frog"].update(x=HANDS[3][0] - 40, feet=HANDS[3][1] + 120, noshadow=True, z=6)
    def ui(img, d):
        for k in range(5):
            c = HANDS[k][2] if k < n else (220, 220, 220); d.ellipse([W / 2 - 250 + k * 110, 80, W / 2 - 170 + k * 110, 160], fill=c, outline=OUTL, width=5)
            if k < n: B.big_text(d, (W / 2 - 210 + k * 110, 120), str(k + 1), 50, (255, 255, 255), 1.0)
    sc.ui.append(ui)
    if u > 11.0:
        for nm in ("kid", "papa", "kip"): sc.A[nm].update(arm=165, arm_l=-165, laugh=True)

FLASH_U = 10.4
@v
def V_reveal(sc):
    u, t = sc.u, sc.t; cast(sc); sc.rainbow = (7, 0.0); sc.handsn = 5; sc.sunk = clamp((u - 2.6) / 1.4)
    for nm in ("kid", "papa", "kip"): sc.A[nm].update(look=(0, -30))
    if u > 4.2:
        for nm in ("kid", "papa", "kip"): sc.A[nm].update(arm=165, arm_l=-165, laugh=True)
        sc.over.append(lambda img, d: [B.star(d, CV[0] + 60 + 120 * k, CV[1] + 40 + 30 * math.sin(u * 3 + k), 16 + 6 * abs(math.sin(u * 5 + k)), (255, 230, 90)) for k in range(6)])
    K_ = sc.A["kip"]
    if 7.6 < u < 12.0:
        K_.update(pouch=1.0 if u < 8.4 else 0.3, arm=120, look=(-20, 0))
        pop_out(sc, "camera", 7.8, u, K_, 1.2)
    fl = clamp(1 - abs(u - FLASH_U - 0.1) / 0.3)
    if fl > 0: sc.flash = fl
    if FLASH_U < u < FLASH_U + 1.2: sc.word("CLICK!", 1500, 260, 100, PURP, u - FLASH_U)
    if u > 12.0: sc.ui.append(lambda img, d: polaroid(img, d, u - 12.0))
def polaroid(img, d, tt):
    k = pop(tt, 0.4); w, h = 480 * k, 390 * k; x, y = 1070, 330
    if k < 0.3: return
    d.rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], fill=(255, 255, 255), outline=OUTL, width=5)
    sm = ROOM.crop((CV[0] - 40, CV[1] - 40, CV[2] + 40, CV[3] + 60)).copy(); dd = ImageDraw.Draw(sm)
    ox, oy = -(CV[0] - 40), -(CV[1] - 40)
    sm2 = Image.new("RGB", sm.size); sm2.paste(sm); dd = ImageDraw.Draw(sm2)
    dd.rectangle([40, 40, 40 + CV[2] - CV[0], 40 + CV[3] - CV[1]], fill=(255, 255, 255))
    class _Off:
        pass
    _wall_draw(dd, ox, oy, 7, 5, 1.0)
    sm2 = sm2.resize((int(w - 40), int(h - 90)))
    img.paste(sm2, (int(x - w / 2 + 20), int(y - h / 2 + 20)))
    if k > 0.9: B.big_text(d, (x, y + h / 2 - 36), "Our Rainbow!", 40, PURP, 1.0)
def _wall_draw(d, ox, oy, n, nh, sunk):
    """draw the finished wall into an offset canvas (for the photo)."""
    cx, cy = RB_C[0] + ox, RB_C[1] + oy
    for i in range(n):
        r = 330 - i * 34; d.arc([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=RAIN[i], width=36)
    for k, (x, y, c) in enumerate(HANDS[:nh]): hand_print(d, x + ox, y + oy, c, 0.9, 0.2 * (k - 2))

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc); sc.rainbow = (7, 0.0); sc.handsn = 5; sc.sunk = 1.0
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 220), ("papa", 520)):
        a_ = sc.A[nm]; a_.update(x=x, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 40, laugh=True, tilt=8 * sw)
    lift, cr = kip_hop(t, 2 * b, 120); sc.A["kip"].update(x=1600, feet=FL - lift, crouch=cr, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True)
    sc.A["frog"].update(x=380, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=200)
    sc.hats = True
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 50, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "RAINBOW PARTY!", u + 0.4, RED, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); sc.rainbow = (7, 0.0); sc.handsn = 5; sc.sunk = 1.0; sc.hats = True
    sc.A["kip"].update(x=1600); sc.A["papa"].update(x=520)
    for nm in ("papa", "kid", "kip"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Kip will be back! Hop, hop, HOORAY!", 76, TEAL, pop(u - 9.0, 0.3)))
    if 9.0 < u < 12.0: sc.A["kip"].update(feet=FL - kip_hop(u, 0.6, 120)[0], crouch=kip_hop(u, 0.6, 120)[1])

# ---------------- render ----------------
def red_nose(d, a):
    hx, hy = papa_top(a); ny = hy + 330 * a["s"] / 0.74
    blob(d, hx, ny, 34, RED, 3); d.ellipse([hx - 12, ny - 16, hx + 2, ny - 4], fill=(255, 150, 150))
def bucket_hat(d, a, t):
    hx, hy = papa_top(a)
    d.polygon([(hx - 110, hy + 90), (hx + 110, hy + 90), (hx + 90, hy - 70), (hx - 90, hy - 70)], fill=(205, 210, 220), outline=OUTL)
    d.line([(hx - 110, hy + 90), (hx + 110, hy + 90), (hx + 90, hy - 70), (hx - 90, hy - 70), (hx - 110, hy + 90)], fill=OUTL, width=5)
    d.rectangle([hx - 104, hy + 10, hx + 104, hy + 60], fill=BLUE)
    for k, dx in enumerate((-90, -40, 30, 85)): drip(d, hx + dx, hy + 88, 50 + 40 * abs(math.sin(t * 2 + k)), BLUE, 16)
def rainbow_papa(d, a, k):
    hx, hy = papa_top(a); s = a["s"] / 0.74
    spots = [(-90, 120, 0), (70, 100, 1), (-20, 60, 2), (110, 230, 3), (-120, 260, 4), (0, 330, 5), (60, 420, 0), (-80, 470, 2), (20, 560, 4), (100, 520, 1), (-30, 200, 3), (-140, 380, 5)]
    for i, (dx, dy, c) in enumerate(spots[:int(len(spots) * k)]): blob(d, hx + dx * s, hy + dy * s, 24 * s, RC[c], i)
    if k >= 1:
        for i, dx in enumerate((-100, -30, 50, 110)): drip(d, hx + dx * s, hy + 40 * s, 40 + 14 * i, RC[i], 12)
def kip_dots(d, a, k):
    if k <= 0: return
    x, f, s = a["x"], a["feet"], a["s"]
    spots = [(-60, 700), (50, 640), (0, 520), (-90, 420), (80, 400), (20, 820), (-40, 980), (70, 900), (-100, 600), (100, 760)]
    for i, (dx, dy) in enumerate(spots[:int(len(spots) * k)]):
        r = 26 * s / 0.55; d.ellipse([x + dx * s - r, f - (1290 - dy) * s - r, x + dx * s + r, f - (1290 - dy) * s + r], fill=RC[i % 6], outline=OUTL, width=2)
def laundry_hat(d, a, t):
    hx, hy = papa_top(a)
    d.polygon([(hx - 60, hy + 40), (hx + 70, hy + 30), (hx + 40, hy - 40), (hx - 40, hy - 30)], fill=(255, 150, 170), outline=OUTL)
    d.line([(hx + 60, hy + 34), (hx + 150, hy + 80 + 10 * math.sin(t * 6))], fill=OUTL, width=30); d.line([(hx + 60, hy + 34), (hx + 150, hy + 80 + 10 * math.sin(t * 6))], fill=(255, 150, 170), width=22)
def party_hat(d, x, y, col):
    d.polygon([(x - 44, y + 10), (x + 44, y + 10), (x, y - 110)], fill=col, outline=OUTL); d.line([(x - 44, y + 10), (x + 44, y + 10), (x, y - 110), (x - 44, y + 10)], fill=OUTL, width=4)
    d.ellipse([x - 16, y - 126, x + 16, y - 94], fill=YEL, outline=OUTL, width=3)
def yfrog_paint(d, a):
    x, f = a["x"], a["feet"]; s = a["s"] / FS
    for (dx, dy) in ((-50, -30), (40, -60), (0, -100)): d.ellipse([x + dx * s - 14, f + dy * s - 14, x + dx * s + 14, f + dy * s + 14], fill=YEL)

def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = te = TL[beat] + u
    sc.bg = "room"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.front = []; sc.veil = 0.0; sc.flash = 0.0
    sc.paint_stroke = None; sc.rednose = False; sc.buckethat = False; sc.rainbowpapa = 0.0; sc.kipdots = 0.0; sc.sockhat = False
    sc.rainbow = None; sc.handsn = 0; sc.sunk = 0.0; sc.hats = False; sc.yfrog = False
    V[beat](sc)
    if sc.bg == "room": img = ROOM.copy()
    elif sc.bg == "play": img = PLAY.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    if sc.bg == "room":
        painted_wall(d, te)
        if beat == "try1" and sc.paint_stroke is not None:
            d.rectangle([1000, min(sc.paint_stroke[1], 560) - 40, 1160, 600], fill=(240, 110, 110))
        if sc.rainbow is not None: rainbow(d, *sc.rainbow)
        clouds_sun(d, sc.sunk)
        hands(d, sc.handsn)
        if beat not in ("meet", "twist"): door_panel(d, 0.0)
        if beat != "froggy" and TL["froggy"] <= te < TL["song2"]: lamp(d, LAMPX + 280, FL - 20)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and not a.get("nodraw") and not a.get("noshadow"):
            ST.shadow(d, a, FL + 4, (150, 105, 70))
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 25:
            if sc.rainbowpapa > 0: rainbow_papa(d, a, sc.rainbowpapa)
            if sc.rednose: red_nose(d, a)
            if sc.buckethat: bucket_hat(d, a, t)
            if sc.sockhat: laundry_hat(d, a, t)
            if sc.hats: x, y = papa_top(a); party_hat(d, x, y + 20, BLUE)
        if a["kind"] == "kip":
            if sc.kipdots > 0: kip_dots(d, a, sc.kipdots)
            if sc.hats: party_hat(d, a["x"], S.kip_head_top(a["x"], a["feet"], a["s"], a.get("crouch", 0.0))[1] + 70, RED)
        if a["kind"] == "kid" and sc.hats and not a.get("noshadow"): x, y = ST.head_top(a); party_hat(d, x, y + 30, PURP)
        if a["kind"] == "frog" and sc.yfrog: yfrog_paint(d, a)
    for f in sc.mid: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.front: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.over: f(img, d); d = ImageDraw.Draw(img)
    if sc.veil > 0:
        img = Image.blend(img, Image.new("RGB", img.size, (255, 255, 255)), sc.veil); d = ImageDraw.Draw(img)
    if sc.flash > 0:
        img = Image.blend(img, Image.new("RGB", img.size, (255, 255, 255)), 0.8 * sc.flash); d = ImageDraw.Draw(img)
    for (txt, x, y, sz, col, tt, stp) in sc.words:
        B.big_text(d, (x, y), txt, sz, col, pop(tt, 0.25) * (1 + 0.04 * math.sin(tt * 10)))
    img, cmap = ST.cam_apply(img, sc); d = ImageDraw.Draw(img)
    if sc.bubbles:
        for (t0, t1, who, txt, b) in DLGT:
            if t0 <= t < t1 and b == beat:
                a_ = sc.A.get(who if who != "all" else "kid")
                if a_ is None or a_.get("hide"): continue
                hx, hy = ST.head_top(a_); hx, hy = cmap(hx, hy)
                if who == "papa" and (sc.buckethat or sc.sockhat or sc.hats): hy -= 90
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 880, 520
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "RAINBOW PAPA!", PURP)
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

def thumb_a(path):
    """RAINBOW PAPA - Papa huge, covered in every color, paint blobs flying, Kip polka-dot laughing, Barsy + Froggy."""
    img = _glow_bg((255, 225, 245), (250, 245, 255), 900, 440); d = ImageDraw.Draw(img)
    d.rectangle([0, 930, W, H], fill=(205, 150, 100)); d.line([(0, 930), (W, 930)], fill=OUTL, width=6)
    cx, cy = 900, 900
    for i in range(7):
        r = 860 - i * 70; d.arc([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=RAIN[i], width=66)
    for k in range(16):
        a = -math.pi * (0.05 + 0.9 * k / 15); r = 520 + 80 * (k % 3)
        blob(d, 900 + r * math.cos(a), 560 + r * math.sin(a) * 0.75, 34 + 8 * (k % 3), RC[k % 6], k)
    P = dict(x=900, feet=1240, s=1.0)
    _stick(img, B.char_layer("papa", 1.0, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(0, -10)), 900, 1240, 14); d = ImageDraw.Draw(img)
    rainbow_papa(d, P, 1.0)
    brush(d, 560, 420, -0.8, RED, 1.6); brush(d, 1250, 420, 0.8, BLUE, 1.6)
    S.kip_sticker(img, 0.78, 1640, 1140, 14, mirror=True, laugh=True, arm=165, arm_l=-60); d = ImageDraw.Draw(img)
    kip_dots(d, dict(x=1640, feet=1140, s=0.78), 1.0)
    _stick(img, B.char_layer("kid", 0.55, mirror=True, laugh=True, arm=170, arm_l=-170), 250, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.frog_sticker(img, 500, 1030, 0.5, -10); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["RAINBOW", "PAPA?!"], 400, 30, [140, 175], [(255, 255, 255), PURP])
    B.bubble(d, 1680, 90, "SPLAT!", RED, 1.25)
    return S.thumb_save(img, path)

def thumb_b(path):
    """BUCKET HAT! - Papa on the wobbly ladder, blue paint can on his head with drips, Kip + Barsy laughing."""
    img = _glow_bg((200, 230, 255), (245, 250, 255), 900, 400); d = ImageDraw.Draw(img)
    d.rectangle([0, 940, W, H], fill=(205, 150, 100)); d.line([(0, 940), (W, 940)], fill=OUTL, width=6)
    ladder(d, 900, 1080, 1.5, 6)
    P = dict(x=900, feet=1000, s=0.95)
    _stick(img, B.char_layer("papa", 0.95, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170), 900, 1000, 14, rot=-6); d = ImageDraw.Draw(img)
    hx, hy = papa_top(P); bucket_hat(d, dict(P, x=hx - 10), 0.4)
    for k in range(10): blob(d, 700 + 50 * k, 1000 - 40 * (k % 3), 30, BLUE, k)
    S.kip_sticker(img, 0.8, 1600, 1140, 14, mirror=True, laugh=True, arm=165, arm_l=-165); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 280, 1120, 12); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BUCKET", "HAT?!"], 400, 30, [150, 180], [(255, 255, 255), BLUE])
    B.bubble(d, 1700, 90, "CLONK!", ORANGE, 1.25)
    return S.thumb_save(img, path)

def thumb_c(path):
    """MIX IT! - blue + yellow = green big, the rainbow wall, Kip pointing, Froggy green."""
    img = ROOM.copy(); d = ImageDraw.Draw(img); rainbow(d, 7); clouds_sun(d, 1.0)
    img = img.filter(ImageFilter.GaussianBlur(2)); d = ImageDraw.Draw(img)
    for j, (c, x) in enumerate(((BLUE, 500), (YEL, 860), (GREEN, 1320))): blob(d, x, 560, 150 if j < 2 else 190, c, j)
    B.big_text(d, (680, 560), "+", 160, (255, 255, 255), 1.0); B.big_text(d, (1080, 560), "=", 160, (255, 255, 255), 1.0)
    S.frog_sticker(img, 1320, 640, 0.7, 0); d = ImageDraw.Draw(img)
    S.kip_sticker(img, 0.75, 1720, 1140, 14, mirror=True, laugh=True, arm=165, arm_l=-60); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, mouth=1.0, arm=170, arm_l=-170), 220, 1120, 12); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["MIX", "COLORS!"], 400, 30, [170, 160], [(255, 255, 255), GREEN])
    B.bubble(d, 1700, 90, "WOW!", PURP, 1.3)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_a(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_painting_mix_up", (W, H))
