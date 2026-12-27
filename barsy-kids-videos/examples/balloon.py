"""Papa's Hot Air Balloon Mix-Up! (Meet Poppy the Llama) - 16:9 story cartoon, ~8 min (2026-12-25, first long video of
the day: debut of POPPY THE LLAMA, Gus the Giraffe visits at the end).
Setting: OUTDOORS a sunny MEADOW launch field (blue sky, puffy clouds, rolling green hills, a white fence, flowers) with a
big striped HOT AIR BALLOON lying flat on the grass next to its wicker basket, a box fan, sandbags, a fence post; a
scrolling daytime MEADOW for the chase and a SKY view (patchwork fields far below) for the ride at the end.
Story: balloon day! PLAN basket / fire / fill / up = SKY RIDE -> a little "cloud" sits in the grass and hums... WHO'S
THAT?! -> "Hum-hum... FLUFF POWER!" it's Poppy -> SONG 1 "Up, Up, Balloon!" -> count 5 balloons in the sky -> TRY 1 the
super fan blows the balloon cloth up... it lands on Papa = GHOST PAPA (bonks the basket) -> TRY 2 the big sandbag rips =
SANDY PAPA (Froggy surfs down the sand) -> call & response PUFF! FLOAT! FLY! -> which haystack is Froggy in? -> TRY 3
the balloon fills, Papa holds the rope... and goes UP = DANGLING PAPA (hook), he drops, Poppy's FLUFF POWER makes a giant
wool cushion = BOING -> sub BONK -> TRY 4 Papa ties the rope to the post... around himself = KNOT PAPA (Froggy pulls,
SPIN!) -> sad -> Poppy: check the WIND / LITTLE puffs / HOLD on tight / TOGETHER -> SONG 2 "Ten Little Clouds" -> TWIST
Froggy hops into the basket, Papa's knot slips, the balloon floats away -> CHASE through the meadow (fence HOP, low
branch DUCK, mud SLIDE, hay pile = HAY PAPA) -> QUIZ "What makes a balloon go up?" -> the balloon comes down, Poppy's
fluff cushion catches the basket -> everyone rides up into the sky, Gus pops his long neck up to say hi -> fluffy cloud
dance -> reprise party -> outro.
Hook (first 5 s): DANGLING PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import toys as TY
import long_kit as LK
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE
heart, arc, hop, badge_ui, cheer = TY.heart, TY.arc, TY.hop, TY.badge_ui, TY.cheer
whoa, chimes, bonk = TY.whoa, TY.chimes, TY.bonk
swish, fluffs, hums = LK.swish, LK.fluff, LK.hum
RED, BLUE, ORANGE, GREEN, PURP, YEL, PINK, TEAL, MAG, GOLD = LK.RED, LK.BLUE, LK.ORANGE, LK.GREEN, LK.PURP, LK.YEL, LK.PINK, LK.TEAL, LK.MAG, LK.GOLD
RC = LK.RC

W, H = 1920, 1080
FL = 950
PX, PS = 820, 0.74
BX, KS = 300, 0.62
FX, FS = 500, 0.5
YX, YS = 1120, 0.36            # Poppy
GXX, GS = 1700, 0.6           # Gus (final)
BLX, BW, BH = 1430, 150, 190   # wicker basket
POSTX = 1740                   # fence post for the rope
SHADOW = (60, 120, 60)

mel = S.mel
SONG1 = [
    mel("Hot air bal ~loon, big and round,", "E5 E5 G5 E5 D5 C5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Wait ~ing on the grass ~y ground!", "C5 D5 E5 F5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Fill it up with warm, warm air,", "G5 A5 G5 E5 F5 G5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Float a ~way to an ~y where!", "A5 G5 F5 E5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Pop ~py hums a fluff ~y tune,", "C5 E5 G5 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Soft as clouds and round as moon!", "A5 G5 F5 E5 F5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Up, up, up we go so high,", "G5 G5 G5 E5 C5 E5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Float ~ing in the big blue sky!", "A5 G5 F5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, lit ~tle clouds float by,", "G4 G4 D5 B4 C5 A4 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, puff ~ing in the sky,", "A4 A4 E5 C5 D5 B4 A4", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, fluff ~y, soft and white,", "B4 B4 F#5 D5 E5 C5 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Pop ~py hums them, what a sight!", "C5 E5 G5 E5 D5 B4 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, they drift and play,", "G5 G5 E5 C5 D5 B4 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten float far a ~way!", "A4 B4 C5 D5 E5 F#5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Ten soft clouds, now count with me,", "G5 E5 C5 E5 D5 B4 A4", ".5 .5 .5 .5 1 1 4"),
    mel("Fluff ~y clouds for you and me!", "B4 C5 D5 G5 F#5 A5 G5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Fluff ~y fun with Pop ~py, yay!", "E5 F5 G5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 110, 112, 120
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 17.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 21.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 17.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 17.0), ("chase", 47.0),
         ("quiz", 15.0), ("land", 18.0), ("final", 19.0), ("dance", 14.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
FIRE3, FULL3, GRAB3, LIFT3, SKY3, DROP3, POOF3, LAND3 = 1.2, 4.6, 5.0, 5.8, 7.4, 10.6, 10.6, 11.6    # try3 (balloon)
HANG = 533                      # Papa: feet below his raised hands
HOOK_BEAT, HOOK_U = "try3", 7.9
HOOK_WORD, HOOK_COL, HOOK_CX, HOOK_CY, HOOK_RW = "DANGLING PAPA!", ORANGE, 960, 430, "Earlier that morning..."
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Balloon day!"), ("open", 3.6, "papa", "I'll fly us up to the clouds!"), ("open", 6.4, "kid", "Basket, fire, balloon!"),
    ("open", 9.2, "papa", "Easy! Watch me!"),
    ("plan", 0.6, "papa", "Basket, fire, fill it up..."), ("plan", 4.4, "kid", "...and UP we go!"), ("plan", 8.4, "star", "Up to the sky!"),
    ("meet", 0.6, "kid", "A little cloud?"), ("meet", 3.0, "papa", "Who's that?!"), ("meet", 6.2, "poppy", "Hum-hum... FLUFF POWER!"),
    ("meet", 9.0, "kid", "A llama! Hi!"), ("meet", 11.2, "poppy", "I'm Poppy! I love the sky!"), ("meet", 14.0, "papa", "Welcome, Poppy!"),
    ("count", 0.6, "poppy", "Let's count balloons!"), ("count", 9.0, "kid", "FIVE balloons!"),
    ("try1", 0.6, "papa", "First, my super fan!"), ("try1", 4.0, "kid", "Papa, look out!"), ("try1", 7.6, "papa", "Who turned off the sun?"),
    ("try1", 11.0, "poppy", "A GHOST PAPA!"), ("try1", 14.6, "frog", "Ribbit! Peek-a-boo!"), ("try1", 17.6, "papa", "Silly Froggy!"),
    ("try2", 0.6, "papa", "Now, the big sandbag!"), ("try2", 3.6, "kid", "It's so heavy!"), ("try2", 7.4, "papa", "Uh-oh... sand!"),
    ("try2", 10.2, "poppy", "A SANDY PAPA!"), ("try2", 14.0, "frog", "Wheee! Sand slide!"), ("try2", 17.0, "kid", "Shake it off, Papa!"),
    ("callresp", 0.6, "poppy", "Say it with us!"), ("callresp", 4.6, "poppy", "Now FLOAT!"), ("callresp", 8.6, "kid", "And... FLY!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "poppy", "In the hay!"), ("froggy", 7.0, "poppy", "Which haystack is Froggy?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Surprise!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.4, "papa", "Fire it up!"), ("try3", 3.0, "kid", "It's getting BIG!"), ("try3", 5.2, "papa", "I've got the rope!"),
    ("try3", 10.7, "poppy", "Hum-hum... FLUFF POWER!"), ("try3", 14.0, "kid", "A fluffy landing!"), ("try3", 17.4, "papa", "So soft! Again!"),
    ("try4", 0.4, "papa", "I'll tie a super knot!"), ("try4", 3.6, "papa", "Around and around..."), ("try4", 8.4, "kid", "Papa, where's the post?"),
    ("try4", 11.2, "poppy", "A KNOT PAPA!"), ("try4", 14.6, "papa", "I'm all dizzy!"),
    ("sad", 1.0, "papa", "Balloons are too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "poppy", "I know sky tricks!"), ("lesson", 3.6, "poppy", "Check the wind..."), ("lesson", 7.2, "poppy", "...little puffs of air!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "poppy", "Let's count clouds!"),
    ("twist", 0.6, "kid", "Look! Froggy!"), ("twist", 2.6, "frog", "Ribbit! A sky ride!"), ("twist", 5.6, "kid", "The knot! It's loose!"),
    ("twist", 8.6, "papa", "Come back, balloon!"), ("twist", 11.6, "poppy", "Follow that balloon!"), ("twist", 13.8, "poppy", "Hum-hum... GO!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "poppy", "A fence! HOP!"), ("chase", 12.4, "kid", "A low branch!"),
    ("chase", 16.6, "poppy", "DUCK!"), ("chase", 22.0, "kid", "Mud! Mud!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "poppy", "Hay! Look out!"), ("chase", 36.6, "papa", "Hay hair!"), ("chase", 40.4, "kid", "It's coming down!"),
    ("land", 0.8, "kid", "It's falling!"), ("land", 3.0, "poppy", "FLUFF POWER!"), ("land", 7.4, "kid", "A soft landing!"),
    ("land", 10.8, "papa", "Hooray for Poppy!"), ("land", 14.2, "kid", "The fluffiest!"),
    ("final", 0.6, "poppy", "Now, all together!"), ("final", 4.0, "kid", "We're flying!"), ("final", 7.2, "papa", "Look! Our house!"),
    ("final", 11.0, "gus", "Hi, friends! Up here!"), ("final", 13.4, "kid", "Gus is SO tall!"), ("final", 16.0, "poppy", "Sky time!"),
    ("dance", 1.8, "poppy", "Fluffy cloud dance!"), ("dance", 5.0, "kid", "Puff, puff!"), ("dance", 9.2, "papa", "I'm a fluffy cloud!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def env_w(y, cy, R, my):
    if y <= cy: return R * math.sqrt(max(0.0, 1 - ((y - cy) / R) ** 2))
    q = clamp((y - cy) / max(1.0, my - cy)); return R * (1 - 0.72 * q ** 1.3)
def envelope(d, cx, my, k=1.0, cols=None, tilt=0.0):
    """the inflated striped balloon; my = the mouth (bottom) y; k = size 0..1+."""
    if k < 0.05: return
    R = 270 * k; cy = my - 330 * k; top = cy - R; n = 8; cols = cols or [RED, YEL, BLUE, ORANGE, GREEN, YEL, PURP, ORANGE]
    ys = [top + (my - top) * j / 30 for j in range(31)]
    def X(i, y): return cx - env_w(y, cy, R, my) * math.cos(math.pi * i / n) + tilt * (my - y) * 0.15
    for i in range(n):
        pts = [(X(i, y), y) for y in ys] + [(X(i + 1, y), y) for y in reversed(ys)]
        d.polygon(pts, fill=cols[i % len(cols)])
    sil = [(X(0, y), y) for y in ys] + [(X(n, y), y) for y in reversed(ys)]
    d.line(sil + sil[:1], fill=OUTL, width=max(3, int(7 * k)))
    for i in range(1, n): d.line([(X(i, y), y) for y in ys], fill=OUTL, width=max(2, int(3 * k)))
    hl = cx - R * 0.45 + tilt * (my - cy) * 0.15
    d.ellipse([hl - 30 * k, cy - R * 0.6, hl + 20 * k, cy - R * 0.1], fill=(255, 255, 255))
    w0 = 0.28 * R; d.rectangle([cx - w0 - 4, my - 6, cx + w0 + 4, my + 14 * k], fill=(120, 80, 50), outline=OUTL, width=max(2, int(4 * k)))
def basket(d, x, base, s=1.0, bags=0, tip=0.0):
    w, h = BW * s, BH * s
    d.rounded_rectangle([x - w, base - h, x + w, base], radius=int(24 * s), fill=(205, 145, 75), outline=OUTL, width=max(3, int(7 * s)))
    for k in range(1, 5): d.line([(x - w + 6, base - h * k / 5), (x + w - 6, base - h * k / 5)], fill=(165, 105, 50), width=max(2, int(5 * s)))
    for k in range(1, 8): d.line([(x - w + 2 * w * k / 8, base - h + 6), (x - w + 2 * w * k / 8, base - 6)], fill=(175, 115, 55), width=max(2, int(4 * s)))
    d.rounded_rectangle([x - w - 10 * s, base - h - 20 * s, x + w + 10 * s, base - h + 14 * s], radius=int(14 * s), fill=(150, 95, 45), outline=OUTL, width=max(3, int(6 * s)))
    for j in range(bags):
        sx = -1 if j % 2 == 0 else 1; yy = base - h + 30 * s + 50 * s * (j // 2)
        sandbag(d, x + sx * (w + 26 * s), yy + 60 * s, 0.6 * s)
def ropes(d, cx, my, x, base, s=1.0, k=1.0):
    R = 270 * k; w0 = 0.28 * R; rim = base - BH * s - 20 * s
    for sx in (-1, 1):
        d.line([(cx + sx * w0, my + 10), (x + sx * (BW - 20) * s, rim)], fill=OUTL, width=max(3, int(6 * s)))
        d.line([(cx + sx * w0, my + 10), (x + sx * (BW - 20) * s, rim)], fill=(230, 200, 140), width=max(1, int(3 * s)))
    d.rectangle([cx - 30 * s, my + 30 * s, cx + 30 * s, my + 60 * s], fill=(150, 150, 165), outline=OUTL, width=max(2, int(4 * s)))
def flame(d, x, y, s=1.0, t=0.0, k=1.0):
    if k < 0.05: return
    for j, col in enumerate(((255, 120, 40), (255, 200, 60), (255, 250, 200))):
        hh = (150 - 40 * j) * s * k * (1 + 0.15 * math.sin(t * 30 + j)); ww = (44 - 12 * j) * s * k
        d.polygon([(x - ww, y), (x - ww * 0.5, y - hh * 0.5), (x + 6 * math.sin(t * 25), y - hh), (x + ww * 0.5, y - hh * 0.5), (x + ww, y)], fill=col)
def sandbag(d, x, y, s=1.0, rip=0.0):
    d.ellipse([x - 50 * s, y - 60 * s, x + 50 * s, y + 50 * s], fill=(205, 180, 135), outline=OUTL, width=max(2, int(5 * s)))
    d.polygon([(x - 20 * s, y - 56 * s), (x + 20 * s, y - 56 * s), (x + 8 * s, y - 80 * s), (x - 8 * s, y - 80 * s)], fill=(205, 180, 135), outline=OUTL)
    d.line([(x - 22 * s, y - 60 * s), (x + 22 * s, y - 60 * s)], fill=(150, 100, 60), width=max(2, int(6 * s)))
    B.big_text(d, (x, y), "SAND", int(22 * s), (150, 110, 70), 1.0)
    if rip > 0: d.line([(x - 30 * s, y + 30 * s), (x - 10 * s, y + 46 * s), (x + 8 * s, y + 30 * s), (x + 28 * s, y + 46 * s)], fill=OUTL, width=max(2, int(5 * s)))
def flat_balloon(d, x0, x1, base, t=0.0, puff=0.0):
    n = 8; cols = [RED, YEL, BLUE, ORANGE, GREEN, YEL, PURP, ORANGE]
    def top(x): return base - (40 + 50 * puff) * (0.65 + 0.35 * math.sin(x / 55 + t * (1 + 6 * puff)))
    seg = (x1 - x0) / n
    for i in range(n):
        xs = [x0 + seg * i + seg * j / 6 for j in range(7)]
        d.polygon([(x, top(x)) for x in xs] + [(xs[-1], base + 8), (xs[0], base + 8)], fill=cols[i])
    pts = [(x0 + (x1 - x0) * j / 48, top(x0 + (x1 - x0) * j / 48)) for j in range(49)]
    d.line(pts, fill=OUTL, width=5); d.line([(x0, base + 8), (x1, base + 8)], fill=OUTL, width=5)
    for i in range(1, n): xx = x0 + seg * i; d.line([(xx, top(xx)), (xx, base + 8)], fill=OUTL, width=3)
def flying_cloth(d, x, y, q):
    cols = [RED, YEL, BLUE, ORANGE, GREEN, YEL]
    pts = []
    for k in range(12):
        a = k * math.pi / 6; r = 260 * (1 + 0.18 * math.sin(q * 7 + k * 1.3))
        pts.append((x + r * math.cos(a) * 1.3, y + r * 0.45 * math.sin(a) + 30 * math.sin(q * 5 + k)))
    for k in range(6):
        d.polygon([(x, y), pts[2 * k], pts[2 * k + 1], pts[(2 * k + 2) % 12]], fill=cols[k])
    d.line(pts + pts[:1], fill=OUTL, width=6)
def fan(d, x, base, t=0.0, on=0.0, s=1.0):
    d.rectangle([x - 20 * s, base - 200 * s, x + 20 * s, base], fill=(150, 150, 170), outline=OUTL, width=max(2, int(5 * s)))
    d.ellipse([x - 120 * s, base - 30 * s, x + 120 * s, base + 10 * s], fill=(120, 120, 140), outline=OUTL, width=max(2, int(5 * s)))
    cx, cy, r = x, base - 300 * s, 150 * s
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(220, 235, 250), outline=OUTL, width=max(3, int(8 * s)))
    a0 = t * (30 if on > 0 else 0)
    for k in range(3):
        a = a0 + k * 2 * math.pi / 3
        d.polygon([(cx, cy), (cx + r * 0.9 * math.cos(a - 0.35), cy + r * 0.9 * math.sin(a - 0.35)), (cx + r * 0.9 * math.cos(a + 0.35), cy + r * 0.9 * math.sin(a + 0.35))], fill=BLUE, outline=OUTL)
    for k in range(1, 4): d.ellipse([cx - r * k / 4, cy - r * k / 4, cx + r * k / 4, cy + r * k / 4], outline=(150, 160, 180), width=max(1, int(3 * s)))
    d.ellipse([cx - 22 * s, cy - 22 * s, cx + 22 * s, cy + 22 * s], fill=RED, outline=OUTL, width=max(2, int(4 * s)))
def post(d, x=POSTX, base=FL + 10):
    d.rectangle([x - 26, base - 260, x + 26, base], fill=(170, 120, 70), outline=OUTL, width=6)
    d.polygon([(x - 26, base - 260), (x + 26, base - 260), (x, base - 290)], fill=(170, 120, 70), outline=OUTL)
def hay(d, x, base=FL + 10, s=1.0):
    d.rounded_rectangle([x - 170 * s, base - 190 * s, x + 170 * s, base], radius=int(40 * s), fill=(240, 200, 90), outline=OUTL, width=max(3, int(6 * s)))
    for k in range(8): d.line([(x - 150 * s + 43 * k * s, base - 180 * s), (x - 140 * s + 43 * k * s, base - 10 * s)], fill=(210, 160, 60), width=max(2, int(5 * s)))
    d.line([(x - 170 * s, base - 95 * s), (x + 170 * s, base - 95 * s)], fill=(190, 60, 50), width=max(3, int(8 * s)))
def mini_balloon(d, x, y, s, col):
    envelope(d, x, y, s, [col, (255, 255, 255)] * 4)
    d.line([(x - 20 * s, y + 10), (x - 30 * s, y + 90 * s)], fill=OUTL, width=2); d.line([(x + 20 * s, y + 10), (x + 30 * s, y + 90 * s)], fill=OUTL, width=2)
    d.rectangle([x - 34 * s, y + 90 * s, x + 34 * s, y + 140 * s], fill=(205, 145, 75), outline=OUTL, width=max(2, int(4 * s)))
def ghost(d, a, t):
    """the balloon cloth thrown over Papa: a striped lump with two big eyes, feet sticking out."""
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); top = hy - 260 * s; bot = a["feet"] - 30
    w = 220 + 14 * math.sin(t * 5); cols = [RED, YEL, BLUE, ORANGE, GREEN, YEL]
    pts = [(x - w * math.cos(math.pi * j / 20) * (1 if j in (0, 20) else 1), top + (bot - top) * (1 - math.sin(math.pi * j / 20)) * 0.0) for j in range(21)]
    dome = []
    for j in range(25):
        a_ = math.pi * j / 24; dome.append((x - w * math.cos(a_), top + (1 - math.sin(a_)) * 220 + 0))
    hem = [(x + w - 40 * k + 12 * math.sin(t * 6 + k), bot + (16 if k % 2 else 0)) for k in range(int(2 * w / 40) + 1)]
    poly = dome + [(x + w, bot)] + hem + [(x - w, bot)]
    d.polygon(poly, fill=YEL)
    for i in range(6):
        x0, x1 = x - w + 2 * w * i / 6, x - w + 2 * w * (i + 1) / 6
        dd = [(xx, yy) for (xx, yy) in dome if x0 <= xx <= x1]
        if len(dd) < 1: dd = [(x0, top + 200), (x1, top + 200)]
        d.polygon([(x0, dd[0][1])] + dd + [(x1, dd[-1][1]), (x1, bot), (x0, bot)], fill=cols[i])
    d.line(poly + poly[:1], fill=OUTL, width=7)
    for sx in (-1, 1):
        ex, ey = x + sx * 70, top + 170
        d.ellipse([ex - 44, ey - 54, ex + 44, ey + 54], fill=(255, 255, 255), outline=OUTL, width=5)
        d.ellipse([ex - 18 + 6 * math.sin(t * 2), ey - 14, ex + 18 + 6 * math.sin(t * 2), ey + 22], fill=OUTL)
def sand_pile(d, a, t, k=1.0):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); top = hy + 110 * s + (1 - k) * 400; bot = a["feet"] + 14
    if bot - top < 10: return
    w = 300 * (0.5 + 0.5 * k)
    pts = [(x - w, bot)] + [(x - w * 0.5 + w * j / 10, top + 20 * math.sin(j * 1.7) + (abs(j - 5) * 8)) for j in range(11)] + [(x + w, bot)]
    d.polygon(pts, fill=(240, 210, 140)); d.line(pts, fill=OUTL, width=6)
    rnd = random.Random(3)
    for j in range(26):
        px = x + rnd.uniform(-w * 0.8, w * 0.8); py = rnd.uniform(top + 40, bot - 10)
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(205, 170, 100))
def knot_rope(d, a, t, k=1.0, loose=0.0):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); y0 = hy + 140 * s; y1 = a["feet"] - 90
    n = 4
    for j in range(n):
        if j / n > k: break
        yy = y0 + (y1 - y0) * (j + 0.5) / n + loose * 60 * j
        d.arc([x - 175, yy - 40, x + 175, yy + 40], 0, 180, fill=OUTL, width=22); d.arc([x - 175, yy - 40, x + 175, yy + 40], 0, 180, fill=(230, 200, 140), width=12)
def hay_hat(d, a, t):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 150 * s
    for k in range(16):
        an = math.pi + k * math.pi / 15; lx, ly = x + 150 * s * math.cos(an), top + 50 * s * math.sin(an) + 20
        d.line([(lx, ly), (lx + 40 * math.cos(an + 0.4 * math.sin(k)), ly - 60 + 10 * math.sin(t * 3 + k))], fill=(240, 200, 90), width=8)
    d.ellipse([x - 120, top - 20, x + 120, top + 40], fill=(240, 200, 90), outline=OUTL, width=4)

# ---------------- backgrounds ----------------
CLOUDS = [(260, 150, 1.0), (760, 100, 0.8), (1250, 170, 0.9), (1720, 110, 0.85)]
def hills(d, y=760):
    d.polygon([(0, y)] + [(x, y - 120 - 70 * math.sin(x / 300 + 1)) for x in range(0, W + 1, 40)] + [(W, y), (0, y)], fill=(120, 195, 120))
    d.polygon([(0, y)] + [(x, y - 60 - 50 * math.sin(x / 210 + 3)) for x in range(0, W + 1, 40)] + [(W, y), (0, y)], fill=(95, 175, 100))
def make_field():
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    LK.sky(d, W, 800)
    for (cx_, cy_, s_) in CLOUDS: LK.cloud(d, cx_, cy_, s_)
    hills(d)
    rnd = random.Random(5)
    for k in range(9):
        tx = 80 + 230 * k + rnd.uniform(-40, 40); ty = 700 - 30 * math.sin(tx / 300)
        d.rectangle([tx - 7, ty - 10, tx + 7, ty + 30], fill=(110, 80, 60)); d.ellipse([tx - 34, ty - 70, tx + 34, ty + 4], fill=(60, 140, 80), outline=OUTL, width=3)
    d.rectangle([0, 760, W, H], fill=(110, 190, 95)); d.line([(0, 760), (W, 760)], fill=OUTL, width=4)
    for y in range(800, H, 6):
        q = (y - 800) / (H - 800); d.rectangle([0, y, W, y + 6], fill=(int(110 - 20 * q), int(190 - 25 * q), int(95 - 15 * q)))
    for k in range(5):
        px = 40 + 110 * k; d.rectangle([px - 12, 640, px + 12, 790], fill=(250, 248, 240), outline=OUTL, width=4)
    for yy in (680, 740): d.rectangle([0, yy - 10, 520, yy + 10], fill=(250, 248, 240), outline=OUTL, width=3)
    for k in range(70):
        gx, gy = rnd.uniform(0, W), rnd.uniform(800, H)
        d.line([(gx, gy), (gx - 6, gy - 18)], fill=(70, 150, 70), width=3); d.line([(gx, gy), (gx + 6, gy - 16)], fill=(70, 150, 70), width=3)
    for k in range(16):
        fx_, fy_ = rnd.uniform(0, W), rnd.uniform(840, H - 20)
        for j in range(5): a = j * 1.256; d.ellipse([fx_ + 9 * math.cos(a) - 6, fy_ + 9 * math.sin(a) - 6, fx_ + 9 * math.cos(a) + 6, fy_ + 9 * math.sin(a) + 6], fill=[(255, 255, 255), (250, 200, 230), (255, 230, 120)][k % 3])
        d.ellipse([fx_ - 5, fy_ - 5, fx_ + 5, fy_ + 5], fill=YEL)
    return img
FIELD = make_field()
def make_meadow_tile(i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    LK.sky(d, W, 800)
    rnd = random.Random(30 + i)
    for k in range(3): LK.cloud(d, rnd.uniform(100, W - 100), rnd.uniform(80, 260), rnd.uniform(0.6, 1.0))
    hills(d, 780)
    d.rectangle([0, 780, W, H], fill=(110, 190, 95)); d.line([(0, 780), (W, 780)], fill=OUTL, width=4)
    for k in range(5):
        tx = 200 + 400 * k + rnd.uniform(-60, 60); r = rnd.uniform(100, 150)
        d.rectangle([tx - 16, 780 - r * 1.4, tx + 16, 790], fill=(120, 85, 60))
        d.ellipse([tx - r, 780 - r * 2.4, tx + r, 780 - r * 0.8], fill=(70, 160, 85), outline=OUTL, width=4)
    d.rectangle([0, 830, W, 880], fill=(205, 175, 120)); d.line([(0, 830), (W, 830)], fill=OUTL, width=3); d.line([(0, 880), (W, 880)], fill=OUTL, width=3)
    for k in range(12):
        fx_, fy_ = rnd.uniform(0, W), rnd.uniform(900, H - 20)
        for j in range(5): a = j * 1.256; d.ellipse([fx_ + 9 * math.cos(a) - 6, fy_ + 9 * math.sin(a) - 6, fx_ + 9 * math.cos(a) + 6, fy_ + 9 * math.sin(a) + 6], fill=[(255, 255, 255), (250, 200, 230), (255, 230, 120)][k % 3])
    for k in range(50):
        gx, gy = rnd.uniform(0, W), rnd.uniform(890, H)
        d.line([(gx, gy), (gx - 6, gy - 18)], fill=(70, 150, 70), width=3)
    return img
_TILES = {}
def strip_bg(scroll):
    i0 = int(scroll // W); off = scroll - i0 * W
    for i in (i0 % 4, (i0 + 1) % 4):
        if i not in _TILES: _TILES[i] = make_meadow_tile(i)
    img = Image.new("RGB", (W, H)); img.paste(_TILES[i0 % 4], (int(-off), 0)); img.paste(_TILES[(i0 + 1) % 4], (int(W - off), 0))
    return img
def make_skyview():
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    LK.sky(d, W, H, (100, 175, 240), (200, 230, 255))
    rnd = random.Random(12)
    cols = [(130, 200, 110), (180, 215, 120), (110, 175, 95), (225, 205, 120), (150, 205, 140)]
    for i in range(14):
        for j in range(3):
            x0 = -200 + i * 170 + j * 60; y0 = 860 + j * 75
            d.polygon([(x0, y0), (x0 + 170, y0), (x0 + 230, y0 + 75), (x0 + 60, y0 + 75)], fill=cols[(i * 3 + j) % 5], outline=(90, 140, 80))
    d.rectangle([0, 840, W, 862], fill=(200, 225, 245))
    for k in range(6):
        hx = rnd.uniform(0, W); hy = rnd.uniform(880, 1040)
        d.rectangle([hx - 10, hy - 10, hx + 10, hy + 8], fill=(240, 240, 240)); d.polygon([(hx - 14, hy - 10), (hx + 14, hy - 10), (hx, hy - 24)], fill=RED)
    return img
SKYVIEW = make_skyview()

# ---------------- audio ----------------
def flame_sfx(mix, st, dur=0.8, amp=0.2):
    n = int(dur * K.SR); rnd = np.random.RandomState(int(st * 10) % 97)
    x = np.convolve(rnd.randn(n), np.ones(12) / 12, mode="same") * np.sin(np.pi * np.arange(n) / n) ** 0.5
    mix.add(st, x * amp * 3)
def rattle(mix, a, b, amp=0.05):
    t = a
    while t < b: mix.tone(t, 180 + 30 * ((t * 13) % 2), 0.05, amp, "wood"); t += 0.09
def build_audio(path): return LK.build_audio(sys.modules[__name__], path)

A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 110); chimes(mix, T + 0.4); mix.add(T + 1.6, B.word_yay(), 0.6, mouth="kid")
    for k, st in enumerate((6.6, 7.4, 8.2)): mix.pop(T + st, 0.25)
    mix.add(T + 10.2, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 104)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
REVEAL_U = 5.6
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + REVEAL_U, "sneaky", 0.34)
    for st in (0.6, 2.2, 3.8): hums(mix, T + st, 0.05)
    mix.riser(T + 4.4, 1.0, 0.12); fluffs(mix, T + REVEAL_U + 0.2, 0.3)
    mix.pop(T + REVEAL_U + 1.2, 0.5); chimes(mix, T + REVEAL_U + 1.4, 0.12)
    ST.bed(mix, T + REVEAL_U + 1.4, T + 17, "happy", 0.34, 112)
    mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid"); mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["poppy"] * 2 + ["all"] * 2, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] in (4, 5): fluffs(mix, L["t1"] - 0.8, 0.08)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
BAL5 = [(300, 330, RED), (620, 230, BLUE), (960, 330, YEL), (1300, 220, GREEN), (1640, 320, PURP)]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 104)
    for k, st in enumerate(COUNT_C): LK.ding(mix, T + st, k, ("C5", "D5", "E5", "G5", "C6"))
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
FAN1, BLOW1, FLY1, COVER1, BONK1, OFF1 = 1.6, 3.0, 4.6, 6.0, 9.6, 13.6
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + FAN1, "calm", 0.32, 104); S.banner_sfx(mix, T + 0.2, 0.5); mix.tone(T + FAN1, 600, 0.08, 0.15, "wood")
    for k in range(int((COVER1 - FAN1) / 0.15)): mix.tone(T + FAN1 + 0.15 * k, 120 + 4 * k, 0.12, 0.05, "bass")
    mix.add(T + BLOW1, S.whoosh(1.4, 0.5, False, seed=3)); mix.add(T + FLY1, S.whoosh(1.2, 0.5, True, seed=5))
    ST.bed(mix, T + BLOW1, T + COVER1, "chase", 0.32)
    mix.thud(T + COVER1, 0.4); mix.add(T + COVER1 + 0.2, whoa(3), 0.8, mouth="papa")
    ST.bed(mix, T + COVER1 + 0.6, T + 21, "sneaky", 0.3, 104)
    for k in range(6): mix.tone(T + 7.0 + 0.4 * k, 200 + 30 * (k % 2), 0.1, 0.08, "wood")
    bonk(mix, T + BONK1, 0.5); mix.add(T + 11.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.add(T + OFF1, S.whoosh(0.5, 0.4, True, seed=9)); mix.boing(T + OFF1 + 0.3, 0.4); mix.pop(T + OFF1 + 0.4, 0.3)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
LIFT2, RIP2, POUR2, SURF2, OUT2 = 2.0, 6.6, 7.0, 13.0, 16.6
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + RIP2, "calm", 0.3, 100); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(4): mix.add(T + LIFT2 + 0.9 * k, B.load_clip("ha_ha_ha") * 0 if False else S.whistle_slide(220, 180, 0.3, 0.06))
    mix.tone(T + RIP2, 300, 0.2, 0.2, "pluck"); mix.add(T + RIP2, S.whoosh(0.3, 0.3, True, seed=4))
    n = int(1.6 / 0.04)
    for k in range(n): mix.tone(T + POUR2 + 0.04 * k, 2400 + 300 * ((k * 7) % 5), 0.03, 0.03, "glock")
    mix.add(T + POUR2 + 0.4, whoa(4), 0.8, mouth="papa")
    ST.bed(mix, T + POUR2 + 1.6, T + 21, "happy", 0.3, 112)
    mix.add(T + 11.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.add(T + SURF2, S.whistle_slide(900, 300, 0.9, 0.1)); mix.boing(T + SURF2 + 1.0, 0.4)
    for k in range(6): swish(mix, T + OUT2 + 0.2 * k, 0.12)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(4): mix.pop(T + 1.6 + 0.6 * k, 0.2)
    fluffs(mix, T + 5.6, 0.14); mix.add(T + 9.6, S.whistle_slide(400, 1200, 0.8, 0.08))
    chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
FRX = [950, 1300, 1650]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); mix.thud(T + 2.0, 0.3)
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.12)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12)
    mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + FIRE3, "happy", 0.34, 116); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(4): flame_sfx(mix, T + FIRE3 + 0.9 * k, 0.7, 0.18)
    mix.riser(T + FIRE3, FULL3 - FIRE3, 0.12); chimes(mix, T + FULL3, 0.1)
    ST.bed(mix, T + LIFT3, T + DROP3, "chase", 0.38); mix.add(T + LIFT3, S.whistle_slide(300, 900, 1.4, 0.1)); mix.add(T + LIFT3 + 0.6, whoa(6), 0.8, mouth="papa")
    for k in range(6): swish(mix, T + 7.0 + 0.6 * k, 0.12)
    mix.add(T + DROP3, S.whistle_slide(1500, 300, 0.8, 0.12)); fluffs(mix, T + POOF3, 0.3)
    mix.boing(T + LAND3, 0.7); mix.add(T + LAND3, S.whoosh(0.4, 0.3, False, seed=21))
    for k in range(4): mix.boing(T + LAND3 + 0.7 + 0.6 * k, 0.3 - 0.05 * k)
    ST.bed(mix, T + LAND3 + 0.8, T + 22, "happy", 0.3, 116); mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.clap(T + 19.4 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
WALK4, TIED4, PULL4, SPIN4, FREE4 = 1.6, 7.0, 12.4, 13.0, 15.0
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + PULL4, "sneaky", 0.3, 108); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(10): mix.tone(T + WALK4 + 0.5 * k, 300 + 20 * (k % 3), 0.06, 0.06, "wood")
    mix.thud(T + TIED4, 0.4); mix.add(T + TIED4 + 0.2, whoa(2), 0.7, mouth="papa"); mix.add(T + 10.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.add(T + PULL4, S.whoosh(0.4, 0.4, True, seed=8))
    for k in range(10): swish(mix, T + SPIN4 + 0.2 * k, 0.15)
    mix.boing(T + FREE4, 0.5); ST.bed(mix, T + FREE4, T + 19, "happy", 0.3, 112)
    for k in range(3): mix.chime(T + FREE4 + 0.3 + 0.4 * k, (1568.0,), 0.06)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("Check the WIND", 1.0, 3.0), ("LITTLE puffs", 3.6, 5.0), ("HOLD on tight", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T): LK.steps_audio(mix, T, STEPS); fluffs(mix, T + 18.6, 0.1)
CL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): CL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
CL10 = [(300, 150), (560, 260), (820, 140), (1080, 250), (1340, 140), (1600, 250), (440, 420), (760, 400), (1180, 420), (1520, 400)]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["poppy"] * 2 + ["all"] * 6, chords=("G", "D", "C", "G"))
    for k, ht in enumerate(CL_T): mix.pop(ht, 0.2); mix.tone(ht, NOTE[["G5", "A5", "B5", "C6", "D6", "E6", "F#6", "G6", "A6", "B6"][k]], 0.15, 0.07, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPIN_U, SLIP_U, AWAY_U = 2.0, 5.0, 6.4
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + SLIP_U, "happy", 0.32, 112); mix.boing(T + HOPIN_U, 0.5); mix.thud(T + HOPIN_U + 0.8, 0.2)
    mix.add(T + SLIP_U, S.whistle_slide(600, 300, 0.5, 0.1)); flame_sfx(mix, T + AWAY_U - 0.4, 0.8, 0.15)
    mix.add(T + AWAY_U, S.whistle_slide(300, 900, 1.2, 0.1))
    ST.bed(mix, T + AWAY_U + 0.4, T + 17, "chase", 0.34); fluffs(mix, T + 14.0, 0.2)
EV = [("hop", 8.0), ("duck", 17.0), ("slide", 26.0), ("bump", 32.0)]
HX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    bu = EV[0][1] + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = EV[1][1] + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = EV[2][1] + PAPA_LAG; mix.add(T + tu, S.whistle_slide(500, 1400, 1.0, 0.12)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    for k in range(5): mix.tone(T + tu + 0.1 * k, 150, 0.08, 0.08, "bass")
    su = EV[3][1] + PAPA_LAG; mix.thud(T + su, 0.3); mix.add(T + su, S.whoosh(0.6, 0.2, False, seed=3)); mix.pop(T + su + 0.3, 0.3)
    hums(mix, T + 39.6, 0.06); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T): LK.quiz_audio(mix, T)
DOWN_U, POOF_U, BUMP_U, HOPF_U = 1.0, 3.0, 5.6, 8.6
@a
def A_land(mix, T):
    ST.bed(mix, T, T + POOF_U, "sneaky", 0.3, 96); mix.add(T + DOWN_U, S.whistle_slide(1200, 400, 2.0, 0.1))
    fluffs(mix, T + POOF_U, 0.34); mix.boing(T + BUMP_U, 0.7)
    for k in range(3): mix.boing(T + BUMP_U + 0.6 + 0.5 * k, 0.3 - 0.07 * k)
    ST.bed(mix, T + BUMP_U, T + 18, "happy", 0.3, 116)
    mix.boing(T + HOPF_U, 0.5); mix.pop(T + HOPF_U + 0.7, 0.5); chimes(mix, T + HOPF_U + 0.8, 0.14)
    mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
GUS_U, GO_U = 10.4, 16.0
@a
def A_final(mix, T):
    ST.bed(mix, T, T + 19, "happy", 0.34, 108); flame_sfx(mix, T + 0.4, 0.8, 0.15)
    for k in range(3): mix.add(T + 2.0 + 4.0 * k, S.whoosh(1.2, 0.08, False, seed=k + 2))
    mix.add(T + 4.6, B.word_yay(), 0.8, mouth="kid"); mix.add(T + GUS_U, S.whistle_slide(300, 900, 0.8, 0.1)); mix.pop(T + GUS_U + 0.8, 0.4)
    mix.add(T + 14.4, B.word_yay(), 1.0, mouth="kid"); mix.add(T + 17.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(7): mix.pop(T + 2 * k + 0.5, 0.15)
    fluffs(mix, T + 4.0, 0.12); mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T): LK.party_audio(mix, T, L3, BPM3, TL.dur["party"])
@a
def A_outro(mix, T): LK.outro_audio(mix, T)

MOUTH = {}

# ---------------- scene helpers ----------------
def pp_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=False); k.update(kw); s = k.pop("s", YS)
    return sc.actor("poppy", "poppy", x, feet, s, **k)
def field(sc, bal="flat", infl=1.0, bby=FL, puff=0.0, fire=0.0, bags=4, fanon=None, haystacks=False, tied=True, postx=POSTX, envx=None):
    t = sc.t
    if haystacks: sc.back.append(lambda img, d: [hay(d, x) for x in FRX])
    if bal != "none": sc.back.append(lambda img, d: post(d, postx))
    if bal == "flat":
        sc.back.append(lambda img, d: flat_balloon(d, BLX + BW - 10, W + 60, FL + 6, t, 0.4 + puff))
        sc.back.append(lambda img, d: basket(d, BLX, FL + 10, 1.0, bags))
    elif bal == "up":
        ex = BLX if envx is None else envx
        my = bby - BH - 20 - 150
        def b(img, d):
            envelope(d, ex, my, infl); ropes(d, ex, my, BLX, bby + 10, 1.0, infl); flame(d, ex, my + 30, 1.0, t, fire)
            if tied: d.line([(BLX + BW, bby - BH + 10), (postx, FL - 230)], fill=OUTL, width=8); d.line([(BLX + BW, bby - BH + 10), (postx, FL - 230)], fill=(230, 200, 140), width=4)
        sc.back.append(b)
        sc.mid.append(lambda img, d: basket(d, BLX, bby + 10, 1.0, bags))
    if fanon is not None: sc.back.append(lambda img, d: fan(d, 1110, FL + 10, t, fanon, 0.8))
def cast(sc, papa=True, kid=True, frog=True, star=True, poppy=None):
    t = sc.t; br = math.sin(t * 2.2)
    if poppy is None: poppy = sc.te >= TL["meet"] + REVEAL_U
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 640 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if poppy: pp_at(sc, YX, FL, z=3, arm=30 + 8 * br, mirror=False)
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def setup(sc):
    sc.ghost = 0.0; sc.sand = 0.0; sc.knot = 0.0; sc.hayhat = False
def background(sc):
    if sc.bg == "strip": return strip_bg(sc.scroll)
    if sc.bg == "sky": return SKYVIEW.copy()
    return FIELD.copy()
def post_actor(img, d, a, t, sc):
    if a["kind"] != "papa" or abs(a.get("rot", 0.0)) > 0.5: return img
    if sc.ghost > 0: ghost(d, a, t)
    if sc.sand > 0: sand_pile(d, a, t, sc.sand)
    if sc.knot > 0: knot_rope(d, a, t, sc.knot)
    if sc.hayhat: hay_hat(d, a, t)
    return img
def bubble_adjust(who, a, hx, hy, sc):
    if who == "papa" and (sc.ghost > 0 or sc.hayhat): hy -= 120
    return hx, hy

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; field(sc); cast(sc, poppy=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    if u < 3.4: Kd.update(arm=170, arm_l=-170, laugh=u > 0.8, feet=hop(u, 6, 30))
    if 3.6 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True, look=(30, -40))
    if 6.4 < u < 9.0: Kd.update(arm=170, arm_l=-60, mouth=0.8)
    if u > 9.2: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 560, "Balloon Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)
    if 6.6 < u < 7.4: sc.word("BASKET!", BLX, 640, 90, ORANGE, u - 6.6)
    if 7.4 < u < 8.2: sc.word("FIRE!", BLX, 520, 90, RED, u - 7.4)
    if 8.2 < u < 9.0: sc.word("BALLOON!", 1650, 700, 90, BLUE, u - 8.2)

@v
def V_sub(sc): field(sc); cast(sc, poppy=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_icon(d, k, cx, cy):
    if k == 0: basket(d, cx, cy + 40, 0.3)
    elif k == 1: flame(d, cx, cy + 40, 0.6, 0.3)
    elif k == 2: envelope(d, cx, cy + 30, 0.2)
    elif k == 3:
        d.polygon([(cx, cy - 44), (cx + 36, cy), (cx + 14, cy), (cx + 14, cy + 40), (cx - 14, cy + 40), (cx - 14, cy), (cx - 36, cy)], fill=GREEN, outline=OUTL)
    else: LK.cloud(d, cx, cy, 0.36, (255, 255, 255)); envelope(d, cx + 10, cy + 10, 0.12)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; field(sc); cast(sc, poppy=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: LK.plan_card(d, 1300, 330, 1000, 330, step, u, ["BASKET", "FIRE", "FILL", "UP!", "SKY RIDE!"], plan_icon))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=230); sc.A["frog"].update(x=400)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1300, 600), "= SKY RIDE!", 80, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

def wool_lump(d, x, base, t, wig=0.0):
    LK.fluff_cushion(d, x, base, 0.55, t, wig)
    for sx in (-1, 1): d.rounded_rectangle([x + sx * 50 - 20, base - 10, x + sx * 50 + 20, base + 12], radius=8, fill=S.PL_HO, outline=OUTL, width=4)
@v
def V_meet(sc):
    u, t = sc.u, sc.t; field(sc); cast(sc, poppy=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -10))
    if u < REVEAL_U:
        wig = 1.0 if (0.6 < u < 1.4 or 2.2 < u < 3.0 or 3.8 < u < 4.6) else 0.0
        sc.mid.append(lambda img, d: wool_lump(d, YX, FL + 10, t, wig))
        if 0.6 < u < 2.4: sc.word("HUM... HUM...", 1200, 300, 90, LK.MAG, u - 0.6)
        if u > 3.0: sc.word("WHO'S THAT?!", 960, 180, 130, ORANGE, u - 3.0); Kd.update(arm=150, arm_l=-40); P.update(arm=60, arm_l=-60, brows=1, mouth=0.8)
    else:
        q = u - REVEAL_U
        if q < 1.6:
            k = clamp(q / 0.5); fl = 1.0 - clamp((q - 0.6) / 0.9)
            pp_at(sc, YX, FL - 140 * math.sin(math.pi * clamp(q / 0.7)), fluff=fl, arm=170, arm_l=-170, z=5, laugh=True, s=YS * (0.4 + 0.6 * k))
            sc.over.append(lambda img, d: [B.star(d, YX + 220 * math.cos(j * 1.25 + q * 4), FL - 360 + 140 * math.sin(j * 1.25 + q * 4), 26, RC[j % 6]) for j in range(6)])
            sc.word("FLUFF POWER!", 1250, 250, 130, LK.MAG, q)
        else:
            pp_at(sc, YX, FL, laugh=9.0 < u < 11.0 or u > 14.6, arm=160 if u < 11.0 else 95, arm_l=-60, wink=12.2 < u < 13.0, z=6, hum=11.2 < u < 12.0)
            if 9.0 < u < 11.4: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 26))
            if 14.0 < u < 16.4: P.update(arm=150, arm_l=-150, laugh=True)
            if 9.0 < u < 10.8: sc.word("A LLAMA!", 960, 300, 110, LK.MAG, u - 9.0)
            if u > 14.6: Kd.update(laugh=True)

@v
def V_song1(sc):
    t = sc.t; field(sc); cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 320), ("papa", 760)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    C = sc.A["poppy"]; C.update(x=YX + 40 * math.sin(ph * math.pi / 4), laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    sc.A["frog"].update(x=520, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li in (4, 5): C.update(hum=True, laugh=False)
    if li in (2, 3, 6, 7):
        for k in range(4): sc.back.append(lambda img, d, k=k: mini_balloon(d, 380 + 420 * k + 30 * math.sin(t + k), 360 - 30 * ((t * 0.3 + k * 0.4) % 1.0) * 6, 0.22, RC[k]))

@v
def V_count(sc):
    u, t = sc.u, sc.t; field(sc); cast(sc); C = sc.A["poppy"]
    sc.A["kid"].update(look=(30, -40)); sc.A["papa"].update(look=(30, -40))
    n = sum(1 for st in COUNT_C if u >= st + 0.3)
    def bals(img, d):
        for k, st in enumerate(COUNT_C):
            if u > st:
                x, y, col = BAL5[k]; q = pop(u - st, 0.3)
                mini_balloon(d, x + 10 * math.sin(t + k), y - 60 * (1 - q) + 6 * math.sin(t * 1.5 + k), 0.32 * max(0.1, q), col)
    sc.back.append(bals)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), BAL5[k][0], BAL5[k][1] + 120, 110, RED, u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=170, arm_l=-40, feet=hop(u - st, 6, 30))
    sc.ui.append(LK.dots_ui(n, 5, draw=lambda d, x, cy: envelope(d, x, cy + 16, 0.1)))
    if u > 8.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 560), "5 balloons!", 100, ORANGE, pop(u - 8.6, 0.3)))
    if 1.4 < u < 8.0: C.update(arm=150, arm_l=-40, look=(0, -40))
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        C.update(laugh=True, arm=170, arm_l=-170)

# ---------------- TRY 1: the super fan -> the cloth flies -> GHOST PAPA ----------------
@v
def V_try1(sc):
    u, t = sc.u, sc.t
    flying = FLY1 < u < COVER1; covered = COVER1 <= u < OFF1
    puff = clamp((u - BLOW1) / 1.0) if u < FLY1 else 0.0
    field(sc, bal="flat" if not (flying or covered) else "none", puff=puff, fanon=1.0 if FAN1 < u < COVER1 + 1 else 0.0)
    if flying or covered: sc.back.append(lambda img, d: (post(d), basket(d, BLX, FL + 10, 1.0, 4)))
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["poppy"]; F = sc.A["frog"]
    C.update(x=1720)
    badge_ui(sc, 1, "THE SUPER FAN!", BLUE, None if u < 19.0 else False)
    if u < FAN1: P.update(x=PX + 60 * ease(clamp(u / 1.2)), laugh=True, arm=150, arm_l=-40, look=(40, 0))
    elif u < COVER1:
        P.update(x=880, arm=170, arm_l=-170, laugh=u < BLOW1, mouth=0.9 if u > BLOW1 + 0.6 else None, look=(40, -30), brows=1 if u > BLOW1 else 0)
        if P.get("mouth") is None: P.pop("mouth", None)
        if FAN1 < u < FAN1 + 1.2: sc.word("CLICK! SUPER!", 1250, 520, 90, BLUE, u - FAN1)
        if u > BLOW1: sc.over.append(lambda img, d: ST.whoosh_lines(d, 1300, 650, 1, 4, 220)); Kd.update(arm=170, arm_l=-60, mouth=0.8, brows=1)
        if BLOW1 < u < FLY1: sc.word("WHOOSH!", 1600, 520, 120, BLUE, u - BLOW1)
        if flying:
            k = clamp((u - FLY1) / (COVER1 - FLY1)); cx_, cy_ = arc((1650, FL - 60), (880, B.head_y(PS, FL) - 40), k, 520)
            sc.over.append(lambda img, d: flying_cloth(d, cx_, cy_, u))
            sc.word("UH-OH!", 1300, 200, 120, RED, u - FLY1)
    elif u < OFF1:
        q = u - COVER1; wx = 880 + (300 * math.sin(q * 0.9) if q < BONK1 - COVER1 else (1180 - 880) * 1.0)
        if q >= BONK1 - COVER1: wx = 880 + 300 * math.sin((BONK1 - COVER1) * 0.9) - 40 * clamp((q - (BONK1 - COVER1)) * 3)
        P.update(x=wx, tilt=8 * math.sin(q * 3), feet=FL - abs(math.sin(q * 5)) * 10, arm=95, arm_l=-95, mouth=0.9)
        sc.ghost = 1.0
        if q < 1.0: sc.word("FLOMP!", 880, 220, 140, ORANGE, q); sc.shake = 5 * (1 - q)
        if 1.6 < q < 4.6: sc.word("GHOST PAPA!", 1380, 430, 110, PURP, q - 1.6)
        if BONK1 < u < BONK1 + 1.2: sc.word("BONK!", 1250, 300, 140, RED, u - BONK1); sc.shake = 6 * (1 - (u - BONK1))
        if q > 1.2: cheer(sc, "kid", u) if q < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 3.0: C.update(laugh=True)
        if u > OFF1 - 1.6:
            F.update(x=P["x"] - 260, feet=FL + 5, arm=0)
            sc.over.append(lambda img, d: d.line([(P["x"] - 230, FL - 40), (P["x"] - 180, FL - 40)], fill=OUTL, width=10))
    else:
        r = u - OFF1; px = 880 + 300 * math.sin((BONK1 - COVER1) * 0.9) - 40
        P.update(x=px, laugh=r > 1.2, arm=170 if r < 1.2 else 95, arm_l=-170 if r < 1.2 else -60, brows=1 if r < 1.2 else 0)
        k = clamp(r / 0.8); cx_, cy_ = arc((px, B.head_y(PS, FL) - 40), (1650, FL - 40), k, 300)
        if k < 1: sc.over.append(lambda img, d: flying_cloth(d, cx_, cy_, u))
        else: sc.back.append(lambda img, d: flat_balloon(d, BLX + BW - 10, W + 60, FL + 6, t, 0.0))
        if r < 1.4: sc.word("PEEK-A-BOO!", 600, 300, 100, GREEN, r)
        F.update(x=px - 260, feet=hop(r, 6, 40) + 5)
        Kd.update(laugh=True, arm=170, arm_l=-170); C.update(laugh=r > 0.6)

# ---------------- TRY 2: the big sandbag rips -> SANDY PAPA ----------------
@v
def V_try2(sc):
    u, t = sc.u, sc.t; field(sc, bags=3); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["poppy"]; F = sc.A["frog"]
    C.update(x=1720)
    badge_ui(sc, 2, "THE SANDBAG!", ORANGE, None if u < 19.0 else False)
    px = 980
    if u < LIFT2: P.update(x=PX + (px - PX) * ease(clamp(u / 1.6)), run=0.6, laugh=True, arm=150, arm_l=-40)
    elif u < POUR2:
        q = u - LIFT2; up = clamp(q / 1.2)
        P.update(x=px + 30 * math.sin(q * 4) * up, arm=170, arm_l=-170, brows=1, mouth=0.6 + 0.3 * math.sin(q * 6), tilt=6 * math.sin(q * 4), feet=FL + 6 * abs(math.sin(q * 8)))
        hy = B.head_y(PS, FL) - 260 - 60 * up
        sc.over.append(lambda img, d: sandbag(d, P["x"], hy, 1.6, 1.0 if u > RIP2 else 0.0))
        if q > 1.2: sc.over.append(lambda img, d: ST.sweat(d, P["x"] + 160, B.head_y(PS, FL) - 120, u))
        if 3.0 < u < 5.0: sc.word("WOBBLE, WOBBLE!", 1400, 450, 90, ORANGE, u - 3.0)
        if u > RIP2: sc.word("RIIIP!", px, 180, 140, RED, u - RIP2)
    else:
        q = u - POUR2; P.update(x=px, arm=170 if q < 1.6 else 30, arm_l=-170 if q < 1.6 else -30, mouth=0.9 if q < 2.0 else None, brows=1 if q < 3 else 0, laugh=q > 6.0)
        if P.get("mouth") is None: P.pop("mouth", None)
        if q < 1.6:
            sc.over.append(lambda img, d: [d.ellipse([px - 90 + 30 * (j % 7) - 6, B.head_y(PS, FL) - 250 + ((q * 600 + j * 40) % 360) - 6, px - 90 + 30 * (j % 7) + 6, B.head_y(PS, FL) - 250 + ((q * 600 + j * 40) % 360) + 6], fill=(230, 195, 120)) for j in range(28)])
            sc.over.append(lambda img, d: sandbag(d, px, B.head_y(PS, FL) - 320, 1.6, 1.0))
        sc.sand = clamp(q / 1.6) if u < OUT2 else max(0.0, 1 - (u - OUT2) / 0.6)
        if 1.8 < q < 4.8: sc.word("SANDY PAPA!", 1400, 450, 110, ORANGE, q - 1.8)
        if q > 1.6: cheer(sc, "kid", u) if q < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 2.2: C.update(laugh=True)
        if SURF2 - 0.6 < u < SURF2 + 1.2:
            k = clamp((u - SURF2 + 0.6) / 1.8); fx, fy = px - 20 + 330 * k, B.head_y(PS, FL) + 80 + (FL - B.head_y(PS, FL) - 80) * k
            F.update(x=fx, feet=fy, rot=-30, z=8, noshadow=True)
            if u > SURF2: sc.word("SAND SLIDE!", 1400, 360, 100, GREEN, u - SURF2)
        elif u > SURF2 + 1.2: F.update(x=px + 330, feet=hop(u, 5, 30) + 5)
        if u > OUT2:
            r = u - OUT2; P.update(tilt=12 * math.sin(r * 14) * max(0, 1 - r / 2), laugh=r > 1.4)
            if r < 1.2: sc.word("SHAKE, SHAKE!", px, 220, 110, BLUE, r)
            if r < 1.0: sc.over.append(lambda img, d: [d.ellipse([px + 260 * math.cos(j * 0.9) * r * 1.5 - 7, FL - 260 + 200 * math.sin(j * 0.9) * r - 7, px + 260 * math.cos(j * 0.9) * r * 1.5 + 7, FL - 260 + 200 * math.sin(j * 0.9) * r + 7], fill=(230, 195, 120)) for j in range(14)])

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; field(sc); cast(sc); C = sc.A["poppy"]
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "PUFF!", 160, MAG, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "FLOAT!", 170, BLUE, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "FLY!", 180, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, MAG, y=300))
    for nm in ("kid", "papa", "poppy"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: op = (u * 3) % 1 < 0.5; a_.update(arm=150 if op else 95, arm_l=-150 if op else -95, mouth=0.8 if op else 0.0)
        if 5.4 < u < 8.4: a_.update(arm=95 + 20 * math.sin(u * 5), arm_l=-95 - 20 * math.sin(u * 5), laugh=True, tilt=10 * math.sin(u * 3))
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, feet=hop(u, 6, 40), laugh=True)
    if 1.4 < u < 4.4: C.update(fluff=0.5 + 0.5 * abs(math.sin(u * 3)))

# ---------------- which haystack is Froggy in? ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; field(sc, bal="none"); cast(sc); F = sc.A["frog"]; C = sc.A["poppy"]
    sc.A["papa"].update(x=560, look=(40, -20)); C.update(x=760, look=(30, 10)); sc.A["kid"].update(x=230, look=(40, -20))
    wig = 10.4 < u < 11.0; lift = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0; sh = 4.0 < u < 7.0
    def stacks(img, d):
        for i, x in enumerate(FRX):
            xx = x + (90 * math.sin(u * 5 + i * 2.1) if sh else 0); yy = FL + 10 - (12 * abs(math.sin(t * 20)) if (wig and i == 0) else 0) - (240 * lift if i == 1 else 0)
            hay(d, xx, yy, 0.9)
    sc.over.append(stacks)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (FRX[1], FL + 5), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=FRX[1], feet=FL + 5 - 60 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=0, noshadow=True)
        sc.word("SURPRISE!", FRX[1], 380, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, FRX[1], 600, u - 11.6, 26, seed=4))
    if sh: sc.word("SHUFFLE, SHUFFLE!", 1250, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Which haystack is Froggy?", 96, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, FRX[i], 640, 90, [RED, BLUE, ORANGE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", FRX[0], 560, 90, PINK, u - 10.4)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the balloon goes UP with Papa on the rope -> DANGLING PAPA (hook) -> fluff cushion ----------------
def lift_y(u):
    """basket bottom y during try3 (field shot)."""
    if u < LIFT3: return FL
    return FL - 850 * ease(clamp((u - LIFT3) / (SKY3 - LIFT3)))
def sky_shot(sc, u, t):
    """the cut-away: high in the sky, Papa dangling under the basket, the fields far below."""
    sc.bg = "sky"; sc.gy = H + 400
    q = u - SKY3; sw = math.sin(q * 2.6); bx = 960 + 40 * math.sin(q * 1.3); by = 230 + 12 * math.sin(q * 3)
    sc.back.append(lambda img, d: [LK.cloud(d, 200 + 520 * k + 40 * math.sin(k), (300 + 260 * k + q * 260) % 1300 - 150, 1.0, (255, 255, 255)) for k in range(4)])
    my = by - BH - 20 - 150
    sc.back.append(lambda img, d: (envelope(d, bx, my, 1.0), ropes(d, bx, my, bx, by + 10), flame(d, bx, my + 30, 1.0, t, 1.0)))
    sc.mid.append(lambda img, d: basket(d, bx, by + 10, 1.0, 2))
    hx = bx - 30 + 130 * sw; hand_y = by + 170; feet = hand_y + HANG
    sc.back.append(lambda img, d: (d.line([(bx - 60, by + 4), (hx, hand_y + 10)], fill=OUTL, width=14), d.line([(bx - 60, by + 4), (hx, hand_y + 10)], fill=(230, 200, 140), width=7)))
    P = sc.actor("papa", "papa", hx, feet, PS, z=2, mirror=True, noshadow=True, arm=170, arm_l=-170, tilt=-sw * 16, mouth=0.9, run=1.0, brows=1, look=(0, 40))
    sc.actor("frog", "frog", bx + 90, by - BH - 10 + 4 * math.sin(t * 5), 0.36, z=0, noshadow=True, arm=0)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, hx + (-220 if sw > 0 else 220), feet - 260, 1 if sw > 0 else -1, 3, 150))
    for j in range(2): sc.over.append(lambda img, d, j=j: ST.whoosh_lines(d, 300 + 1300 * j, 700, 1, 2, 80))
    sc.word("DANGLING PAPA!", 960, 960, 120, ORANGE, q - 0.1) if not sc.hook else None
    if 0.4 < q < 2.4: sc.word("HELP!", hx + 320, 520, 110, RED, q - 0.4)
    return P
@v
def V_try3(sc):
    u, t = sc.u, sc.t
    if SKY3 <= u < DROP3:
        sky_shot(sc, u, t); badge_ui(sc, 3, "UP, UP, UP!", PURP, None); return
    infl = 0.0 if u < FIRE3 else clamp((u - FIRE3) / (FULL3 - FIRE3)); by = lift_y(u) if u < SKY3 else FL - 850 + 850 * ease(clamp((u - DROP3) / 3.0))
    fire = 1.0 if FIRE3 < u < FULL3 + 0.6 or LIFT3 < u < SKY3 else 0.0
    if infl < 0.3: field(sc, bal="flat", puff=infl * 3)
    else: field(sc, bal="up", infl=0.3 + 0.7 * infl, bby=by, fire=fire, tied=False)
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["poppy"]; F = sc.A["frog"]
    badge_ui(sc, 3, "UP, UP, UP!", PURP, None if u < 20.0 else False)
    Kd.update(x=300, look=(40, -30)); C.update(x=640, look=(40, -30))
    if u >= GRAB3 - 0.4 and u < DROP3: F.update(nodraw=True)
    if u < GRAB3:
        P.update(x=BLX - 330, arm=150 if u > FIRE3 else 30, arm_l=-40, laugh=u < 3.0, look=(40, -40), mouth=0.8 if u > 3.0 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        if FIRE3 < u < FIRE3 + 1.4 and not sc.hook: sc.word("FWOOSH!", BLX, 480, 110, ORANGE, u - FIRE3)
        if 2.6 < u < 4.4 and not sc.hook: sc.word("BIGGER... BIGGER!", 1000, 200, 100, BLUE, u - 2.6)
        if u > 2.6: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 4, 20))
    elif u < SKY3:
        hx = BLX - 120; hand_y = min(by + 40, FL - HANG); feet = hand_y + HANG
        P.update(x=hx, feet=feet, noshadow=feet < FL - 20, arm=170, arm_l=-170, mouth=0.9 if u > LIFT3 + 0.4 else None, run=1.0 if u > LIFT3 + 0.5 else 0.0, brows=1 if u > LIFT3 else 0, look=(0, 40), z=2)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.back.append(lambda img, d: (d.line([(BLX - 60, by), (hx, hand_y + 10)], fill=OUTL, width=12), d.line([(BLX - 60, by), (hx, hand_y + 10)], fill=(230, 200, 140), width=6)))
        if LIFT3 < u < LIFT3 + 1.4 and not sc.hook: sc.word("UH-OH!", 900, 220, 120, RED, u - LIFT3)
        if u > LIFT3: Kd.update(arm=170, arm_l=-60, mouth=0.9, brows=1, laugh=False); C.update(shock=True, arm=170, arm_l=-170)
    else:
        q = u - DROP3; cx_ = 1060
        sc.under.append(lambda img, d: LK.fluff_cushion(d, cx_, FL + 10, pop(q, 0.3) * (1.0 - 0.15 * abs(math.sin(q * 6)) * max(0, 1 - q / 3)), t))
        C.update(fluff=1.0 if q < 4 else max(0.0, 1 - (q - 4) / 1.0), arm=170, arm_l=-170, laugh=q > 1.2, x=560)
        Kd.update(x=260)
        cy_top = FL - 230
        if u < LAND3:
            k = clamp(q / (LAND3 - DROP3)); P.update(x=cx_, feet=-200 + (cy_top + 200) * k ** 2, noshadow=True, arm=170, arm_l=-170, mouth=1.0)
            if not sc.hook: sc.word("WHOOOA!", 1300, 230, 130, RED, q)
            Kd.update(arm=170, arm_l=-60, mouth=0.9, brows=1)
        else:
            r = u - LAND3; bounce = abs(math.sin(r * 4.5)) * 160 * max(0.0, 1 - r / 3.5)
            P.update(x=cx_, feet=cy_top - bounce, noshadow=True, z=5, arm=170, arm_l=-170, laugh=r > 0.6, mouth=0.9 if r < 0.6 else None)
            if P.get("mouth") is None: P.pop("mouth", None)
            if r < 1.2 and not sc.hook: sc.word("BOING!", cx_, 220, 150, PINK, r); sc.shake = 6 * (1 - r)
            if 1.0 < r < 4.0: sc.word("FLUFF POWER!", 1300, 330, 110, MAG, r - 1.0)
            if r > 1.0: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
            if r > 2.0: F.update(x=FX - 60)

@v
def V_bonk(sc):
    field(sc, bal="up"); cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 180))

# ---------------- TRY 4: the super knot -> KNOT PAPA ----------------
@v
def V_try4(sc):
    u, t = sc.u, sc.t
    field(sc, bal="up", tied=u > FREE4); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["poppy"]; F = sc.A["frog"]
    C.update(x=640); Kd.update(x=300)
    badge_ui(sc, 4, "A SUPER KNOT!", TEAL, None if u < 17.0 else False)
    if u < WALK4: P.update(x=PX + (POSTX - 60 - PX) * ease(clamp(u / WALK4)), run=0.8, arm=150, arm_l=-40, laugh=True)
    elif u < TIED4:
        q = u - WALK4; ang = q * 2.2
        P.update(x=POSTX + 80 * math.sin(ang), z=1 if math.cos(ang) > 0 else 0, mirror=math.cos(ang) > 0, run=1.0, arm=95, arm_l=-60, laugh=True)
        sc.knot = clamp(q / (TIED4 - WALK4))
        sc.back.append(lambda img, d: (d.line([(BLX + BW, FL - BH + 10), (P["x"], FL - 330)], fill=OUTL, width=8), d.line([(BLX + BW, FL - BH + 10), (P["x"], FL - 330)], fill=(230, 200, 140), width=4)))
        if 2.0 < q < 4.4: sc.word("AROUND AND AROUND!", 1000, 430, 90, TEAL, q - 2.0)
    elif u < SPIN4:
        q = u - TIED4; P.update(x=POSTX, z=2, mirror=True, arm=0, arm_l=0, mouth=0.9 if q < 2.0 else None, brows=1, tilt=4 * math.sin(q * 3))
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.knot = 1.0
        sc.back.append(lambda img, d: (d.line([(BLX + BW, FL - BH + 10), (POSTX - 150, FL - 330)], fill=OUTL, width=8), d.line([(BLX + BW, FL - BH + 10), (POSTX - 150, FL - 330)], fill=(230, 200, 140), width=4)))
        if q < 1.0: sc.word("ZIP!", POSTX, 260, 130, ORANGE, q); sc.shake = 4 * (1 - q)
        if 3.2 < q < 6.2: sc.word("KNOT PAPA!", 1050, 650, 110, TEAL, q - 3.2)
        if q > 2.0: cheer(sc, "kid", u) if q < 5 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 3.6: C.update(laugh=True)
        if u > PULL4 - 1.4:
            F.update(x=POSTX - 300, feet=FL + 5)
            sc.over.append(lambda img, d: (d.line([(POSTX - 170, FL - 260), (POSTX - 280, FL - 60)], fill=OUTL, width=10), d.line([(POSTX - 170, FL - 260), (POSTX - 280, FL - 60)], fill=(230, 200, 140), width=5)))
            if u > PULL4 - 0.6: sc.word("PULL!", POSTX - 300, 520, 100, GREEN, u - PULL4 + 0.6)
    else:
        q = u - SPIN4; spin = q < FREE4 - SPIN4
        P.update(x=POSTX - 200 * clamp(q / 2.0), mirror=(int(q * 8) % 2 == 0) if spin else True, arm=170, arm_l=-170, mouth=0.9 if spin else None, laugh=q > 3.0, z=2)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.knot = max(0.0, 1 - q / (FREE4 - SPIN4))
        if spin: sc.word("SPIN, SPIN, SPIN!", 1100, 260, 110, PINK, q)
        if q > FREE4 - SPIN4: sc.over.append(lambda img, d: ST.dizzy(d, P["x"], B.head_y(PS, FL) - 200, t))
        F.update(x=POSTX - 300, feet=hop(u, 5, 40) + 5)
        Kd.update(laugh=True, arm=170, arm_l=-170)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; field(sc, bal="up"); cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=820, feet=FL)
    sc.A["poppy"].update(look=(-10, 20), brows=2)
    sc.A["kid"].update(brows=2, look=(20, 10), x=480, arm=120, arm_l=-30); sc.A["frog"].update(x=260)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; field(sc, bal="up"); cast(sc); C = sc.A["poppy"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    C.update(arm=150, arm_l=-40, look=(-10, 10)); P.update(look=(30, 10))
    sc.ui.append(LK.steps_ui(u, STEPS))
    if 1.0 < u < 3.6:
        sc.word("WHICH WAY?", 1170, 440, 90, BLUE, u - 1.0); C.update(arm=170, arm_l=-30)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, 1300, 300, 1, 3, 160))
    elif 3.6 <= u < 5.4: sc.word("PUFF... PUFF...", 1170, 440, 90, ORANGE, u - 3.6); sc.back.append(lambda img, d: flame(d, BLX, FL - BH - 120, 0.6, t, 0.6))
    elif 5.4 <= u < 7.4: sc.word("HOLD ON!", 1170, 440, 100, TEAL, u - 5.4); [sc.A[n].update(arm=95, arm_l=-95) for n in ("kid", "papa", "poppy")]
    elif 7.4 <= u < 10.6: C.update(laugh=True, arm=170, arm_l=-170, fluff=0.6)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: C.update(laugh=True, feet=FL - 40 * abs(math.sin(u * 5)), hum=True)

@v
def V_song2(sc):
    t = sc.t; u = sc.u; field(sc, bal="up"); cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in CL_T if t >= x)
    sc.back.append(lambda img, d: [LK.cloud(d, CL10[k][0] + 30 * math.sin(t * 0.8 + k), CL10[k][1] + 10 * math.sin(t + k), 0.5 * pop(t - CL_T[k], 0.3), (255, 255, 255), True, t) for k in range(n)])
    for nm, x in (("kid", 300), ("papa", 760)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["poppy"].update(laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20, fluff=0.3 + 0.3 * abs(math.sin(ph * math.pi / 2)))
    sc.A["frog"].update(x=520, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(CL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), CL10[k][0], CL10[k][1] + 90, 90, [RED, BLUE, ORANGE, GREEN, PURP][k % 5], t - ht)
    sc.ui.append(LK.dots_ui(n, 10, draw=lambda d, x, cy: LK.cloud(d, x, cy, 0.18)))
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy hops in, the knot slips, the balloon floats away ----------------
def away_y(u):
    if u < AWAY_U: return FL
    return FL - 70 * (u - AWAY_U) - 22 * (u - AWAY_U) ** 2
def away_x(u):
    if u < AWAY_U: return BLX
    return BLX + 40 * (u - AWAY_U) + 18 * (u - AWAY_U) ** 2
@v
def V_twist(sc):
    u, t = sc.u, sc.t; bx, by = away_x(u), away_y(u)
    sc.back.append(lambda img, d: post(d))
    if by > -800:
        my = by - BH - 20 - 150
        sc.back.append(lambda img, d: (envelope(d, bx, my, 1.0), ropes(d, bx, my, bx, by + 10), flame(d, bx, my + 30, 1.0, t, 1.0 if AWAY_U - 0.4 < u < AWAY_U + 2 else 0.0)))
        if u < SLIP_U: sc.back.append(lambda img, d: (d.line([(bx + BW, by - BH + 10), (POSTX, FL - 230)], fill=OUTL, width=8), d.line([(bx + BW, by - BH + 10), (POSTX, FL - 230)], fill=(230, 200, 140), width=4)))
        else:
            q = u - SLIP_U; sc.back.append(lambda img, d: d.line([(bx + BW, by - BH + 10), (bx + BW + 60, by - BH + 200 + 30 * math.sin(q * 4))], fill=OUTL, width=8))
        sc.mid.append(lambda img, d: basket(d, bx, by + 10, 1.0, 0))
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; C = sc.A["poppy"]
    if u < HOPIN_U: cheer(sc, "kid", u)
    elif u < HOPIN_U + 0.8: fx, fy = arc((FX, FL + 5), (BLX, FL - 160), (u - HOPIN_U) / 0.8, 420); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif by > -400: F.update(x=bx, feet=by - 150 + 4 * math.sin(t * 4), z=0, noshadow=True, s=0.44, arm=0)
    else: F.update(nodraw=True)
    if HOPIN_U + 0.8 < u < HOPIN_U + 2.0: sc.word("PLOP!", BLX, 560, 110, GREEN, u - HOPIN_U - 0.8)
    if SLIP_U < u < SLIP_U + 1.2: sc.word("SLIP!", POSTX, 560, 110, RED, u - SLIP_U)
    if AWAY_U < u < AWAY_U + 1.8: sc.word("UP, UP, AWAY!", 900, 250, 110, PURP, u - AWAY_U)
    if u > SLIP_U: P.update(arm=170, arm_l=-60, look=(40, -40), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -40), laugh=False)
    if 11.6 < u < 14.0: C.update(laugh=True)
    if 13.8 < u < 14.8: C.update(fluff=0.7, mouth=0.8)
    if u > 14.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=640 + 1200 * ease(clamp((u - 15.4) / 2.0)))
        C.update(x=YX + 900 * ease(clamp((u - 14.6) / 1.8)), run=1.0)

# ---------------- chase through the meadow ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def balloon_ahead(sc, x, y, u, t, s=0.7):
    my = y - (BH + 20 + 150) * s
    sc.back.append(lambda img, d: (envelope(d, x, my, s), ropes(d, x, my, x, y + 10, s, s)))
    sc.actor("frog", "frog", x, y - 120 * s + 6 * math.sin(t * 6), 0.36, z=0, noshadow=True, arm=0)
    sc.mid.append(lambda img, d: basket(d, x, y + 10, s, 0))
def fence(d, x):
    for k in range(4): px = x - 180 + 120 * k; d.rectangle([px - 16, FL - 230, px + 16, FL + 10], fill=(250, 245, 235), outline=OUTL, width=5); d.polygon([(px - 16, FL - 230), (px + 16, FL - 230), (px, FL - 260)], fill=(250, 245, 235), outline=OUTL)
    for yy in (FL - 190, FL - 90): d.rectangle([x - 210, yy - 14, x + 210, yy + 14], fill=(250, 245, 235), outline=OUTL, width=4)
def low_branch(d, x):
    d.line([(x + 500, 0), (x - 260, 470)], fill=OUTL, width=60); d.line([(x + 500, 0), (x - 260, 470)], fill=(120, 85, 60), width=46)
    for k in range(6): lx, ly = x + 400 - 130 * k, 60 + 80 * k; d.ellipse([lx - 60, ly - 30, lx + 60, ly + 30], fill=(70, 160, 85), outline=OUTL, width=4)
def mud(d, x):
    d.ellipse([x - 320, FL - 20, x + 320, FL + 60], fill=(140, 95, 60), outline=OUTL, width=5)
    for k in range(4): d.ellipse([x - 200 + 120 * k - 20, FL + 4, x - 200 + 120 * k + 20, FL + 24], fill=(170, 120, 80))
def hay_pile(d, x): hay(d, x + 60, FL + 10, 1.1)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    bh = FL - 520 + 30 * math.sin(u * 1.3) + (240 * clamp((u - 40.0) / 7.0))
    balloon_ahead(sc, chase_hx(u), bh, u, t)
    P = LK.runner(sc, "papa", PXC, FL, PS, u); Kd = LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    def at(ev): return gx(ev) - sc.scroll
    evs = [("hop", EV[0][1], fence, "back", "HOP!", PURP), ("duck", EV[1][1], low_branch, "mid", "DUCK!", RED),
           ("slide", EV[2][1], mud, "under", "SLIDE!", ORANGE), ("bump", EV[3][1], hay_pile, "mid", "FLUMP!", GOLD)]
    if LK.chase_events(sc, P, Kd, u, PAPA_LAG, PXC, FL, evs, at): sc.hayhat = True
    tu = EV[2][1] + PAPA_LAG
    if tu - 0.2 < u < tu + 1.0: sc.over.append(lambda img, d: [d.ellipse([PXC - 200 + 70 * k - 12, FL - 60 - 100 * math.sin(math.pi * clamp((u - tu + 0.2) * 1.2)) - 12, PXC - 200 + 70 * k + 12, FL - 60 - 100 * math.sin(math.pi * clamp((u - tu + 0.2) * 1.2)) + 12], fill=(140, 95, 60), outline=OUTL, width=3) for k in range(6)])
    su = EV[3][1] + PAPA_LAG
    if su < u < su + 1.6: sc.word("HAY PAPA!", 1300, 260, 110, GOLD, u - su - 0.3)
    pp_at(sc, PXC + 330 + 20 * math.sin(u * 2), FL - abs(math.sin(u * 5 + 2)) * 18, z=3, mirror=True, run=1.0, arm=95, arm_l=-95, tilt=8)
    if 39.4 < u < 41.0: sc.A["poppy"].update(hum=True)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT BALLOON!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    balloon_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), FL - 280, u, t)
    LK.runner(sc, "papa", PXC, FL, PS, u); LK.runner(sc, "kid", KXC, FL, KS, u, 1.0); sc.hayhat = True
    pp_at(sc, PXC + 330, FL, z=3, mirror=True, run=1.0)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0: flame(d, cx, cy + 50 * s, 0.9 * s, 0.3)
        elif i == 1:
            for j in range(3): d.ellipse([cx - 50 * s + 40 * j * s - 26 * s, cy + 10 * s - (j % 2) * 30 * s - 22 * s, cx - 50 * s + 40 * j * s + 26 * s, cy + 10 * s - (j % 2) * 30 * s + 22 * s], fill=(150, 150, 160), outline=OUTL, width=4)
        else:
            d.polygon([(cx, cy - 50 * s), (cx + 36 * s, cy + 10 * s), (cx, cy + 46 * s), (cx - 36 * s, cy + 10 * s)], fill=(90, 170, 240), outline=OUTL)
            d.ellipse([cx - 36 * s, cy - 20 * s, cx + 36 * s, cy + 48 * s], fill=(90, 170, 240), outline=OUTL, width=4)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What makes a balloon go UP?", 84, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Hot air"), ("B", "Rocks"), ("C", "Water")], u - 1.0, 0 if u > 11.0 else None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "HOT AIR! Up, up, up!", 110, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + TL.dur["quiz"]) * SPEED + 600
    CX = 1300; cush = FL - 230
    if u < BUMP_U: by = (FL - 620) + (cush + 20 - (FL - 620)) * ease(clamp((u - DOWN_U) / (BUMP_U - DOWN_U)))
    else: by = cush + 20 - abs(math.sin((u - BUMP_U) * 4)) * 120 * max(0.0, 1 - (u - BUMP_U) / 2.4)
    if u > POOF_U: sc.under.append(lambda img, d: LK.fluff_cushion(d, CX, FL + 10, pop(u - POOF_U, 0.3) * (1 - 0.12 * abs(math.sin((u - BUMP_U) * 6)) * (u > BUMP_U) * max(0, 1 - (u - BUMP_U) / 2)), t))
    my = by - BH - 20 - 150
    sc.back.append(lambda img, d: (envelope(d, CX, my, 1.0 - 0.3 * clamp((u - BUMP_U) / 3) if u > BUMP_U else 1.0), ropes(d, CX, my, CX, by + 10)))
    sc.mid.append(lambda img, d: basket(d, CX, by + 10, 1.0, 0))
    if u < HOPF_U: sc.actor("frog", "frog", CX, by - 150 + 4 * math.sin(t * 4), 0.44, z=0, noshadow=True, arm=0)
    else:
        q = u - HOPF_U; fx, fy = arc((CX, by - 150), (760, B.head_y(PS, FL) - 150), clamp(q / 0.7), 320)
        sc.actor("frog", "frog", fx, fy if q < 0.7 else B.head_y(PS, FL) - 150 - 20 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45, z=8, noshadow=True)
        if 0.6 < q < 1.4: sc.over.append(lambda img, d: K.confetti(d, 760, 300, q - 0.6, 30, seed=5))
        if 0.7 < q < 2.2: sc.word("GOT YOU!", 760, 220, 120, GREEN, q - 0.7)
    pp_at(sc, 1720, FL, fluff=1.0 if POOF_U < u < BUMP_U + 2 else 0.0, arm=170 if u > POOF_U - 0.3 and u < 10 else 95, arm_l=-170 if u > POOF_U - 0.3 and u < 10 else -60,
          mouth=0.9 if POOF_U < u < POOF_U + 1.2 else None, laugh=u > BUMP_U + 0.4, z=9, mirror=False)
    if sc.A["poppy"].get("mouth") is None: sc.A["poppy"].pop("mouth", None)
    if POOF_U < u < POOF_U + 1.6: sc.word("FLUFF POWER!", 1300, 250, 120, MAG, u - POOF_U)
    if u < POOF_U: sc.word("IT'S FALLING!", 960, 260, 100, RED, u - 0.4)
    if BUMP_U < u < BUMP_U + 1.2: sc.word("BOING!", CX, 420, 130, PINK, u - BUMP_U)
    sc.actor("papa", "papa", 760, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170 if u > HOPF_U else 30, arm_l=-170 if u > HOPF_U else -30, laugh=u > 10.4, look=(30, -20), brows=1 if u < BUMP_U else 0)
    sc.actor("kid", "kid", 420, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=5, mirror=True, arm=150 if u > HOPF_U + 0.5 else 40, arm_l=-150 if u > HOPF_U + 0.5 else -30, laugh=u > 10.4, look=(30, -20))
    sc.hayhat = u < 11.0
    sc.actor("star", "star", 300 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 900 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])

# ---------------- FINAL: the sky ride (Gus says hi) ----------------
SKY_B = 900
def sky_basket(d, x, base, s, t):
    basket(d, x, base, s, 0)
@v
def V_final(sc):
    u, t = sc.u, sc.t; sc.bg = "sky"; sc.gy = H + 400
    dx = 30 * math.sin(t * 0.5); dy = 14 * math.sin(t * 0.8); cx = 960 + dx; s = 1.9; base = 1050 + dy
    rim = base - BH * s - 20 * s; my = rim - 300
    sc.back.append(lambda img, d: [LK.cloud(d, (300 + 500 * k - u * 60 * (1 + k % 2)) % (W + 600) - 300, 200 + 220 * (k % 3), 0.9, (255, 255, 255)) for k in range(6)])
    sc.back.append(lambda img, d: (envelope(d, cx, my, 1.0), ropes(d, cx, my, cx, base, s, 1.0), flame(d, cx, my + 40, 1.0, t, 1.0 if u < 1.4 else 0.0)))
    sc.mid.append(lambda img, d: basket(d, cx, base, s, 0))
    rimy = rim + 10
    sc.actor("kid", "kid", cx - 230, rimy + 150, KS, z=2, mirror=True, arm=170, arm_l=-170 if 4.0 < u < 6.0 else -30, laugh=True, look=(20, 20), noshadow=True)
    sc.actor("papa", "papa", cx + 20, rimy + 190, PS, z=1, mirror=True, arm=150, arm_l=-40, laugh=u > 7.0, look=(30, 30), noshadow=True)
    pp_at(sc, cx + 300, rimy + 150, z=3, arm=150 if u > 15.6 else 60, arm_l=-60, laugh=True, noshadow=True, mirror=False)
    sc.actor("frog", "frog", cx - 90, rimy - 40 - abs(math.sin(t * 3)) * 30, 0.42, z=4, noshadow=True)
    sc.actor("star", "star", cx - 430 + 30 * math.sin(t), rimy - 160, 55, z=5, rot=0.2 * math.sin(t * 2))
    for k in range(3):
        bx_ = (W + 200 - (u * 140 + k * 220)) % (W + 400) - 200; by_ = 260 + 40 * k + 20 * math.sin(t * 3 + k)
        sc.over.append(lambda img, d, bx_=bx_, by_=by_: (d.arc([bx_ - 30, by_ - 14, bx_, by_ + 12], 200, 340, fill=OUTL, width=5), d.arc([bx_, by_ - 14, bx_ + 30, by_ + 12], 200, 340, fill=OUTL, width=5)))
    if 4.0 < u < 6.4: sc.word("WE'RE FLYING!", 960, 180, 120, BLUE, u - 4.0)
    if 7.2 < u < 9.4: sc.word("WAVE BYE-BYE!", 960, 180, 110, ORANGE, u - 7.2)
    if u > GUS_U:
        q = u - GUS_U; _, ht = ST.head_top(dict(kind="gus", x=0, feet=0, s=GS, stretch=1.0))
        gy = (560 + (1 - ease(clamp(q / 1.0))) * 900) - ht
        sc.actor("gus", "gus", 1720, gy, GS, z=6, mirror=False, stretch=1.0, arm=150, arm_l=-30, laugh=q > 1.4, wig=0.6, noshadow=True)
        if 0.6 < q < 2.6: sc.word("GUS?!", 1500, 240, 120, (215, 135, 15), q - 0.6)
    if u > GO_U: sc.word("SKY TIME!", 960, 180, 130, MAG, u - GO_U)

def cloud_party(sc, t):
    sc.back.append(lambda img, d: [LK.cloud(d, W / 2 + 760 * math.cos(t * 0.4 + k * 1.05), 200 + 90 * math.sin(t * 0.7 + k), 0.45, (255, 255, 255), True, t) for k in range(6)])
@v
def V_dance(sc):
    u, t = sc.u, sc.t; field(sc, bal="up"); cast(sc)
    for i, (nm, x) in enumerate((("kid", 380), ("papa", 720), ("poppy", 1040))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st])
        sc.A[nm].update(feet=FL - (24 if st % 2 else 0))
    sc.A["poppy"].update(fluff=[0.0, 0.5, 1.0, 0.5][int(u * 2) % 4])
    sc.actor("gus", "gus", 1720, FL, GS, z=0, mirror=False, arm=150 + 25 * math.sin(u * 6), arm_l=-150, laugh=True, wig=0.6)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=700)
    cloud_party(sc, t)
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "FLUFFY CLOUD DANCE!", u + 0.4, MAG, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word("PUFF!", 960, 230, 120, PINK, u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; field(sc, bal="up"); cast(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 380), ("papa", 720)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["poppy"].update(x=1040 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 30, arm=150 + 25 * sw, arm_l=-150, laugh=True, fluff=0.3 + 0.4 * abs(sw))
    sc.actor("gus", "gus", 1720, FL - abs(math.sin(ph * math.pi / 2)) * 20, GS, z=0, mirror=False, arm=150 + 25 * sw, arm_l=-150, laugh=True, wig=0.6)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=700)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    cloud_party(sc, t)
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "BALLOON PARTY!", u + 0.4, PURP, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; field(sc, bal="up"); cast(sc)
    sc.A["papa"].update(x=720); sc.A["kid"].update(x=380); sc.A["frog"].update(x=560)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["poppy"].update(x=1040, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.actor("gus", "gus", 1720, FL, GS, z=0, mirror=False, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True, wig=0.6)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.A["star"].update(x=960, feet=700)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Poppy will be back! FLUFF POWER!", 66, MAG, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["poppy"].update(fluff=1.0, laugh=False, mouth=0.8)

# ---------------- render ----------------
def frame(t): return LK.frame(sys.modules[__name__], t)

# ---------------- covers ----------------
_stick = TY._stick
def _field_bg(cx, cy, blur=3):
    img = FIELD.copy().filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 245, 200), (190, 225, 255), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=110)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """DANGLING PAPA?! - Papa hanging from the rope under the flying balloon, Poppy's fluff cushion below."""
    img = _field_bg(1150, 380); d = ImageDraw.Draw(img)
    envelope(d, 1300, 250, 0.95); ropes(d, 1300, 250, 1300, 560, 1.0, 0.95); basket(d, 1300, 560, 1.0, 2)
    hx, hy = 1180, 640
    d.line([(1240, 540), (hx, hy)], fill=OUTL, width=14); d.line([(1240, 540), (hx, hy)], fill=(230, 200, 140), width=7)
    L = B.char_layer("papa", 0.8, mouth=1.0, brows=1, arm=170, arm_l=-170, mirror=True)
    _stick(img, L, hx + 10, hy + 560, 14, rot=12); d = ImageDraw.Draw(img)
    ST.whoosh_lines(d, hx - 260, hy + 200, -1, 4, 200)
    LK.fluff_cushion(d, 1500, 1110, 0.8, 0.3)
    S.poppy_sticker(img, 0.42, 1760, 1060, 12, t=0.3, fluff=1.0, arm=170, arm_l=-170, shock=True, mirror=True); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170), 260, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    img.paste(B.frog_img(0.5), (470, 930), B.frog_img(0.5))
    S.thumb_words(d, ["DANGLING", "PAPA?!"], 400, 30, [150, 180], [ORANGE, PURP])
    B.bubble(d, 1680, 90, "UH-OH!", RED, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """GHOST PAPA?! - the striped balloon cloth over Papa, everyone laughing, Froggy peeking."""
    img = _field_bg(1000, 520); d = ImageDraw.Draw(img)
    mini_balloon(d, 1350, 330, 0.55, RED); mini_balloon(d, 690, 560, 0.3, BLUE)
    a_ = dict(x=980, feet=1180, s=0.92)
    _stick(img, B.char_layer("papa", 0.92, mirror=True), 980, 1180, 4); d = ImageDraw.Draw(img)
    ghost(d, a_, 0.3)
    S.poppy_sticker(img, 0.44, 1600, 1060, 12, t=0.3, laugh=True, arm=170, arm_l=-60); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    img.paste(B.frog_img(0.5), (640, 950), B.frog_img(0.5))
    S.thumb_words(d, ["GHOST", "PAPA?!"], 330, 30, [180, 180], [PURP, ORANGE])
    B.bubble(d, 1680, 90, "BOO!", BLUE, 1.1)
    return S.thumb_save(img, path)
def thumb_c(path):
    """SANDY PAPA?! - Papa buried in sand up to his chin, Froggy surfing down."""
    img = _field_bg(1000, 520); d = ImageDraw.Draw(img)
    a_ = dict(x=980, feet=1230, s=0.9)
    _stick(img, B.char_layer("papa", 0.9, mouth=1.0, brows=1, arm=170, arm_l=-170, mirror=True), 980, 1230, 14); d = ImageDraw.Draw(img)
    sand_pile(d, a_, 0.3, 1.0)
    sandbag(d, 980, 300, 1.8, 1.0)
    fr = B.frog_img(0.5).rotate(-25, expand=True); img.paste(fr, (1180, 720), fr); d = ImageDraw.Draw(img)
    S.poppy_sticker(img, 0.44, 1680, 1060, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SANDY", "PAPA?!"], 330, 30, [180, 180], [ORANGE, BLUE])
    B.bubble(d, 1680, 90, "RIIIP!", RED, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_b(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_hot_air_balloon_mix_up", (W, H))
