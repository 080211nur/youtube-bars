"""Papa's Garden Mix-Up! (Meet Dottie the Ladybug) — 16:9 STORY cartoon, ~8.2 min (2026-12-17, first long video of the day).
DOTTIE THE LADYBUG debuts (red shell with black dots, big blue eyes, curly antennae with yellow pom-poms, see-through wings,
yellow shoes; tiny and super quick, catchphrase "Dot, dot, ZOOM!").
Setting: an American BACKYARD (blue house, white picket fence, an empty garden bed), a scrolling chase past fences, houses,
sprinklers and laundry lines, and a flower meadow.
Story: Barsy finds a packet of SUNFLOWER SEEDS -> PLAN: dig, seeds, water, sun = flowers -> the flower pots wiggle... BZZZ...
"Who's that?!" DOTTIE zooms out and lands on Papa's head -> SONG 1 "My Flower Garden" -> COUNT 5 seeds with Dottie ->
TRY 1 Papa throws ALL the seeds, the bag rips: BIRDS land all over him (BIRD PAPA) -> TRY 2 the heavy watering can spins him
round and lands on his head (WATERING CAN HAT) -> call & response (DIG, say GROW, freeze like a flower) -> FROGGY hides in a
flower pot -> TRY 3 super plant food, the whole bottle: a GIANT SUNFLOWER shoots up with Papa in the middle (FLOWER PAPA, hook),
it bends like a slide -> sub BONK -> TRY 4 the rakes: BONK, BONK, BONK! -> sad -> Dottie: "Gardens grow SLOW! Dig, drop,
cover, water!" -> SONG 2 "Ten Little Sprouts" (count 1..10) -> TWIST: Froggy grabs a giant dandelion and the wind carries him
up and away -> CHASE (sprinkler SPLOOSH, laundry line ghost, wheelbarrow hop, Dottie blown back by the wind) -> QUIZ "Who can
catch Froggy up in the air?" -> Dottie's ZOOM: soft landing in the flowers -> ONE WEEK LATER the garden blooms -> flower crowns
for every friend -> reprise party -> outro.
Hook (first 5 s): FLOWER PAPA -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
DOTX, DS = 1560, 0.36          # Dottie (hovering)
GX = 1100                      # the garden bed (790..1410)
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); TEAL = (20, 150, 145); DRED = (215, 35, 50); PINK = (240, 100, 160)
DIRT = (150, 100, 60); DIRT2 = (115, 75, 42); STEM = (80, 170, 70); PETAL = (255, 200, 30)
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]

mel = S.mel
SONG1 = [
    mel("Dig a lit ~tle hole, so deep,", "G4 C5 C5 E5 D5 C5 A4", ".5 .5 .5 .5 1 1 4"),
    mel("Drop a seed in, time to sleep!", "A4 C5 D5 E5 G5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Pat the dirt and give a drink,", "E5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Dot, dot, ZOOM! What do you think?", "C5 C5 C5 E5 G5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Sun ~shine warm and rain ~drops slow,", "G4 C5 C5 E5 D5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Grow, grow, lit ~tle flow ~er, grow!", "A4 C5 D5 E5 G5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Red and yel ~low, pink and blue,", "E5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Flow ~er gar ~den, I love you!", "G5 E5 D5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One sprout, two sprouts, pop, pop, pop!", "C5 D5 E5 C5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Count the flow ~ers, do not stop!", "D5 E5 F5 D5 A5 G5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Three sprouts, four sprouts, in a row,", "E5 F5 G5 E5 C6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, sev ~en, watch them grow!", "G5 G5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Eight sprouts, nine sprouts, reach ~ing high,", "C5 D5 E5 C5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("TEN lit ~tle flow ~ers say hi!", "D5 E5 F5 D5 A5 G5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Dig and drop and cov ~er too,", "E5 E5 F5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Wa ~ter, sun, and love from you!", "G5 E5 G5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Thank you, Dot ~tie, Dot, dot, ZOOM!", "G5 E5 D5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 116, 112, 126
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 14.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 22.0), ("try2", 20.0), ("callresp", 14.0), ("froggy", 18.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 18.0), ("sad", 9.0), ("lesson", 23.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 18.0), ("chase", 48.0),
         ("quiz", 15.0), ("land", 22.0), ("bloom", 14.0), ("crowns", 19.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
GROW_U, SLIDE_U = 6.4, 15.0       # try3: the giant sunflower shoots up / bends down
HOOK_BEAT, HOOK_U = "try3", GROW_U + 1.0
SPEED = 450.0

DLG = [
    ("open", 1.0, "kid", "Papa, look! Seeds!"), ("open", 4.6, "papa", "Let's grow a flower garden!"), ("open", 8.6, "kid", "A BIG sunflower!"),
    ("plan", 0.6, "papa", "First we dig..."), ("plan", 4.4, "kid", "...then seeds and water!"), ("plan", 8.4, "star", "And sunshine!"),
    ("meet", 0.6, "kid", "The flowers are wiggling!"), ("meet", 2.6, "kid", "Who's that?!"), ("meet", 5.4, "dottie", "Dot, dot, ZOOM! I'm Dottie!"),
    ("meet", 8.6, "dottie", "I LOVE gardens!"), ("meet", 11.4, "papa", "She's on my head!"),
    ("count", 0.6, "dottie", "Count the seeds with me!"), ("count", 9.0, "kid", "FIVE seeds!"),
    ("try1", 0.6, "papa", "I'll throw ALL the seeds!"), ("try1", 3.8, "papa", "Whoops! The bag ripped!"), ("try1", 7.4, "kid", "Papa, BIRDS!"),
    ("try1", 12.4, "dottie", "Papa is a bird house!"), ("try1", 16.0, "papa", "Shoo, shoo, birdies!"),
    ("try2", 0.6, "papa", "Now, water! This can is HEAVY!"), ("try2", 4.4, "papa", "Whoa, whoa, WHOA!"), ("try2", 8.8, "kid", "Papa, look out!"),
    ("try2", 12.6, "dottie", "A watering can HAT!"), ("try2", 16.2, "papa", "Drip... drip..."),
    ("callresp", 0.6, "dottie", "Can you DIG like me?"), ("callresp", 4.6, "dottie", "Now say GROW!"), ("callresp", 8.6, "kid", "Freeze like a flower!"),
    ("froggy", 1.4, "kid", "Where is Froggy?"), ("froggy", 4.8, "papa", "Froggy? Froggy!"), ("froggy", 8.4, "dottie", "That pot is wiggling!"),
    ("froggy", 12.0, "frog", "Ribbit! Peek-a-boo!"), ("froggy", 14.6, "kid", "He was in the flower pot!"),
    ("try3", 0.6, "papa", "Super plant food! GROW FAST!"), ("try3", 3.0, "papa", "The WHOLE bottle!"), ("try3", 5.0, "kid", "Papa, not so much!"),
    ("try3", 10.0, "kid", "Papa is a FLOWER!"), ("try3", 13.4, "dottie", "Hold on, Papa!"), ("try3", 18.6, "papa", "That was fun!"),
    ("try4", 0.6, "papa", "Now I'll rake the leaves."), ("try4", 5.0, "kid", "Papa stepped on the rake!"), ("try4", 9.6, "kid", "AGAIN?!"),
    ("try4", 11.4, "dottie", "Watch the rakes, Papa!"), ("try4", 15.4, "papa", "A tiny rake?! Ow!"),
    ("sad", 1.0, "papa", "Our garden is a mess..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "dottie", "Gardens grow SLOW!"), ("lesson", 3.6, "dottie", "Dig, drop, cover..."), ("lesson", 7.4, "dottie", "...and a little water!"),
    ("lesson", 11.4, "kid", "And lots of sunshine!"), ("lesson", 15.0, "papa", "Slow and gentle!"), ("lesson", 18.6, "dottie", "Let's plant! ZOOM!"),
    ("twist", 0.6, "kid", "A giant dandelion!"), ("twist", 4.2, "frog", "Ribbit! Mine!"), ("twist", 6.4, "kid", "The wind!"),
    ("twist", 9.4, "papa", "Froggy is flying away!"), ("twist", 13.0, "dottie", "I'll follow him! ZOOM!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 9.4, "kid", "Look out! A sprinkler!"), ("chase", 16.0, "papa", "Sploosh!"),
    ("chase", 19.6, "kid", "The laundry!"), ("chase", 23.8, "papa", "Who turned off the lights?"), ("chase", 29.6, "kid", "A wheelbarrow!"),
    ("chase", 34.0, "papa", "Hop!"), ("chase", 40.6, "dottie", "Almost got him!"), ("chase", 44.4, "kid", "Oh no, the wind!"),
    ("land", 0.8, "kid", "Go, Dottie, go!"), ("land", 2.4, "dottie", "Dot, dot, ZOOM!"), ("land", 5.0, "dottie", "Got you, Froggy!"),
    ("land", 9.6, "frog", "Ribbit! Soft landing!"), ("land", 14.0, "papa", "Hooray for Dottie!"), ("land", 18.0, "kid", "Thank you, Dottie!"),
    ("bloom", 4.6, "kid", "WOW! Flowers!"), ("bloom", 8.6, "papa", "Our sunflower is SO tall!"), ("bloom", 11.4, "dottie", "Slow and gentle!"),
    ("crowns", 0.6, "dottie", "Flower crowns for everyone!"), ("crowns", 4.0, "kid", "Pink for me!"), ("crowns", 7.4, "papa", "A crown for Papa!"),
    ("crowns", 10.8, "kid", "One for Froggy!"), ("crowns", 14.0, "dottie", "And one for ME!"), ("crowns", 16.6, "frog", "Ribbit!"),
]
DLGT = ST.dialogue_times(TL, DLG)

# ---------------- props ----------------
def Tf(x, y, s, rot):
    ca, sa = math.cos(rot), math.sin(rot)
    return lambda px, py: (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)

def leaf(d, x, y, s=1.0, rot=0.0, col=(90, 180, 70)):
    ca, sa = math.cos(rot), math.sin(rot)
    pts = [(x + (24 * math.cos(a) * ca - 12 * math.sin(a) * sa) * s, y + (24 * math.cos(a) * sa + 12 * math.sin(a) * ca) * s) for a in np.linspace(0, 2 * math.pi, 12)]
    d.polygon(pts, fill=col, outline=OUTL)

def shovel(d, x, y, ang, s=1.0):
    T = Tf(x, y, s, ang)
    d.line([T(0, 0), T(0, -220)], fill=OUTL, width=int(18 * s)); d.line([T(0, 0), T(0, -220)], fill=(170, 110, 60), width=int(10 * s))
    d.line([T(-26, -220), T(26, -220)], fill=OUTL, width=int(16 * s))
    blade = [T(-38, 0), T(38, 0), T(30, 70), T(0, 96), T(-30, 70)]
    d.polygon(blade, fill=(200, 205, 215), outline=OUTL); d.line(blade + blade[:1], fill=OUTL, width=max(2, int(5 * s)))

def sun_head(d, cx, cy, R, rot=0.0, n=18):
    """a sunflower head: yellow petals + a brown seed disk."""
    if R < 4: return
    for k in range(n):
        a = rot + k * 2 * math.pi / n; b = 0.17
        pts = [(cx + R * 0.5 * math.cos(a - b), cy + R * 0.5 * math.sin(a - b)), (cx + R * math.cos(a), cy + R * math.sin(a)), (cx + R * 0.5 * math.cos(a + b), cy + R * 0.5 * math.sin(a + b))]
        d.polygon(pts, fill=PETAL if k % 2 else (255, 175, 20), outline=OUTL)
    r = R * 0.55; d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(140, 85, 40), outline=OUTL, width=max(2, int(R / 25)))
    for k in range(10):
        a = k * 2.4; rr = r * 0.75 * math.sqrt((k + 1) / 10)
        q = max(2, R / 30); d.ellipse([cx + rr * math.cos(a) - q, cy + rr * math.sin(a) - q, cx + rr * math.cos(a) + q, cy + rr * math.sin(a) + q], fill=(95, 55, 25))

def stalk(d, p0, p1, w=30, bend=0.0):
    """a green stem from p0 (bottom) to p1 (top); bend pushes the middle sideways."""
    mx, my = (p0[0] + p1[0]) / 2 + bend, (p0[1] + p1[1]) / 2
    pts = [((1 - q) ** 2 * p0[0] + 2 * (1 - q) * q * p0[0] + q * q * p1[0] + bend * 4 * q * (1 - q), (1 - q) ** 2 * p0[1] + 2 * (1 - q) * q * my + q * q * p1[1]) for q in np.linspace(0, 1, 14)]
    d.line(pts, fill=OUTL, width=int(w + 10), joint="curve"); d.line(pts, fill=STEM, width=int(w), joint="curve")
    return pts

def sunflower(d, x, base, h, R=90, sway=0.0):
    if h < 6: return
    top = (x + sway, base - h)
    pts = stalk(d, (x, base), top, max(8, R * 0.22))
    if h > 120:
        for k, q in enumerate((0.35, 0.6)):
            px, py = pts[int(q * 13)]; leaf(d, px + (1 if k else -1) * 40 * R / 90, py, 2.4 * R / 90, 0.5 if k else -0.5)
    sun_head(d, top[0], top[1], R, 0.1 * sway / 40)

def flower(d, x, base, h, col, k=1.0, r=34):
    """a little garden flower that grows with k (0..1)."""
    if k <= 0.02: return
    h = h * ease(k); top = (x, base - h)
    d.line([(x, base), top], fill=OUTL, width=12); d.line([(x, base), top], fill=STEM, width=7)
    if h > 40: leaf(d, x + 18, base - h * 0.4, 1.0, 0.5)
    rr = r * clamp(k * 1.3)
    if rr < 3: return
    for j in range(5):
        a = j * 2 * math.pi / 5 - math.pi / 2; px, py = top[0] + rr * 0.75 * math.cos(a), top[1] + rr * 0.75 * math.sin(a)
        d.ellipse([px - rr * 0.55, py - rr * 0.55, px + rr * 0.55, py + rr * 0.55], fill=col, outline=OUTL, width=3)
    d.ellipse([top[0] - rr * 0.38, top[1] - rr * 0.38, top[0] + rr * 0.38, top[1] + rr * 0.38], fill=YEL, outline=OUTL, width=3)

def sprout(d, x, base, k=1.0):
    if k <= 0.02: return
    h = 70 * ease(clamp(k)); top = (x, base - h)
    d.line([(x, base), top], fill=OUTL, width=11); d.line([(x, base), top], fill=STEM, width=6)
    s = clamp(k * 1.5); leaf(d, x - 20 * s, top[1] + 4, 1.0 * s, -0.4, (110, 200, 80)); leaf(d, x + 20 * s, top[1] + 4, 1.0 * s, 0.4, (110, 200, 80))

def seed(d, x, y, r=8, rot=0.0):
    T = Tf(x, y, r / 8, rot)
    pts = [T(8 * math.cos(a), 5 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 10)]
    d.polygon(pts, fill=(70, 65, 70), outline=OUTL); d.line([T(-5, 0), T(5, 0)], fill=(220, 220, 220), width=max(1, int(r / 4)))

def mound(d, x, base, w=70):
    d.chord([x - w / 2, base - 26, x + w / 2, base + 20], 180, 360, fill=DIRT, outline=OUTL, width=3)

def hole(d, x, base, w=90):
    d.ellipse([x - w / 2, base - 14, x + w / 2, base + 16], fill=DIRT2, outline=OUTL, width=3)

def packet(d, x, y, s=1.0, rot=0.0, rip=0.0):
    """a seed packet with a sunflower picture; rip > 0 = torn top."""
    T = Tf(x, y, s, rot)
    body = [T(-60, -80), T(60, -80), T(60, 80), T(-60, 80)]
    d.polygon(body, fill=(255, 245, 215), outline=OUTL); d.line(body + body[:1], fill=OUTL, width=max(2, int(5 * s)))
    c = T(0, -10); sun_head(d, c[0], c[1], 46 * s, rot, 12)
    for k in range(2):
        a, b = T(-44, 46 + 16 * k), T(44, 46 + 16 * k); d.line([a, b], fill=(120, 170, 90), width=max(2, int(6 * s)))
    if rip > 0:
        d.polygon([T(-60, -80), T(60, -80), T(40, -96 - 30 * rip), T(10, -80 - 10 * rip), T(-20, -100 - 30 * rip)], fill=(255, 245, 215), outline=OUTL)

def bird(d, x, y, s=1.0, flap=0.0, col=(80, 150, 235), mirror=False):
    sx = -1 if mirror else 1
    d.polygon([(x - sx * 28 * s, y - 2 * s), (x - sx * 60 * s, y - 22 * s), (x - sx * 56 * s, y + 8 * s)], fill=col, outline=OUTL)
    d.ellipse([x - 36 * s, y - 28 * s, x + 36 * s, y + 26 * s], fill=col, outline=OUTL, width=max(2, int(4 * s)))
    d.ellipse([x - 18 * s, y - 4 * s, x + 26 * s, y + 22 * s], fill=(255, 235, 210))
    hx, hy = x + sx * 26 * s, y - 28 * s
    d.ellipse([hx - 22 * s, hy - 22 * s, hx + 22 * s, hy + 22 * s], fill=col, outline=OUTL, width=max(2, int(4 * s)))
    d.polygon([(hx + sx * 18 * s, hy - 4 * s), (hx + sx * 40 * s, hy + 2 * s), (hx + sx * 18 * s, hy + 9 * s)], fill=ORANGE, outline=OUTL)
    d.ellipse([hx + sx * 4 * s - 5 * s, hy - 8 * s, hx + sx * 4 * s + 5 * s, hy + 2 * s], fill=OUTL)
    wy = -30 * s * flap
    d.polygon([(x - 18 * s, y - 6 * s), (x + 16 * s, y - 8 * s), (x - sx * 6 * s, y + 14 * s + wy * 2)] if flap < 0.2 else
              [(x - 16 * s, y - 8 * s), (x + 14 * s, y - 8 * s), (x - sx * 20 * s, y - 50 * s * flap)], fill=tuple(int(v * 0.8) for v in col), outline=OUTL)

def wcan(d, x, y, s=1.0, rot=0.0, col=(60, 165, 120)):
    """a watering can centred at (x, y); rot=pi = upside down (hat)."""
    T = Tf(x, y, s, rot)
    sp0, sp1 = T(58, 20), T(150, -70)
    d.line([sp0, sp1], fill=OUTL, width=int(26 * s)); d.line([sp0, sp1], fill=col, width=int(16 * s))
    r = T(158, -78); d.ellipse([r[0] - 22 * s, r[1] - 22 * s, r[0] + 22 * s, r[1] + 22 * s], fill=(230, 200, 70), outline=OUTL, width=max(2, int(4 * s)))
    hd = [T(-40, -50), T(-20, -105), T(30, -105), T(45, -50)]
    d.line(hd, fill=OUTL, width=int(22 * s), joint="curve"); d.line(hd, fill=col, width=int(12 * s), joint="curve")
    body = [T(-62, -55), T(62, -55), T(72, 55), T(-72, 55)]
    d.polygon(body, fill=col, outline=OUTL); d.line(body + body[:1], fill=OUTL, width=max(2, int(5 * s)))
    band = [T(-66, -10), T(66, -10), T(68, 10), T(-68, 10)]; d.polygon(band, fill=(240, 240, 240))

def food(d, x, y, s=1.0, rot=0.0):
    """the super plant food bottle (green with a sprout label)."""
    T = Tf(x, y, s, rot)
    body = [T(-36, -60), T(36, -60), T(36, 64), T(-36, 64)]
    d.polygon([T(-15, -60), T(15, -60), T(15, -92), T(-15, -92)], fill=(90, 200, 110), outline=OUTL)
    d.polygon([T(-19, -92), T(19, -92), T(19, -114), T(-19, -114)], fill=RED, outline=OUTL)
    d.polygon(body, fill=(90, 200, 110), outline=OUTL); d.line(body + body[:1], fill=OUTL, width=max(2, int(5 * s)))
    d.polygon([T(-36, -24), T(36, -24), T(36, 34), T(-36, 34)], fill=(255, 235, 120))
    c = T(0, 18); top = T(0, -14); d.line([c, top], fill=STEM, width=max(2, int(6 * s)))
    leaf(d, top[0] - 10 * s, top[1] + 4 * s, 0.6 * s, -0.4); leaf(d, top[0] + 10 * s, top[1] + 4 * s, 0.6 * s, 0.4)
    return T(0, -114)

def pot(d, x, base, s=1.0, wig=0.0, t=0.0, plant=True):
    a = wig * 0.12 * math.sin(t * 30)
    T = Tf(x, base, s, a)
    body = [T(-80, 0), T(80, 0), T(100, -150), T(-100, -150)]
    d.polygon(body, fill=(215, 110, 70), outline=OUTL); d.line(body + body[:1], fill=OUTL, width=max(2, int(5 * s)))
    rim = [T(-118, -150), T(118, -150), T(118, -192), T(-118, -192)]
    d.polygon(rim, fill=(230, 130, 85), outline=OUTL); d.line(rim + rim[:1], fill=OUTL, width=max(2, int(5 * s)))
    if plant:
        for k, c in enumerate((PINK, YEL)):
            b = T(-40 + 80 * k, -190); tp = T(-60 + 120 * k, -330)
            d.line([b, tp], fill=OUTL, width=int(12 * s)); d.line([b, tp], fill=STEM, width=int(7 * s))
            r = 26 * s
            for j in range(5):
                aa = j * 1.2566; d.ellipse([tp[0] + r * math.cos(aa) - r * 0.6, tp[1] + r * math.sin(aa) - r * 0.6, tp[0] + r * math.cos(aa) + r * 0.6, tp[1] + r * math.sin(aa) + r * 0.6], fill=c, outline=OUTL, width=2)
            d.ellipse([tp[0] - r * 0.4, tp[1] - r * 0.4, tp[0] + r * 0.4, tp[1] + r * 0.4], fill=ORANGE)
def pot_front(d, x, base, s=1.0, wig=0.0, t=0.0):
    """only the front of the pot (drawn over Froggy when he hides inside)."""
    pot(d, x, base, s, wig, t, plant=False)

def rake(d, px, py, ang, L=400, s=1.0):
    """garden rake: tines at the pivot (px, py), the handle points at angle ang (deg, 0 = lying to the right)."""
    a = math.radians(ang); tip = (px + L * math.cos(a), py - L * math.sin(a))
    d.line([(px, py), tip], fill=OUTL, width=int(18 * s)); d.line([(px, py), tip], fill=(195, 140, 80), width=int(10 * s))
    nx, ny = math.sin(a), math.cos(a)
    c0, c1 = (px - nx * 55 * s, py - ny * 55 * s), (px + nx * 55 * s, py + ny * 55 * s)
    d.line([c0, c1], fill=OUTL, width=int(18 * s)); d.line([c0, c1], fill=(150, 155, 165), width=int(10 * s))
    for k in range(6):
        q = k / 5; bx, by = c0[0] + (c1[0] - c0[0]) * q, c0[1] + (c1[1] - c0[1]) * q
        d.line([(bx, by), (bx - 26 * s * math.cos(a), by + 26 * s * math.sin(a))], fill=OUTL, width=max(2, int(6 * s)))

def dandelion(d, x, y, r=90, k=1.0, seed_=3):
    """a white fluffy dandelion puff centred at (x, y)."""
    if r * k < 4: return
    rnd = random.Random(seed_); R = r * k
    d.ellipse([x - R * 0.92, y - R * 0.92, x + R * 0.92, y + R * 0.92], fill=(248, 250, 252))
    for j in range(34):
        a = j * 2 * math.pi / 34 + rnd.uniform(-0.05, 0.05); rr = R * rnd.uniform(0.85, 1.05)
        ex, ey = x + rr * math.cos(a), y + rr * math.sin(a)
        d.line([(x, y), (ex, ey)], fill=(205, 210, 215), width=2)
        d.ellipse([ex - 7, ey - 7, ex + 7, ey + 7], fill=(255, 255, 255), outline=(180, 185, 195), width=2)
    d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=(200, 190, 120), outline=OUTL, width=3)

def fluff(d, x, y, s=1.0):
    """one flying dandelion seed (parachute)."""
    d.line([(x, y), (x, y + 30 * s)], fill=(190, 195, 200), width=2)
    for j in range(7):
        a = math.pi + j * math.pi / 6; d.line([(x, y), (x + 18 * s * math.cos(a), y + 18 * s * math.sin(a))], fill=(255, 255, 255), width=2)
    d.ellipse([x - 3, y + 28 * s, x + 3, y + 34 * s], fill=(150, 120, 80))

def crown(d, x, y, s=1.0):
    """a flower crown sitting on a head whose top is at (x, y)."""
    d.arc([x - 100 * s, y - 10 * s, x + 100 * s, y + 50 * s], 180, 360, fill=STEM, width=max(3, int(10 * s)))
    for k in range(7):
        a = math.pi + (k + 0.5) * math.pi / 7; px, py = x + 100 * s * math.cos(a), y + 20 * s + 30 * s * math.sin(a)
        r = 17 * s; c = (PINK, YEL, (120, 170, 240), (255, 120, 80), (190, 120, 230), (255, 255, 255), PINK)[k]
        for j in range(5):
            aa = j * 1.2566; d.ellipse([px + r * 0.7 * math.cos(aa) - r * 0.55, py + r * 0.7 * math.sin(aa) - r * 0.55, px + r * 0.7 * math.cos(aa) + r * 0.55, py + r * 0.7 * math.sin(aa) + r * 0.55], fill=c, outline=OUTL, width=2)
        d.ellipse([px - r * 0.35, py - r * 0.35, px + r * 0.35, py + r * 0.35], fill=YEL)

def heart(d, x, y, r, col=RED):
    d.ellipse([x - r, y - r * 0.8, x, y + r * 0.2], fill=col); d.ellipse([x, y - r * 0.8, x + r, y + r * 0.2], fill=col)
    d.polygon([(x - r * 0.95, y - r * 0.2), (x + r * 0.95, y - r * 0.2), (x, y + r)], fill=col)

def drops(d, x, y, tt, n=12, col=(90, 170, 240), spread=500, seed_=5):
    rnd = random.Random(seed_)
    for k in range(n):
        a = rnd.uniform(-2.8, -0.3); sp = rnd.uniform(0.5, 1.0) * spread; px = x + sp * math.cos(a) * tt; py = y + sp * math.sin(a) * tt + 900 * tt * tt
        r = rnd.uniform(8, 16); d.ellipse([px - r, py - r * 1.3, px + r, py + r], fill=col, outline=(40, 110, 200), width=2)

def thought(d, x, y, k, t=0.0):
    """a dream cloud with a big sunflower inside."""
    if k < 0.05: return
    for j, (dx, dy, r) in enumerate(((-120, 0, 120), (0, -40, 150), (120, 0, 120), (0, 60, 120))):
        d.ellipse([x + (dx - r) * k, y + (dy - r) * k, x + (dx + r) * k, y + (dy + r) * k], fill=(255, 255, 255), outline=OUTL, width=5)
    for (dx, dy, r) in ((-220, 160, 26), (-270, 220, 16)): d.ellipse([x + (dx - r) * k, y + (dy - r) * k, x + (dx + r) * k, y + (dy + r) * k], fill=(255, 255, 255), outline=OUTL, width=4)
    d.ellipse([x - 150 * k, y - 160 * k, x + 150 * k, y + 160 * k], fill=(255, 255, 255))
    sun_head(d, x, y - 10 * k, 120 * k, 0.2 * math.sin(t * 2))

def flower_patch(d, x, base, s=1.0, wig=0.0, t=0.0):
    """tall flowers by the fence (Dottie hides in them)."""
    for k, (dx, h, c) in enumerate(((-130, 300, PINK), (-60, 380, YEL), (10, 330, (120, 170, 240)), (80, 400, (255, 120, 80)), (150, 300, PURP))):
        sw = wig * 24 * math.sin(t * 22 + k * 1.3)
        top = (x + dx * s + sw, base - h * s)
        d.line([(x + dx * s, base), top], fill=OUTL, width=14); d.line([(x + dx * s, base), top], fill=STEM, width=8)
        leaf(d, x + dx * s + 18, base - h * s * 0.45, 1.5, 0.5)
        r = 44 * s
        for j in range(6):
            a = j * 1.047 + k; d.ellipse([top[0] + r * 0.7 * math.cos(a) - r * 0.55, top[1] + r * 0.7 * math.sin(a) - r * 0.55, top[0] + r * 0.7 * math.cos(a) + r * 0.55, top[1] + r * 0.7 * math.sin(a) + r * 0.55], fill=c, outline=OUTL, width=3)
        d.ellipse([top[0] - r * 0.38, top[1] - r * 0.38, top[0] + r * 0.38, top[1] + r * 0.38], fill=YEL, outline=OUTL, width=3)
    for k in range(7):
        bx = x + (-180 + 60 * k) * s; d.ellipse([bx - 50, base - 60, bx + 50, base + 20], fill=(80, 170, 75), outline=OUTL, width=4)

def sprinkler(d, x, base, t, on=True):
    d.rectangle([x - 40, base - 16, x + 40, base + 6], fill=(255, 205, 60), outline=OUTL, width=4)
    d.rectangle([x - 8, base - 60, x + 8, base - 16], fill=(170, 170, 180), outline=OUTL, width=3)
    if not on: return
    a0 = math.sin(t * 2.4) * 0.9
    for j in range(5):
        for q in np.linspace(0.08, 1, 9):
            ang = -math.pi / 2 + a0 + (j - 2) * 0.16; vx, vy = 900 * math.cos(ang) * q * 0.5, -620 * q + 700 * q * q
            px, py = x + vx, base - 60 + vy + 0 * math.sin(ang)
            r = 9 - 4 * q; d.ellipse([px - r, py - r, px + r, py + r], fill=(110, 190, 245), outline=(40, 110, 200), width=1)

def laundry(d, x, y, sheet=True, t=0.0):
    """a clothesline: two posts, a shirt, socks and a big white sheet in the middle."""
    for px in (x - 420, x + 420):
        d.rectangle([px - 12, y - 20, px + 12, FL + 10], fill=(170, 120, 80), outline=OUTL, width=4)
    d.line([(x - 420, y), (x, y + 30), (x + 420, y)], fill=(240, 240, 240), width=5)
    sw = 8 * math.sin(t * 3)
    d.polygon([(x - 340, y + 12), (x - 220, y + 18), (x - 200, y + 70), (x - 240, y + 66), (x - 244, y + 190 + sw), (x - 320, y + 186 + sw), (x - 322, y + 66), (x - 362, y + 72)], fill=(80, 170, 230), outline=OUTL)
    if sheet:
        d.polygon([(x - 140, y + 26), (x + 120, y + 26), (x + 128 + sw, y + 330), (x - 132 + sw, y + 330)], fill=(255, 255, 255), outline=OUTL)
        for k in range(4): d.line([(x - 90 + 60 * k, y + 60), (x - 86 + 60 * k + sw, y + 300)], fill=(220, 225, 235), width=4)
    for k, c in enumerate((RED, YEL)):
        sx = x + 230 + 70 * k; d.polygon([(sx, y + 16), (sx + 30, y + 14), (sx + 30, y + 100), (sx + 60, y + 120), (sx + 56, y + 144), (sx, y + 130)], fill=c, outline=OUTL)

def barrow(d, x, base):
    d.ellipse([x - 160, base - 70, x - 60, base + 30], fill=(60, 60, 70), outline=OUTL, width=5)
    d.ellipse([x - 130, base - 40, x - 90, base], fill=(170, 170, 180))
    d.polygon([(x - 200, base - 200), (x + 120, base - 200), (x + 70, base - 80), (x - 150, base - 80)], fill=RED, outline=OUTL)
    d.line([(x - 200, base - 200), (x + 120, base - 200), (x + 70, base - 80), (x - 150, base - 80), (x - 200, base - 200)], fill=OUTL, width=6)
    for sy in (-1, 1): d.line([(x + 60, base - 120), (x + 240, base - 150 + sy * 6)], fill=OUTL, width=12)
    d.line([(x + 40, base - 80), (x + 60, base + 20)], fill=OUTL, width=10)
    for k in range(4): d.ellipse([x - 160 + 60 * k, base - 240, x - 100 + 60 * k, base - 190], fill=DIRT, outline=OUTL, width=3)

# ---------------- backgrounds ----------------
GROUND = 820
def sky(img, d, i=0):
    for (x, y, s) in [(520 + 200 * i, 110, 0.7), (1150 - 100 * i, 80, 0.6), (1600, 170, 0.5)]: K.cloud(d, x, y, s)
    d.ellipse([1700, 40, 1860, 200], fill=(255, 225, 90)); d.ellipse([1720, 60, 1840, 180], fill=(255, 240, 140))
def oak(d, x, base, s=1.0):
    d.polygon([(x - 70 * s, base), (x - 50 * s, base - 420 * s), (x + 50 * s, base - 420 * s), (x + 70 * s, base)], fill=(140, 90, 50), outline=OUTL)
    d.line([(x - 70 * s, base), (x - 50 * s, base - 420 * s)], fill=OUTL, width=5); d.line([(x + 70 * s, base), (x + 50 * s, base - 420 * s)], fill=OUTL, width=5)
    for (dx, dy, r) in ((-150, -520, 150), (0, -620, 180), (150, -520, 150), (-60, -460, 140), (90, -440, 140)):
        d.ellipse([x + (dx - r) * s, base + (dy - r) * s, x + (dx + r) * s, base + (dy + r) * s], fill=(80, 175, 80), outline=OUTL, width=5)
    for (dx, dy, r) in ((-90, -600, 60), (80, -680, 70), (180, -540, 50)):
        d.ellipse([x + (dx - r) * s, base + (dy - r) * s, x + (dx + r) * s, base + (dy + r) * s], fill=(110, 200, 100))
def picket(d, x0, x1, y0, y1, col=(252, 252, 246)):
    d.rectangle([x0, y0 + 50, x1, y0 + 70], fill=col, outline=OUTL, width=3); d.rectangle([x0, y1 - 60, x1, y1 - 40], fill=col, outline=OUTL, width=3)
    for x in range(int(x0), int(x1), 56):
        d.polygon([(x + 6, y1), (x + 6, y0 + 20), (x + 23, y0), (x + 40, y0 + 20), (x + 40, y1)], fill=col, outline=OUTL)
def house(d, x, base, w, h, col, roof=(200, 80, 70)):
    d.rectangle([x - w / 2, base - h, x + w / 2, base], fill=col, outline=OUTL, width=5)
    for k in range(1, int(h / 34)): d.line([(x - w / 2 + 4, base - h + 34 * k), (x + w / 2 - 4, base - h + 34 * k)], fill=tuple(int(v * 0.9) for v in col), width=2)
    d.polygon([(x - w / 2 - 30, base - h), (x + w / 2 + 30, base - h), (x, base - h - w * 0.45)], fill=roof, outline=OUTL)
    for wx in (x - w * 0.25, x + w * 0.25):
        d.rectangle([wx - 40, base - h * 0.7 - 40, wx + 40, base - h * 0.7 + 40], fill=(200, 230, 255), outline=(255, 255, 255), width=8)
        d.line([(wx, base - h * 0.7 - 36), (wx, base - h * 0.7 + 36)], fill=(255, 255, 255), width=5)
def bed(d):
    d.polygon([(790, FL - 34), (1410, FL - 34), (1440, FL + 44), (760, FL + 44)], fill=DIRT, outline=OUTL)
    d.line([(790, FL - 34), (1410, FL - 34), (1440, FL + 44), (760, FL + 44), (790, FL - 34)], fill=OUTL, width=5)
    for k in range(3): d.line([(800 + 6 * k, FL - 14 + 20 * k), (1420 - 6 * k, FL - 14 + 20 * k)], fill=DIRT2, width=4)
def make_yard():
    img = B.gradient(W, H, (120, 195, 255), (220, 245, 255)).convert("RGB"); d = ImageDraw.Draw(img); sky(img, d)
    d.ellipse([-300, 560, 1100, 900], fill=(140, 205, 110), outline=OUTL, width=4); d.ellipse([800, 580, 2300, 900], fill=(150, 212, 118), outline=OUTL, width=4)
    oak(d, 1720, GROUND + 10, 0.85)
    picket(d, 340, W + 40, 640, GROUND)
    # the blue house on the left
    d.rectangle([-30, 360, 330, GROUND], fill=(120, 170, 225), outline=OUTL, width=6)
    for k in range(1, 14): d.line([(-26, 360 + 34 * k), (326, 360 + 34 * k)], fill=(105, 155, 210), width=2)
    d.polygon([(-60, 360), (370, 360), (150, 200)], fill=(90, 90, 110), outline=OUTL)
    d.rectangle([90, 440, 230, 580], fill=(200, 230, 255), outline=(255, 255, 255), width=10)
    d.line([(160, 444), (160, 576)], fill=(255, 255, 255), width=6); d.line([(94, 510), (226, 510)], fill=(255, 255, 255), width=6)
    d.rectangle([70, 580, 250, 600], fill=(255, 255, 255), outline=OUTL, width=3)
    for k in range(4): d.ellipse([84 + 42 * k, 556, 116 + 42 * k, 588], fill=(PINK, YEL, RED, PURP)[k], outline=OUTL, width=2)
    d.rectangle([0, GROUND, W, H], fill=(115, 200, 90)); d.line([(0, GROUND), (W, GROUND)], fill=OUTL, width=5)
    K.flowers(d, W, 1010, H - 10, seed=4, n=16)
    bed(d)
    return img
TILE_KIND = ["fence", "garden", "fence", "trees", "garden", "fence"]
HOUSE_COLS = [((250, 215, 120), (190, 80, 70)), ((240, 170, 190), (110, 100, 140)), ((170, 220, 170), (200, 90, 70)), ((250, 245, 235), (80, 120, 190))]
def make_tile(kind, i):
    img = B.gradient(W, H, (120, 195, 255), (220, 245, 255)).convert("RGB"); d = ImageDraw.Draw(img)
    K.cloud(d, 300 + 400 * (i % 3), 120, 0.6)
    d.ellipse([-300, 520, 1200, 800], fill=(140, 205, 110), outline=OUTL, width=4); d.ellipse([900, 540, 2300, 800], fill=(150, 212, 118), outline=OUTL, width=4)
    if kind == "fence":
        for k, x in enumerate((330, 960, 1590)):
            c, r = HOUSE_COLS[(k + i) % 4]; house(d, x, 760, 380, 300, c, r)
        picket(d, -20, W + 40, 690, 830)
    elif kind == "garden":
        for k, x in enumerate((250, 1650)): oak(d, x, 780, 0.6)
        for row in range(2):
            y = 720 + 50 * row; d.rectangle([450, y, 1450, y + 30], fill=DIRT, outline=OUTL, width=3)
            for k in range(16): flower(d, 480 + 62 * k + 20 * row, y + 10, 70, RC[(k + row) % 6], 1.0, 22)
    else:
        for k, x in enumerate((300, 960, 1600)): oak(d, x, 800, 0.55 + 0.1 * (k % 2))
    d.rectangle([0, 830, W, H], fill=(115, 200, 90)); d.line([(0, 830), (W, 830)], fill=OUTL, width=5)
    d.rectangle([0, 905, W, 1000], fill=(215, 215, 222)); d.line([(0, 905), (W, 905)], fill=OUTL, width=4); d.line([(0, 1000), (W, 1000)], fill=OUTL, width=4)
    for k in range(10): d.line([(k * 200 + 100, 905), (k * 200 + 100, 1000)], fill=(185, 185, 195), width=4)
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
LBX = 1180                         # the flower bed in the meadow (soft landing)
def make_meadow():
    img = make_tile("garden", 1).copy(); d = ImageDraw.Draw(img)
    d.ellipse([LBX - 330, FL - 60, LBX + 330, FL + 60], fill=(95, 180, 80), outline=OUTL, width=5)
    return img
YARD = make_yard(); MEADOW = make_meadow()
SEEDX = [860, 980, 1100, 1220, 1340]
SPX = [835 + 59 * k for k in range(10)]

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def tweet(mix, st, amp=0.08): mix.add(st, S.whistle_slide(2300, 3100, 0.07, amp)); mix.add(st + 0.1, S.whistle_slide(2500, 3300, 0.07, amp))
def glug(mix, st, n=4, amp=0.14):
    for k in range(n): mix.tone(st + k * 0.22, 170 + 40 * (k % 2), 0.12, amp, "wood")
def rip(mix, st, amp=0.3): mix.add(st, S.whoosh(0.35, amp, False, seed=int(st * 7) % 91))
def wind(mix, st, dur=1.6, amp=0.3): mix.add(st, S.whoosh(dur, amp, True, seed=int(st * 3) % 77))
def buzz(mix, st, dur=0.6, amp=0.1): mix.add(st, S.dottie_buzz(dur, amp))
def bonk(mix, st, amp=0.7): S.hit(mix, st, amp); mix.thud(st, amp * 0.7); mix.boing(st + 0.05, amp * 0.5)
def splashx(mix, st, big=1.0): mix.add(st, S.splash(0.9 + 0.6 * big, 0.35 + 0.2 * big, seed=int(st * 7) % 83))
def chimes(mix, st, amp=0.12): mix.chime(st, (1046.5, 1318.5, 1568.0, 2093.0), amp)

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
    for k in range(3): mix.tone(T + 3.0 + k * 0.2, NOTE[["C5", "E5", "G5"][k]], 0.12, 0.08, "toy")
    mix.pop(T + 8.6, 0.5); chimes(mix, T + 8.8, 0.14); mix.add(T + 9.4, B.word_wow(), 0.9, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 100)
    for k, st in enumerate((2.0, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 3.4, "sneaky", 0.4)
    for k in range(4): buzz(mix, T + 0.6 + k * 0.7, 0.5, 0.08)
    S.dottie_zoom_sfx(mix, T + 3.2, 0.35); chimes(mix, T + 4.4, 0.12)
    ST.bed(mix, T + 4.2, T + 14, "happy", 0.34, 118); mix.add(T + 6.6, B.word_yay(), 0.9, mouth="kid")
    buzz(mix, T + 10.0, 0.6, 0.1); mix.pop(T + 10.6, 0.5); mix.add(T + 12.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); buzz(mix, T + 13.0, 0.8, 0.08)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["dottie"] * 2 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 3: S.dottie_zoom_sfx(mix, L["t0"] + 1.0, 0.18)
        if L["li"] == 5:
            for k in range(3): mix.pop(L["t0"] + 1.0 + k * 0.5, 0.2)
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k, st in enumerate(SEED_C): mix.add(T + st - 0.5, S.whistle_slide(1200, 500, 0.4, 0.06)); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.2)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + RIP_U, "happy", 0.34, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.add(T + THROW_U, S.whoosh(0.4, 0.2)); rip(mix, T + RIP_U, 0.4); mix.add(T + RIP_U + 0.1, S.whistle_slide(900, 300, 0.6, 0.1))
    for k in range(10): mix.tone(T + RIP_U + 0.3 + k * 0.08, 2000 - 90 * k, 0.05, 0.05, "glock")
    ST.bed(mix, T + RIP_U + 0.4, T + 21, "happy", 0.28, 120)
    for k in range(N_BIRD): tweet(mix, T + BIRD_U + k * BIRD_GAP, 0.09); mix.add(T + BIRD_U + k * BIRD_GAP - 0.2, S.whoosh(0.25, 0.06, seed=k))
    for k in range(10): tweet(mix, T + BIRD_U + 2.4 + k * 0.7, 0.06)
    mix.add(T + 8.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(8): mix.add(T + FLY_U + k * 0.12, S.whoosh(0.2, 0.08, seed=30 + k)); tweet(mix, T + FLY_U + k * 0.15, 0.07)
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + 2.4, "sneaky", 0.34, 110); S.banner_sfx(mix, T + 0.2, 0.5); mix.thud(T + 1.2, 0.4)
    ST.bed(mix, T + 2.4, T + CAN_U, "chase", 0.34)
    for k in range(8): mix.add(T + 2.6 + k * 0.62, S.whoosh(0.5, 0.15, seed=k + 3))
    mix.add(T + 4.4, whoa(), 0.8, mouth="papa")
    mix.add(T + CAN_U, S.whistle_slide(400, 1300, 0.5, 0.12)); mix.tone(T + CAN_U + 0.6, 300, 0.3, 0.2, "wood"); mix.thud(T + CAN_U + 0.6, 0.5)
    splashx(mix, T + CAN_U + 0.7, 1.2)
    for k in range(8): mix.tone(T + CAN_U + 1.2 + k * 0.15, 1800 - 100 * k, 0.08, 0.05, "glock")
    ST.bed(mix, T + CAN_U + 1.2, T + 20, "happy", 0.3, 120); mix.add(T + 10.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(5): mix.tone(T + 16.4 + k * 0.6, 1400, 0.06, 0.06, "glock")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.36, 120); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(6): mix.thud(T + 1.6 + k * 0.5, 0.15)
    mix.add(T + 5.6, B.word_yay(), 1.0, mouth="kid"); mix.riser(T + 5.4, 1.2, 0.1)
    mix.tone(T + 9.6, 880, 0.12, 0.15, "toy"); mix.gong(T + 9.6, 0.15)
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 18, "sneaky", 0.34, 104); mix.boing(T + 0.8, 0.4); mix.pop(T + 1.6, 0.3)
    buzz(mix, T + 7.8, 0.6, 0.1)
    for k in range(6): mix.tone(T + 8.6 + k * 0.4, 300 + 30 * k, 0.08, 0.12, "wood")
    mix.pop(T + 11.6, 0.6); chimes(mix, T + 11.8, 0.12); mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + GROW_U, "sneaky", 0.36, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.chime(T + 1.0, (1318.5, 1568.0, 2093.0), 0.08)
    glug(mix, T + 2.6, 9, 0.12); mix.riser(T + 4.6, GROW_U - 4.6, 0.14)
    for k in range(int((GROW_U - 4.6) / 0.15)): mix.thud(T + 4.6 + k * 0.15, 0.06 + 0.02 * k)
    S.hit(mix, T + GROW_U, 0.9); mix.add(T + GROW_U, S.whistle_slide(200, 1600, 0.7, 0.16)); mix.add(T + GROW_U, S.whoosh(0.8, 0.45))
    mix.boing(T + GROW_U + 0.6, 0.5); chimes(mix, T + GROW_U + 0.8, 0.12)
    ST.bed(mix, T + GROW_U + 0.6, T + SLIDE_U, "party", 0.3, 120); mix.add(T + 10.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    S.dottie_zoom_sfx(mix, T + 13.0, 0.25)
    mix.add(T + SLIDE_U, S.whistle_slide(1200, 300, 2.0, 0.12)); mix.add(T + SLIDE_U + 0.3, whoa(5), 0.7, mouth="papa")
    mix.thud(T + SLIDE_U + 2.6, 0.5); mix.boing(T + SLIDE_U + 2.6, 0.4); ST.bed(mix, T + SLIDE_U, T + 22, "happy", 0.3, 120)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.32, 116); S.banner_sfx(mix, T + 0.2, 0.5)
    for (st, rx, L) in RAKES:
        mix.add(T + st, S.whistle_slide(300, 900, 0.14, 0.1)); bonk(mix, T + st + 0.15, 0.7 if L > 300 else 0.45)
        for k in range(6): mix.tone(T + st + 0.5 + k * 0.15, 1800 - 100 * k, 0.08, 0.04, "glock")
    mix.add(T + 5.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(6): mix.tone(T + 12.2 + k * 0.4, NOTE[["C5", "E5"][k % 2]], 0.1, 0.07, "pluck")
    mix.add(T + 16.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    for k in range(3): mix.pop(T + 11.6 + k * 0.5, 0.2)
    S.dottie_zoom_sfx(mix, T + 18.8, 0.25)
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["dottie"] * 2 + ["all"] * 6, chords=("C", "G", "Am", "F"))
    for k, ht in enumerate(SPROUT_T): mix.pop(ht, 0.2); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    chimes(mix, SPROUT_T[-1] + 0.2, 0.14)
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + 6.0, "happy", 0.32, 120)
    mix.boing(T + 4.0, 0.5); mix.pop(T + 4.8, 0.3)
    wind(mix, T + 5.8, 2.0, 0.4); mix.add(T + 6.4, S.whistle_slide(400, 1200, 1.4, 0.12))
    ST.bed(mix, T + 6.4, T + 18, "chase", 0.4)
    S.dottie_zoom_sfx(mix, T + 13.4, 0.3)
    for k in range(10): mix.thud(T + 15.0 + k * 0.3, 0.08)
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 48, "chase", 0.42)
    for k in range(int(48 / 0.3)): mix.thud(T + k * 0.3, 0.04)
    for k in range(int(48 / 2.0)): buzz(mix, T + k * 2.0, 0.5, 0.04)
    su = SPRINK_U + PAPA_LAG; splashx(mix, T + su, 1.0); mix.add(T + su + 0.1, S.whistle_slide(900, 300, 0.5, 0.1))
    lu = LAUNDRY_U + PAPA_LAG; mix.add(T + lu, S.whoosh(0.4, 0.3)); mix.thud(T + lu + 0.2, 0.3)
    mix.add(T + lu + 1.0, S.whistle_slide(500, 300, 0.5, 0.08)); mix.add(T + lu + 4.6, S.whoosh(0.5, 0.25, seed=9))
    bu = BARROW_U + PAPA_LAG; mix.boing(T + bu + 0.2, 0.7)
    S.dottie_zoom_sfx(mix, T + 40.8, 0.3); wind(mix, T + 41.6, 1.6, 0.4); mix.add(T + 41.8, S.whistle_slide(1400, 400, 0.9, 0.12))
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
    buzz(mix, T + 1.4, 0.9, 0.12); S.dottie_zoom_sfx(mix, T + ZIP_U - 0.3, 0.4); mix.add(T + ZIP_U, S.whistle_slide(400, 1700, 0.9, 0.14))
    mix.pop(T + GRAB_U, 0.5); chimes(mix, T + GRAB_U + 0.2, 0.12)
    ST.bed(mix, T + GRAB_U + 0.4, T + 22, "calm", 0.34, 100); mix.add(T + GRAB_U + 0.6, S.whistle_slide(1400, 500, LAND_U - GRAB_U - 0.6, 0.05))
    mix.add(T + LAND_U, S.whoosh(0.5, 0.25)); mix.pop(T + LAND_U, 0.6); mix.chime(T + LAND_U + 0.2, (1318.5, 1568.0, 2093.0), 0.12)
    ST.bed(mix, T + 12.0, T + 22, "happy", 0.3, 120)
    mix.add(T + 14.4, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 18.4, (1318.5, 1568.0, 2093.0), 0.1)
@a
def A_bloom(mix, T):
    ST.bed(mix, T, T + 3.0, "calm", 0.3, 100)
    for k in range(7): mix.tone(T + 0.5 + k * 0.32, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5"][k]], 0.2, 0.08, "glock")
    ST.bed(mix, T + 3.0, T + 14, "happy", 0.34, 120)
    for k in range(10): mix.pop(T + 3.0 + k * 0.15, 0.15)
    mix.riser(T + 3.0, 1.6, 0.1); chimes(mix, T + 4.6, 0.16); mix.add(T + 5.2, B.word_wow(), 0.9, mouth="kid")
    buzz(mix, T + 10.0, 1.4, 0.08)
@a
def A_crowns(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.34, 120)
    for k, (nm, st) in enumerate(CROWN_T): buzz(mix, T + st - 1.2, 0.8, 0.07); mix.pop(T + st, 0.4); mix.chime(T + st + 0.05, (1318.5, 1568.0, 2093.0), 0.1)
    mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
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
    if dot is None: dot = sc.te >= TL["meet"] + 3.4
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
        if u < 3.2: B.big_text(d, (W / 2, 100), label, 100, col, pop(u - 0.3, 0.3) * (1 - clamp((u - 2.8) / 0.4)))
    sc.ui.append(f)

def dot_at(sc, x, feet, **kw):
    k = dict(z=4, fly=1.0, arm=30, arm_l=-30, look=(-12, 4)); k.update(kw)
    return sc.actor("dottie", "dottie", x, feet, DS, **k)

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, dot=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    P.update(x=860, arm=150, arm_l=-30, look=(-20, 10))
    sc.over.append(lambda img, d: shovel(d, hand(P)[0] + 6, hand(P)[1] + 170, 0.08, 1.0))
    if u < 4.4:
        Kd.update(x=BX + 260 * ease(clamp((u - 0.4) / 1.6)), feet=hop(u, 9, 18) if 0.4 < u < 2.0 else FL, arm=150 if u > 2.2 else 40, look=(20, 10))
    else:
        Kd.update(x=560, arm=165, arm_l=-150 if u > 8.4 else -30, look=(20, -10), laugh=u > 8.6, feet=hop(u, 7, 40) if u > 8.6 else FL)
    hx, hy = hand(Kd)
    sc.over.append(lambda img, d: packet(d, hx + 10, hy - 60, 0.9, 0.15 * math.sin(t * 3)))
    if 1.0 < u < 2.4: sc.word("SEEDS!", hx + 40, hy - 260, 80, ORANGE, u - 1.0)
    if u > 8.6: sc.over.append(lambda img, d: thought(d, 1320, 330, pop(u - 8.6, 0.4), t))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 300, "The Flower Garden!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc):
    cast(sc, dot=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4):
        d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0: hole(d, cx, cy + 20, 80); shovel(d, cx + 20, cy + 6, 0.5, 0.35)
        elif k == 1: [seed(d, cx - 20 + 20 * j, cy + 6 * (j % 2), 10, 0.4 * j) for j in range(3)]
        elif k == 2: d.polygon([(cx, cy - 40), (cx + 28, cy + 10), (cx, cy + 36), (cx - 28, cy + 10)], fill=(90, 170, 240), outline=OUTL)
        elif k == 3: d.ellipse([cx - 32, cy - 32, cx + 32, cy + 32], fill=YEL, outline=OUTL, width=3); [d.line([(cx + 40 * math.cos(j * 0.785), cy + 40 * math.sin(j * 0.785)), (cx + 52 * math.cos(j * 0.785), cy + 52 * math.sin(j * 0.785))], fill=ORANGE, width=5) for j in range(8)]
        else: sun_head(d, cx, cy, 46, 0.0, 14)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        lab = ["DIG", "SEEDS", "WATER", "SUN", "FLOWER!"][k]
        B.big_text(d, (cx, cy + 100), lab, 46, BLUE if k < 4 else ORANGE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, dot=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1240, 330, 1040, 340, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40)
    if u > 10.0:
        sc.ui.append(lambda img, d: B.big_text(d, (1240, 610), "= FLOWERS!", 110, RED, pop(u - 10.0, 0.3)))
        sc.A["kid"].update(arm=170, arm_l=-170, feet=hop(u), laugh=True)

FLX = 1640
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, dot=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -10), brows=1 if u < 4.0 else 0)
    if 0.6 < u < 3.4: Kd.update(arm=150, arm_l=-40)
    wig = 1.0 if u < 3.4 else 0.0
    sc.back.append(lambda img, d: flower_patch(d, FLX, FL + 10, 1.1, wig, t))
    if u < 3.4:
        if 1.0 < u < 3.2: sc.word("BZZZ!", FLX - 40, 380, 90, DRED, (u - 1.0) % 0.7)
    else:
        q = u - 3.4; hx0 = 1380
        if q < 1.0:
            x, f = arc((FLX, FL - 200), (hx0, FL - 260), q, 380); lp = 2 * math.pi * q
            x += 140 * math.sin(lp); f -= 120 * (1 - math.cos(lp))
            Dt = dot_at(sc, x, f, arm=160, arm_l=-160, ant=1.0)
            sc.over.append(lambda img, d: ST.whoosh_lines(d, x + 160, f - 150, -1, 3, 110))
        elif u < 10.0:
            Dt = dot_at(sc, hx0 + 20 * math.sin(t), dot_hover(t) - 20, laugh=4.4 < u < 5.6 or 8.6 < u < 10.0, arm=160 if 5.4 < u < 7.4 or u > 8.6 else 30,
                        arm_l=-160 if 5.4 < u < 7.4 or u > 8.6 else -30, ant=1.0 if 5.2 < u < 7.4 else 0.0, look=(-14, 4))
        else:
            ptx, pty = papa_top(P)
            if u < 10.6: x, f = arc((hx0, dot_hover(t) - 20), (ptx, pty + 30), (u - 10.0) / 0.6, 200); Dt = dot_at(sc, x, f, z=6)
            elif u < 13.0: Dt = dot_at(sc, ptx, pty + 30, z=6, fly=0.0, laugh=u > 11.8, arm=150 if u > 12.0 else 30, arm_l=-150 if u > 12.0 else -30, look=(0, 10))
            else: x, f = arc((ptx, pty + 30), (hx0, dot_hover(t)), (u - 13.0) / 0.8, 160); Dt = dot_at(sc, x, f)
            if 10.6 < u < 13.0:
                sc.papa_up = 300; P.update(look=(0, -40), brows=1, mouth=0.4 if u < 11.4 else None)
                if P.get("mouth") is None: P.pop("mouth", None)
            if u > 11.8: Kd.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 6, 30))
        if q < 1.2: sc.word("ZOOM!", 1250, 200, 120, DRED, q)
        if 6.4 < u < 8.4: Kd.update(arm=170, arm_l=-170, feet=hop(u), laugh=u > 6.8)
    if 4.4 < u < 7.6: sc.ui.append(lambda img, d: ST.name_card(d, 600, 190, "DOTTIE", "the Ladybug!", u - 4.4, DRED))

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
    if li in (0, 1): sc.under.append(lambda img, d: [hole(d, x, FL + 5, 70) for x in SEEDX])
    if li == 1:
        q = t - L["t0"]; sc.over.append(lambda img, d: [seed(d, x, FL - 200 + min(200, 400 * max(0, q - 0.4 * k)), 9, q * 4) for k, x in enumerate(SEEDX)])
    if li in (2, 3): sc.under.append(lambda img, d: [mound(d, x, FL + 5) for x in SEEDX])
    if li == 4:
        q = t - L["t0"]; sc.over.append(lambda img, d: [d.ellipse([400 + 140 * k - 8, (160 + 500 * ((q * 0.9 + k * 0.37) % 1)) - 12, 400 + 140 * k + 8, (160 + 500 * ((q * 0.9 + k * 0.37) % 1)) + 12], fill=(90, 170, 240), outline=(40, 110, 200)) for k in range(9)])
    if li in (5, 6):
        q = t - L["t0"]; sc.under.append(lambda img, d: [flower(d, x, FL + 5, 160 + 40 * (k % 2), RC[k], clamp((q - 0.3 * k) / 0.8) if li == 5 else 1.0) for k, x in enumerate(SEEDX)])
    if li == 7: sc.under.append(lambda img, d: [flower(d, x, FL + 5, 160 + 40 * (k % 2), RC[k], 1.0) for k, x in enumerate(SEEDX)]); sc.over.append(lambda img, d: [heart(d, 500 + 230 * k, 240 - 30 * math.sin(t * 3 + k), 28) for k in range(5)])
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    sc.A["star"].update(rot=ph * 0.8)
    if L is not None: sc.karaoke = L
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG!", sc.u + 0.5, RED, y=300))

SEED_C = (2.0, 3.2, 4.4, 5.6, 6.8)                # Dottie drops seed 1..5 into the bed
@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); Dt = sc.A["dottie"]
    sc.A["papa"].update(x=600, look=(20, -10)); sc.A["kid"].update(look=(20, -10))
    ts = [0.0, 1.0]; xs = [DOTX, SEEDX[0]]
    for k, st in enumerate(SEED_C): ts += [st - 0.7, st - 0.3]; xs += [SEEDX[k], SEEDX[k]]
    ts += [8.0]; xs += [1500]
    dx = float(np.interp(u, ts, xs)); Dt.update(x=dx, feet=FL - 300 + 12 * math.sin(t * 4), look=(0, 20), arm=150, arm_l=-40)
    def seeds(img, d):
        for k, st in enumerate(SEED_C):
            if u < st - 0.3: continue
            if u < st: seed(d, SEEDX[k], (FL - 420) + (FL - (FL - 420)) * ((u - st + 0.3) / 0.3) ** 2, 16, u * 5)
            else: mound(d, SEEDX[k], FL + 5, 96); seed(d, SEEDX[k], FL - 26, 14, 0.3)
    sc.under.append(seeds)
    for k, st in enumerate(SEED_C):
        if st < u < st + 1.4: sc.word(str(k + 1), SEEDX[k], 600, 90, RC[k], u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    def ui(img, d):
        n = sum(1 for st in SEED_C if u >= st)
        for k in range(5):
            c = RC[k] if k < n else (220, 220, 220); d.ellipse([W / 2 - 250 + k * 110, 80, W / 2 - 170 + k * 110, 160], fill=c, outline=OUTL, width=5)
            if k < n: B.big_text(d, (W / 2 - 210 + k * 110, 120), str(k + 1), 50, (255, 255, 255), 1.0)
        if u > 8.6: B.big_text(d, (W / 2, 240), "5 seeds!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        Dt.update(laugh=True, arm=160, arm_l=-160)

# ---------------- TRY 1: throw ALL the seeds -> BIRD PAPA ----------------
THROW_U, RIP_U, BIRD_U, FLY_U = 2.4, 3.6, 6.4, 17.2
N_BIRD, BIRD_GAP = 7, 0.3
BIRD_COLS = [(80, 150, 235), (240, 90, 80), (255, 190, 50), (80, 190, 120), (170, 110, 220), (80, 150, 235), (255, 140, 60)]
P1X = 900
def bird_spots(P):
    hx, hy = papa_top(P); rx, ry = hand(P); lx, ly = hand(P, True); sy = B.head_y(P["s"], P["feet"]) + 170 * P["s"]
    return [(hx - 70, hy + 6, True), (hx + 75, hy, False), (rx + 10, ry - 50, False), (lx - 10, ly - 50, True),
            (P["x"] + 140, sy - 30, False), (P["x"] - 140, sy - 30, True), (hx, hy - 56, False)]
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Dt = sc.A["dottie"]
    if not sc.hook: badge_ui(sc, 1, "THROW THE SEEDS!")
    P.update(x=P1X, look=(10, -10))
    if u < THROW_U: P.update(arm=150 + 10 * math.sin(u * 3), arm_l=-40, brows=1)
    elif u < RIP_U:
        q = (u - THROW_U) / (RIP_U - THROW_U); P.update(arm=60 + 120 * ease(q), arm_l=-60, tilt=-8 + 16 * q, mouth=0.6)
    elif u < BIRD_U: P.update(arm=170, arm_l=-170, mouth=0.8, brows=1, look=(0, -30))
    else: P.update(arm=90 + 6 * math.sin(u * 2), arm_l=-90 - 6 * math.sin(u * 2), brows=1, mouth=0.5 if u < 9 else None, look=(0, -20))
    if u > FLY_U: P.update(arm=120 + 50 * math.sin(u * 14), arm_l=-120 - 50 * math.sin(u * 14), laugh=u > FLY_U + 1.2)
    if P.get("mouth") is None: P.pop("mouth", None)
    hx, hy = hand(P)
    if u < RIP_U + 0.3: sc.over.append(lambda img, d: packet(d, hx + 10, hy - 50, 0.8, 0.3 * math.sin(u * 4), rip=clamp((u - RIP_U) / 0.2)))
    if RIP_U < u < RIP_U + 1.0: sc.word("RIIIP!", hx + 120, hy - 200, 100, RED, u - RIP_U)
    if u > RIP_U:
        q = u - RIP_U; rnd = random.Random(7)
        sd = [(rnd.uniform(-1, 1) * 700, rnd.uniform(500, 900), rnd.uniform(0, 6)) for _ in range(34)]
        def sp(img, d):
            for (vx, vy, r0) in sd:
                tt = min(q, 1.2); x = hx + vx * tt; y = hy - 60 - vy * tt + 900 * tt * tt
                if y > FL + 10: y = FL + 10
                seed(d, x, y, 14, r0 + q * 6 * (tt < 1.2))
        if q < 3.0: sc.over.append(sp)
        else: sc.under.append(lambda img, d: [seed(d, 760 + 47 * k, FL + 4 + 8 * (k % 3), 13, k) for k in range(14)])
        sc.seedy = True
    if u > BIRD_U:
        spots = bird_spots(P)
        def birds(img, d):
            for k, (bx, by, mir) in enumerate(spots):
                st = BIRD_U + k * BIRD_GAP; q = u - st
                if q < 0: continue
                if u > FLY_U + k * 0.1:
                    qq = u - FLY_U - k * 0.1; x, y = bx + (300 if not mir else -300) * qq, by - 600 * qq; fl = abs(math.sin(qq * 20))
                elif q < 0.8:
                    x0 = 2100 if k % 2 == 0 else -200; x, y = arc((x0, 80 + 40 * k), (bx, by), q / 0.8, -120); fl = abs(math.sin(q * 20))
                else: x, y, fl = bx, by + 4 * math.sin(t * 6 + k), 0.0
                bird(d, x, y, 1.5, fl, BIRD_COLS[k], mir if q >= 0.8 or u > FLY_U else (k % 2 == 1))
        sc.over.append(birds)
        for k in range(N_BIRD):
            q = u - BIRD_U - k * BIRD_GAP - 0.8
            if 0 < q < 0.8 and k % 2 == 0: sc.word("TWEET!", spots[k][0] + (200 if k % 4 == 0 else -200), spots[k][1] - 120, 70, BLUE, q)
        if BIRD_U + 2.2 < u < BIRD_U + 4.2 and not sc.hook: sc.word("BIRD PAPA!", 1400, 260, 120, ORANGE, u - BIRD_U - 2.2)
    if u > 7.4: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 11.0 else FL)
    if 12.4 < u < 15.4: Dt.update(laugh=True, x=P1X + 360 + 60 * math.sin(u * 2), arm=150, arm_l=-150)
    if FLY_U < u < FLY_U + 1.4: sc.word("FLAP! FLAP!", P1X + 420, 560, 100, PURP, u - FLY_U)

# ---------------- TRY 2: the heavy watering can spins Papa -> WATERING CAN HAT ----------------
CAN_U = 7.8
P2X = 820
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Dt = sc.A["dottie"]
    if not sc.hook: badge_ui(sc, 2, "WATER TIME!")
    sc.seedy = u < 1.0
    P.update(x=P2X)
    if u < 2.4:
        P.update(arm=110, arm_l=-110, brows=1, mouth=0.6, tilt=4 * math.sin(u * 10), feet=FL)
        cx, cy, rot = P2X + 150, 700 + 8 * math.sin(u * 10), 0.0
        if 1.0 < u < 2.4: sc.word("HEAVY!", P2X + 420, 460, 100, ORANGE, u - 1.0)
    elif u < CAN_U:
        q = u - 2.4; ph = q * (2.4 + 0.9 * q)
        P.update(mirror=math.cos(ph) > 0, arm=100, arm_l=-100, mouth=0.9, brows=1, tilt=8 * math.sin(ph), feet=hop(q, 5, 14))
        cx, cy, rot = P2X + 260 * math.cos(ph), 690 + 30 * math.sin(ph), -0.4 * math.cos(ph)
        def spray(img, d, ph=ph):
            for j in range(10):
                a = ph - j * 0.32; r = 300 + 20 * j
                x, y = P2X + r * math.cos(a), 640 + 40 * math.sin(a) + 30 * j * 0.3
                rr = 12 - j * 0.6; d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(110, 190, 245), outline=(40, 110, 200), width=2)
        sc.over.append(spray)
        if 3.0 < u < 4.4: sc.word("SPIN!", P2X, 260, 110, PURP, u - 3.0)
        if 5.6 < u < 7.0: sc.word("FASTER!", 1400, 260, 100, ORANGE, u - 5.6)
        sc.shake = 2 * clamp(q - 3.0)
    else:
        q = u - CAN_U; ptx, pty = papa_top(dict(P, mirror=True, feet=FL))
        P.update(mirror=True, arm=40 if q > 2.0 else 170, arm_l=-40 if q > 2.0 else -170, brows=1, feet=FL)
        if q < 0.6: cx, cy = arc((P2X + 260, 690), (ptx, pty + 10), q / 0.6, 420); rot = math.pi * ease(q / 0.6)
        else: cx, cy, rot = ptx, pty + 10, math.pi; sc.canhat = True
        if 0.6 < q < 2.2:
            def pour(img, d, q=q):
                for j in range(16):
                    yy = pty + 40 + ((q * 900 + j * 47) % 560); xx = ptx + (-150 + 20 * j) + 10 * math.sin(j)
                    d.ellipse([xx - 9, yy - 14, xx + 9, yy + 10], fill=(110, 190, 245), outline=(40, 110, 200), width=2)
            sc.over.append(pour); sc.word("SPLOOSH!", ptx + 260, pty - 80, 120, BLUE, q - 0.6)
            if q < 1.0: sc.shake = 10
        if q > 0.8: sc.wet = True
        if 1.2 < q < 4.0: sc.over.append(lambda img, d: ST.dizzy(d, ptx, pty - 80, t, 140, 4))
        if P.get("mouth") is None: P.pop("mouth", None)
    if not sc.canhat:
        sc.over.append(lambda img, d: wcan(d, cx, cy, 1.15, rot))
    if u > 9.6: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 13 else FL)
    if 12.6 < u < 15.6: Dt.update(laugh=True, arm=150, arm_l=-150)
    if u > 16.2: P.update(brows=2, look=(0, 30))

# ---------------- call & response ----------------
@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 150), "DIG! DIG!", 130, (150, 95, 50), pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.rainbow_text(d, W / 2, 150, "GROW!", 150, pop(u - 5.4, 0.3) * (0.8 + 0.3 * clamp((u - 5.4) / 2)))
        if 9.4 < u < 13.4: B.big_text(d, (W / 2, 150), "FREEZE!", 140, BLUE, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "DO IT WITH US!", u + 0.6, PURP, y=300))
    if 1.4 < u < 4.4:
        ph = (u - 1.4) * 6
        for k, nm in enumerate(("kid", "papa")): sc.A[nm].update(arm=120 + 50 * math.sin(ph + k), arm_l=-120 - 50 * math.sin(ph + k), tilt=10 * math.sin(ph + k), look=(10, 30))
        sc.A["dottie"].update(arm=120 + 50 * math.sin(ph), arm_l=-120 - 50 * math.sin(ph), feet=dot_hover(t) + 30 * math.sin(ph))
        sc.under.append(lambda img, d: [d.ellipse([x - 12 + 30 * math.sin(ph + x), 880 - 60 * abs(math.sin(ph + x)), x + 12 + 30 * math.sin(ph + x), 904 - 60 * abs(math.sin(ph + x))], fill=DIRT, outline=OUTL, width=2) for x in (380, 820, 1500)])
    if 5.4 < u < 8.4:
        q = clamp((u - 5.4) / 1.2)
        for nm in ("kid", "papa"): sc.A[nm].update(arm=175, arm_l=-175, laugh=True, feet=FL - 30 * q)
        sc.A["dottie"].update(arm=170, arm_l=-170, ant=1.0, laugh=True, feet=dot_hover(t) - 80 * q)
        sc.A["frog"].update(feet=FL + 5 - 60 * q)
    if 9.6 < u < 13.4:
        for nm, (a1, a2) in (("kid", (170, -170)), ("papa", (150, -150))): sc.A[nm].update(arm=a1, arm_l=a2, blink=False, mouth=0.0, look=(0, 0))
        sc.A["dottie"].update(arm=170, arm_l=-170, fly=0.0, feet=FL, x=1500, mouth=0.0)
        sc.A["papa"].update(feet=FL, tilt=10)
        if 12.0 < u: sc.A["papa"].update(tilt=10 + 30 * clamp((u - 12.0) / 0.8), brows=1)
        if 12.6 < u: sc.word("WOBBLE!", 760, 300, 90, ORANGE, u - 12.6)

# ---------------- Froggy hides in a flower pot ----------------
POTX, POTS = 1240, 1.15
POT_TOP = FL - 192 * POTS
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; Dt = sc.A["dottie"]
    wig = 1.0 if 8.4 < u < 11.6 else 0.0
    sc.under.append(lambda img, d: pot(d, POTX, FL + 6, POTS, wig, t))
    if u < 0.8: pass
    elif u < 1.6: fx, fy = arc((FX, FL + 5), (POTX, POT_TOP + 40), (u - 0.8) / 0.8, 420); F.update(x=fx, feet=fy, z=5, noshadow=True)
    else: F.update(nodraw=True)
    if 1.6 < u < 2.2: sc.word("PLOP!", POTX, POT_TOP - 200, 80, GREEN, u - 1.6)
    if 4.0 < u < 8.4:
        sc.A["papa"].update(look=(-30 if (u * 0.8) % 2 < 1 else 30, 10), x=PX - 60 * math.sin((u - 4.0) * 1.2), brows=1)
        sc.A["kid"].update(look=(30, 10) if (u * 0.6) % 2 < 1 else (-30, 10))
        if u > 5.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Where is Froggy?", 110, GREEN, pop(u - 5.0, 0.3)))
    if 7.4 < u < 8.2: x, f = arc((DOTX, dot_hover(t)), (POTX + 30, POT_TOP), (u - 7.4) / 0.8, 200); Dt.update(x=x, feet=f, z=6)
    elif u >= 8.2: Dt.update(x=POTX + 150, feet=POT_TOP + 10 + (6 * math.sin(u * 30) if wig else 0), fly=0.0, z=6, look=(-30, 20), brows=1 if u < 11.6 else 0,
                             laugh=u > 12.4, arm=150 if u > 12.4 else 30, arm_l=-150 if u > 12.4 else -30)
    if 8.4 < u < 11.6: sc.over.append(lambda img, d: S.ring(d, POTX, POT_TOP + 60, 160 + 8 * math.sin(u * 8), YEL, 10))
    if u > 11.6:
        q = u - 11.6; F.update(nodraw=False, x=POTX, feet=POT_TOP + 150 - 100 * ease(clamp(q / 0.3)), z=0, noshadow=True)
        sc.mid.append(lambda img, d: pot_front(d, POTX, FL + 6, POTS, 0.0, t))
        hx, hy = ST.head_top(F)
        sc.mid.append(lambda img, d: flower(d, hx + 30, hy + 30, 50, PINK, 1.0, 22))
        if q < 1.2: sc.word("PEEK-A-BOO!", POTX + 420, POT_TOP - 260, 90, GREEN, q)
        if u > 14.0: sc.A["kid"].update(laugh=True, feet=hop(u, 6, 30), arm=170, arm_l=-170)

# ---------------- TRY 3: super plant food -> FLOWER PAPA ----------------
SFX = 1000
FP_R = 380                               # how high the giant sunflower lifts Papa
def fp_pos(u):
    """(x, feet) of Papa riding the giant sunflower in try3."""
    if u < GROW_U: return SFX, FL
    q = u - GROW_U
    lift = FP_R * (1 - math.exp(-6 * q) * math.cos(9 * q)) if q < 1.2 else FP_R
    if u < SLIDE_U: return SFX + 6 * math.sin(u * 1.6), FL - lift
    b = ease(clamp((u - SLIDE_U) / 2.0)); ang = math.radians(90 - 68 * b)
    return SFX + FP_R * math.cos(ang), FL - FP_R * math.sin(ang)
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Dt = sc.A["dottie"]
    if not sc.hook: badge_ui(sc, 3, "SUPER PLANT FOOD!")
    P.update(x=SFX)
    if u < 2.4:
        P.update(arm=160, arm_l=-40, look=(10, -30), laugh=1.0 < u < 2.0)
        hx, hy = hand(P); sc.over.append(lambda img, d: food(d, hx + 6, hy - 40, 1.0, 0.0))
        if u < 2.0: sc.over.append(lambda img, d: [B.star(d, hx + 70 * math.cos(u * 3 + k * 2.1), hy - 60 + 70 * math.sin(u * 3 + k * 2.1), 16, YEL) for k in range(3)])
    elif u < GROW_U:
        P.update(arm=100, arm_l=-40, look=(20, 30), brows=1, mouth=0.5)
        hx, hy = hand(P)
        def pour(img, d, hx=hx, hy=hy):
            tip = food(d, hx + 20, hy - 10, 1.0, 2.3)
            for j in range(7):
                yy = tip[1] + ((u * 500 + j * 40) % 280); d.ellipse([tip[0] - 8 + 4 * math.sin(j), yy - 10, tip[0] + 8 + 4 * math.sin(j), yy + 10], fill=(120, 220, 120), outline=OUTL, width=2)
        sc.over.append(pour)
        if 2.8 < u < 4.2: sc.word("GLUG! GLUG!", SFX + 300, 300, 90, GREEN, u - 2.8)
        if u > 4.6:
            sc.shake = 3 + 4 * clamp((u - 4.6) / 1.6); k = clamp((u - 4.6) / 1.6)
            sc.under.append(lambda img, d: sprout(d, SFX + 60, FL - 10, k))
            if u > 5.0: sc.word("RUMBLE...", 1500, 300, 80, (150, 95, 50), u - 5.0)
    else:
        q = u - GROW_U; x, f = fp_pos(u); P.update(x=x, feet=f, noshadow=True)
        k = clamp(q / 0.4)
        sc.flowerpapa = (x, f, k)
        if u < SLIDE_U: P.update(arm=170, arm_l=-170, mouth=0.9 if q < 2.4 else None, brows=1 if q < 2.4 else 0, laugh=q > 3.4, look=(0, 20))
        else: P.update(arm=170, arm_l=-170, mouth=0.9, brows=1)
        if u > SLIDE_U + 2.0:
            qq = u - SLIDE_U - 2.0
            if qq < 0.6: x2, f2 = arc((x, f), (SFX + FP_R + 60, FL), qq / 0.6, 120); P.update(x=x2, feet=f2)
            else: P.update(x=SFX + FP_R + 60, feet=FL, noshadow=False, mouth=None, brows=0, laugh=u > 18.4, arm=150 if u > 18.4 else 30, arm_l=-150 if u > 18.4 else -30)
            sc.flowerpapa = (x, f, 1.0, False)
            if qq > 0.6: sc.petalhair = True
        if P.get("mouth") is None: P.pop("mouth", None)
        if q < 0.6:
            bx, by = arc((SFX + 120, 640), (SFX + 700, -200), q / 0.6, 0); sc.over.append(lambda img, d: food(d, bx, by, 1.0, q * 12))
        if q < 1.0 and not sc.hook: sc.word("FWOOMP!", SFX + 500, 420, 130, ORANGE, q)
        if q < 0.5: sc.shake = 14 * (1 - q / 0.5)
        if SLIDE_U < u < SLIDE_U + 2.2: sc.word("WHEEE!", x + 300, f - 520, 100, PURP, u - SLIDE_U)
        if SLIDE_U + 2.0 < u < SLIDE_U + 3.0: sc.word("BOING!", SFX + FP_R + 120, 380, 90, TEAL, u - SLIDE_U - 2.0)
        if u > 9.6: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 13.0 else FL)
        if 12.8 < u < SLIDE_U + 2.2:
            tx, tf = x + 260, f - 120
            if u < 13.4: x3, f3 = arc((DOTX, dot_hover(t)), (tx, tf), (u - 12.8) / 0.6, 160); Dt.update(x=x3, feet=f3, z=6)
            else: Dt.update(x=tx, feet=tf, z=6, arm=150, arm_l=-150, look=(-30, 0), ant=1.0)
        if u > SLIDE_U + 2.2: Dt.update(x=1760 + 20 * math.sin(t), feet=dot_hover(t) - 120, laugh=True, arm=160, arm_l=-160)

def flower_papa_back(d, fp, t):
    """the giant sunflower behind Papa (he is the middle of the flower)."""
    x, f, k = fp[0], fp[1], fp[2]
    cx, cy = x, f - 260
    stalk(d, (SFX, FL + 20), (cx, f - 40), 46, bend=-40 if f < FL - 200 else 60)
    if FL - f > 140:
        leaf(d, (SFX + cx) / 2 - 70, (FL + f) / 2, 3.0, -0.5); leaf(d, (SFX + cx) / 2 + 70, (FL + f) / 2 + 60, 3.0, 0.5)
    sun_head(d, cx, cy, 300 * ease(k), 0.06 * math.sin(t * 2), 22)
def flower_bent(d, t):
    """the giant sunflower after Papa slid down (bent over)."""
    x, f = fp_pos(SLIDE_U + 3.0)
    stalk(d, (SFX, FL + 20), (x, f - 40), 46, bend=60); sun_head(d, x, f - 260, 300, 0.05 * math.sin(t), 22)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]; sc.petalhair = True
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 200))

# ---------------- TRY 4: the rakes: BONK, BONK, BONK ----------------
RAKES = [(4.0, 760, 400), (8.4, 1060, 400), (14.6, 1380, 240)]       # (u of the step, tines x, handle length)
def rake_ang(u, st):
    if u < st: return 0.0
    q = u - st
    if q < 0.15: return 90 * q / 0.15
    if q < 1.4: return 90.0
    return 90 * (1 - ease(clamp((q - 1.4) / 0.5)))
def papa_walk_x(u):
    return float(np.interp(u, [0.0, 1.0, 4.0, 6.4, 8.4, 11.0, 12.0, 14.6], [520, 520, 760, 760, 1060, 1060, 1060, 1380]))
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Dt = sc.A["dottie"]
    if not sc.hook: badge_ui(sc, 4, "RAKE THE LEAVES!")
    sc.petalhair = u < 1.0
    x = papa_walk_x(u); walking = (1.0 < u < 4.0) or (6.4 < u < 8.4) or (12.0 < u < 14.6)
    P.update(x=x, feet=hop(u, 7, 14) if walking else FL, arm=30 + 30 * math.sin(u * 7) if walking else 30, arm_l=-30 - 30 * math.sin(u * 7) if walking else -30, look=(20, 20))
    if 12.0 < u < 14.6: P.update(feet=FL - 50 * abs(math.sin((u - 12.0) * 3.6)), arm=150, arm_l=-150, look=(10, 40), brows=1)
    sc.under.append(lambda img, d: [leaf(d, 600 + 97 * k, FL + 20 + 10 * (k % 2), 1.4, k * 0.9, ((200, 120, 40), (230, 170, 50), (190, 80, 40))[k % 3]) for k in range(12)])
    n = 0
    for (st, rx, L) in RAKES:
        ang = rake_ang(u, st)
        sc.over.append(lambda img, d, rx=rx, ang=ang, L=L: rake(d, rx, FL - 6, ang, L, 1.0 if L > 300 else 0.7))
        if u >= st + 0.15:
            n += 1; q = u - st - 0.15
            if q < 1.6:
                P.update(tilt=-14 * math.exp(-q * 2) * math.cos(q * 10), brows=1, mouth=0.9 if q < 0.8 else 0.4, arm=160, arm_l=-160)
                if q < 1.0: sc.word("BONK!", rx + 230, 330, 140, RED, q)
                if q < 0.4: sc.shake = 12 * (1 - q / 0.4)
                ptx, pty = papa_top(P); sc.over.append(lambda img, d, ptx=ptx, pty=pty: ST.dizzy(d, ptx, pty - 40, t, 120, 4))
    if P.get("mouth") is None: P.pop("mouth", None)
    def ui(img, d):
        if n > 0: B.big_text(d, (W / 2, 100), ["1 BONK!", "2 BONKS!", "3 BONKS!"][n - 1], 90, RED, 1.0 + 0.04 * math.sin(u * 8))
    sc.ui.append(ui)
    if 5.0 < u < 7.0 or u > 15.4: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30))
    if 11.4 < u < 13.4: Dt.update(x=1420, feet=FL - 420, arm=150, arm_l=-40, brows=1, look=(-20, 20))
    if u > 16.0: Dt.update(laugh=True, arm=160, arm_l=-160)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.under.append(lambda img, d: (flower_bent(d, t), [seed(d, 760 + 47 * k, FL + 4 + 8 * (k % 3), 9, k) for k in range(14)], rake(d, 600, FL - 6, 0, 400), hole(d, 900, FL, 120), hole(d, 1250, FL, 100)))
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=640)
    sc.A["dottie"].update(look=(-10, 20), brows=2, x=1560)
    sc.A["kid"].update(brows=2, look=(20, 10), x=400, arm=120, arm_l=-30)
    sc.petalhair = True

# ---------------- lesson: dig, drop, cover, water ----------------
STEPS = [("DIG", 1.0, 3.0), ("DROP", 3.6, 5.0), ("COVER", 5.4, 7.0), ("WATER a little", 7.4, 9.6)]
@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); Dt = sc.A["dottie"]; P = sc.A["papa"]
    Dt.update(x=1100, feet=FL - 330 + 12 * math.sin(t * 3), arm=150, arm_l=-40, look=(-10, 30))
    P.update(x=560, look=(30, 10))
    def steps(img, d):
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 300 + k * 92; kk = pop(u - st, 0.3)
            d.rounded_rectangle([30, y - 40, 30 + 600 * kk, y + 40], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (80, y), str(k + 1), 58, ORANGE, kk); B.big_text(d, (325, y), lab, 52, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(568, y), (585, y + 18 * c), (613, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    gx = 1100
    def demo(img, d):
        if 1.0 < u < 3.6: hole(d, gx, FL + 6, 30 + 70 * clamp((u - 1.0) / 1.6)); shovel(d, gx + 60, FL - 120 + 30 * math.sin(u * 8), 0.5, 0.8)
        elif 3.6 <= u < 5.4:
            hole(d, gx, FL + 6, 100); y = min(FL - 8, FL - 300 + 600 * (u - 3.6) ** 2); seed(d, gx, y, 11, u * 4)
        elif u >= 5.4:
            mound(d, gx, FL + 6, 100 * clamp((u - 5.4) / 0.8) + 1)
            if u > 7.4 and u < 10.0: [d.ellipse([gx - 40 + 26 * j - 7, FL - 260 + ((u * 300 + j * 50) % 240) - 10, gx - 40 + 26 * j + 7, FL - 260 + ((u * 300 + j * 50) % 240) + 10], fill=(110, 190, 245), outline=(40, 110, 200), width=2) for j in range(4)]
            if u > 9.6: sprout(d, gx, FL - 10, clamp((u - 9.6) / 1.0))
    sc.under.append(demo)
    if 7.4 < u < 10.0: sc.over.append(lambda img, d: wcan(d, gx + 140, FL - 330, 0.6, 0.6))
    if 11.4 < u < 15.0:
        sc.A["kid"].update(arm=170, arm_l=-170, laugh=True)
        sc.ui.append(lambda img, d: B.big_text(d, (1300, 200), "SUN + WATER + LOVE", 76, ORANGE, pop(u - 11.6, 0.3)))
        sc.over.append(lambda img, d: [heart(d, 1350 + 120 * k, 330 - 40 * math.sin(u * 3 + k), 30) for k in range(3)])
    if 15.0 < u < 18.4: P.update(arm=150, arm_l=-40, look=(20, 10))
    if u > 18.6:
        q = u - 18.6; Dt.update(x=1100 + 360 * math.sin(q * 3), feet=FL - 330 - 160 * abs(math.sin(q * 3)), laugh=True, arm=170, arm_l=-170, ant=1.0)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, Dt["x"] - 160, Dt["feet"] - 150, 1, 3, 100))

SPROUT_T = []
for li, offs in ((0, (0.0, 1.0)), (2, (0.0, 1.0)), (3, (0.0, 0.5, 1.0)), (4, (0.0, 1.0)), (5, (0.0,))):
    for o in offs: SPROUT_T.append(L2[li]["t0"] + o * 60 / BPM2)
SPROUT_T.sort()
@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L2, t)
    n = sum(1 for x in SPROUT_T if t >= x)
    sc.A["papa"].update(x=560, arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 26)
    sc.A["kid"].update(x=300, arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 26)
    sc.A["frog"].update(x=150, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80); sc.A["star"].update(x=420)
    tx = SPX[min(n, 9)]; sc.A["dottie"].update(x=tx + 30 * math.sin(t * 3), feet=FL - 330 + 20 * math.sin(t * 4), arm=150, arm_l=-150, laugh=n >= 10, look=(0, 20))
    def spr(img, d):
        for k, ht in enumerate(SPROUT_T):
            if t >= ht: sprout(d, SPX[k], FL - 10, clamp((t - ht) / 0.35))
    sc.under.append(spr)
    def ui(img, d):
        for k in range(10):
            c = RC[k % 6] if k < n else (225, 225, 225); x = W / 2 - 450 + k * 100
            d.ellipse([x - 38, 90, x + 38, 166], fill=c, outline=OUTL, width=5)
            if k < n: B.big_text(d, (x, 128), str(k + 1), 44, (255, 255, 255), 1.0)
    sc.ui.append(ui)
    for i, ht in enumerate(SPROUT_T):
        if ht < t < ht + 1.0: sc.word(str(i + 1), SPX[i], 640, 80, RC[i % 6], t - ht)
    if n >= 10:
        sc.A["kid"].update(laugh=True, arm=165, arm_l=-165); sc.A["papa"].update(laugh=True)
        sc.over.append(lambda img, d: [heart(d, 850 + 130 * k, 520 - 30 * math.sin(t * 3 + k), 24) for k in range(5)])
    if L is not None: sc.karaoke = L
    if u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "COUNT THE SPROUTS!", u + 0.5, GREEN, y=380))

# ---------------- twist: Froggy flies away on a giant dandelion ----------------
DNX, DNY = 1520, 520                     # puff centre
def frog_ride(sc, fx, fy, rot=0.0, z=5, s=FS):
    """Froggy hanging under a dandelion puff (feet at fx, fy)."""
    py = fy - 330
    sc.over.append(lambda img, d: (d.line([(fx, fy - 120), (fx, py)], fill=OUTL, width=14), d.line([(fx, fy - 120), (fx, py)], fill=STEM, width=8), dandelion(d, fx, py, 95)))
    return sc.actor("frog", "frog", fx, fy, s, z=z, noshadow=True, rot=rot)
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; Dt = sc.A["dottie"]
    sc.under.append(lambda img, d: [sprout(d, x, FL - 10, 1.0) for x in SPX])
    Dt.update(x=1200)
    if u < 6.0:
        sc.under.append(lambda img, d: (d.line([(DNX, FL), (DNX, DNY)], fill=OUTL, width=16), d.line([(DNX, FL), (DNX, DNY)], fill=STEM, width=9),
                                         leaf(d, DNX - 40, FL - 60, 2.4, -0.6), leaf(d, DNX + 40, FL - 50, 2.4, 0.6), dandelion(d, DNX, DNY, 95 * clamp(0.6 + u))))
        if u < 4.0: Kd.update(arm=150, arm_l=-40, look=(30, -20)); P.update(look=(30, -20))
        if 4.0 < u < 4.8: fx, fy = arc((FX, FL + 5), (DNX, DNY + 330), (u - 4.0) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
        if u >= 4.8: F.update(nodraw=True); frog_ride(sc, DNX, DNY + 330)
        if 4.4 < u < 5.4: sc.word("MINE!", DNX, 300, 100, GREEN, u - 4.4)
    else:
        q = u - 6.0; fx, fy = DNX + 90 * q + 40 * q * q, DNY + 330 - 70 * q - 12 * q * q + 20 * math.sin(q * 3)
        F.update(nodraw=True)
        if fx < W + 300 and fy > -250: frog_ride(sc, fx, fy, 10 * math.sin(q * 2))
        if q < 1.2: sc.under.append(lambda img, d: (d.line([(DNX, FL), (DNX, FL - 60)], fill=OUTL, width=16), d.line([(DNX, FL), (DNX, FL - 60)], fill=STEM, width=9)))
        if q < 3.0: sc.over.append(lambda img, d: [ST.whoosh_lines(d, 300 + 400 * k + 600 * (q % 1), 260 + 160 * k, 1, 3, 160) for k in range(3)])
        if q < 1.4: sc.word("WHOOSH!", 1000, 250, 120, BLUE, q)
        if 0.5 < q: P.update(arm=170, arm_l=-60, look=(40, -40), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -40))
        if 1.0 < q < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "Up, up and away!", q - 1.0 + 0.3, BLUE, y=300))
        sc.over.append(lambda img, d: [fluff(d, 900 + 260 * k + 200 * q, 700 - 140 * q - 60 * k + 20 * math.sin(q * 3 + k), 1.0) for k in range(4)])
    if 13.0 < u:
        q = u - 13.4
        if q < 0: Dt.update(ant=1.0, arm=160, arm_l=-160, look=(30, -20))
        else: Dt.update(x=1200 + 1400 * ease(clamp(q / 1.4)), feet=dot_hover(t) - 300 * clamp(q / 1.4), ant=1.0); sc.over.append(lambda img, d: ST.whoosh_lines(d, Dt["x"] - 170, Dt["feet"] - 150, 1, 3, 120))
        if 13.4 < u < 14.6: sc.word("ZOOM!", 1500, 260, 110, DRED, u - 13.4)
    if u > 15.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), feet=hop(u, 9, 20), arm=170, arm_l=-170)
        Kd.update(x=BX + 1600 * ease(clamp((u - 15.2) / 2.0)), feet=hop(u, 9, 24), arm=170, arm_l=-170)
        sc.A["star"].update(x=620 + 1700 * ease(clamp((u - 15.4) / 2.0)))

# ---------------- chase through the neighborhood ----------------
WX, WY = 1340, 430                        # Froggy (feet) floating ahead
PXC, KXC = 860, 520
SPRINK_U, LAUNDRY_U, BARROW_U = 9.0, 21.0, 30.0
PAPA_LAG = (WX - PXC) / SPEED
def chase_frog(u):
    x = WX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.5))
    return x, WY + 30 * math.sin(u * 1.3), 8 * math.sin(u * 1.1)
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=150 + 25 * math.sin(u * 9), arm_l=-150 + 25 * math.sin(u * 9), brows=1, look=(30, -20), tilt=5 * math.sin(u * 9)); p.update(kw)
    return sc.actor("papa", "papa", PXC, hop(u, 9, 22), PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=150 + 25 * math.sin(u * 9 + 1), arm_l=-150 + 25 * math.sin(u * 9 + 1), look=(30, -20)); k.update(kw)
    return sc.actor("kid", "kid", KXC, hop(u + 0.2, 9, 26), KS, **k)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    fx, fy, rot = chase_frog(u); frog_ride(sc, fx, fy, rot, z=0)
    P = papa_runner(sc, u, mouth=0.9 if u < 4 else None)
    if P.get("mouth") is None: P.pop("mouth", None)
    kid_runner(sc, u)
    # sprinkler
    su = SPRINK_U + PAPA_LAG; xs_ = PXC + SPEED * su - sc.scroll
    if -500 < xs_ < W + 500: sc.mid.append(lambda img, d: sprinkler(d, xs_, FL + 10, t))
    if su < u < su + 1.4:
        q = (u - su) / 1.4; P.update(mouth=0.9, brows=1, arm=170, arm_l=-170, feet=FL - 60 * math.sin(math.pi * q))
        sc.word("SPLOOSH!", PXC + 80, 230, 120, BLUE, u - su)
    if u > su + 0.4: sc.wet = True
    # laundry line -> ghost papa
    lu = LAUNDRY_U + PAPA_LAG; xl = PXC + SPEED * lu - sc.scroll
    if -700 < xl < W + 700: sc.back.append(lambda img, d: laundry(d, xl, 420, sheet=u < lu, t=t))
    if lu < u < lu + 5.0:
        sc.ghost = True; P.update(arm=170, arm_l=-170)
        if u - lu < 1.2: sc.word("FLOMP!", PXC, 230, 110, PURP, u - lu)
        if 1.2 < u - lu < 2.6: sc.word("BOO?!", PXC + 260, 300, 110, (120, 120, 140), u - lu - 1.2)
        sc.A["kid"].update(laugh=True)
    if lu + 5.0 < u < lu + 6.2:
        q = u - lu - 5.0; sx, sy = arc((PXC, 520), (PXC - 900, 100), q / 1.2, 200)
        sc.over.append(lambda img, d: d.polygon([(sx - 120, sy), (sx + 120, sy - 20), (sx + 140, sy + 220), (sx - 130, sy + 240)], fill=(255, 255, 255), outline=OUTL))
    # wheelbarrow
    bu = BARROW_U + PAPA_LAG; xb = PXC + 180 + SPEED * bu - sc.scroll
    if -500 < xb < W + 500: sc.back.append(lambda img, d: barrow(d, xb, FL + 10))
    if bu < u < bu + 1.2:
        q = (u - bu) / 1.2; P.update(feet=FL - 340 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True)
        sc.word("HOP!", PXC, 200, 120, TEAL, u - bu)
    kq = u - bu - 0.25
    if 0 < kq < 1.2: sc.A["kid"].update(feet=FL - 300 * math.sin(math.pi * kq / 1.2), noshadow=True)
    # Dottie tries to grab Froggy - the wind blows her back
    dx, df = fx - 330 + 30 * math.sin(u * 2), fy - 40 + 30 * math.sin(u * 3)
    dkw = dict(arm=150, arm_l=-150, look=(30, -10), ant=1.0)
    if 40.8 < u < 44.6:
        q = u - 40.8
        if q < 0.8: dx, df = arc((fx - 330, fy - 40), (fx - 90, fy - 80), q / 0.8, 60)
        elif q < 2.4:
            qq = (q - 0.8) / 1.6; dx, df = (fx - 90) + (300 - (fx - 90)) * ease(qq), fy - 80 + 120 * math.sin(math.pi * qq); dkw.update(tilt=-720 * qq, brows=1, mouth=0.8)
            sc.over.append(lambda img, d: [ST.whoosh_lines(d, 1700 - 500 * qq - 300 * k, 300 + 120 * k, -1, 3, 160) for k in range(3)])
            if qq < 0.6: sc.word("WHOOSH!", 1450, 640, 120, BLUE, q - 0.8)
        else:
            qq = (q - 2.4) / 1.2; dx, df = 300 + (fx - 330 - 300) * ease(qq), fy - 40; dkw.update(brows=1)
            if qq < 0.8: sc.over.append(lambda img, d: ST.dizzy(d, dx, df - 330, t, 80, 3))
    dot_at(sc, dx, df, z=3, **dkw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 3.0: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT FROGGY!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    fx, fy, rot = chase_frog(u + 2.0); frog_ride(sc, min(fx, WX + 300), fy, rot, z=0)
    papa_runner(sc, u); kid_runner(sc, u); sc.wet = True
    dot_at(sc, 600, 500 + 20 * math.sin(t * 3), arm=150, arm_l=-150)
    sc.veil = 0.55; sc.bubbles = False
    sc_img = []
    def icon(d, i, cx, cy, s):
        if i == 0: B.put(sc_img[0], "papa", 0.3 * s, cx, cy + 120 * s, arm=165, arm_l=-165)
        elif i == 1: S.dottie(sc_img[0], cx, cy + 120 * s, 0.26 * s, t, fly=1.0, arm=160, arm_l=-160, laugh=True)
        else: B.star(ImageDraw.Draw(sc_img[0]), cx, cy, 90 * s, YEL)
    def q(img, d):
        sc_img.clear(); sc_img.append(img)
        B.big_text(d, (W / 2, 120), "Who can catch Froggy?", 100, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Papa"), ("B", "Dottie's wings"), ("C", "Little Star")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "Let's see!", 120, GREEN, pop((u - 8.0) % 1, 0.25)))

# ---------------- land: Dottie's ZOOM + a soft landing ----------------
ZIP_U, GRAB_U, LAND_U = 2.6, 3.6, 8.6
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "meadow"
    if u < GRAB_U: fx = 2100 - (2100 - 1250) * ease(clamp(u / GRAB_U)); fy = 420 + 20 * math.sin(u * 2)
    elif u < LAND_U: q = ease((u - GRAB_U) / (LAND_U - GRAB_U)); fx = 1250 + (LBX - 1250) * q + 30 * math.sin(u * 2) * (1 - q); fy = 420 + 20 * math.sin(GRAB_U * 2) * (1 - q) + (FL - 40 - 420) * q
    else: fx, fy = LBX, FL - 40
    if u < LAND_U: frog_ride(sc, fx, fy, 6 * math.sin(u * 2) * (u < GRAB_U), z=5)
    else:
        F = sc.actor("frog", "frog", LBX, FL - 30 - 20 * abs(math.sin((u - LAND_U) * 5)) * (u < 10.0), FS, z=5, noshadow=True, laugh=True)
        q = u - LAND_U
        if q < 3.5: sc.over.append(lambda img, d: [fluff(d, LBX + (k - 4) * 70 + 260 * q * math.cos(k), FL - 370 - 160 * q - 30 * k + 20 * math.sin(q * 3 + k), 1.2) for k in range(9)])
        if q < 1.2: sc.over.append(lambda img, d: [flower(d, LBX - 240 + 60 * k, FL + 30, 40 + 60 * abs(math.sin(k)), RC[k % 6], 1.0, 26) for k in range(9)]); sc.word("POOF!", LBX, 360, 110, PINK, q)
        if 0.8 < q < 2.6: sc.word("SOFT LANDING!", LBX, 260, 100, GREEN, q - 0.8)
    sc.under.append(lambda img, d: [flower(d, LBX - 260 + 58 * k, FL + 20 - 10 * (k % 2), 70 + 30 * (k % 3), RC[k % 6], 1.0, 28) for k in range(10)])
    # Dottie
    if u < ZIP_U: Dt = dot_at(sc, 700, dot_hover(t) - 60, ant=1.0, arm=150, arm_l=-150 if u > 1.0 else -30, look=(30, -20), brows=1)
    elif u < GRAB_U:
        q = (u - ZIP_U) / (GRAB_U - ZIP_U); x, f = arc((700, dot_hover(t) - 60), (fx + 170, fy - 40), q, 300); Dt = dot_at(sc, x, f, arm=170, arm_l=-170, ant=1.0)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 180, f - 150, 1, 3, 120))
    elif u < LAND_U + 0.6: Dt = dot_at(sc, fx + 170, fy - 40 + 10 * math.sin(u * 4), arm=170, arm_l=-60, look=(-30, 20), laugh=u > GRAB_U + 1.5, z=6)
    else: Dt = dot_at(sc, LBX + 260, dot_hover(t) - 20, laugh=True, arm=160, arm_l=-160)
    if ZIP_U < u < GRAB_U + 0.4: sc.word("ZOOM!", 1000, 540, 120, DRED, u - ZIP_U)
    if GRAB_U < u < GRAB_U + 1.0: sc.word("GOT YOU!", 1500, 560, 100, GREEN, u - GRAB_U)
    # Papa + Barsy on the left
    sc.wet = True
    P = sc.actor("papa", "papa", 440, hop(u, 6, 30) if 12.4 < u < 15 else FL, PS, z=4, mirror=True, arm=170, arm_l=-170 if u > GRAB_U else -40, brows=1 if u < GRAB_U + 0.5 else 0,
                 laugh=u > 12.0, look=(30, -30))
    sc.actor("kid", "kid", 160, hop(u, 7, 40) if 12.0 < u < 15.0 else FL, KS, z=3, mirror=True, arm=170, arm_l=-170 if u > GRAB_U else -40, laugh=u > 12.0, look=(30, -20))
    sc.actor("star", "star", 760 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 16.0: sc.over.append(lambda img, d: [heart(d, 1000 + 90 * k, 200 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 2.0: sc.ui.append(lambda img, d: S.banner(d, W, "GO, DOTTIE, GO!", u + 0.4, DRED, y=300))

# ---------------- one week later: the garden blooms ----------------
BLOOM0 = 3.0
def bloom_k(te, k): return clamp((te - TL["bloom"] - BLOOM0 - 0.15 * k) / 0.5)
def garden_bloom(d, te, t):
    kk = clamp((te - TL["bloom"] - BLOOM0) / 1.4)
    sunflower(d, 1240, FL - 30, 120 + 480 * ease(kk), 70 + 80 * ease(kk), 10 * math.sin(t * 1.2))
    for k, x in enumerate(SPX):
        if abs(x - 1240) < 40: continue
        flower(d, x, FL - 10, 110 + 50 * (k % 3), RC[k % 6], bloom_k(te, k), 34)
@v
def V_bloom(sc):
    u, t = sc.u, sc.t; cast(sc); Dt = sc.A["dottie"]
    if u < BLOOM0:
        sc.under.append(lambda img, d: [sprout(d, x, FL - 10, 1.0) for x in SPX])
        sc.veil = 0.6 * (1 - clamp((u - 2.6) / 0.4)); sc.bubbles = False
        def wk(img, d):
            B.rainbow_text(d, W / 2, 330, "ONE WEEK LATER...", 120, pop(u - 0.1, 0.3))
            n = min(7, int((u - 0.4) / 0.32) + 1) if u > 0.4 else 0
            for k in range(7):
                x = W / 2 - 330 + k * 110; c = YEL if k < n else (230, 230, 230)
                d.ellipse([x - 40, 500, x + 40, 580], fill=c, outline=OUTL, width=5)
                if k < n: B.big_text(d, (x, 540), str(k + 1), 44, ORANGE, 1.0)
        sc.ui.append(wk)
    if u > BLOOM0 + 1.6:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=u < 8.4, look=(20, -30))
        sc.A["kid"].update(feet=hop(u, 6, 30) if u < 8.0 else FL)
    if BLOOM0 + 1.6 < u < BLOOM0 + 3.0: sc.word("WOW!", 1100, 300, 140, YEL, u - BLOOM0 - 1.6)
    if 8.6 < u < 11.4: sc.A["papa"].update(look=(20, -40), arm=150, arm_l=-40)
    if u > 10.0: Dt.update(x=1000 + 300 * math.sin((u - 10.0) * 1.5), feet=FL - 300 + 40 * math.sin(u * 3), laugh=True, arm=150, arm_l=-150)
    sc.crowns = set()

# ---------------- flower crowns ----------------
CROWN_T = [("kid", 3.0), ("papa", 6.4), ("frog", 9.8), ("dottie", 13.4)]
def crown_spot(a):
    k = a["kind"]
    if k == "papa": x, y = papa_top(a); return x, y + 30
    if k == "kid": x, y = ST.head_top(a); return x, y + 40
    if k == "dottie": x, y = S.dottie_head_top(a["x"], a["feet"], a["s"]); return x, y + 150 * a["s"] - 10
    x, y = ST.head_top(a); return x, y + 30
@v
def V_crowns(sc):
    u, t = sc.u, sc.t; cast(sc); Dt = sc.A["dottie"]
    sc.A["papa"].update(x=640); sc.A["kid"].update(x=330); sc.A["frog"].update(x=740)
    have = set(); pts = [(0.0, DOTX, dot_hover(t))]
    for nm, st in CROWN_T:
        a_ = sc.A[nm]
        if nm == "dottie": cx, cy = 1520, dot_hover(t) - 100
        else: cx, cy = crown_spot(a_); cy -= 40
        pts += [(st - 1.4, cx, cy), (st, cx, cy)]
        if u >= st: have.add(nm)
    tt = [p[0] for p in pts]; dxs = [p[1] for p in pts]; dys = [p[2] for p in pts]
    if u < 13.4:
        x = float(np.interp(u, tt, dxs)); yhead = float(np.interp(u, tt, dys))
        Dt.update(x=x, feet=yhead - 30, arm=160, arm_l=-160, look=(0, 30), z=6)
        nxt = [st for nm, st in CROWN_T if st > u]
        if nxt and nxt[0] - u < 1.6: sc.over.append(lambda img, d: crown(d, x, yhead + 20, 0.8))
    else: Dt.update(x=1520, feet=dot_hover(t) - 70, laugh=True, arm=160, arm_l=-160)
    for nm, st in CROWN_T:
        if st < u < st + 1.0: sc.word("TA-DA!", sc.A[nm]["x"], 260, 80, PINK, u - st)
        if u > st and nm != "dottie": sc.A[nm].update(laugh=u < st + 2.0)
    sc.crowns = have
    if u > 15.0:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        sc.A["frog"].update(feet=FL - abs(math.sin(u * 5)) * 60)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 260), ("papa", 620)):
        a_ = sc.A[nm]; a_.update(x=x, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 40, laugh=True, tilt=8 * sw)
    sc.A["dottie"].update(x=1420 + 280 * math.sin(ph * math.pi / 8), feet=FL - 330 - 120 * abs(math.sin(ph * math.pi / 2)), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True, ant=1.0)
    sc.A["frog"].update(x=760, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.crowns = {"kid", "papa", "frog", "dottie"}
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 50, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "GARDEN PARTY!", u + 0.4, PINK, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); sc.crowns = {"kid", "papa", "frog", "dottie"}
    sc.A["papa"].update(x=620); sc.A["kid"].update(x=260); sc.A["frog"].update(x=760)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["dottie"].update(x=1600, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Dottie will be back! Dot, dot, ZOOM!", 76, DRED, pop(u - 9.0, 0.3)))
    if 9.0 < u < 12.0: sc.A["dottie"].update(x=1600 + 200 * math.sin((u - 9.0) * 4), feet=dot_hover(t) - 150 * abs(math.sin((u - 9.0) * 2)), ant=1.0)

# ---------------- render ----------------
def seed_spots(d, a, t):
    hx, hy = papa_top(a)
    for k, (dx, dy) in enumerate(((-60, 60), (40, 40), (0, 20), (-80, 300), (70, 380), (0, 470), (60, 250), (-40, 200))):
        seed(d, hx + dx, hy + dy, 9, k)
def wet_drips(d, a, t):
    hx, hy = papa_top(a)
    for k in range(6):
        dx = -110 + 44 * k; yy = hy + 120 + ((t * 260 + k * 70) % 380)
        d.ellipse([hx + dx - 8, yy - 12, hx + dx + 8, yy + 8], fill=(110, 190, 245), outline=(40, 110, 200), width=2)
def petal_hair(d, a, t):
    hx, hy = papa_top(a)
    for k in range(8):
        ang = math.pi + k * math.pi / 7; px, py = hx + 105 * math.cos(ang), hy + 70 + 60 * math.sin(ang)
        T = Tf(px, py, 1.0, ang + 1.57)
        d.polygon([T(0, -30), T(14, 0), T(0, 30), T(-14, 0)], fill=PETAL if k % 2 else (255, 175, 20), outline=OUTL)
def can_hat(d, a, t):
    hx, hy = papa_top(a); wcan(d, hx, hy + 10, 0.9, math.pi + 0.08 * math.sin(t * 2))
    for k in range(3):
        yy = hy + 70 + ((t * 200 + k * 60) % 160); xx = hx - 50 + 50 * k
        d.ellipse([xx - 7, yy - 10, xx + 7, yy + 7], fill=(110, 190, 245), outline=(40, 110, 200), width=2)
def ghost(d, a, t):
    hx, hy = papa_top(a); top = hy - 10; bot = a["feet"] - 20; w = 200
    pts = [(hx - w, bot)] + [(hx - w + 2 * w * q, bot - 20 * math.sin(q * 12 + t * 6)) for q in np.linspace(0, 1, 9)] + [(hx + w, bot), (hx + w - 20, top + 160)]
    pts += [(hx + 150 * math.cos(a_), top + 160 - 170 * math.sin(a_)) for a_ in np.linspace(0, math.pi, 12)] + [(hx - w + 20, top + 160)]
    d.polygon(pts, fill=(255, 255, 255), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=5)
    for sx in (-1, 1): d.ellipse([hx + sx * 50 - 20, hy + 120, hx + sx * 50 + 20, hy + 170], fill=OUTL)
    d.ellipse([hx - 24, hy + 210, hx + 24, hy + 250], fill=OUTL)

def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = te = TL[beat] + u
    sc.bg = "yard"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.seedy = False; sc.wet = False; sc.canhat = False; sc.ghost = False; sc.petalhair = False; sc.flowerpapa = None; sc.crowns = set(); sc.papa_up = 0
    V[beat](sc)
    if sc.bg == "yard": img = YARD.copy()
    elif sc.bg == "meadow": img = MEADOW.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    if sc.bg == "yard":
        if te >= TL["bloom"] + BLOOM0: garden_bloom(d, te, t)
        elif beat in ("twist", "chase") or (beat == "bloom"): pass
        elif TL["song2"] < te < TL["twist"] and beat != "song2": [sprout(d, x, FL - 10, 1.0) for x in SPX]
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    if sc.flowerpapa: flower_papa_back(d, sc.flowerpapa, t)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and not a.get("nodraw") and not a.get("noshadow"):
            ST.shadow(d, a, FL + 4, (90, 150, 70))
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.seedy: seed_spots(d, a, t)
            if sc.wet: wet_drips(d, a, t)
            if sc.petalhair and not sc.crowns: petal_hair(d, a, t)
            if sc.canhat: can_hat(d, a, t)
            if sc.ghost: ghost(d, a, t)
        if a["kind"] in sc.crowns:
            cx, cy = crown_spot(a); crown(d, cx, cy, 0.8 if a["kind"] in ("papa", "kid") else 0.6)
    for f in sc.mid: f(img, d); d = ImageDraw.Draw(img)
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
                if who == "papa" and (sc.canhat or sc.petalhair or sc.ghost): hy -= 80
                if who == "papa" and sc.flowerpapa: hy -= 160
                if who == "papa": hy -= sc.papa_up
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 1000, 470
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "FLOWER PAPA!", ORANGE)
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
def _ground(d, y, c1=(115, 200, 90)):
    d.rectangle([0, y, W, H], fill=c1); d.line([(0, y), (W, y)], fill=OUTL, width=6)

def thumb_a(path):
    """FLOWER PAPA?! - Papa huge in the middle of a giant sunflower high in the sky, Dottie zooming, Barsy laughing, the bottle flying."""
    img = _glow_bg((120, 195, 255), (230, 245, 255), 900, 480, (255, 235, 150)); d = ImageDraw.Draw(img)
    for (x, y, s) in [(1500, 130, 0.8), (300, 900, 0.6)]: K.cloud(d, x, y, s)
    _ground(d, 990)
    picket(d, -20, W + 40, 880, 1000)
    stalk(d, (900, 1100), (900, 760), 70, bend=-60)
    leaf(d, 820, 960, 4.2, -0.5); leaf(d, 990, 900, 4.2, 0.5)
    sun_head(d, 900, 520, 470, 0.05, 24)
    _stick(img, B.char_layer("papa", 1.02, mirror=True, mouth=1.0, brows=1, arm=172, arm_l=-172, look=(0, 10)), 900, 860, 14); d = ImageDraw.Draw(img)
    food(d, 1420, 360, 1.7, 0.9)
    for k in range(5): d.ellipse([1300 - 60 * k - 12, 470 + 40 * k - 16, 1300 - 60 * k + 12, 470 + 40 * k + 16], fill=(120, 220, 120), outline=OUTL, width=3)
    S.dottie_sticker(img, 0.62, 1600, 960, 14, t=0.3, fly=1.0, laugh=True, arm=165, arm_l=-165, ant=1.0, tilt=-10); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 250, 1140, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["FLOWER", "PAPA?!"], 400, 30, [140, 175], [(255, 255, 255), (255, 190, 30)])
    B.bubble(d, 1680, 90, "FWOOMP!", RED, 1.15)
    return S.thumb_save(img, path)

def thumb_b(path):
    """BIRD PAPA! - Papa arms out with birds on his head and arms, seeds flying, Dottie laughing, Barsy pointing."""
    img = _glow_bg((255, 225, 150), (255, 248, 225), 960, 420); d = ImageDraw.Draw(img)
    _ground(d, 950)
    P = dict(x=960, feet=1240, s=1.05, mirror=True, arm=90, arm_l=-90)
    _stick(img, B.char_layer("papa", 1.05, mirror=True, mouth=1.0, brows=1, arm=90, arm_l=-90, look=(0, -20)), 960, 1240, 14); d = ImageDraw.Draw(img)
    for k, (bx, by, mir) in enumerate(bird_spots(P)): bird(d, bx, by, 1.6, 0.0 if k % 3 else 0.8, BIRD_COLS[k], mir)
    for k in range(3): bird(d, 1150 + 220 * k, 230 + 90 * (k % 2), 1.4, 1.0, BIRD_COLS[k + 2], k == 1)
    rnd = random.Random(3)
    for k in range(22): seed(d, rnd.uniform(300, 1700), rnd.uniform(250, 900), 14, rnd.uniform(0, 6))
    S.dottie_sticker(img, 0.62, 1640, 1100, 14, fly=1.0, laugh=True, arm=165, arm_l=-165); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 250, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BIRD", "PAPA?!"], 400, 30, [160, 185], [(255, 255, 255), BLUE])
    B.bubble(d, 1680, 90, "TWEET!", ORANGE, 1.2)
    return S.thumb_save(img, path)

def thumb_c(path):
    """WHO'S THAT?! - Dottie zooms out of the flowers with ZOOM lines, Papa + Barsy amazed, Froggy hopping."""
    img = _glow_bg((120, 195, 255), (230, 245, 255), 1300, 420); d = ImageDraw.Draw(img)
    for (x, y, s) in [(380, 130, 0.8), (1100, 90, 0.7)]: K.cloud(d, x, y, s)
    _ground(d, 920)
    flower_patch(d, 1450, 1060, 1.5, 0.3, 0.2)
    S.dottie_sticker(img, 0.95, 1380, 900, 16, fly=1.0, laugh=True, arm=170, arm_l=-170, ant=1.0, tilt=8); d = ImageDraw.Draw(img)
    for k in range(3): ST.whoosh_lines(d, 1060, 360 + 110 * k, -1, 2, 160)
    _stick(img, B.char_layer("papa", 0.85, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-60, look=(20, -20)), 640, 1180, 14)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, mouth=1.0, brows=1, arm=160, arm_l=-160, look=(20, -20)), 250, 1120, 12); d = ImageDraw.Draw(img)
    packet(d, 900, 640, 1.4, 0.3)
    S.frog_sticker(img, 1000, 1010, 0.55, 14); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["WHO'S", "THAT?!"], 400, 30, [160, 185], [(255, 255, 255), DRED])
    B.bubble(d, 1700, 90, "ZOOM!", ORANGE, 1.25)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_a(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_garden_mix_up", (W, H))
