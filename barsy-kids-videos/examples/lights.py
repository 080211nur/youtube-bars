"""Papa's Holiday Lights Mix-Up! (Meet Ollie the Owl) — 16:9 STORY cartoon, ~8.1 min (2026-12-18, first long video of the day).
OLLIE THE OWL debuts (chocolate-brown owl, cream heart face, HUGE amber eyes, ear tufts, orange beak + feet, a mint striped
scarf; he can see in the dark and turns his head ALL the way round; catchphrase "Hoo-hoo-HOORAY!").
Setting: an American FRONT YARD on a snowy winter EVENING (the family house with a red door, a tall pine tree, a bare oak with
a hollow), a scrolling chase down a snowy street of houses with holiday lights, and a snow hill.
Story: Barsy brings a big box of holiday lights -> PLAN: untangle, ladder, roof, tree, plug in = GLOW -> "Hoo? Hoo?"
two big eyes blink in the oak hollow... "Who's that?!" OLLIE flies down, sees in the dark, turns his head all the way round
-> SONG 1 "Holiday Lights" -> COUNT 5 colors of bulbs -> TRY 1 the ladder walks like stilts, CRASH into the door
(WREATH PAPA) -> TRY 2 the inflatable snowman gets GIANT, BOING: Papa upside down in the snow -> call & response (TWINKLE,
say GLOW, freeze like a snowman) -> FROGGY hides in a present -> TRY 3 the big knot: Papa spins, gets wrapped up, Little
Star plugs in: LIGHT-UP PAPA (hook) ... POP! -> sub BONK -> TRY 4 the bendy pole flings Papa INTO the pine (TREE PAPA with
the star on his head) -> sad -> Ollie: untangle slowly, hold the ladder, hang one by one, THEN plug in -> SONG 2 "Ten Little
Lights" (count 1..10 on the roof) -> TWIST: Froggy rides the sled down the hill with the golden tree star, into the dark ->
CHASE (a neighbor's snowman BONK + carrot nose, an icy patch belly-slide, the mailbox DUCK, a snow pile HOP; Ollie's eyes
shine like flashlights) -> QUIZ "Who can see in the dark?" -> Ollie swoops and catches the sled rope -> the star goes on
top, 3-2-1 PLUG IN: the whole house glows -> reprise party in the falling snow -> outro.
Hook (first 5 s): LIGHT-UP PAPA -> "How did THIS happen?!" -> "Earlier that evening..."."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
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
OLX, OS = 1560, 0.41           # Ollie
GROUND = 830
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); TEAL = (20, 150, 145); PINK = (240, 100, 160); BROWN = (150, 95, 55); GOLD = (255, 200, 40)
SNOW = (236, 242, 255); SNOW2 = (200, 212, 240); PINE = (40, 130, 80); PINE2 = (28, 100, 62)
BULB = [(255, 70, 70), (70, 150, 255), (255, 215, 50), (80, 220, 110), (190, 110, 255), (255, 150, 60)]

mel = S.mel
SONG1 = [
    mel("Red and green and blue and gold,", "E4 G4 C5 C5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Shin ~y lights to beat the cold!", "D5 E5 F5 E5 D5 B4 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Hang them high and hang them low,", "C5 C5 E5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Hoo, hoo, Ol ~lie, watch them glow!", "F5 F5 E5 D5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Up the roof and round the tree,", "E4 G4 C5 C5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Lights for you and lights for me!", "D5 E5 F5 E5 D5 B4 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Blink, blink, blink, the night is bright,", "C5 C5 C5 E5 G5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Hol ~i ~day lights, what a sight!", "A5 G5 E5 D5 E5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One light, two lights, on the wire,", "C5 E5 D5 F5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Three and four go high ~er, high!", "E5 G5 F5 A5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Five lights, six lights, red and blue,", "C5 E5 D5 F5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, and yel ~low too!", "E5 G5 F5 A5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine lights blink ~ing in a row,", "G5 G5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("TEN lit ~tle lights! Now, GLOW, GLOW!", "C5 D5 E5 F5 G5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Slow and care ~ful, one by one,", "E5 E5 F5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Hang ~ing lights is so much fun!", "G5 E5 G5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Hoo, hoo, hoo ~ray for Ol ~lie!", "A5 G5 E5 D5 E5 D5 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 116, 112, 126
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 16.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 22.0), ("try2", 20.0), ("callresp", 14.0), ("froggy", 18.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 23.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 18.0), ("chase", 48.0),
         ("quiz", 15.0), ("land", 20.0), ("lightup", 17.0), ("cocoa", 15.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
PLUG_U, POP_U = 7.4, 16.0          # try3: Little Star plugs in / the lights pop
HOOK_BEAT, HOOK_U = "try3", PLUG_U + 0.9
SPEED = 450.0

DLG = [
    ("open", 1.0, "kid", "Papa, look! Lights!"), ("open", 4.6, "papa", "Let's light up our house!"), ("open", 8.6, "kid", "The BRIGHTEST house!"),
    ("plan", 0.6, "papa", "Lights on the roof..."), ("plan", 4.4, "kid", "...and on the tree!"), ("plan", 8.4, "star", "And a star on top!"),
    ("meet", 0.6, "kid", "What's that sound?"), ("meet", 2.8, "kid", "Who's that?!"), ("meet", 5.8, "ollie", "Hoo-hoo-HOORAY! I'm Ollie!"),
    ("meet", 9.4, "ollie", "I can see in the dark!"), ("meet", 13.2, "papa", "His head goes ALL the way round!"),
    ("count", 0.6, "ollie", "Count the colors with me!"), ("count", 9.0, "kid", "FIVE colors!"),
    ("try1", 0.6, "papa", "First, the ladder!"), ("try1", 4.8, "papa", "Whoa! It's WALKING!"), ("try1", 10.0, "kid", "Papa, look out!"),
    ("try1", 13.0, "ollie", "A wreath necklace!"), ("try1", 16.6, "papa", "Fa-la-la... ow."),
    ("try2", 0.6, "papa", "A big snowman! Pump, pump!"), ("try2", 4.4, "kid", "Papa, STOP! Too big!"), ("try2", 9.8, "ollie", "Papa is UPSIDE DOWN!"),
    ("try2", 12.6, "kid", "Wiggle, Papa, wiggle!"), ("try2", 16.6, "papa", "Brrr! Snow in my ears!"),
    ("callresp", 0.6, "ollie", "Can you TWINKLE like me?"), ("callresp", 4.6, "ollie", "Now say GLOW!"), ("callresp", 8.6, "kid", "Freeze like a snowman!"),
    ("froggy", 1.4, "kid", "Where is Froggy?"), ("froggy", 4.8, "papa", "Froggy? Froggy!"), ("froggy", 8.4, "ollie", "That present is hopping!"),
    ("froggy", 12.0, "frog", "Ribbit! I'm a present!"), ("froggy", 14.6, "kid", "Froggy was in the box!"),
    ("try3", 0.6, "papa", "This is ONE big knot!"), ("try3", 2.6, "papa", "I'll PULL it!"), ("try3", 5.6, "kid", "Papa is all tied up!"),
    ("try3", 10.0, "kid", "LIGHT-UP PAPA!"), ("try3", 13.0, "ollie", "So shiny! Hoo-hoo!"), ("try3", 17.6, "papa", "Uh-oh. They popped."),
    ("try4", 0.6, "papa", "The star goes on TOP!"), ("try4", 4.4, "kid", "Papa, use the pole!"), ("try4", 7.0, "papa", "It's bending..."),
    ("try4", 11.4, "star", "YOU are the star, Papa!"), ("try4", 14.4, "ollie", "Slide down slowly!"), ("try4", 17.0, "papa", "Pine needles... ow!"),
    ("sad", 1.0, "papa", "Our lights keep going wrong..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "ollie", "Slow and careful!"), ("lesson", 3.6, "ollie", "Untangle, hold, hang..."), ("lesson", 7.4, "ollie", "...THEN plug in!"),
    ("lesson", 11.4, "kid", "And help each other!"), ("lesson", 15.0, "papa", "Slow and careful!"), ("lesson", 18.6, "ollie", "Let's try! Hoo-hoo!"),
    ("twist", 0.6, "kid", "Now the star for the tree!"), ("twist", 3.4, "frog", "Ribbit! Wheee!"), ("twist", 6.0, "kid", "Froggy! The star!"),
    ("twist", 9.0, "papa", "He's sliding down the hill!"), ("twist", 11.4, "kid", "It's so dark!"), ("twist", 13.4, "ollie", "I can see in the dark! Follow me!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "ollie", "A snowman! Look out!"), ("chase", 12.6, "kid", "Papa has a carrot nose!"),
    ("chase", 18.6, "ollie", "Ice! Careful!"), ("chase", 24.6, "papa", "Wheee! On my tummy!"), ("chase", 28.6, "kid", "A mailbox! DUCK!"),
    ("chase", 34.6, "ollie", "Snow pile! HOP!"), ("chase", 40.4, "ollie", "Almost... too fast!"), ("chase", 44.4, "kid", "He's getting away!"),
    ("land", 0.8, "kid", "Go, Ollie, go!"), ("land", 2.4, "ollie", "Hoo-hoo! I see you!"), ("land", 5.2, "ollie", "Got the rope!"),
    ("land", 10.0, "frog", "Ribbit! I saved the star!"), ("land", 13.6, "papa", "Hooray for Ollie!"), ("land", 16.6, "kid", "Thank you, Ollie!"),
    ("lightup", 0.6, "ollie", "The star goes on top!"), ("lightup", 3.6, "kid", "Ready? 3, 2, 1..."), ("lightup", 10.2, "papa", "The BRIGHTEST house!"),
    ("lightup", 13.4, "ollie", "Hoo-hoo-HOORAY!"),
    ("cocoa", 0.6, "papa", "Hot cocoa for everyone!"), ("cocoa", 3.8, "kid", "With marshmallows!"), ("cocoa", 6.6, "ollie", "One, two, THREE!"),
    ("cocoa", 10.4, "frog", "Ribbit! Yum!"), ("cocoa", 12.4, "kid", "Cheers, friends!"),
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
def Tf(x, y, s, rot):
    ca, sa = math.cos(rot), math.sin(rot)
    return lambda px, py: (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)

def halo(sc, x, y, r, col):
    sc.glows.append((x, y, r, col))

def bulb(d, x, y, col, on=True, s=1.0, ang=0.0):
    """one holiday bulb hanging from (x, y) (the socket), pointing down (ang tilts it)."""
    T = Tf(x, y, s, ang)
    d.polygon([T(-6, 0), T(6, 0), T(6, 10), T(-6, 10)], fill=(40, 70, 50))
    c = col if on else tuple(int(v * 0.45 + 80) for v in col)
    pts = [T(0, 8)] + [T(11 * math.sin(a), 22 - 12 * math.cos(a)) for a in np.linspace(-math.pi * 0.85, math.pi * 0.85, 12)] + [T(0, 8)]
    d.polygon(pts, fill=c, outline=OUTL)
    if on: h = T(-3, 16); d.ellipse([h[0] - 3 * s, h[1] - 4 * s, h[0] + 3 * s, h[1] + 4 * s], fill=(255, 255, 255))

def wire_pts(p0, p1, sag=30, n=16):
    return [(p0[0] + (p1[0] - p0[0]) * q, p0[1] + (p1[1] - p0[1]) * q + sag * 4 * q * (1 - q)) for q in np.linspace(0, 1, n)]

def light_string(sc, d, path, n, on=True, lit=None, t=0.0, blink=0.0, s=1.0, cols=BULB, glow=True):
    """bulbs along a polyline path (list of points); lit = how many are on (None = all); blink > 0 = chase blinking."""
    d.line(path, fill=(30, 60, 40), width=max(2, int(5 * s)), joint="curve")
    seg = [math.hypot(path[i + 1][0] - path[i][0], path[i + 1][1] - path[i][1]) for i in range(len(path) - 1)]
    tot = sum(seg)
    if tot < 1 or n < 1: return
    for k in range(n):
        target = tot * (k + 0.5) / n; acc = 0.0; i = 0
        while i < len(seg) - 1 and acc + seg[i] < target: acc += seg[i]; i += 1
        q = (target - acc) / max(1e-6, seg[i]); x = path[i][0] + (path[i + 1][0] - path[i][0]) * q; y = path[i][1] + (path[i + 1][1] - path[i][1]) * q
        on_k = on and (lit is None or k < lit)
        if on_k and blink > 0: on_k = (int(t * 4 * blink) + k) % 3 != 0
        col = cols[k % len(cols)]
        bulb(d, x, y, col, on_k, s, 0.25 * math.sin(k * 1.7))
        if on_k and glow: halo(sc, x, y + 20 * s, 26 * s, col)

def knot(d, x, y, R, t, k=1.0):
    """the big tangled ball of lights (k = size 0..1)."""
    if k <= 0.05: return
    rnd = random.Random(7); R = R * k
    for j in range(9):
        a0 = rnd.uniform(0, 6.3); rr = R * rnd.uniform(0.5, 1.0); e = rnd.uniform(0.3, 1.0)
        pts = [(x + rr * math.cos(a0 + q) , y + rr * e * math.sin(a0 + q * 1.3)) for q in np.linspace(0, 2 * math.pi, 18)]
        d.line(pts, fill=OUTL, width=8); d.line(pts, fill=(40, 90, 55), width=4)
    for j in range(14):
        a = rnd.uniform(0, 6.3); rr = R * rnd.uniform(0.2, 0.95)
        bulb(d, x + rr * math.cos(a), y + rr * 0.8 * math.sin(a) - 10, BULB[j % 6], False, 0.9, rnd.uniform(-2, 2))

def wreath(d, x, y, r=62, t=0.0, lit=False, sc=None):
    if r < 6: return
    d.ellipse([x - r, y - r, x + r, y + r], fill=PINE, outline=OUTL, width=5)
    d.ellipse([x - r * 0.52, y - r * 0.52, x + r * 0.52, y + r * 0.52], fill=(170, 50, 50) if False else None, outline=OUTL, width=4)
    for k in range(12):
        a = k * 2 * math.pi / 12; px, py = x + r * 0.76 * math.cos(a), y + r * 0.76 * math.sin(a)
        d.ellipse([px - r * 0.22, py - r * 0.16, px + r * 0.22, py + r * 0.16], fill=PINE2 if k % 2 else (55, 150, 90))
    for k in range(6):
        a = k * 2 * math.pi / 6 + 0.3; px, py = x + r * 0.72 * math.cos(a), y + r * 0.72 * math.sin(a)
        c = BULB[k % 6] if lit and (int(t * 3) + k) % 2 else RED
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=c, outline=OUTL, width=2)
        if lit and sc is not None: halo(sc, px, py, 16, c)
    d.polygon([(x, y + r * 0.85), (x - r * 0.5, y + r * 0.6), (x - r * 0.45, y + r * 1.05)], fill=RED, outline=OUTL)
    d.polygon([(x, y + r * 0.85), (x + r * 0.5, y + r * 0.6), (x + r * 0.45, y + r * 1.05)], fill=RED, outline=OUTL)
    d.ellipse([x - 12, y + r * 0.85 - 12, x + 12, y + r * 0.85 + 12], fill=RED, outline=OUTL, width=3)

def wreath_hole(d, x, y, r=62):
    """the inside of the wreath is a hole: re-draw the door colour there."""
    d.ellipse([x - r * 0.5, y - r * 0.5, x + r * 0.5, y + r * 0.5], fill=DOOR)

def ladder(d, p0, p1, w=90, rungs=7):
    """ladder from foot p0 to top p1."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L * w / 2, dx / L * w / 2
    for sx in (-1, 1):
        a, b = (p0[0] + sx * nx, p0[1] + sx * ny), (p1[0] + sx * nx, p1[1] + sx * ny)
        d.line([a, b], fill=OUTL, width=20); d.line([a, b], fill=(225, 175, 90), width=11)
    for k in range(1, rungs + 1):
        q = k / (rungs + 1); cx, cy = p0[0] + dx * q, p0[1] + dy * q
        d.line([(cx - nx, cy - ny), (cx + nx, cy + ny)], fill=OUTL, width=14); d.line([(cx - nx, cy - ny), (cx + nx, cy + ny)], fill=(225, 175, 90), width=7)

def snowman(d, x, base, k=1.0, t=0.0, lit=False, sc=None, wob=0.0):
    """the inflatable snowman: k = 0 flat, 1 normal, ~1.9 GIANT."""
    if k < 0.08:
        d.ellipse([x - 120, base - 20, x + 120, base + 14], fill=(245, 248, 255), outline=OUTL, width=4); return
    s = k; tl = wob * 0.08 * math.sin(t * 9)
    T = Tf(x, base, s, tl)
    r1, r2 = 120, 84
    c1 = T(0, -r1); c2 = T(0, -2 * r1 - r2 + 30)
    for (c, r) in ((c1, r1), (c2, r2)):
        d.ellipse([c[0] - r * s, c[1] - r * s, c[0] + r * s, c[1] + r * s], fill=(250, 252, 255), outline=OUTL, width=max(3, int(5 * s)))
    for j in range(3):
        b = T(0, -r1 - 50 + 50 * j); d.ellipse([b[0] - 9 * s, b[1] - 9 * s, b[0] + 9 * s, b[1] + 9 * s], fill=OUTL)
    for sx in (-1, 1):
        e = T(sx * 30, -2 * r1 - r2 + 10); d.ellipse([e[0] - 10 * s, e[1] - 10 * s, e[0] + 10 * s, e[1] + 10 * s], fill=OUTL)
    n0 = T(0, -2 * r1 - r2 + 40); n1 = T(70, -2 * r1 - r2 + 50)
    d.polygon([T(0, -2 * r1 - r2 + 30), n1, T(0, -2 * r1 - r2 + 52)], fill=ORANGE, outline=OUTL)
    m = T(0, -2 * r1 - r2 + 62); d.arc([m[0] - 30 * s, m[1] - 20 * s, m[0] + 30 * s, m[1] + 14 * s], 20, 160, fill=OUTL, width=max(2, int(5 * s)))
    sc1, sc2 = T(-r2 - 4, -2 * r1 + 34), T(r2 + 4, -2 * r1 + 34)
    d.line([sc1, sc2], fill=OUTL, width=int(36 * s)); d.line([sc1, sc2], fill=RED, width=int(24 * s))
    hb = [T(-70, -2 * r1 - r2 * 2 + 50), T(70, -2 * r1 - r2 * 2 + 50), T(70, -2 * r1 - r2 * 2 + 30), T(-70, -2 * r1 - r2 * 2 + 30)]
    d.polygon(hb, fill=(40, 40, 50), outline=OUTL)
    ht = [T(-48, -2 * r1 - r2 * 2 + 32), T(48, -2 * r1 - r2 * 2 + 32), T(44, -2 * r1 - r2 * 2 - 50), T(-44, -2 * r1 - r2 * 2 - 50)]
    d.polygon(ht, fill=(40, 40, 50), outline=OUTL)
    if lit and sc is not None:
        for j in range(6): p = T(-110 + 44 * j, -40 - 20 * (j % 2)); halo(sc, p[0], p[1], 30, BULB[j % 6]); d.ellipse([p[0] - 9, p[1] - 9, p[0] + 9, p[1] + 9], fill=BULB[j % 6], outline=OUTL, width=2)

def pump(d, x, base, push=0.0):
    """a foot/hand air pump; push 0..1 = handle down."""
    d.rectangle([x - 26, base - 150, x + 26, base], fill=(70, 130, 220), outline=OUTL, width=4)
    d.rectangle([x - 60, base - 14, x + 60, base + 4], fill=(60, 60, 70), outline=OUTL, width=3)
    hy = base - 150 - 110 * (1 - push)
    d.line([(x, base - 150), (x, hy)], fill=OUTL, width=12); d.line([(x, base - 150), (x, hy)], fill=(200, 200, 210), width=6)
    d.line([(x - 60, hy), (x + 60, hy)], fill=OUTL, width=20); d.line([(x - 60, hy), (x + 60, hy)], fill=(230, 80, 80), width=12)

def hose(d, p0, p1):
    pts = wire_pts(p0, p1, 40, 12); d.line(pts, fill=OUTL, width=14, joint="curve"); d.line(pts, fill=(60, 60, 70), width=8, joint="curve")

def topper(d, x, y, r=50, t=0.0, glow=True, sc=None):
    B.star(d, x, y, r, GOLD)
    if glow and sc is not None: halo(sc, x, y, r * 1.4, (255, 230, 120))

def present(d, x, base, w=200, h=150, col=(70, 150, 235), rib=RED, wig=0.0, t=0.0, lid=0.0):
    a = wig * 0.12 * math.sin(t * 28); T = Tf(x, base - wig * 20 * abs(math.sin(t * 9)), 1.0, a)
    body = [T(-w / 2, 0), T(w / 2, 0), T(w / 2, -h), T(-w / 2, -h)]
    d.polygon(body, fill=col, outline=OUTL); d.line(body + body[:1], fill=OUTL, width=5)
    d.polygon([T(-14, 0), T(14, 0), T(14, -h), T(-14, -h)], fill=rib)
    ly = -h - 200 * lid; lr = 0.6 * lid
    L = Tf(T(0, ly)[0], T(0, ly)[1], 1.0, a + lr)
    lidp = [L(-w / 2 - 12, 0), L(w / 2 + 12, 0), L(w / 2 + 12, -36), L(-w / 2 - 12, -36)]
    d.polygon(lidp, fill=col, outline=OUTL); d.line(lidp + lidp[:1], fill=OUTL, width=5)
    d.polygon([L(-14, 0), L(14, 0), L(14, -36), L(-14, -36)], fill=rib)
    bow(d, L(0, -40)[0], L(0, -40)[1], 1.0, rib)

def bow(d, x, y, s=1.0, col=RED):
    for sx in (-1, 1): d.polygon([(x, y), (x + sx * 50 * s, y - 34 * s), (x + sx * 50 * s, y + 20 * s)], fill=col, outline=OUTL)
    d.ellipse([x - 14 * s, y - 14 * s, x + 14 * s, y + 14 * s], fill=col, outline=OUTL, width=3)

def sled(d, x, base, rot=0.0, s=1.0):
    T = Tf(x, base, s, rot)
    run = [T(-150, -10), T(140, -10), T(170, -40), T(185, -70)]
    d.line(run, fill=OUTL, width=int(16 * s), joint="curve"); d.line(run, fill=(170, 170, 185), width=int(8 * s), joint="curve")
    for k in (-90, 60): d.line([T(k, -10), T(k, -40)], fill=OUTL, width=int(10 * s))
    top = [T(-170, -40), T(150, -40), T(150, -64), T(-170, -64)]
    d.polygon(top, fill=(215, 55, 55), outline=OUTL); d.line(top + top[:1], fill=OUTL, width=max(2, int(5 * s)))
    return T(-160, -50)

def pole(d, base, top, bend=0.0):
    """a long bendy pole from base (on the ground) to top; bend pushes the middle sideways."""
    pts = [(base[0] + (top[0] - base[0]) * q + bend * 4 * q * (1 - q), base[1] + (top[1] - base[1]) * q) for q in np.linspace(0, 1, 14)]
    d.line(pts, fill=OUTL, width=20, joint="curve"); d.line(pts, fill=(250, 250, 250), width=11, joint="curve")
    for k in range(1, 13, 2): d.line([pts[k], pts[k + 1]], fill=RED, width=11)
    return pts[-1]

def plug(d, x, y, s=1.0):
    d.rectangle([x - 20 * s, y - 16 * s, x + 20 * s, y + 16 * s], fill=(245, 245, 245), outline=OUTL, width=3)
    for sx in (-1, 1): d.rectangle([x + sx * 8 * s - 3, y - 30 * s, x + sx * 8 * s + 3, y - 16 * s], fill=(200, 200, 200), outline=OUTL)

def heart(d, x, y, r, col=RED):
    d.ellipse([x - r, y - r, x, y], fill=col, outline=OUTL, width=3); d.ellipse([x, y - r, x + r, y], fill=col, outline=OUTL, width=3)
    d.polygon([(x - r + 2, y - r * 0.35), (x + r - 2, y - r * 0.35), (x, y + r * 0.9)], fill=col)

def smoke(d, x, y, tt, n=5):
    for k in range(n):
        q = clamp(tt * 0.8 - 0.1 * k); r = 20 + 40 * q
        if q <= 0 or q >= 1: continue
        px, py = x + 50 * math.sin(k * 2.1) * q, y - 160 * q - 30 * k
        d.ellipse([px - r, py - r, px + r, py + r], fill=(185, 185, 195), outline=(120, 120, 130), width=3)

def flakes(d, t, n=46, seed_=3, y0=0, y1=1080, s=1.0):
    rnd = random.Random(seed_)
    for k in range(n):
        x0 = rnd.uniform(0, W); sp = rnd.uniform(40, 90); r = rnd.uniform(4, 9) * s; ph = rnd.uniform(0, 1)
        y = y0 + ((ph * (y1 - y0) + sp * t) % (y1 - y0)); x = x0 + 30 * math.sin(t * 0.8 + k)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255))

def snow_pile(d, x, base, w=340, h=150):
    d.chord([x - w / 2, base - h, x + w / 2, base + h * 0.6], 180, 360, fill=SNOW, outline=OUTL, width=5)
    d.chord([x - w * 0.3, base - h * 0.75, x + w * 0.1, base - h * 0.2], 180, 360, fill=(250, 252, 255))

def carrot(d, x, y, s=1.0, mirror=False):
    sx = -1 if mirror else 1
    d.polygon([(x, y - 14 * s), (x + sx * 90 * s, y), (x, y + 14 * s)], fill=ORANGE, outline=OUTL)
    for k in range(2): d.line([(x + sx * (20 + 25 * k) * s, y - 8 * s), (x + sx * (26 + 25 * k) * s, y + 6 * s)], fill=(200, 100, 30), width=3)

def mailbox(d, x, base, flag=0.0):
    d.rectangle([x - 12, base - 230, x + 12, base], fill=(130, 90, 60), outline=OUTL, width=3)
    d.rounded_rectangle([x - 90, base - 330, x + 90, base - 230], radius=40, fill=(70, 110, 200), outline=OUTL, width=5)
    d.rectangle([x + 70, base - 330 - 50 * flag, x + 80, base - 270], fill=RED, outline=OUTL)
    d.chord([x - 90, base - 350, x + 90, base - 300], 180, 360, fill=SNOW, outline=OUTL, width=3)

def icepatch(d, x, base, w=420):
    d.ellipse([x - w / 2, base - 26, x + w / 2, base + 26], fill=(170, 220, 250), outline=(90, 150, 210), width=4)
    for k in range(3): d.line([(x - w / 3 + 90 * k, base - 8), (x - w / 3 + 90 * k + 50, base + 4)], fill=(255, 255, 255), width=5)

def beams(img, x, y, tx, ty, w=150, a=80):
    """Ollie's eyes shine like two flashlights from (x, y) to (tx, ty)."""
    m = Image.new("L", (W, H), 0); md = ImageDraw.Draw(m)
    dx, dy = tx - x, ty - y; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
    md.polygon([(x + nx * 12, y + ny * 12), (x - nx * 12, y - ny * 12), (tx - nx * w, ty - ny * w), (tx + nx * w, ty + ny * w)], fill=a)
    md.ellipse([tx - w, ty - w * 0.8, tx + w, ty + w * 0.8], fill=a)
    m = m.filter(ImageFilter.GaussianBlur(14))
    img.paste((255, 240, 160), (0, 0), m)
    return img

# ---------------- backgrounds ----------------
DOOR = (190, 60, 60)
DOORX, WRX, WRY = 560, 560, 650
OUTX, OUTY = 735, 770                     # the outlet on the house wall
PINEX, PINEB, PINET = 1300, 862, 250      # the pine tree: x, base, top
OAKX, HOLX, HOLY = 1765, 1765, 470        # the oak and Ollie's hollow
EAVE = [(10, 404), (750, 404)]
def roof_path(): return wire_pts(EAVE[0], EAVE[1], 26, 20)
def sky_night(img, d, seed_=2):
    rnd = random.Random(seed_)
    for k in range(70):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 600); r = rnd.choice((2, 3, 3, 4))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 220))
    for k in range(6):
        x, y = rnd.uniform(200, W - 200), rnd.uniform(40, 400); B.star(d, x, y, 12, (255, 240, 170))
def moon(d, x, y, r=62):
    d.ellipse([x - r - 18, y - r - 18, x + r + 18, y + r + 18], fill=(70, 70, 140))
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 248, 210), outline=OUTL, width=4)
    for (dx, dy, rr) in ((-20, -10, 14), (18, 20, 10), (10, -28, 8)): d.ellipse([x + dx - rr, y + dy - rr, x + dx + rr, y + dy + rr], fill=(240, 228, 180))
def pine(d, x, base, top, tiers=(0, 1, 2, 3), lit=False, t=0.0, sc=None):
    h = base - top; n = 4
    d.rectangle([x - 26, base - 60, x + 26, base + 6], fill=(120, 80, 50), outline=OUTL, width=4)
    for i in tiers:
        q0 = i / n; yb = base - 50 - (h - 50) * q0 * 0.92; yt = yb - (h - 50) * 0.42; wdt = 230 * (1 - 0.2 * i)
        pts = [(x - wdt, yb), (x + wdt, yb), (x, yt)]
        d.polygon(pts, fill=PINE, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=5)
        for j in range(5):
            px = x - wdt + wdt * 2 * (j + 0.5) / 5; d.chord([px - 40, yb - 22, px + 40, yb + 18], 180, 360, fill=SNOW)
        if lit and sc is not None:
            for j in range(5):
                q = (j + 0.5) / 5; px = x - wdt * 0.85 + wdt * 1.7 * q; py = yb - 34 - 30 * math.sin(math.pi * q)
                c = BULB[(j + i) % 6]; on = (int(t * 3) + j + i) % 4 != 0
                d.ellipse([px - 10, py - 10, px + 10, py + 10], fill=c if on else tuple(int(v * 0.5 + 60) for v in c), outline=OUTL, width=2)
                if on: halo(sc, px, py, 22, c)
def oak(d, x, base):
    d.polygon([(x - 70, base), (x - 46, 300), (x + 46, 300), (x + 70, base)], fill=(110, 80, 60), outline=OUTL)
    d.line([(x - 70, base), (x - 46, 300)], fill=OUTL, width=6); d.line([(x + 70, base), (x + 46, 300)], fill=OUTL, width=6)
    for (a, b, w_) in (((x - 30, 330), (x - 230, 150), 34), ((x + 30, 320), (x + 200, 120), 34), ((x - 120, 240), (x - 170, 90), 18), ((x + 120, 220), (x + 260, 260), 18), ((x, 310), (x + 20, 60), 30)):
        d.line([a, b], fill=OUTL, width=w_ + 10); d.line([a, b], fill=(110, 80, 60), width=w_)
        d.line([(b[0] - 20, b[1] - 6), (a[0] - 10, a[1] - 20)], fill=SNOW, width=8)
    d.ellipse([HOLX - 58, HOLY - 72, HOLX + 58, HOLY + 72], fill=(45, 30, 30), outline=OUTL, width=6)
def house(d, lit_win=True):
    d.rectangle([-40, 400, 760, GROUND], fill=(150, 160, 205), outline=OUTL, width=6)
    for k in range(1, 13): d.line([(-36, 400 + 34 * k), (756, 400 + 34 * k)], fill=(135, 145, 190), width=2)
    d.polygon([(-90, 404), (810, 404), (360, 200)], fill=(85, 78, 115), outline=OUTL)
    d.line([(-90, 404), (360, 200), (810, 404)], fill=SNOW, width=18); d.line([(-90, 404), (360, 200), (810, 404)], fill=OUTL, width=4)
    for wx in (150, 330):
        d.rectangle([wx - 62, 470, wx + 62, 590], fill=(255, 215, 120) if lit_win else (90, 100, 150), outline=(255, 255, 255), width=10)
        d.line([(wx, 474), (wx, 586)], fill=(255, 255, 255), width=6); d.line([(wx - 58, 530), (wx + 58, 530)], fill=(255, 255, 255), width=6)
        d.rectangle([wx - 72, 590, wx + 72, 606], fill=SNOW, outline=OUTL, width=3)
    d.rectangle([DOORX - 80, 570, DOORX + 80, GROUND], fill=DOOR, outline=OUTL, width=6)
    d.ellipse([DOORX + 44, 700, DOORX + 60, 716], fill=GOLD, outline=OUTL, width=2)
    d.rectangle([OUTX - 18, OUTY - 26, OUTX + 18, OUTY + 26], fill=(245, 245, 245), outline=OUTL, width=3)
    for sx in (-1, 1): d.rectangle([OUTX + sx * 7 - 2, OUTY - 8, OUTX + sx * 7 + 2, OUTY + 4], fill=OUTL)
def snow_ground(d, y=GROUND):
    d.rectangle([0, y, W, H], fill=SNOW); d.line([(0, y), (W, y)], fill=OUTL, width=5)
    for k in range(9): d.arc([k * 230 - 60, y + 40 + 30 * (k % 3), k * 230 + 180, y + 110 + 30 * (k % 3)], 200, 340, fill=SNOW2, width=5)
def make_yard():
    img = B.gradient(W, H, (22, 32, 88), (125, 98, 178)).convert("RGB"); d = ImageDraw.Draw(img); sky_night(img, d); moon(d, 1080, 130)
    d.ellipse([700, 700, 2300, 960], fill=(215, 225, 248), outline=OUTL, width=4)
    oak(d, OAKX, GROUND + 10)
    house(d)
    snow_ground(d)
    d.line([(OUTX, OUTY + 26), (OUTX, GROUND + 4)], fill=OUTL, width=6)
    return img
YARD = make_yard()
HOUSE_COLS = [((250, 215, 120), (190, 80, 70)), ((240, 170, 190), (110, 100, 140)), ((170, 220, 170), (200, 90, 70)), ((250, 245, 235), (80, 120, 190))]
def street_house(d, x, base, w, h, col, roof, i):
    d.rectangle([x - w / 2, base - h, x + w / 2, base], fill=tuple(int(v * 0.75) for v in col), outline=OUTL, width=5)
    d.polygon([(x - w / 2 - 30, base - h), (x + w / 2 + 30, base - h), (x, base - h - w * 0.45)], fill=roof, outline=OUTL)
    d.line([(x - w / 2 - 30, base - h), (x, base - h - w * 0.45), (x + w / 2 + 30, base - h)], fill=SNOW, width=12)
    for wx in (x - w * 0.25, x + w * 0.25):
        d.rectangle([wx - 40, base - h * 0.7 - 40, wx + 40, base - h * 0.7 + 40], fill=(255, 215, 120), outline=(255, 255, 255), width=8)
    path = wire_pts((x - w / 2 - 20, base - h + 4), (x + w / 2 + 20, base - h + 4), 20, 12)
    d.line(path, fill=(30, 60, 40), width=4)
    for k in range(9):
        q = (k + 0.5) / 9; px = x - w / 2 - 20 + (w + 40) * q; py = base - h + 4 + 20 * 4 * q * (1 - q)
        c = BULB[(k + i) % 6]; d.ellipse([px - 16, py + 2, px + 16, py + 34], fill=tuple(int(v * 0.5 + 127) for v in c))
        d.ellipse([px - 8, py + 6, px + 8, py + 28], fill=c, outline=OUTL, width=2)
def lamp_post(d, x, base):
    d.ellipse([x - 70, base - 470, x + 70, base - 330], fill=(120, 110, 150))
    d.rectangle([x - 8, base - 400, x + 8, base], fill=(60, 60, 80), outline=OUTL, width=3)
    d.ellipse([x - 34, base - 440, x + 34, base - 372], fill=(255, 235, 150), outline=OUTL, width=4)
TILE_KIND = ["houses", "trees", "houses", "lamps", "houses", "trees"]
def make_tile(kind, i):
    img = B.gradient(W, H, (22, 32, 88), (125, 98, 178)).convert("RGB"); d = ImageDraw.Draw(img); sky_night(img, d, 10 + i)
    d.ellipse([-300, 600, 1200, 900], fill=(215, 225, 248), outline=OUTL, width=4); d.ellipse([900, 620, 2300, 900], fill=(205, 218, 245), outline=OUTL, width=4)
    if kind == "houses":
        for k, x in enumerate((330, 960, 1590)):
            c, r = HOUSE_COLS[(k + i) % 4]; street_house(d, x, 810, 380, 300, c, r, k + i)
    elif kind == "trees":
        for k, x in enumerate((300, 960, 1600)): pine(d, x, 830, 330 + 60 * (k % 2))
    else:
        for k, x in enumerate((250, 900, 1550)): lamp_post(d, x, 830)
        for k, x in enumerate((580, 1230)): pine(d, x, 830, 420)
    snow_ground(d)
    d.rectangle([0, 905, W, 1000], fill=(205, 215, 235)); d.line([(0, 905), (W, 905)], fill=OUTL, width=4); d.line([(0, 1000), (W, 1000)], fill=OUTL, width=4)
    for k in range(10): d.line([(k * 200 + 100, 905), (k * 200 + 100, 1000)], fill=(180, 190, 215), width=4)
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
LBX = 1200                          # the soft snow pile at the bottom of the hill
def make_hill():
    img = make_tile("trees", 1).copy(); d = ImageDraw.Draw(img)
    return img
HILL = make_hill()
CNT_X = [880, 1000, 1120, 1240, 1360]
ROOF_N = 10

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def hoot(mix, st, amp=0.22, n=2): S.ollie_hoot_sfx(mix, st, amp, n)
def flap(mix, st, n=3, amp=0.18): S.ollie_flap_sfx(mix, st, n, amp)
def bonk(mix, st, amp=0.7): S.hit(mix, st, amp); mix.thud(st, amp * 0.7); mix.boing(st + 0.05, amp * 0.5)
def chimes(mix, st, amp=0.12): mix.chime(st, (1046.5, 1318.5, 1568.0, 2093.0), amp)
def jingle(mix, st, n=6, amp=0.06):
    for k in range(n): mix.tone(st + k * 0.11, 2200 + 300 * (k % 3), 0.06, amp, "glock")
def zap(mix, st, amp=0.25): mix.add(st, S.whistle_slide(1800, 200, 0.25, amp * 0.5)); mix.add(st, S.whoosh(0.25, amp, False, seed=int(st * 5) % 70))
def pshh(mix, st, dur=0.5, amp=0.2): mix.add(st, S.whoosh(dur, amp, False, seed=int(st * 11) % 90))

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
    ST.bed(mix, T, T + 12, "happy", 0.34, 116); jingle(mix, T + 0.3, 8, 0.07)
    for k in range(3): mix.tone(T + 3.0 + k * 0.2, NOTE[["C5", "E5", "G5"][k]], 0.12, 0.08, "toy")
    mix.pop(T + 8.6, 0.5); chimes(mix, T + 8.8, 0.14); mix.add(T + 9.4, B.word_wow(), 0.9, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 100)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12); jingle(mix, T + 10.2)
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 4.4, "sneaky", 0.4)
    hoot(mix, T + 0.8, 0.22); hoot(mix, T + 2.4, 0.24)
    flap(mix, T + 4.4, 4, 0.2); chimes(mix, T + 5.6, 0.12)
    ST.bed(mix, T + 5.4, T + 16, "happy", 0.34, 118); mix.add(T + 7.4, B.word_yay(), 0.9, mouth="kid")
    mix.add(T + 9.6, S.whistle_slide(600, 1400, 0.5, 0.08))
    for k in range(8): mix.tone(T + 11.6 + k * 0.2, 400 + 60 * k, 0.08, 0.08, "wood")
    mix.add(T + 13.4, S.whistle_slide(300, 900, 0.3, 0.1)); mix.add(T + 14.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["ollie"] * 2 + ["all"] * 4, chords=("C", "Am", "F", "G"))
    for L in L1:
        if L["li"] == 3: hoot(mix, L["t0"] + 3.4, 0.14)
        if L["li"] == 6:
            for k in range(3): jingle(mix, L["t0"] + 0.1 + k * 0.5, 3, 0.05)
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k, st in enumerate(COUNT_C): flap(mix, T + st - 0.6, 2, 0.08); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.2)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + LAD_U, "happy", 0.34, 120); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(5): mix.tone(T + 2.4 + k * 0.4, 300 + 40 * k, 0.1, 0.12, "wood")
    ST.bed(mix, T + LAD_U, T + CRASH_U, "chase", 0.34)
    for k in range(int((CRASH_U - LAD_U) / 0.45)): mix.thud(T + LAD_U + k * 0.45, 0.25); mix.tone(T + LAD_U + k * 0.45, 220, 0.1, 0.1, "wood")
    mix.add(T + 4.8, whoa(), 0.8, mouth="papa")
    S.hit(mix, T + CRASH_U, 0.8); mix.thud(T + CRASH_U, 0.6); jingle(mix, T + CRASH_U + 0.1, 8, 0.07)
    for k in range(6): mix.tone(T + CRASH_U + 0.5 + k * 0.15, 1800 - 100 * k, 0.08, 0.05, "glock")
    ST.bed(mix, T + CRASH_U + 1.0, T + 22, "happy", 0.3, 120); mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 16.8 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + BOING_U, "happy", 0.32, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(int((BOING_U - 1.6) / 0.8)): pshh(mix, T + 1.6 + k * 0.8, 0.35, 0.16)
    mix.riser(T + 3.6, BOING_U - 3.6, 0.12)
    mix.boing(T + BOING_U, 0.9); S.hit(mix, T + BOING_U, 0.6); mix.add(T + BOING_U + 0.1, S.whistle_slide(500, 1500, 0.6, 0.12))
    mix.add(T + BOING_U + 0.2, whoa(5), 0.8, mouth="papa"); mix.thud(T + FLUMP_U, 0.7); mix.add(T + FLUMP_U, S.whoosh(0.5, 0.3, False))
    ST.bed(mix, T + FLUMP_U + 0.4, T + 20, "happy", 0.3, 118); mix.add(T + 10.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(6): mix.tone(T + 12.6 + k * 0.3, NOTE[["C5", "E5"][k % 2]], 0.1, 0.07, "pluck")
    mix.pop(T + OUT_U, 0.6); mix.boing(T + OUT_U, 0.4); pshh(mix, T + 17.4, 1.2, 0.2)
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.36, 120); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(6): jingle(mix, T + 1.6 + k * 0.5, 2, 0.05)
    mix.add(T + 5.6, B.word_yay(), 1.0, mouth="kid"); mix.riser(T + 5.4, 1.2, 0.1)
    mix.tone(T + 9.6, 880, 0.12, 0.15, "toy"); mix.gong(T + 9.6, 0.15)
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 18, "sneaky", 0.34, 104); mix.boing(T + 0.8, 0.4); mix.pop(T + 1.6, 0.3)
    for k in range(4): mix.tone(T + 3.0 + k * 0.4, 500 + 80 * k, 0.08, 0.06, "wood")
    for k in range(6): mix.tone(T + 8.6 + k * 0.4, 300 + 30 * k, 0.08, 0.12, "wood"); mix.thud(T + 8.6 + k * 0.4, 0.12)
    mix.pop(T + 11.6, 0.6); chimes(mix, T + 11.8, 0.12); mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + PULL_U, "sneaky", 0.36, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(4): mix.tone(T + PULL_U + k * 0.35, 200 + 30 * k, 0.15, 0.15, "wood")
    mix.add(T + 3.2, whoa(2), 0.6, mouth="papa")
    mix.add(T + SPIN_U, S.whistle_slide(300, 1200, WRAP_U - SPIN_U, 0.14))
    for k in range(int((WRAP_U - SPIN_U) / 0.12)): mix.add(T + SPIN_U + k * 0.12, S.whoosh(0.1, 0.12, seed=k))
    mix.thud(T + WRAP_U, 0.4); jingle(mix, T + WRAP_U, 6, 0.06)
    mix.tone(T + PLUG_U - 0.2, 600, 0.08, 0.15, "wood"); mix.pop(T + PLUG_U, 0.4)
    S.hit(mix, T + PLUG_U, 0.7); chimes(mix, T + PLUG_U + 0.1, 0.16); mix.add(T + PLUG_U, S.whistle_slide(400, 1800, 0.5, 0.12))
    ST.bed(mix, T + PLUG_U + 0.4, T + POP_U, "party", 0.32, 124)
    for k in range(int((POP_U - PLUG_U) / 0.25)): mix.tone(T + PLUG_U + 0.5 + k * 0.25, 1500 + 200 * (k % 4), 0.05, 0.035, "glock")
    mix.add(T + 10.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); hoot(mix, T + 14.4, 0.18)
    mix.riser(T + POP_U - 1.6, 1.6, 0.14); mix.pop(T + POP_U, 1.0); S.hit(mix, T + POP_U, 0.6); zap(mix, T + POP_U + 0.05, 0.3)
    ST.bed(mix, T + POP_U + 0.6, T + 22, "sad", 0.26, 90)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 19, "happy", 0.32, 116); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.add(T + THROW_U, S.whistle_slide(500, 1400, 0.7, 0.12)); mix.add(T + THROW_U + 0.7, S.whistle_slide(1400, 500, 0.6, 0.12)); bonk(mix, T + STARBONK_U, 0.6)
    for k in range(int((FLING_U - BEND_U) / 0.3)): mix.tone(T + BEND_U + k * 0.3, 200 + 40 * k, 0.12, 0.12, "wood")
    mix.boing(T + FLING_U, 1.0); mix.add(T + FLING_U, S.whistle_slide(400, 1700, 1.0, 0.14)); mix.add(T + FLING_U + 0.2, whoa(7), 0.8, mouth="papa")
    mix.thud(T + TREE_U, 0.6); jingle(mix, T + TREE_U, 8, 0.06); chimes(mix, T + TREE_U + 0.4, 0.12)
    mix.add(T + 12.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); flap(mix, T + 13.8, 3, 0.15)
    mix.add(T + SLIDE_U, S.whistle_slide(1200, 300, 1.6, 0.12)); mix.thud(T + SLIDE_U + 1.8, 0.5); mix.boing(T + SLIDE_U + 1.8, 0.4)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    for k in range(3): mix.pop(T + 11.6 + k * 0.5, 0.2)
    hoot(mix, T + 19.6, 0.18)
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["ollie"] * 2 + ["all"] * 6, chords=("F", "C", "G", "C"))
    for k, ht in enumerate(ROOF_T): mix.pop(ht, 0.2); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    chimes(mix, ROOF_T[-1] + 0.2, 0.14)
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + SLED_U, "happy", 0.32, 120)
    mix.boing(T + 2.4, 0.5); mix.pop(T + 3.0, 0.3); jingle(mix, T + 3.0, 4)
    mix.add(T + SLED_U, S.whistle_slide(1200, 400, 2.4, 0.12)); mix.add(T + SLED_U, S.whoosh(2.0, 0.35, True, seed=12))
    ST.bed(mix, T + SLED_U + 0.4, T + 10.6, "chase", 0.36)
    mix.add(T + 10.6, S.whistle_slide(900, 200, 0.8, 0.1)); ST.bed(mix, T + 10.8, T + 13.4, "sneaky", 0.36)
    hoot(mix, T + 13.4, 0.24); mix.add(T + 14.6, S.whistle_slide(500, 1500, 0.4, 0.1))
    ST.bed(mix, T + 14.6, T + 18, "chase", 0.4)
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 48, "chase", 0.42)
    for k in range(int(48 / 0.3)): mix.thud(T + k * 0.3, 0.04)
    for k in range(int(48 / 2.4)): flap(mix, T + k * 2.4, 2, 0.05)
    su = SNOWMAN_U + PAPA_LAG; bonk(mix, T + su, 0.7); mix.add(T + su + 0.3, S.whistle_slide(900, 1400, 0.3, 0.08))
    iu = ICE_U + PAPA_LAG; mix.add(T + iu, S.whistle_slide(1300, 500, 2.4, 0.12)); mix.add(T + iu + 0.2, whoa(9), 0.7, mouth="papa")
    mu = MAIL_U + PAPA_LAG; mix.add(T + mu - 0.2, S.whoosh(0.4, 0.25)); mix.tone(T + mu + 0.1, 700, 0.1, 0.1, "wood")
    pu = PILE_U + PAPA_LAG; mix.boing(T + pu + 0.2, 0.7)
    flap(mix, T + 40.4, 4, 0.2); mix.add(T + 41.6, S.whistle_slide(1400, 400, 0.9, 0.12))
    mix.riser(T + 44.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
@a
def A_land(mix, T):
    ST.bed(mix, T, T + GRAB_U, "chase", 0.4)
    hoot(mix, T + 1.4, 0.22); flap(mix, T + ZIP_U - 0.3, 4, 0.25); mix.add(T + ZIP_U, S.whistle_slide(400, 1700, 0.9, 0.14))
    mix.pop(T + GRAB_U, 0.5); chimes(mix, T + GRAB_U + 0.2, 0.12)
    ST.bed(mix, T + GRAB_U + 0.4, T + 20, "calm", 0.34, 100); mix.add(T + GRAB_U + 0.6, S.whistle_slide(1200, 500, STOP_U - GRAB_U - 0.6, 0.05))
    mix.add(T + STOP_U, S.whoosh(0.5, 0.25)); mix.pop(T + STOP_U, 0.6); mix.chime(T + STOP_U + 0.2, (1318.5, 1568.0, 2093.0), 0.12)
    ST.bed(mix, T + 11.0, T + 20, "happy", 0.3, 120)
    mix.add(T + 14.0, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 17.0, (1318.5, 1568.0, 2093.0), 0.1)
@a
def A_lightup(mix, T):
    ST.bed(mix, T, T + 4.0, "calm", 0.3, 100); flap(mix, T + 0.6, 4, 0.15); chimes(mix, T + 2.8, 0.12)
    for k in range(3): mix.tone(T + 4.4 + k * 0.9, 880, 0.25, 0.16, "toy")
    mix.riser(T + 4.4, 2.8, 0.14)
    mix.pop(T + GLOW_U, 0.6); S.hit(mix, T + GLOW_U, 0.5); mix.add(T + GLOW_U, S.whistle_slide(300, 2000, 0.8, 0.14)); chimes(mix, T + GLOW_U + 0.2, 0.18)
    jingle(mix, T + GLOW_U + 0.4, 10, 0.07)
    ST.bed(mix, T + GLOW_U + 0.4, T + 17, "happy", 0.36, 120); mix.add(T + GLOW_U + 1.0, B.word_wow(), 1.0, mouth="kid")
    hoot(mix, T + 14.6, 0.2, 3)
@a
def A_cocoa(mix, T):
    ST.bed(mix, T, T + 15, "calm", 0.34, 100); chimes(mix, T + 0.4, 0.1)
    for k, st in enumerate(MALLOW_T): mix.pop(T + st, 0.4); mix.tone(T + st, NOTE[["C5", "E5", "G5"][k]], 0.2, 0.1, "glock")
    mix.add(T + 10.0, B.word_yay(), 0.9, mouth="kid")
    for k in range(3): mix.tone(T + 12.8 + k * 0.06, 2600 + 200 * k, 0.15, 0.07, "glock")
    chimes(mix, T + 13.0, 0.12)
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
def owl_hover(t): return FL - 260 + 18 * math.sin(t * 2.4)
def cast(sc, papa=True, kid=True, frog=True, star=True, owl=None):
    t = sc.t; br = math.sin(t * 2.2)
    if owl is None: owl = sc.te >= TL["meet"] + 5.0
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 620 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if owl: sc.actor("ollie", "ollie", OLX, FL, OS, z=3, arm=30 + 8 * br, arm_l=-30, look=(-14, 4), mirror=True)

def hop(u, f=8, amp=40): return FL - abs(math.sin(u * f)) * amp
def hand(a, left=False):
    ang = math.radians(a.get("arm_l" if left else "arm", -28 if left else 25)); sh = (245, 625) if left else (455, 625)
    ln = 130 if left else 140
    lx, ly = sh[0] + ln * math.sin(ang), sh[1] + ln * math.cos(ang)
    if a.get("mirror"): lx = 700 - lx
    return a["x"] - 350 * a["s"] + lx * a["s"], a["feet"] - 900 * a["s"] + ly * a["s"]
def papa_top(a): return a["x"], B.head_y(a["s"], a["feet"]) - 230 * a["s"]
def papa_neck(a): return a["x"], B.head_y(a["s"], a["feet"]) + 175 * a["s"]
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
def owl_eyes(a):
    hx, hy = S.ollie_head(a["x"], a["feet"], a["s"]); return hx, hy - 15 * a["s"]

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, owl=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    P.update(x=860, look=(-20, 10))
    if u < 4.4:
        Kd.update(x=BX + 260 * ease(clamp((u - 0.4) / 1.6)), feet=hop(u, 9, 18) if 0.4 < u < 2.0 else FL, arm=110, arm_l=-110, look=(20, 10))
    else:
        Kd.update(x=560, arm=110 if u < 8.4 else 170, arm_l=-110 if u < 8.4 else -170, look=(20, -10), laugh=u > 8.6, feet=hop(u, 7, 40) if u > 8.6 else FL)
    hx, hy = hand(Kd)
    if u < 8.4:
        def box(img, d):
            bx_, by_ = Kd["x"] + 10, hy + 40
            d.rectangle([bx_ - 110, by_ - 90, bx_ + 110, by_ + 60], fill=(210, 160, 100), outline=OUTL, width=5)
            d.line([(bx_ - 110, by_ - 60), (bx_ + 110, by_ - 60)], fill=OUTL, width=4)
            B.big_text(d, (bx_, by_ + 4), "LIGHTS", 40, RED, 1.0)
            knot(d, bx_, by_ - 100, 60, t, 1.0)
        sc.over.append(box)
    else: sc.under.append(lambda img, d: knot(d, 760, FL - 40, 70, t, 1.0))
    if 1.0 < u < 2.4: sc.word("LIGHTS!", Kd["x"] + 40, 300, 80, YEL, u - 1.0)
    if u > 8.6:
        def th(img, d):
            k = pop(u - 8.6, 0.4)
            if k <= 0.05: return
            cx, cy = 1320, 330
            for (dx, dy, r) in ((-150, 0, 120), (0, -40, 140), (150, 0, 120), (0, 50, 120)): d.ellipse([cx + (dx - r) * k, cy + (dy - r) * k, cx + (dx + r) * k, cy + (dy + r) * k], fill=(255, 255, 255), outline=OUTL, width=5)
            for (dx, dy, r) in ((-200, 0, 120), (-40, -60, 140), (160, -10, 130), (0, 80, 120)): pass
            d.rectangle([cx - 110 * k, cy - 30 * k, cx + 110 * k, cy + 90 * k], fill=(150, 160, 205), outline=OUTL, width=4)
            d.polygon([(cx - 140 * k, cy - 30 * k), (cx + 140 * k, cy - 30 * k), (cx, cy - 130 * k)], fill=(85, 78, 115), outline=OUTL)
            for j in range(9): q = j / 8; c = BULB[(j + int(t * 4)) % 6]; d.ellipse([cx - 140 * k + 280 * k * q - 10 * k, cy - 30 * k - 10 * k - 100 * k * (1 - abs(2 * q - 1)), cx - 140 * k + 280 * k * q + 10 * k, cy - 30 * k + 10 * k - 100 * k * (1 - abs(2 * q - 1))], fill=c, outline=OUTL)
            for j in range(3): d.ellipse([1150 - 30 * j - 14, 520 + 40 * j - 14, 1150 - 30 * j + 14, 520 + 40 * j + 14], fill=(255, 255, 255), outline=OUTL, width=3)
        sc.over.append(th)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 300, "The Holiday Lights!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc):
    cast(sc, owl=False); sc.under.append(lambda img, d: knot(d, 760, FL - 40, 70, sc.t, 1.0)); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0: knot(d, cx, cy + 6, 40, u, 1.0)
        elif k == 1: ladder(d, (cx - 10, cy + 44), (cx + 10, cy - 44), 40, 4)
        elif k == 2:
            d.polygon([(cx - 46, cy + 10), (cx + 46, cy + 10), (cx, cy - 34)], fill=(85, 78, 115), outline=OUTL)
            for j in range(5): d.ellipse([cx - 40 + 20 * j - 6, cy + 14, cx - 40 + 20 * j + 6, cy + 28], fill=BULB[j], outline=OUTL)
        elif k == 3:
            d.polygon([(cx - 40, cy + 40), (cx + 40, cy + 40), (cx, cy - 46)], fill=PINE, outline=OUTL); B.star(d, cx, cy - 46, 16, GOLD)
        else: plug(d, cx - 10, cy + 10, 1.4); [d.line([(cx + 30, cy - 20 + 18 * j), (cx + 48, cy - 26 + 18 * j)], fill=ORANGE, width=6) for j in range(3)]
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        lab = ["UNTANGLE", "LADDER", "ROOF", "TREE", "PLUG IN!"][k]
        B.big_text(d, (cx, cy + 100), lab, 42, BLUE if k < 4 else ORANGE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, owl=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1380, 330, 1000, 340, step, u))
    sc.under.append(lambda img, d: knot(d, 900, FL - 40, 70, t, 1.0))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40)
    if u > 10.0:
        sc.ui.append(lambda img, d: B.big_text(d, (1380, 610), "= GLOW!", 110, YEL, pop(u - 10.0, 0.3)))
        sc.A["kid"].update(arm=170, arm_l=-170, feet=hop(u), laugh=True)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, owl=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    sc.under.append(lambda img, d: knot(d, 900, FL - 40, 70, t, 1.0))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -30), brows=1 if u < 5.0 else 0)
    if 0.6 < u < 4.4: Kd.update(arm=150, arm_l=-40)
    if u < 4.4:
        bl = (u % 1.3) > 1.15
        def eyes(img, d):
            for sx in (-1, 1):
                ex, ey = HOLX + sx * 24, HOLY - 6
                if bl: d.line([(ex - 16, ey), (ex + 16, ey)], fill=OWL_AM, width=6)
                else: d.ellipse([ex - 18, ey - 18, ex + 18, ey + 18], fill=(255, 200, 60), outline=OUTL, width=3); d.ellipse([ex - 8, ey - 8, ex + 8, ey + 8], fill=OUTL)
                halo(sc, ex, ey, 30, (255, 200, 60))
        sc.over.append(eyes)
        for st in (0.8, 2.4):
            if st < u < st + 1.2: sc.word("HOO? HOO?", HOLX - 260, HOLY - 160, 80, BROWN, u - st)
        if 2.8 < u: sc.A["papa"].update(arm=150, arm_l=-40)
    else:
        q = u - 4.4
        if q < 1.2:
            x, f = arc((HOLX, HOLY + 170), (OLX - 120, FL), q / 1.2, 160); O = owl_at(sc, x, f, fly=1.0, arm=150, arm_l=-150)
            sc.over.append(lambda img, d: ST.whoosh_lines(d, x + 150, f - 200, -1, 3, 110))
        else:
            ox = OLX - 120
            kw = dict(laugh=5.6 < u < 6.4 or 7.6 < u < 9.0, arm=160 if 5.6 < u < 8.0 else 30, arm_l=-160 if 5.6 < u < 8.0 else -30)
            if 9.4 < u < 11.2: kw.update(shock=True, brows=1)
            if 11.6 < u < 13.2: kw.update(turn=ease((u - 11.6) / 1.6), arm=90, arm_l=-90)
            if u > 13.6: kw.update(laugh=True)
            O = owl_at(sc, ox, hop(u - 5.6, 7, 30) if 5.6 < u < 6.6 else FL, **kw)
            if 9.4 < u < 11.2:
                ex, ey = owl_eyes(O)
                sc.ui.append(lambda img, d: beams(img, ex, ey, 520, 880, 150, 70) and None)
            if 11.6 < u < 13.4: sc.word("WHOA!", ox, 330, 100, ORANGE, u - 11.6)
        if q < 1.0: sc.word("FLAP FLAP!", OLX, 300, 90, BROWN, q)
        if 6.0 < u < 9.4: sc.ui.append(lambda img, d: ST.name_card(d, 600, 190, "OLLIE", "the Owl!", u - 6.0, BROWN))
        if 7.0 < u < 8.6: Kd.update(arm=170, arm_l=-170, feet=hop(u), laugh=u > 7.2)
        if u > 13.6: Kd.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 6, 30)); P.update(laugh=u > 14.6, brows=1)

OWL_AM = S.OWL_AM
@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, base in (("kid", 0), ("papa", 1)):
        A_ = sc.A[nm]; A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi + base)) * 26, tilt=6 * sw * (1 if nm == "kid" else -1))
    O = sc.A["ollie"]; O.update(x=1450, feet=FL - abs(math.sin(ph * math.pi)) * 40, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, laugh=True)
    if li == 3:
        q = t - L["t0"]; O.update(x=W / 2 + 560 * math.cos(q * 2.0), feet=640 + 160 * math.sin(q * 2.0), fly=1.0, laugh=False)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, O["x"], O["feet"] - 200, 1 if math.sin(q * 2.0) > 0 else -1, 3, 100))
    sc.under.append(lambda img, d: knot(d, 900, FL - 40, 70, t, 1.0))
    def bulbs_(img, d):
        if li in (0, 1, 6, 7):
            for k in range(8): bulb(d, 300 + 190 * k, 170 + 40 * math.sin(t * 3 + k), BULB[k % 6], True, 2.2, 0.3 * math.sin(t * 2 + k)); halo(sc, 300 + 190 * k, 210 + 40 * math.sin(t * 3 + k), 50, BULB[k % 6])
        if li in (2, 4, 5): light_string(sc, d, roof_path(), ROOF_N, True, None, t, 1.0)
        if li == 7:
            for k in range(5): heart(d, 500 + 230 * k, 300 - 30 * math.sin(t * 3 + k), 28)
    sc.over.append(bulbs_)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    sc.A["star"].update(rot=ph * 0.8)
    if L is not None: sc.karaoke = L
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG!", sc.u + 0.5, RED, y=300))

COUNT_C = (2.0, 3.2, 4.4, 5.6, 6.8)
@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); O = sc.A["ollie"]
    sc.A["papa"].update(x=640, look=(20, -10)); sc.A["kid"].update(look=(20, -10))
    ts = [0.0, 1.0]; xs = [OLX, CNT_X[0]]
    for k, st in enumerate(COUNT_C): ts += [st - 0.7, st - 0.3]; xs += [CNT_X[k], CNT_X[k]]
    ts += [8.0]; xs += [1500]
    ox = float(np.interp(u, ts, xs)); O.update(x=ox, feet=FL - 330 + 14 * math.sin(t * 4), fly=1.0, look=(0, 20), arm=150, arm_l=-150)
    wp = wire_pts((800, 560), (1440, 560), 60, 14)
    def wire(img, d):
        d.line(wp, fill=(30, 60, 40), width=5)
        for k, st in enumerate(COUNT_C):
            if u < st: continue
            x = CNT_X[k]; y = 560 + 60 * 4 * ((x - 800) / 640) * (1 - (x - 800) / 640)
            bulb(d, x, y, BULB[k], True, 2.0); halo(sc, x, y + 40, 56, BULB[k])
    sc.over.append(wire)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), CNT_X[k], 780, 90, BULB[k], u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    def ui(img, d):
        n = sum(1 for st in COUNT_C if u >= st)
        for k in range(5):
            c = BULB[k] if k < n else (220, 220, 220); d.ellipse([60 + k * 110, 60, 140 + k * 110, 140], fill=c, outline=OUTL, width=5)
            if k < n: B.big_text(d, (100 + k * 110, 100), str(k + 1), 50, (255, 255, 255), 1.0)
        if u > 8.6: B.big_text(d, (W / 2, 240), "5 colors!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        O.update(laugh=True, arm=160, arm_l=-160)

# ---------------- TRY 1: the walking ladder -> WREATH PAPA ----------------
LAD_U, CRASH_U = 4.6, 9.0
LTOP0, LFOOT0 = (720, 430), (900, FL)
def ladder_pose(u):
    """(foot, top) of the ladder."""
    if u < LAD_U: return LFOOT0, LTOP0
    q = (u - LAD_U) / (CRASH_U - LAD_U)
    fx = 900 - 300 * ease(q); step = math.sin(q * math.pi * 8)
    foot = (fx + 30 * step, FL - 30 * abs(step))
    lean = 0.25 * math.sin(q * math.pi * 8 + 1) - 0.25 * clamp((q - 0.8) / 0.2)
    L = 540; top = (foot[0] + L * math.sin(lean), foot[1] - L * math.cos(lean))
    return foot, top
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; O = sc.A["ollie"]
    if not sc.hook: badge_ui(sc, 1, "THE LADDER!")
    sc.under.append(lambda img, d: knot(d, 1150, FL - 40, 60, t, 1.0))
    if u < CRASH_U:
        foot, top = ladder_pose(u)
        sc.back.append(lambda img, d: ladder(d, foot, top))
        if u < 2.4: P.update(x=1000, arm=150, arm_l=-40, look=(-20, -30))
        else:
            q = clamp((u - 2.4) / 2.0) if u < LAD_U else 1.0
            px_ = foot[0] + (top[0] - foot[0]) * (0.15 + 0.45 * q); pf = foot[1] + (top[1] - foot[1]) * (0.15 + 0.45 * q) + 40
            P.update(x=px_, feet=pf, arm=170, arm_l=-170 if u > LAD_U else -40, mirror=True, brows=1 if u > LAD_U else 0, mouth=0.8 if u > LAD_U else None, noshadow=True, z=5)
            if P.get("mouth") is None: P.pop("mouth", None)
            if u > LAD_U: sc.word("WOBBLE!", 1200, 300, 100, ORANGE, u - LAD_U)
    else:
        q = u - CRASH_U
        if q < 0.6: sc.shake = 16 * (1 - q / 0.6)
        if q < 1.2 and not sc.hook: sc.word("CRASH!", 700, 300, 140, RED, q)
        sc.under.append(lambda img, d: ladder(d, (300, FL - 20), (840, FL - 60), 90, 8))
        P.update(x=640, feet=FL, arm=170 if q > 1.0 else 100, arm_l=-170 if q > 1.0 else -100, brows=1, look=(0, 10), laugh=q > 6.0)
        if q < 1.2: sc.over.append(lambda img, d: ST.dizzy(d, 640, papa_top(P)[1] + 40, t, 120, 5))
        sc.wreath = True
        if 1.2 < q < 3.4 and not sc.hook: sc.word("WREATH PAPA!", 1300, 320, 110, GREEN, q - 1.2)
        if u > 10.4: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 13.0 else FL)
        if u > 12.6: O.update(laugh=True, arm=160, arm_l=-160)
        sc.door_empty = True

def wreath_collar(d, a, t):
    x, y = papa_neck(a)
    for k in range(14):
        ang = k * 2 * math.pi / 14; px, py = x + 150 * math.cos(ang), y + 55 * math.sin(ang)
        d.ellipse([px - 34, py - 24, px + 34, py + 24], fill=PINE2 if k % 2 else (55, 150, 90), outline=OUTL, width=3)
    for k in range(6):
        ang = k * 2 * math.pi / 6 + 0.4; px, py = x + 150 * math.cos(ang), y + 55 * math.sin(ang)
        d.ellipse([px - 10, py - 10, px + 10, py + 10], fill=RED, outline=OUTL, width=2)
    bow(d, x, y + 60, 1.1)

# ---------------- TRY 2: the inflatable snowman -> upside-down Papa in the snow ----------------
SMX, PMX, SNX = 1080, 860, 1560
BOING_U, FLUMP_U, OUT_U = 6.2, 7.4, 15.4
def snow_k(u):
    if u < 1.6: return 0.0
    if u < 4.0: return (u - 1.6) / 2.4
    if u < BOING_U: return 1.0 + 0.9 * (u - 4.0) / (BOING_U - 4.0)
    if u < 17.4: return 1.9 + 0.05 * math.sin(u * 8) * (u < BOING_U + 0.8)
    return max(1.0, 1.9 - 0.9 * (u - 17.4) / 0.8)
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; O = sc.A["ollie"]; Kd = sc.A["kid"]
    if not sc.hook: badge_ui(sc, 2, "THE SNOWMAN!")
    k = snow_k(u)
    sc.back.append(lambda img, d: (snow_pile(d, SNX, FL + 30, 380, 170), snowman(d, SMX, FL + 10, k, t, wob=1.0 if BOING_U < u < BOING_U + 1.0 else 0.0)))
    push = abs(math.sin((u - 1.6) * math.pi / 0.8)) if 1.6 < u < BOING_U else 0.0
    sc.under.append(lambda img, d: (hose(d, (PMX + 20, FL), (SMX - 100, FL + 4)), pump(d, PMX, FL + 10, push)))
    Kd.update(x=330)
    if u < BOING_U:
        P.update(x=PMX - 120, arm=150 - 40 * push, arm_l=-150 + 40 * push, look=(30, 10), feet=FL - 20 * push, brows=1 if u > 4.0 else 0)
        if 1.6 < u and (u - 1.6) % 0.8 < 0.5: sc.word("PUMP!", PMX, 380 - 40 * int((u - 1.6) / 0.8 % 3), 70, BLUE, (u - 1.6) % 0.8)
        if u > 4.4: Kd.update(arm=170, arm_l=-170, brows=1, look=(40, -20))
        if u > 4.0: sc.word("BIGGER...", SMX + 280, 260, 80, ORANGE, u - 4.0)
    elif u < FLUMP_U:
        q = (u - BOING_U) / (FLUMP_U - BOING_U); x, f = arc((PMX - 120, FL), (SNX, FL - 120), q, 420)
        P.update(x=x, feet=f, rot=-200 * q, cy=f - 330, arm=170, arm_l=-170, mouth=0.9, noshadow=True, z=5)
        if q < 0.6 and not sc.hook: sc.word("BOING!", SMX, 300, 140, PURP, u - BOING_U)
    elif u < OUT_U:
        P.update(x=SNX, rot=180 + 10 * math.sin(t * 8), cy=FL - 230, arm=150 + 20 * math.sin(t * 9), arm_l=-150 - 20 * math.sin(t * 9), noshadow=True, z=3)
        sc.over.append(lambda img, d: snow_pile(d, SNX, FL + 30, 380, 170))
        if u - FLUMP_U < 1.2: sc.word("FLUMP!", SNX, 320, 120, BLUE, u - FLUMP_U); sc.shake = 10 * (1 - (u - FLUMP_U) / 1.2)
        if 8.8 < u < 11.0 and not sc.hook: sc.word("UPSIDE DOWN!", 1100, 240, 100, ORANGE, u - 8.8)
        if u > 10.0: Kd.update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 12.0 else FL)
        if 12.6 < u < 14.6: Kd.update(laugh=False, arm=150 + 30 * math.sin(t * 10), arm_l=-150 - 30 * math.sin(t * 10), tilt=10 * math.sin(t * 10))
        O.update(laugh=u > 10.6, x=1820, arm=150 if u > 10.6 else 30, arm_l=-150 if u > 10.6 else -30, look=(-30, 10))
    else:
        q = u - OUT_U
        x, f = arc((SNX, FL - 200), (SNX - 300, FL), q / 0.8, 200) if q < 0.8 else (SNX - 300, FL)
        P.update(x=x, feet=f, rot=0, brows=1, arm=150, arm_l=-150, look=(0, -20), noshadow=q < 0.8)
        sc.snowhead = True
        if q < 1.0: sc.word("POP!", SNX, 300, 120, TEAL, q)
        if u > 17.4 and u < 18.4: sc.word("PFFFT!", SMX + 120, 300, 90, (150, 150, 170), u - 17.4)
        O.update(x=1820)

def snow_head(d, a, t):
    hx, hy = papa_top(a)
    d.chord([hx - 120, hy - 50, hx + 120, hy + 80], 180, 360, fill=SNOW, outline=OUTL, width=4)
    d.ellipse([hx - 40, hy - 70, hx + 30, hy - 20], fill=SNOW, outline=OUTL, width=3)
    for k in range(3):
        yy = hy + 80 + ((t * 160 + k * 50) % 160); xx = hx - 60 + 60 * k; d.ellipse([xx - 8, yy - 8, xx + 8, yy + 8], fill=(255, 255, 255), outline=SNOW2)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); O = sc.A["ollie"]; O.update(x=1250)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 150), "TWINKLE!", 130, YEL, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.rainbow_text(d, W / 2, 150, "GLOW!", 150, pop(u - 5.4, 0.3) * (0.8 + 0.3 * clamp((u - 5.4) / 2)))
        if 9.4 < u < 13.4: B.big_text(d, (W / 2, 150), "FREEZE!", 140, BLUE, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "DO IT WITH US!", u + 0.6, PURP, y=300))
    if 1.4 < u < 4.4:
        ph = (u - 1.4) * 9
        for k, nm in enumerate(("kid", "papa", "ollie")): sc.A[nm].update(arm=160 + 12 * math.sin(ph + k), arm_l=-160 - 12 * math.sin(ph + k * 2), look=(0, -30))
        def tw(img, d):
            for nm in ("kid", "papa"):
                for left in (False, True):
                    hx, hy = hand(sc.A[nm], left)
                    for j in range(3): B.star(d, hx + 40 * math.cos(u * 7 + j * 2.1), hy - 30 + 40 * math.sin(u * 7 + j * 2.1), 14, BULB[(j + 2) % 6])
        sc.over.append(tw)
    if 5.4 < u < 8.4:
        q = clamp((u - 5.4) / 1.2)
        for nm in ("kid", "papa", "ollie"): sc.A[nm].update(arm=175, arm_l=-175, laugh=True, feet=FL - 30 * q)
        sc.A["frog"].update(feet=FL + 5 - 60 * q)
        sc.over.append(lambda img, d: light_string(sc, d, roof_path(), ROOF_N, True, None, t, 2.0))
    if 9.6 < u < 13.4:
        for nm, (a1, a2) in (("kid", (170, -170)), ("papa", (150, -150)), ("ollie", (90, -90))): sc.A[nm].update(arm=a1, arm_l=a2, blink=False, mouth=0.0, look=(0, 0))
        sc.A["papa"].update(feet=FL, tilt=10)
        sc.over.append(lambda img, d: flakes(d, t, 30, 9))
        if 12.0 < u: sc.A["papa"].update(tilt=10 + 30 * clamp((u - 12.0) / 0.8), brows=1)
        if 12.6 < u: sc.word("WOBBLE!", 760, 300, 90, ORANGE, u - 12.6)

# ---------------- Froggy hides in a present ----------------
PRX = 1180
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; O = sc.A["ollie"]
    wig = 1.0 if 8.4 < u < 11.6 else 0.0; lid = ease(clamp((u - 11.6) / 0.3)) if u > 11.6 else 0.0
    sc.under.append(lambda img, d: present(d, PRX, FL + 6, 220, 170, (70, 150, 235), RED, wig, t, lid))
    if u < 0.8: pass
    elif u < 1.6: fx, fy = arc((FX, FL + 5), (PRX, FL - 170), (u - 0.8) / 0.8, 420); F.update(x=fx, feet=fy, z=5, noshadow=True)
    else: F.update(nodraw=True)
    if 1.6 < u < 2.2: sc.word("PLOP!", PRX, 560, 80, GREEN, u - 1.6)
    if 3.0 < u < 5.0: O.update(turn=ease((u - 3.0) / 2.0), look=(0, 0))
    if 4.0 < u < 8.4:
        sc.A["papa"].update(look=(-30 if (u * 0.8) % 2 < 1 else 30, 10), x=PX - 60 * math.sin((u - 4.0) * 1.2), brows=1)
        sc.A["kid"].update(look=(30, 10) if (u * 0.6) % 2 < 1 else (-30, 10))
        if u > 5.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Where is Froggy?", 110, GREEN, pop(u - 5.0, 0.3)))
    if 7.4 < u < 8.2: x, f = arc((OLX, FL), (PRX + 200, FL), (u - 7.4) / 0.8, 160); O.update(x=x, feet=f, fly=1.0)
    elif u >= 8.2: O.update(x=PRX + 200, look=(-40, 20), brows=1 if u < 11.6 else 0, laugh=u > 12.4, arm=150 if u > 12.4 else 30, arm_l=-150 if u > 12.4 else -30)
    if 8.4 < u < 11.6: sc.over.append(lambda img, d: S.ring(d, PRX, FL - 90, 160 + 8 * math.sin(u * 8), YEL, 10))
    if u > 11.6:
        q = u - 11.6; F.update(nodraw=False, x=PRX, feet=FL - 120 - 60 * ease(clamp(q / 0.3)), z=0, noshadow=True)
        sc.mid.append(lambda img, d: present(d, PRX, FL + 6, 220, 140, (70, 150, 235), RED, 0.0, t, -1))
        hx, hy = ST.head_top(F)
        sc.mid.append(lambda img, d: bow(d, hx, hy + 20, 1.0))
        if q < 1.2: sc.word("PEEK-A-BOO!", PRX - 420, 400, 90, GREEN, q)
        if u > 14.0: sc.A["kid"].update(laugh=True, feet=hop(u, 6, 30), arm=170, arm_l=-170)

def present_front(d, x, base):
    pass

# ---------------- TRY 3: the big knot -> LIGHT-UP PAPA ----------------
TGX = 1150
PULL_U, SPIN_U, WRAP_U = 2.6, 4.0, 5.6
P3X = 860
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; O = sc.A["ollie"]; St = sc.A["star"]; Kd = sc.A["kid"]
    if not sc.hook: badge_ui(sc, 3, "UNTANGLE!")
    P.update(x=P3X)
    O.update(x=1650)
    kk = 1.0 if u < SPIN_U else max(0.0, 1.0 - (u - SPIN_U) / (WRAP_U - SPIN_U))
    sc.under.append(lambda img, d: knot(d, TGX, FL - 50, 90, t, kk))
    if u < SPIN_U:
        hx, hy = hand(P)
        if u > 0.4: sc.over.append(lambda img, d: d.line(wire_pts((hx, hy), (TGX - 60, FL - 60), 30 * (1 - clamp((u - PULL_U) / 0.6)), 10), fill=(30, 60, 40), width=5))
        if u > PULL_U: P.update(arm=100, arm_l=-60, tilt=-12 * clamp((u - PULL_U) / 0.6), look=(30, 0), brows=1, mouth=0.7)
        else: P.update(arm=120, arm_l=-30, look=(30, 10))
        if u > PULL_U: sc.word("PULL!", P3X + 220, 300, 100, RED, u - PULL_U)
    elif u < WRAP_U:
        q = (u - SPIN_U) / (WRAP_U - SPIN_U)
        P.update(mirror=int(u * 12) % 2 == 0, arm=170, arm_l=-170, mouth=0.9, brows=1)
        sc.wrap = q
        sc.over.append(lambda img, d: [ST.whoosh_lines(d, P3X + 220 * (1 if k % 2 else -1), 500 + 80 * k, 1 if k % 2 else -1, 3, 100) for k in range(3)])
        if not sc.hook: sc.word("SPIN!", P3X + 330, 420, 120, PURP, u - SPIN_U)
    else:
        sc.wrap = 1.0
        P.update(arm=20, arm_l=-20, brows=1, look=(0, 10))
        if u > PLUG_U: P.update(arm=120, arm_l=-120, laugh=PLUG_U + 1.6 < u < POP_U - 1.4, brows=1 if u > POP_U - 1.4 else 0)
        sc.lit_papa = PLUG_U < u < POP_U
        sc.blink_fast = clamp((u - (POP_U - 2.0)) / 2.0)
    # Little Star plugs it in
    if WRAP_U + 0.4 < u < PLUG_U + 1.6:
        q = clamp((u - WRAP_U - 0.4) / (PLUG_U - WRAP_U - 0.4)); sx_, sy_ = 620 + (OUTX + 60 - 620) * ease(q), 300 + (OUTY - 300) * ease(q)
        St.update(x=sx_, feet=sy_, rot=0.3 * math.sin(t * 6))
        sc.mid.append(lambda img, d: (d.line(wire_pts((P3X, FL - 300), (sx_ - 40, sy_ + 20), 120, 12), fill=(30, 60, 40), width=5), plug(d, sx_ - 40, sy_ + 20)))
        if u > PLUG_U and u < PLUG_U + 1.0 and not sc.hook: sc.word("CLICK!", OUTX + 120, OUTY - 160, 80, GREEN, u - PLUG_U)
    elif u > PLUG_U:
        sc.mid.append(lambda img, d: d.line(wire_pts((P3X, FL - 300), (OUTX, OUTY), 120, 12), fill=(30, 60, 40), width=5))
    if PLUG_U < u < POP_U:
        q = u - PLUG_U
        if q < 0.4: sc.flash = 0.5 * (1 - q / 0.4)
        if 0.3 < q < 2.6 and not sc.hook: sc.word("LIGHT-UP PAPA!", 1300, 280, 120, YEL, q - 0.3)
        if u > 10.6: Kd.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 6, 30) if u < 13.0 else FL)
        if u > 13.0: O.update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 5, 20))
    if u > POP_U:
        q = u - POP_U
        if q < 1.0: sc.word("POP!", P3X, 260, 140, (120, 120, 140), q); sc.shake = 12 * (1 - q)
        sc.over.append(lambda img, d: smoke(d, P3X, papa_top(P)[1] + 40, q))
        P.update(brows=2 if q > 1.0 else 1, blink=1.4 < q < 1.6, look=(0, -20))
        Kd.update(brows=1, mouth=0.6 if q < 1.4 else None)
        if Kd.get("mouth") is None: Kd.pop("mouth", None)
    if P.get("mouth") is None: P.pop("mouth", None)

def wrapped(d, sc, a, t, k=1.0, lit=False, fast=0.0):
    """the light string wound round Papa (k = how far it is wound)."""
    x, f = a["x"], a["feet"]; hx, hy = papa_top(a); top = hy + 230; bot = f - 60
    n = int(1 + 6 * k)
    for j in range(n):
        y = bot - (bot - top) * j / 6.0; w = 190 + 30 * math.sin(j)
        pts = [(x + w * math.cos(q), y + 26 * math.sin(q)) for q in np.linspace(0.15, math.pi - 0.15, 9)]
        d.line(pts, fill=(30, 60, 40), width=6)
        for i, (px, py) in enumerate(pts[::2]):
            col = BULB[(i + j) % 6]
            on = lit and ((int(t * (3 + 10 * fast)) + i + j) % 3 != 0)
            bulb(d, px, py, col, on, 1.3)
            if on: halo(sc, px, py + 26, 40, col)

def V_bonk_(sc): pass
@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 200))

# ---------------- TRY 4: the bendy pole -> TREE PAPA ----------------
THROW_U, STARBONK_U, BEND_U, FLING_U, TREE_U, SLIDE_U = 1.8, 3.2, 5.6, 8.4, 9.6, 15.4
P4X = 1000
TREE_FEET = FL - 260
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; O = sc.A["ollie"]; St = sc.A["star"]; Kd = sc.A["kid"]
    if not sc.hook: badge_ui(sc, 4, "STAR ON TOP!")
    sc.pine_front = None
    O.update(x=1760)
    if u < THROW_U:
        P.update(x=P4X, arm=150, arm_l=-40, look=(30, -40)); hx, hy = hand(P)
        sc.over.append(lambda img, d: topper(d, hx, hy - 50, 44, t, True, sc))
    elif u < STARBONK_U:
        q = (u - THROW_U) / (STARBONK_U - THROW_U); P.update(x=P4X, arm=170, arm_l=-60, look=(20, -60))
        hx, hy = papa_top(P); x, y = arc((P4X + 60, 400), (hx, hy - 30), q, 700)
        if q < 0.5: x, y = arc((P4X + 60, 400), (PINEX - 120, PINET + 20), q * 2, 200)
        else: x, y = arc((PINEX - 120, PINET + 20), (hx, hy - 30), (q - 0.5) * 2, 60)
        sc.over.append(lambda img, d: topper(d, x, y, 44, t, True, sc))
        if q > 0.4: sc.word("MISS!", PINEX - 120, 200, 90, RED, (q - 0.4) * 2)
    elif u < BEND_U:
        q = u - STARBONK_U; P.update(x=P4X, brows=1, look=(0, -10))
        hx, hy = papa_top(P); sc.over.append(lambda img, d: topper(d, hx + 60, FL - 20, 44, t, False))
        if q < 1.2: sc.over.append(lambda img, d: ST.dizzy(d, hx, hy + 20, t, 110, 5)); sc.word("BONK!", hx + 150, hy - 60, 110, ORANGE, q)
        if u > 4.4: Kd.update(arm=150, arm_l=-40, look=(30, -20))
    elif u < FLING_U:
        q = (u - BEND_U) / (FLING_U - BEND_U)
        P.update(x=P4X, arm=170, arm_l=-170, feet=FL - 120 * ease(q), lean=0, tilt=-8 * q, brows=1, mouth=0.6 if u > 7.0 else None, noshadow=True)
        if P.get("mouth") is None: P.pop("mouth", None)
        hx, hy = hand(P)
        sc.under.append(lambda img, d: (pole(d, (P4X + 260, FL + 10), (hx, hy), -260 * ease(q)), topper(d, hx, hy - 40, 40, t, True, sc)))
        if 7.0 < u: sc.word("BEND...", P4X + 300, 300, 80, ORANGE, u - 7.0)
    elif u < TREE_U:
        q = (u - FLING_U) / (TREE_U - FLING_U)
        x, f = arc((P4X, FL - 120), (PINEX, TREE_FEET), q, 420)
        P.update(x=x, feet=f, rot=-360 * q, cy=f - 330, arm=170, arm_l=-170, mouth=0.9, noshadow=True, z=5)
        sc.under.append(lambda img, d: pole(d, (P4X + 260, FL + 10), (P4X + 200 - 80 * math.sin(q * 12) * (1 - q), 420), 0))
        if q < 0.8 and not sc.hook: sc.word("BOING!", P4X, 260, 140, PURP, u - FLING_U)
    elif u < SLIDE_U:
        q = u - TREE_U
        P.update(x=PINEX, feet=TREE_FEET, arm=150 + 15 * math.sin(t * 3), arm_l=-150 - 15 * math.sin(t * 3), brows=1 if q < 2 else 0, laugh=3.0 < q < 5.0, look=(-10, -10), z=5)
        sc.pine_front = (0, 1)
        sc.starhat = True
        sc.under.append(lambda img, d: pole(d, (P4X + 260, FL + 10), (P4X + 200, 420), 0))
        if q < 1.0: sc.shake = 10 * (1 - q)
        if 0.2 < q < 2.4 and not sc.hook: sc.word("TREE PAPA!", 760, 300, 120, GREEN, q - 0.2)
        if u > 11.0: St.update(x=PINEX - 300 + 30 * math.sin(t * 3), feet=320, rot=0.3 * math.sin(t * 5))
        if u > 12.2: Kd.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 6, 30) if u < 14.0 else FL)
        if u > 13.6:
            qq = clamp((u - 13.6) / 0.8); O.update(x=1760 + (PINEX + 260 - 1760) * ease(qq), feet=FL - 230 * ease(qq) + 10 * math.sin(t * 4), fly=1.0)
    else:
        q = clamp((u - SLIDE_U) / 1.8)
        P.update(x=PINEX - 40 * q, feet=TREE_FEET + (FL - TREE_FEET) * q * q, arm=170, arm_l=-170, mouth=0.8 if q < 1 else None, brows=1, z=5)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.pine_front = (0, 1) if q < 0.7 else None
        sc.starhat = True; sc.needles = q >= 1.0
        sc.under.append(lambda img, d: pole(d, (P4X + 260, FL + 10), (P4X + 200, 420), 0))
        O.update(x=PINEX + 240, feet=FL - 230 + 230 * q, fly=1.0 if q < 1 else 0.0, laugh=q >= 1)
        if q < 0.9: sc.word("WHEEE!", PINEX - 360, 380, 100, PURP, u - SLIDE_U)

def star_hat(d, sc, a, t):
    hx, hy = papa_top(a); topper(d, hx, hy - 20, 60, t, True, sc)
def needles(d, a, t):
    hx, hy = papa_top(a)
    for k in range(9):
        px, py = hx - 110 + 27 * k, hy + 40 + 30 * math.sin(k * 1.9)
        d.line([(px, py), (px + 16 * math.cos(k), py + 26)], fill=PINE2, width=6)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.under.append(lambda img, d: (knot(d, 1150, FL - 40, 80, t, 1.0), ladder(d, (900, FL - 20), (1380, FL - 50), 90, 7), snowman(d, 1650, FL + 10, 0.0)))
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=640)
    sc.A["ollie"].update(look=(-10, 20), brows=2, x=1520)
    sc.A["kid"].update(brows=2, look=(20, 10), x=400, arm=120, arm_l=-30)
    sc.needles = True

# ---------------- lesson ----------------
STEPS = [("UNTANGLE slowly", 1.0, 3.0), ("HOLD the ladder", 3.6, 5.0), ("HANG one by one", 5.4, 7.0), ("then PLUG IN!", 7.4, 9.6)]
@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); O = sc.A["ollie"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    O.update(x=1250, arm=150, arm_l=-40, look=(-10, 30))
    P.update(x=560, look=(30, 10))
    def steps(img, d):
        if u > 10.6: return
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 260 + k * 92; kk = pop(u - st, 0.3)
            d.rounded_rectangle([30, y - 40, 30 + 640 * kk, y + 40], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (80, y), str(k + 1), 58, ORANGE, kk); B.big_text(d, (345, y), lab, 50, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(608, y), (625, y + 18 * c), (653, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    def demo(img, d):
        if u < 3.6:
            q = clamp((u - 1.0) / 2.0); knot(d, 1000, FL - 40, 80, t, 1.0 - 0.7 * q)
            d.line(wire_pts((1060, FL - 40), (1060 + 400 * q, FL - 10), 10, 10), fill=(30, 60, 40), width=5)
        elif u < 5.4:
            ladder(d, (900, FL), (760, 440)); d.line([(760, FL - 10), (900, FL - 10)], fill=OUTL, width=1)
        elif u < 7.4:
            light_string(sc, d, roof_path(), int(1 + 9 * clamp((u - 5.4) / 1.6)), False)
        else:
            light_string(sc, d, roof_path(), ROOF_N, True, None, t)
            plug(d, OUTX, OUTY, 1.0)
    sc.under.append(demo)
    if 3.6 < u < 5.4: Kd.update(x=840, arm=150, arm_l=-150, look=(20, -10))
    if 11.4 < u < 13.4: Kd.update(arm=170, arm_l=-170, laugh=True)
    if u > 15.0: P.update(arm=150, arm_l=-150, laugh=u > 16.4)

ROOF_T = []
for li, offs in ((0, (0.0, 1.0)), (1, (0.0, 1.0)), (2, (0.0, 1.0)), (3, (0.0, 1.0)), (4, (0.0,)), (5, (0.0,))):
    for o in offs: ROOF_T.append(L2[li]["t0"] + o * 60 / BPM2)
ROOF_T.sort()
@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L2, t)
    n = sum(1 for x in ROOF_T if t >= x)
    sc.roof = n
    for nm, base in (("kid", 0), ("papa", 1)):
        A_ = sc.A[nm]; A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi + base)) * 26, look=(0, -30))
    sc.A["ollie"].update(x=1250, feet=FL - abs(math.sin(ph * math.pi)) * 40, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, laugh=True)
    for k, ht in enumerate(ROOF_T):
        if ht < t < ht + 1.2:
            x = EAVE[0][0] + (EAVE[1][0] - EAVE[0][0]) * (k + 0.5) / ROOF_N
            sc.word(str(k + 1), x, 300, 80, BULB[k % 6], t - ht)
    def ui(img, d):
        for k in range(ROOF_N):
            c = BULB[k % 6] if k < n else (220, 220, 220); x = W / 2 - 405 + k * 90
            d.ellipse([x - 34, 60, x + 34, 128], fill=c, outline=OUTL, width=5)
            if k < n: B.big_text(d, (x, 94), str(k + 1), 40, (255, 255, 255), 1.0)
    sc.ui.append(ui)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy sleds away with the star ----------------
SLED_U = 4.6
SLX = 1000
def sled_x(u): return SLX + (0 if u < SLED_U else 120 * (u - SLED_U) ** 2)
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; O = sc.A["ollie"]
    sc.roof = ROOF_N
    x = sled_x(u)
    if u < 2.0:
        sc.under.append(lambda img, d: (sled(d, SLX, FL + 10), topper(d, SLX - 40, FL - 90, 46, t, True, sc)))
        Kd.update(arm=150, arm_l=-40, look=(30, 10))
        if u < 1.6: sc.word("THE STAR!", SLX, 560, 70, GOLD, u - 0.2)
    elif u < 2.8:
        fx, fy = arc((FX, FL + 5), (SLX, FL - 60), (u - 2.0) / 0.8, 300); F.update(x=fx, feet=fy, z=5)
        sc.under.append(lambda img, d: (sled(d, SLX, FL + 10), topper(d, SLX - 40, FL - 90, 46, t, True, sc)))
    else:
        if x < W + 400:
            F.update(x=x, feet=FL - 60, z=5, arm=150, arm_l=-150, laugh=True)
            hx, hy = ST.head_top(F)
            sc.under.append(lambda img, d: sled(d, x, FL + 10, 0.0))
            sc.over.append(lambda img, d: topper(d, x + 70, hy - 20, 46, t, True, sc))
        else: F.update(nodraw=True)
        if SLED_U < u < SLED_U + 1.4: sc.word("WHEEE!", x, 420, 100, GREEN, u - SLED_U)
    if 6.0 < u: P.update(arm=170, arm_l=-60, look=(40, -10), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -10))
    if 10.6 < u < 14.6:
        sc.dark = 0.55 * clamp((u - 10.6) / 0.6)
        if u < 12.4: sc.word("SO DARK!", 1400, 240, 110, (200, 200, 255), u - 10.8)
    if 12.6 < u < 18:
        O.update(x=1350, fly=0.0, shock=True, look=(30, 0))
        ex, ey = owl_eyes(O)
        sc.ui.append(lambda img, d: beams(img, ex, ey, 1950, 760, 170, 90) and None)
        sc.dark = max(sc.dark, 0.4)
    if u > 15.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), feet=hop(u, 9, 20), arm=170, arm_l=-170)
        Kd.update(x=BX + 1600 * ease(clamp((u - 15.2) / 2.0)), feet=hop(u, 9, 24), arm=170, arm_l=-170)
        sc.A["star"].update(x=620 + 1700 * ease(clamp((u - 15.4) / 2.0)))
        O.update(x=1350 + 700 * ease(clamp((u - 15.4) / 1.6)), fly=1.0, feet=FL - 300)

# ---------------- chase down the snowy street ----------------
WX, WY = 1360, FL - 50                    # Froggy's sled ahead
PXC, KXC = 860, 520
SNOWMAN_U, ICE_U, MAIL_U, PILE_U = 8.0, 18.0, 27.0, 33.0
PAPA_LAG = (WX - PXC) / SPEED
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_sled(u):
    x = WX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.5))
    return x, WY
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=150 + 25 * math.sin(u * 9), arm_l=-150 + 25 * math.sin(u * 9), brows=1, look=(30, -20), tilt=5 * math.sin(u * 9)); p.update(kw)
    return sc.actor("papa", "papa", PXC, hop(u, 9, 22), PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=150 + 25 * math.sin(u * 9 + 1), arm_l=-150 + 25 * math.sin(u * 9 + 1), look=(30, -20)); k.update(kw)
    return sc.actor("kid", "kid", KXC, hop(u + 0.2, 9, 26), KS, **k)
def frog_sled(sc, x, base, t, z=0):
    sc.under.append(lambda img, d: sled(d, x, base + 10, 0.0))
    F = sc.actor("frog", "frog", x, base - 60, FS, z=z, noshadow=True, arm=150, arm_l=-150, laugh=True)
    hx, hy = ST.head_top(F); sc.over.append(lambda img, d: topper(d, x + 70, hy - 20, 46, t, True, sc))
    return F
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED; sc.dark = 0.3
    sx, sy = chase_sled(u); frog_sled(sc, sx, sy + 40, t)
    P = papa_runner(sc, u)
    kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    # neighbour's snowman
    xs_ = at(SNOWMAN_U)
    if -400 < xs_ < W + 400: sc.mid.append(lambda img, d: snowman(d, xs_ + 140, FL + 10, 0.9 if u < SNOWMAN_U + PAPA_LAG else 0.9))
    su = SNOWMAN_U + PAPA_LAG
    if su < u < su + 1.2:
        q = (u - su) / 1.2; P.update(feet=FL, mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("BONK!", PXC + 100, 260, 120, ORANGE, u - su)
        sc.over.append(lambda img, d: ST.dizzy(d, PXC, 320, t, 110, 5))
    if u > su + 0.3: sc.carrot = True
    # icy patch -> belly slide
    xi = at(ICE_U)
    if -500 < xi < W + 500: sc.back.append(lambda img, d: icepatch(d, xi + 200, FL + 10, 520))
    iu = ICE_U + PAPA_LAG
    if iu < u < iu + 2.4:
        q = (u - iu) / 2.4; P.update(rot=-80, cy=FL - 150, x=PXC + 60 * math.sin(q * math.pi), arm=170, arm_l=-170, mouth=0.9, noshadow=True)
        sc.word("WHEEE!", PXC + 200, 400, 110, BLUE, u - iu)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, PXC - 300, FL - 120, 1, 3, 160))
    # mailbox -> duck
    xm = at(MAIL_U)
    if -400 < xm < W + 400: sc.mid.append(lambda img, d: mailbox(d, xm + 80, FL + 10, 1.0))
    mu = MAIL_U + PAPA_LAG
    if mu - 0.5 < u < mu + 0.6:
        P.update(feet=FL + 0, tilt=-25, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 300, 120, RED, u - mu + 0.5)
    # snow pile -> hop
    xp = at(PILE_U)
    if -500 < xp < W + 500: sc.back.append(lambda img, d: snow_pile(d, xp + 180, FL + 30, 360, 150))
    pu = PILE_U + PAPA_LAG
    if pu < u < pu + 1.2:
        q = (u - pu) / 1.2; P.update(feet=FL - 340 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True)
        sc.word("HOP!", PXC, 200, 120, TEAL, u - pu)
    kq = u - pu - 0.25
    if 0 < kq < 1.2: sc.A["kid"].update(feet=FL - 300 * math.sin(math.pi * kq / 1.2), noshadow=True)
    # Ollie flies ahead and shines his eyes on the sled
    ox, oy = sx - 330 + 30 * math.sin(u * 2), FL - 420 + 30 * math.sin(u * 3)
    okw = dict(fly=1.0, arm=150, arm_l=-150, look=(30, 20))
    if 40.4 < u < 44.4:
        q = u - 40.4
        if q < 0.8: ox, oy = arc((sx - 330, FL - 420), (sx - 60, FL - 200), q / 0.8, 60)
        elif q < 2.4:
            qq = (q - 0.8) / 1.6; ox, oy = (sx - 60) + (300 - (sx - 60)) * ease(qq), FL - 200 - 200 * math.sin(math.pi * qq); okw.update(brows=1, mouth=0.8)
            if qq < 0.6: sc.word("TOO FAST!", 1450, 640, 110, RED, q - 0.8)
        else:
            qq = (q - 2.4) / 1.6; ox, oy = 300 + (sx - 330 - 300) * ease(qq), FL - 420
    O = owl_at(sc, ox, oy, z=3, **okw)
    ex, ey = owl_eyes(O)
    sc.ui.append(lambda img, d: beams(img, ex, ey, sx, sy - 60, 130, 70) and None)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 3.0: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT SLED!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED; sc.dark = 0.3
    sx, sy = chase_sled(u + 2.0); frog_sled(sc, min(sx, WX + 300), sy + 40, t)
    papa_runner(sc, u); kid_runner(sc, u); sc.carrot = True
    owl_at(sc, 600, 560 + 20 * math.sin(t * 3), fly=1.0, arm=150, arm_l=-150)
    sc.veil = 0.55; sc.bubbles = False
    sc_img = []
    def icon(d, i, cx, cy, s):
        if i == 0: B.put(sc_img[0], "papa", 0.3 * s, cx, cy + 120 * s, arm=165, arm_l=-165)
        elif i == 1: S.ollie(sc_img[0], cx, cy + 120 * s, 0.26 * s, t, laugh=True, arm=160, arm_l=-160)
        else: S.frog_sticker(sc_img[0], cx, cy + 100 * s, 0.38 * s, 0, 6)
    def q(img, d):
        sc_img.clear(); sc_img.append(img)
        B.big_text(d, (W / 2, 120), "Who can see in the dark?", 100, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Papa"), ("B", "Ollie's eyes"), ("C", "Froggy")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "Let's see!", 120, GREEN, pop((u - 8.0) % 1, 0.25)))

# ---------------- land: Ollie swoops and catches the rope ----------------
ZIP_U, GRAB_U, STOP_U = 2.6, 3.6, 8.0
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "hill"; sc.dark = 0.25 * (1 - clamp((u - STOP_U) / 2.0))
    if u < GRAB_U: sx = 2100 - (2100 - 1500) * ease(clamp(u / GRAB_U))
    elif u < STOP_U: q = ease((u - GRAB_U) / (STOP_U - GRAB_U)); sx = 1500 + (LBX - 1500) * q
    else: sx = LBX
    sc.back.append(lambda img, d: snow_pile(d, LBX + 120, FL + 30, 420, 190))
    frog_sled(sc, sx, FL - 10, t, z=3)
    if u > STOP_U:
        q = u - STOP_U
        if q < 1.2: sc.over.append(lambda img, d: [d.ellipse([LBX + 80 + 200 * math.cos(k) * q - 30, FL - 120 - 160 * q * abs(math.sin(k)) - 30, LBX + 80 + 200 * math.cos(k) * q + 30, FL - 120 - 160 * q * abs(math.sin(k)) + 30], fill=SNOW, outline=SNOW2, width=3) for k in range(8)]); sc.word("POOF!", LBX, 360, 110, BLUE, q)
        if 0.8 < q < 2.6: sc.word("SOFT LANDING!", LBX, 260, 100, GREEN, q - 0.8)
        sc.A["frog"].update(laugh=True, arm=170, arm_l=-170)
    rope = None
    if u < ZIP_U: O = owl_at(sc, 700, owl_hover(t) - 120, fly=1.0, arm=150, arm_l=-150, look=(30, 20), brows=1)
    elif u < GRAB_U:
        q = (u - ZIP_U) / (GRAB_U - ZIP_U); x, f = arc((700, owl_hover(t) - 120), (sx - 220, FL - 200), q, 300); O = owl_at(sc, x, f, fly=1.0, arm=170, arm_l=-170)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 180, f - 200, 1, 3, 120))
    else:
        O = owl_at(sc, sx - 260 - 20 * math.sin(u * 4), FL - 200 + 10 * math.sin(u * 4), fly=1.0 if u < STOP_U + 0.4 else 0.0, arm=60, arm_l=-60, look=(30, 10), laugh=u > STOP_U + 0.8)
        if u > STOP_U + 0.4: O.update(feet=FL)
        hx = O["x"] + 60; hy = O["feet"] - 200
        rope = (hx, hy, sx - 160, FL - 50)
    if rope: sc.mid.append(lambda img, d: d.line(wire_pts(rope[:2], rope[2:], 40, 10), fill=(150, 100, 60), width=8))
    if ZIP_U < u < GRAB_U + 0.4: sc.word("SWOOP!", 1000, 540, 120, BROWN, u - ZIP_U)
    if GRAB_U < u < GRAB_U + 1.2: sc.word("GOT IT!", 1500, 600, 100, GREEN, u - GRAB_U)
    sc.carrot = True
    P = sc.actor("papa", "papa", 440, hop(u, 6, 30) if 12.4 < u < 15 else FL, PS, z=4, mirror=True, arm=170, arm_l=-170 if u > GRAB_U else -40, brows=1 if u < GRAB_U + 0.5 else 0,
                 laugh=u > 12.0, look=(30, -30))
    sc.actor("kid", "kid", 160, hop(u, 7, 40) if 12.0 < u < 15.0 else FL, KS, z=3, mirror=True, arm=170, arm_l=-170 if u > GRAB_U else -40, laugh=u > 12.0, look=(30, -20))
    sc.actor("star", "star", 760 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 15.0: sc.over.append(lambda img, d: [heart(d, 1000 + 90 * k, 200 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 2.0: sc.ui.append(lambda img, d: S.banner(d, W, "GO, OLLIE, GO!", u + 0.4, BROWN, y=300))

# ---------------- light up: 3, 2, 1, PLUG IN! ----------------
GLOW_U = 7.4
@v
def V_lightup(sc):
    u, t = sc.u, sc.t; cast(sc); O = sc.A["ollie"]; Kd = sc.A["kid"]; P = sc.A["papa"]
    sc.roof = ROOF_N; sc.all_lit = u > GLOW_U; sc.tree_star = u > 2.6
    if u < 2.6:
        q = u / 2.6; x, f = arc((OLX, FL), (PINEX + 70, PINET + 330), q, 200); O.update(x=x, feet=f, fly=1.0, arm=150, arm_l=-150)
        if u < 2.4: sc.over.append(lambda img, d: topper(d, x - 60, f - 360, 46, t, True, sc))
    elif u < 4.0: O.update(x=PINEX + 70, feet=PINET + 330 + 10 * math.sin(t * 4), fly=1.0, laugh=True)
    else:
        q = clamp((u - 4.0) / 1.0); O.update(x=PINEX + 70 + (1150 - PINEX - 70) * ease(q), feet=PINET + 330 + (FL - PINET - 330) * ease(q), fly=1.0 if q < 1 else 0.0)
    Kd.update(x=OUTX - 90); P.update(x=320)
    if u > 3.6 and u < GLOW_U: Kd.update(arm=120, arm_l=-40, look=(30, 0))
    sc.mid.append(lambda img, d: (d.line(wire_pts((Kd["x"] + 60, FL - 260), (OUTX + (0 if u > GLOW_U else 40), OUTY + (0 if u > GLOW_U else 30)), 60, 10), fill=(30, 60, 40), width=5),
                                   plug(d, OUTX + 40, OUTY + 30) if u < GLOW_U else None))
    if 4.0 < u < GLOW_U:
        n = 3 - min(2, int((u - 4.0) / 1.0))
        if u < 7.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 260), str(n), 200, YEL, pop((u - 4.0) % 1.0, 0.25)))
    if u > GLOW_U:
        q = u - GLOW_U
        if q < 0.5: sc.flash = 0.6 * (1 - q / 0.5)
        if q < 2.0: sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 230, "PLUG IN!", 150, pop(q, 0.3)))
        elif q < 5.0: sc.word("WOW!", 1010, 480, 150, YEL, q - 2.0)
        for nm in ("kid", "papa"): sc.A[nm].update(arm=165, arm_l=-165, laugh=True, feet=hop(u, 6, 30) if q < 3.0 else FL, look=(20, -30))
        O.update(laugh=True, arm=160, arm_l=-160)
        sc.over.append(lambda img, d: flakes(d, t, 40, 5))

MALLOW_T = (7.0, 7.8, 8.6)
def mug(d, x, y, col=RED, s=1.0, t=0.0, n=0):
    d.rounded_rectangle([x - 46 * s, y - 60 * s, x + 46 * s, y + 50 * s], radius=int(14 * s), fill=col, outline=OUTL, width=5)
    d.arc([x + 26 * s, y - 34 * s, x + 76 * s, y + 20 * s], 270, 90, fill=OUTL, width=int(12 * s)); d.arc([x + 26 * s, y - 34 * s, x + 76 * s, y + 20 * s], 270, 90, fill=col, width=int(6 * s))
    d.ellipse([x - 40 * s, y - 70 * s, x + 40 * s, y - 50 * s], fill=(120, 70, 40), outline=OUTL, width=3)
    for k in range(n): d.rounded_rectangle([x - 34 * s + 24 * k * s, y - 80 * s, x - 14 * s + 24 * k * s, y - 60 * s], radius=int(5 * s), fill=(255, 255, 255), outline=OUTL, width=2)
    for k in range(2):
        q = (t * 0.7 + k * 0.5) % 1; sx_ = x - 14 * s + 28 * k * s + 10 * math.sin(t * 3 + k)
        d.arc([sx_ - 14 * s, y - 120 * s - 60 * q * s, sx_ + 14 * s, y - 80 * s - 60 * q * s], 90, 270, fill=(255, 255, 255), width=int(5 * s))
@v
def V_cocoa(sc):
    u, t = sc.u, sc.t; cast(sc); sc.roof = ROOF_N; sc.all_lit = True; sc.tree_star = True
    P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["ollie"]
    P.update(x=660, arm=120, arm_l=-40, look=(20, 10)); Kd.update(x=330, arm=120, arm_l=-40, look=(20, 10)); O.update(x=1250, arm=100, arm_l=-30)
    n = sum(1 for x in MALLOW_T if u >= x)
    cheers = u > 12.6
    def mugs(img, d):
        for nm, col, s in (("papa", RED, 1.1), ("kid", BLUE, 0.9)):
            hx, hy = hand(sc.A[nm])
            if cheers: hx, hy = (900 if nm == "papa" else 860) + 30 * (nm == "papa"), 520
            mug(d, hx + 20, hy - 30, col, s, t, n)
        ox, oy = owl_eyes(O); mug(d, (980 if cheers else ox + 110), (540 if cheers else oy + 150), GREEN, 0.6, t, n)
        for k, st in enumerate(MALLOW_T):
            if st - 0.5 < u < st:
                q = (u - st + 0.5) / 0.5; hx, hy = hand(P)
                d.rounded_rectangle([hx - 14, 200 + (hy - 280) * q - 10, hx + 14, 200 + (hy - 280) * q + 14], radius=5, fill=(255, 255, 255), outline=OUTL, width=2)
    sc.over.append(mugs)
    for k, st in enumerate(MALLOW_T):
        if st < u < st + 1.0: sc.word(str(k + 1), 900 + 160 * k, 300, 100, PINK, u - st)
    if cheers:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=150, arm_l=-40, laugh=True)
        O.update(laugh=True, arm=150)
        if u < 14.4: sc.word("CHEERS!", 940, 300, 130, ORANGE, u - 12.6)
        sc.over.append(lambda img, d: [heart(d, 760 + 140 * k, 220 - 30 * ((u * 1.5 + k) % 2), 26) for k in range(3)])
    sc.over.append(lambda img, d: flakes(d, t, 36, 7))
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "HOT COCOA TIME!", u + 0.4, (150, 90, 50), y=300))

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc); sc.roof = ROOF_N; sc.all_lit = True; sc.tree_star = True
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 260), ("papa", 620)):
        a_ = sc.A[nm]; a_.update(x=x, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 40, laugh=True, tilt=8 * sw)
    sc.A["ollie"].update(x=1080 + 100 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 60, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True, turn=(ph / 8) % 1.0 if int(ph / 8) % 4 == 3 else 0.0)
    sc.A["frog"].update(x=820, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.over.append(lambda img, d: (flakes(d, t, 50, 6), K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5))))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "LIGHTS PARTY!", u + 0.4, PINK, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); sc.roof = ROOF_N; sc.all_lit = True; sc.tree_star = True
    sc.A["papa"].update(x=620); sc.A["kid"].update(x=260); sc.A["frog"].update(x=820)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["ollie"].update(x=1080, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.over.append(lambda img, d: flakes(d, t, 40, 8))
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Ollie will be back! Hoo-hoo-HOORAY!", 76, BROWN, pop(u - 9.0, 0.3)))
    if 9.0 < u < 12.0: sc.A["ollie"].update(turn=ease(clamp((u - 9.4) / 1.6)), laugh=False)

# ---------------- render ----------------
def bloom(img, glows):
    G = Image.new("RGB", (W // 4, H // 4), (0, 0, 0)); gd = ImageDraw.Draw(G)
    for (x, y, r, col) in glows:
        r4 = r / 4; gd.ellipse([x / 4 - r4, y / 4 - r4, x / 4 + r4, y / 4 + r4], fill=col)
    G = G.filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BILINEAR)
    return ImageChops.screen(img, G)

def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = te = TL[beat] + u
    sc.bg = "yard"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0; sc.glows = []; sc.dark = 0.0
    sc.wreath = False; sc.door_empty = False; sc.snowhead = False; sc.wrap = 0.0; sc.lit_papa = False; sc.blink_fast = 0.0
    sc.pine_front = None; sc.starhat = False; sc.needles = False; sc.carrot = False; sc.roof = 0; sc.all_lit = False; sc.tree_star = False
    V[beat](sc)
    if sc.bg == "yard": img = YARD.copy()
    elif sc.bg == "hill": img = HILL.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    if sc.bg == "yard":
        pine(d, PINEX, PINEB, PINET, lit=sc.all_lit, t=t, sc=sc)
        if sc.tree_star: topper(d, PINEX, PINET - 10, 56, t, True, sc)
        empty_door = sc.door_empty or (TL["try1"] + CRASH_U <= te < TL["lightup"])
        if not empty_door: wreath(d, WRX, WRY, 62, t, sc.all_lit, sc)
        if sc.roof > 0: light_string(sc, d, roof_path(), sc.roof, True, None, t, 1.0 if sc.all_lit else 0.0)
        if sc.all_lit:
            snowman(d, 1660, FL + 10, 0.85, t, True, sc)
            for wx in (150, 330): halo(sc, wx, 530, 90, (255, 210, 120))
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    if sc.glows:   # background glows (windows, tree, wreath) go BEHIND the cast
        img = bloom(img, sc.glows); d = ImageDraw.Draw(img); sc.glows = []
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and not a.get("nodraw") and not a.get("noshadow"):
            ST.shadow(d, a, FL + 4, (195, 205, 235))
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.wrap > 0: wrapped(d, sc, a, t, sc.wrap, sc.lit_papa, sc.blink_fast)
            if sc.wreath: wreath_collar(d, a, t)
            if sc.snowhead: snow_head(d, a, t)
            if sc.needles: needles(d, a, t)
            if sc.carrot: carrot(d, a["x"] + 20, B.head_y(a["s"], a["feet"]) + 40, 1.0)
            if sc.pine_front: pine(d, PINEX, PINEB, PINET, tiers=sc.pine_front)
            if sc.starhat: star_hat(d, sc, a, t)
    for f in sc.mid: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.over: f(img, d); d = ImageDraw.Draw(img)
    if sc.dark > 0:
        img = Image.blend(img, Image.new("RGB", img.size, (10, 12, 40)), sc.dark); d = ImageDraw.Draw(img)
    if sc.glows:
        img = bloom(img, sc.glows); d = ImageDraw.Draw(img)
    if sc.flash > 0:
        img = Image.blend(img, Image.new("RGB", img.size, (255, 255, 230)), clamp(sc.flash)); d = ImageDraw.Draw(img)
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
                if who == "papa" and abs(a_.get("rot", 0.0)) > 90: hx, hy = cmap(a_["x"], a_.get("cy", FL - 300) - 120)
                if who == "papa" and (sc.snowhead or sc.starhat): hy -= 80
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = P3X, 560
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "LIGHT-UP PAPA!", ORANGE, rw_txt="Earlier that evening...")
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
def _night_bg(cx, cy):
    img = B.gradient(W, H, (30, 40, 110), (140, 110, 200)).convert("RGB")
    rays = B.rays(W, H, (255, 240, 200), (255, 200, 120), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=110)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170))); d = ImageDraw.Draw(img); sky_night(img, d, 4)
    return img
class _G:
    def __init__(self): self.glows = []
def _apply_glow(img, g):
    G = Image.new("RGB", (W // 4, H // 4), (0, 0, 0)); gd = ImageDraw.Draw(G)
    for (x, y, r, col) in g.glows: r4 = r / 4; gd.ellipse([x / 4 - r4, y / 4 - r4, x / 4 + r4, y / 4 + r4], fill=col)
    return ImageChops.screen(img, G.filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BILINEAR))

def thumb_a(path):
    """LIGHT-UP PAPA?! - Papa wrapped in glowing lights, Little Star with the plug, Barsy laughing, Ollie flying, the lit house."""
    img = _night_bg(960, 460); d = ImageDraw.Draw(img); g = _G()
    moon(d, 1750, 150, 70)
    d.rectangle([-40, 640, 380, 1000], fill=(150, 160, 205), outline=OUTL, width=6)
    d.polygon([(-80, 640), (420, 640), (170, 500)], fill=(85, 78, 115), outline=OUTL)
    light_string(g, d, wire_pts((-20, 650), (400, 650), 20, 10), 7, True, None, 0.4, 0, 1.6)
    snow_ground(d, 980)
    a = dict(x=960, feet=1250, s=1.06, mirror=True, kind="papa")
    _stick(img, B.char_layer("papa", 1.06, mirror=True, mouth=1.0, brows=1, arm=125, arm_l=-125, look=(0, 0)), 960, 1250, 14); d = ImageDraw.Draw(img)
    wrapped(d, g, a, 0.35, 1.0, True, 0.0)
    for k in range(6): ST.whoosh_lines(d, 960 + (420 if k % 2 else -420), 430 + 90 * (k // 2), 1 if k % 2 else -1, 2, 120)
    B.star(d, 1430, 330, 80, YEL); d.line(wire_pts((1380, 380), (1200, 700), 80, 10), fill=(30, 60, 40), width=7); plug(d, 1380, 380, 1.6)
    S.ollie_sticker(img, 0.62, 1690, 1000, 14, t=0.2, fly=1.0, laugh=True, arm=165, arm_l=-165, tilt=-8); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1140, 12, rot=6); d = ImageDraw.Draw(img)
    S.frog_sticker(img, 470, 1075, 0.5, 0, 12); d = ImageDraw.Draw(img)
    img = _apply_glow(img, g); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["LIGHT-UP", "PAPA?!"], 420, 30, [140, 175], [(255, 255, 255), YEL])
    B.bubble(d, 1690, 90, "BLINK!", RED, 1.15)
    return S.thumb_save(img, path)

def thumb_b(path):
    """WHO'S THAT?! - Ollie huge with shining eyes popping out of the oak hollow at night, Papa + Barsy amazed."""
    img = _night_bg(1250, 450); d = ImageDraw.Draw(img); g = _G()
    moon(d, 300, 160, 70)
    d.polygon([(1150, 1100), (1200, 300), (1500, 300), (1560, 1100)], fill=(110, 80, 60), outline=OUTL)
    d.ellipse([1150, 320, 1550, 820], fill=(45, 30, 30), outline=OUTL, width=10)
    for (a_, b_) in (((1250, 320), (1000, 90)), ((1450, 320), (1750, 60))): d.line([a_, b_], fill=OUTL, width=70); d.line([a_, b_], fill=(110, 80, 60), width=56)
    S.ollie_sticker(img, 0.75, 1350, 860, 16, t=0.2, shock=True, brows=1, arm=160, arm_l=-160, mouth=0.9); d = ImageDraw.Draw(img)
    for sx in (-1, 1): g.glows.append((1350 + sx * 72, 420, 120, (255, 210, 80)))
    snow_ground(d, 960)
    _stick(img, B.char_layer("papa", 0.85, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-60, look=(30, -20)), 640, 1180, 14)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, mouth=1.0, brows=1, arm=160, arm_l=-160, look=(30, -20)), 250, 1120, 12); d = ImageDraw.Draw(img)
    S.frog_sticker(img, 930, 1040, 0.5, 0, 12); d = ImageDraw.Draw(img)
    knot(d, 1000, 950, 70, 0.0)
    img = _apply_glow(img, g); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["WHO'S", "THAT?!"], 400, 30, [160, 185], [(255, 255, 255), (255, 200, 60)])
    B.bubble(d, 1700, 90, "HOO?!", ORANGE, 1.2)
    return S.thumb_save(img, path)

def thumb_c(path):
    """TREE PAPA?! - Papa stuck in the pine with the golden star on his head, Little Star laughing, Ollie, Barsy."""
    img = _night_bg(960, 420); d = ImageDraw.Draw(img); g = _G()
    moon(d, 1700, 150, 70); snow_ground(d, 980)
    pine(d, 960, 1160, 160, lit=True, t=0.3, sc=g)
    a = dict(x=960, feet=1000, s=0.95, mirror=True, kind="papa")
    _stick(img, B.char_layer("papa", 0.95, mirror=True, mouth=1.0, brows=1, arm=160, arm_l=-160, look=(0, -10)), 960, 1000, 14); d = ImageDraw.Draw(img)
    pine(d, 960, 1160, 160, tiers=(0, 1), lit=True, t=0.3, sc=g)
    hx, hy = 960, B.head_y(0.95, 1000) - 230 * 0.95; topper(d, hx, hy - 30, 80, 0, True, g)
    S.ollie_sticker(img, 0.55, 1560, 860, 14, t=0.2, fly=1.0, laugh=True, arm=165, arm_l=-165); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 250, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    B.star(d, 1500, 300, 70, YEL)
    img = _apply_glow(img, g); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["TREE", "PAPA?!"], 380, 30, [160, 185], [(255, 255, 255), (120, 230, 120)])
    B.bubble(d, 1700, 90, "BOING!", PURP, 1.2)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_a(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_holiday_lights", (W, H))
