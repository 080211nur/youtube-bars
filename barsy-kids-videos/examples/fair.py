"""Papa's Fun Fair Mix-Up! — 16:9 STORY cartoon, ~8.1 min (2026-12-15, third long video of the day).
GUS THE GIRAFFE (debuted the same day in apples.py) comes along - he wears his striped sock on his horn like a hat now.
Setting: a sunny county FUN FAIR (Ferris wheel, striped tents, bunting), a RING TOSS booth with ten bottles in a pyramid and the
BIG STAR prize, a strength tester, a cotton-candy cart, a duck pond, then a scrolling chase through the fair (popcorn cart,
bouncy castle, dunk tank) and the Ferris wheel at sunset with fireworks.
Story: "The FAIR!" -> PLAN: ring toss, 10 rings on 10 bottles = the BIG STAR prize -> Gus: "I can see the WHOLE fair!" ->
SONG 1 "Fun Fair Day" -> count the DUCKS (1..5) -> TRY 1 throw fast: rings land on Gus's horns, on Froggy and on Papa's head ->
TRY 2 "muscles!": the strength tester - the hammer spins Papa like a top -> call & response (clap, stomp, stretch UP) ->
FROGGY hides between the rubber ducks -> TRY 3 "a snack!": the cotton-candy machine on MAX: PINK PAPA (hook), Gus licks the
fluff -> sub BONK -> TRY 4 the duck-pond fishing pole: it hooks Gus's sock -> sad -> Gus: "Slow and steady - look, breathe,
gentle toss" -> SONG 2 "Ten Little Rings" (count 1..10) -> the BIG STAR prize! -> TWIST: Froggy hugs the star and zooms off
in a BUMPER CAR -> CHASE (popcorn explosion, bouncy castle, dunk tank SPLASH) -> QUIZ "Who can stop the bumper car?" -> Gus
grabs the antenna with his tongue -> the star for Little Star -> the FERRIS WHEEL at sunset (Gus is as tall as the top!) ->
reprise party with fireworks -> outro.
Hook (first 5 s): PINK PAPA -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
GX, GS = 1730, 0.6
BOOTHX = 1180
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); GUC = (215, 135, 15); PINK = (255, 120, 190)
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]

mel = S.mel
SONG1 = [
    mel("Fun fair, fun fair, here we go!", "C5 C5 E5 E5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Lights and mu ~sic, what a show!", "D5 D5 F5 F5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Round and round the wheel goes high,", "E5 E5 G5 G5 C6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("UP, UP, UP in ~to the sky!", "C5 E5 G5 C6 B5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Fun fair, fun fair, games to play!", "C5 C5 E5 E5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Ring toss, duck pond, hip hoo ~ray!", "D5 D5 F5 F5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Pop ~corn pop ~ping, yum, yum, yum,", "E5 E5 G5 G5 C6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Fun fair days are so much fun!", "G5 E5 G5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One ring, two rings, nice and slow,", "C5 E5 G5 E5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Aim and breathe, and gent ~ly throw!", "D5 F5 A5 F5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Three rings, four rings, on they go,", "E5 G5 C6 G5 A5 G5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, sev ~en, in a row!", "G5 G5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Eight rings, nine rings, al ~most there,", "C5 E5 G5 E5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("TEN big rings! A star to share!", "D5 F5 A5 F5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Slow and stead ~y, that's the way,", "E5 E5 F5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("We did it! Hip, hip, hoo ~ray!", "G5 E5 G5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = [
    mel("Fun fair, fun fair, here we go!", "C5 C5 E5 E5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Lights and mu ~sic, what a show!", "D5 D5 F5 F5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Round and round the wheel goes high,", "E5 E5 G5 G5 C6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("UP, UP, UP in ~to the sky!", "C5 E5 G5 C6 B5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Fun fair, fun fair, games to play!", "C5 C5 E5 E5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Ring toss, duck pond, hip hoo ~ray!", "D5 D5 F5 F5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Pop ~corn pop ~ping, yum, yum, yum,", "E5 E5 G5 G5 C6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Thank you, Gus, for help ~ing me!", "G5 E5 G5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 4"),
]
BPM1, BPM2, BPM3 = 120, 112, 126
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 14.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("ducks", 14.0), ("try1", 22.0), ("try2", 20.0), ("callresp", 14.0), ("froggy", 18.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 18.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 18.0), ("chase", 48.0),
         ("quiz", 15.0), ("land", 22.0), ("prize", 14.0), ("ferris", 20.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
PINK_U = 7.0                      # u in try3 when the cotton candy explodes
HOOK_BEAT, HOOK_U = "try3", PINK_U + 2.0
SPEED = 450.0

DLG = [
    ("open", 1.0, "kid", "Papa! The FUN FAIR!"), ("open", 4.4, "papa", "Look at the Ferris wheel!"),
    ("open", 8.0, "star", "So many lights!"), ("open", 10.6, "frog", "Ribbit!"),
    ("plan", 0.6, "papa", "Let's play RING TOSS!"), ("plan", 4.0, "kid", "Ten rings on ten bottles..."), ("plan", 7.4, "kid", "...wins the BIG STAR!"),
    ("plan", 10.0, "star", "A star like me!"),
    ("meet", 0.6, "kid", "Who's that by the tent?"), ("meet", 3.6, "gus", "UP, UP, UP! Hi, friends!"), ("meet", 6.4, "kid", "GUS! You came!"),
    ("meet", 8.6, "gus", "I can see the WHOLE fair!"), ("meet", 11.6, "papa", "Let's have fun!"),
    ("ducks", 0.6, "star", "Look! Rubber ducks!"), ("ducks", 2.6, "kid", "Let's count them!"), ("ducks", 10.4, "kid", "FIVE little ducks!"),
    ("try1", 0.6, "papa", "Throw, throw, THROW!"), ("try1", 5.0, "gus", "Hey! My horns!"), ("try1", 8.6, "frog", "Ribbit?!"),
    ("try1", 12.4, "kid", "Papa, look UP!"), ("try1", 15.8, "kid", "Gus is a ring holder! Ha ha!"), ("try1", 18.8, "papa", "Zero rings..."),
    ("try2", 0.6, "papa", "I need big muscles!"), ("try2", 3.4, "papa", "Heavy... heavy..."), ("try2", 6.4, "kid", "Swing, Papa!"),
    ("try2", 10.6, "papa", "Whoa! I'm a spinning top!"), ("try2", 15.0, "kid", "Silly Papa!"),
    ("callresp", 0.6, "kid", "Can you CLAP with us?"), ("callresp", 4.6, "kid", "Now STOMP, stomp!"), ("callresp", 8.6, "gus", "Now stretch UP like me!"),
    ("froggy", 2.6, "frog", "Ribbit! Hide and seek!"), ("froggy", 5.0, "papa", "Where did Froggy go?"), ("froggy", 8.4, "kid", "I see him! Do YOU?"),
    ("froggy", 11.0, "papa", "A green duck?"), ("froggy", 14.0, "kid", "It's FROGGY!"),
    ("try3", 0.6, "papa", "I need a SNACK first!"), ("try3", 3.6, "papa", "Cotton candy! Turn it to MAX!"), ("try3", 6.0, "kid", "Papa, too much!"),
    ("try3", 10.0, "kid", "Papa is a PINK cloud!"), ("try3", 13.2, "gus", "Yum! Sweet and fluffy!"), ("try3", 17.4, "papa", "I'm Pink Papa!"),
    ("try4", 0.6, "papa", "I'll use a fishing pole!"), ("try4", 5.2, "papa", "Swing... and HOOK!"), ("try4", 8.4, "gus", "Hey! My SOCK!"),
    ("try4", 12.0, "kid", "Papa caught a SOCK!"), ("try4", 15.0, "papa", "Oops! Sorry, Gus!"),
    ("sad", 1.0, "papa", "I can't win the star..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "gus", "Slow and steady, Papa!"), ("lesson", 3.4, "gus", "LOOK at the bottle."), ("lesson", 7.0, "gus", "Take a big breath..."),
    ("lesson", 10.8, "gus", "And a GENTLE toss!"), ("lesson", 14.2, "kid", "It landed!"), ("lesson", 17.4, "papa", "My turn! Slow and steady!"),
    ("twist", 0.6, "kid", "We won the BIG STAR!"), ("twist", 4.4, "frog", "Ribbit! Mine!"), ("twist", 6.4, "kid", "Froggy! That's a bumper car!"),
    ("twist", 9.6, "papa", "Come back, Froggy!"), ("twist", 13.0, "gus", "Hop on, Barsy! UP, UP, UP!"),
    ("chase", 2.4, "papa", "Stop, Froggy! STOP!"), ("chase", 9.4, "kid", "The popcorn!"), ("chase", 16.4, "papa", "Popcorn hair!"),
    ("chase", 19.6, "kid", "The bouncy castle!"), ("chase", 23.6, "papa", "Boing, boing, BOING!"), ("chase", 31.6, "kid", "Look out, Papa!"),
    ("chase", 38.0, "papa", "I'm all wet!"), ("chase", 41.0, "gus", "I can reach it!"), ("chase", 44.4, "kid", "Go, Gus, go!"),
    ("land", 0.8, "kid", "Gus, grab the car!"), ("land", 2.6, "gus", "UP, UP... GOT IT!"), ("land", 7.4, "papa", "The star! Catch it!"),
    ("land", 11.4, "kid", "I got it!"), ("land", 14.6, "frog", "Ribbit... sorry!"), ("land", 18.0, "papa", "Thank you, Gus!"),
    ("prize", 0.6, "kid", "Little Star, this is for you!"), ("prize", 4.8, "star", "Two stars! Twinkle, twinkle!"),
    ("prize", 9.0, "gus", "Now let's ride the Ferris wheel!"),
    ("ferris", 1.0, "kid", "We're up so high!"), ("ferris", 4.6, "gus", "UP, UP, UP! Hi, friends!"), ("ferris", 8.0, "papa", "Gus is as tall as the wheel!"),
    ("ferris", 12.0, "kid", "Look! Fireworks!"), ("ferris", 15.6, "gus", "What a fun day!"),
]
DLGT = ST.dialogue_times(TL, DLG)

# ---------------- drawing: props ----------------
def ring(d, x, y, col, r=40, flat=0.38, w=12):
    d.ellipse([x - r - 3, y - r * flat - 3, x + r + 3, y + r * flat + 3], outline=OUTL, width=w + 6)
    d.ellipse([x - r, y - r * flat, x + r, y + r * flat], outline=col, width=w)

def bottle(d, x, base, col=(120, 200, 140)):
    d.rounded_rectangle([x - 26, base - 80, x + 26, base], radius=10, fill=col, outline=OUTL, width=4)
    d.polygon([(x - 26, base - 74), (x + 26, base - 74), (x + 10, base - 104), (x - 10, base - 104)], fill=col, outline=OUTL)
    d.rectangle([x - 10, base - 134, x + 10, base - 100], fill=col, outline=OUTL, width=4)
    d.rectangle([x - 12, base - 140, x + 12, base - 130], fill=(240, 240, 240), outline=OUTL, width=3)
    d.line([(x - 14, base - 66), (x - 14, base - 16)], fill=(220, 255, 225), width=6)
BOT = []
for row, n in enumerate((4, 3, 2, 1)):
    for k in range(n): BOT.append((BOOTHX + (k - (n - 1) / 2) * 110, 720 - row * 105))
# landing order for the count (bottom row first, left to right)
def bottle_neck(i): x, base = BOT[i]; return x, base - 118

def booth(d, t, rings=(), prize=True, sign=True):
    x = BOOTHX
    for px in (x - 330, x + 330): d.rectangle([px - 14, 250, px + 14, FL], fill=(240, 240, 240), outline=OUTL, width=4)
    d.rectangle([x - 330, 300, x + 330, 760], fill=(255, 245, 225), outline=OUTL, width=4)
    for row in range(4):
        y = 720 - row * 105; w = (4 - row) * 110 / 2 + 30
        d.rectangle([x - w, y, x + w, y + 16], fill=(190, 140, 90), outline=OUTL, width=3)
    for i, (bx, by) in enumerate(BOT): bottle(d, bx, by, ((120, 200, 140), (120, 180, 235), (255, 200, 120), (235, 150, 200))[i % 4])
    for (i, c) in rings: nx, ny = bottle_neck(i); ring(d, nx, ny + 6, c, 34, 0.38, 10)
    d.rectangle([x - 360, 760, x + 360, FL], fill=(232, 52, 52), outline=OUTL, width=5)
    for k in range(8): d.rectangle([x - 360 + k * 90, 760, x - 315 + k * 90, FL], fill=(255, 255, 255))
    d.rectangle([x - 360, 760, x + 360, FL], outline=OUTL, width=5); d.rectangle([x - 380, 742, x + 380, 770], fill=(190, 140, 90), outline=OUTL, width=4)
    for k in range(9):
        x0 = x - 380 + k * 760 / 9; c = (232, 52, 52) if k % 2 == 0 else (255, 255, 255)
        d.polygon([(x0, 200), (x0 + 760 / 9, 200), (x0 + 760 / 9, 290), (x0 + 760 / 18, 320), (x0, 290)], fill=c, outline=OUTL)
    d.rectangle([x - 380, 180, x + 380, 210], fill=(255, 205, 60), outline=OUTL, width=4)
    if sign: B.big_text(d, (x, 196), "RING TOSS", 34, RED, 1.0)
    if prize: star_prize(d, x + 250, 400, 80, t)

def star_prize(d, x, y, r, t=0.0, rot=0.0, face=True):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5 + rot; rr = r if k % 2 == 0 else r * 0.5
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(pts, fill=(255, 210, 50), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=max(3, int(r * 0.08)), joint="curve")
    inner = [(x + (px - x) * 0.7, y + (py - y) * 0.7 + r * 0.02) for px, py in pts]; d.polygon(inner, fill=(255, 232, 110))
    if face:
        for sx in (-1, 1): d.ellipse([x + sx * r * 0.2 - r * 0.07, y - r * 0.12, x + sx * r * 0.2 + r * 0.07, y + r * 0.04], fill=OUTL)
        d.arc([x - r * 0.18, y - r * 0.05, x + r * 0.18, y + r * 0.22], 20, 160, fill=OUTL, width=max(2, int(r * 0.05)))
        for sx in (-1, 1): d.ellipse([x + sx * r * 0.36 - r * 0.08, y + r * 0.04, x + sx * r * 0.36 + r * 0.08, y + r * 0.14], fill=(255, 150, 150))

def mallet(d, x, y, ang, s=1.0):
    ca, sa = math.cos(ang), math.sin(ang)
    def T(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    d.line([T(0, 0), T(0, -260)], fill=OUTL, width=int(22 * s)); d.line([T(0, 0), T(0, -260)], fill=(200, 150, 100), width=int(14 * s))
    hd = [T(-80, -250), T(80, -250), T(80, -330), T(-80, -330)]
    d.polygon(hd, fill=(232, 52, 52), outline=OUTL); d.line(hd + hd[:1], fill=OUTL, width=int(6 * s))
    for sx in (-1, 1): a_, b_ = T(sx * 80, -250), T(sx * 80, -330); d.line([a_, b_], fill=(180, 150, 120), width=int(16 * s))

def tester(d, x, base, puck=0.0, ding=0.0):
    top = base - 680
    d.rectangle([x - 28, top, x + 28, base - 40], fill=(255, 255, 255), outline=OUTL, width=4)
    for k, c in enumerate(((80, 190, 90), (255, 200, 40), (255, 150, 50), (235, 70, 70))):
        y0 = base - 40 - (k + 1) * (base - 40 - top - 60) / 4; d.rectangle([x - 26, y0, x + 26, y0 + (base - 100 - top) / 4], fill=c)
    for k in range(9): y = base - 60 - k * 64; d.line([(x - 26, y), (x - 6, y)], fill=OUTL, width=3)
    d.rectangle([x - 28, top, x + 28, base - 40], outline=OUTL, width=4)
    r = 60 + 10 * ding
    if ding > 0: d.ellipse([x - r - 30 * ding, top - 50 - r - 30 * ding, x + r + 30 * ding, top - 50 + r + 30 * ding], fill=(255, 240, 150))
    d.pieslice([x - 60, top - 110, x + 60, top + 10], 180, 360, fill=(255, 205, 60), outline=OUTL, width=5)
    d.rectangle([x - 64, top - 54, x + 64, top - 40], fill=(255, 205, 60), outline=OUTL, width=4)
    py = base - 80 - puck * (base - 140 - top)
    d.rounded_rectangle([x - 46, py - 18, x + 46, py + 18], radius=10, fill=(60, 120, 230), outline=OUTL, width=4)
    d.rounded_rectangle([x - 110, base - 50, x + 110, base], radius=14, fill=(110, 110, 120), outline=OUTL, width=5)
    d.ellipse([x - 70, base - 66, x + 70, base - 30], fill=(232, 52, 52), outline=OUTL, width=4)
    B.big_text(d, (x - 150, top + 40), "MAX", 40, RED, 1.0); B.big_text(d, (x - 160, base - 120), "TINY", 36, GREEN, 1.0)

def candy_cart(d, x, base, fluff=0.0, t=0.0, knob=0.0):
    d.rounded_rectangle([x - 170, base - 330, x + 170, base - 60], radius=20, fill=(255, 150, 200), outline=OUTL, width=6)
    for k in range(4): d.rectangle([x - 170 + k * 85 + 20, base - 330, x - 170 + k * 85 + 60, base - 60], fill=(255, 200, 230))
    d.rounded_rectangle([x - 170, base - 330, x + 170, base - 60], radius=20, outline=OUTL, width=6)
    for sx in (-1, 1): d.ellipse([x + sx * 120 - 40, base - 80, x + sx * 120 + 40, base], fill=(90, 90, 100), outline=OUTL, width=5); d.ellipse([x + sx * 120 - 12, base - 52, x + sx * 120 + 12, base - 28], fill=(200, 200, 210))
    d.ellipse([x - 150, base - 420, x + 150, base - 300], fill=(220, 225, 235), outline=OUTL, width=6)
    d.ellipse([x - 120, base - 400, x + 120, base - 330], fill=(180, 185, 200))
    if fluff > 0:
        r = 60 + 120 * fluff
        for k in range(8):
            a = k * math.pi / 4 + t * 2; fx, fy = x + r * 0.6 * math.cos(a), base - 390 - r * 0.3 + r * 0.35 * math.sin(a)
            rr = r * 0.5; d.ellipse([fx - rr, fy - rr, fx + rr, fy + rr], fill=(255, 170, 215))
        d.ellipse([x - r * 0.7, base - 390 - r * 0.8, x + r * 0.7, base - 390 + r * 0.2], fill=(255, 190, 225))
    kx, ky = x + 110, base - 200; d.ellipse([kx - 30, ky - 30, kx + 30, ky + 30], fill=(255, 255, 255), outline=OUTL, width=4)
    a = math.radians(-120 + 240 * knob); d.line([(kx, ky), (kx + 24 * math.sin(a), ky - 24 * math.cos(a))], fill=OUTL, width=6)
    B.big_text(d, (x - 40, base - 200), "COTTON\nCANDY", 30, (255, 255, 255), 1.0)

def pink_fluff(d, cx, cy, r, t, seed=1):
    rnd = random.Random(seed)
    blobs = [(rnd.uniform(-1, 1) * r * 0.75, rnd.uniform(-1, 1) * r * 0.75, rnd.uniform(0.35, 0.55) * r) for _ in range(16)]
    for (dx, dy, rr) in blobs: d.ellipse([cx + dx - rr - 5, cy + dy - rr - 5, cx + dx + rr + 5, cy + dy + rr + 5], fill=(225, 110, 170))
    for k, (dx, dy, rr) in enumerate(blobs):
        rr2 = rr * (1 + 0.04 * math.sin(t * 3 + k)); d.ellipse([cx + dx - rr2, cy + dy - rr2, cx + dx + rr2, cy + dy + rr2], fill=(255, 175, 215))
    for k, (dx, dy, rr) in enumerate(blobs[:8]): d.ellipse([cx + dx - rr * 0.4, cy + dy - rr * 0.5, cx + dx, cy + dy - rr * 0.1], fill=(255, 215, 235))

def pink_back(d, P, t):
    """big pink cloud behind Papa"""
    x, f = P["x"], P["feet"]; hy = B.head_y(P["s"], f)
    pink_fluff(d, x, (hy + f) / 2 - 40, 330, t, 5)
def pink_papa(d, P, t):
    """Papa's body wrapped in pink cotton candy, pink fluffy 'hair' - his face stays visible."""
    x, f = P["x"], P["feet"]; hx, hy = x, B.head_y(P["s"], f); s = P["s"] / 0.74
    pink_fluff(d, x, f - 110 * s, 150 * s, t, 3)
    for k in range(9):
        a = -math.pi * 0.08 - k * math.pi * 0.84 / 8; rr = 56 * s
        bx, by = hx + 175 * s * math.cos(a), hy - 10 * s + 160 * s * math.sin(a)
        d.ellipse([bx - rr - 4, by - rr - 4, bx + rr + 4, by + rr + 4], fill=(225, 110, 170)); d.ellipse([bx - rr, by - rr, bx + rr, by + rr], fill=(255, 175, 215))

def duck(d, x, y, s=1.0, col=(255, 210, 40), face_left=False):
    m = -1 if face_left else 1
    d.ellipse([x - 50 * s, y - 26 * s, x + 50 * s, y + 26 * s], fill=col, outline=OUTL, width=max(2, int(4 * s)))
    hx = x + m * 30 * s; d.ellipse([hx - 26 * s, y - 64 * s, hx + 26 * s, y - 14 * s], fill=col, outline=OUTL, width=max(2, int(4 * s)))
    d.polygon([(hx + m * 20 * s, y - 42 * s), (hx + m * 48 * s, y - 36 * s), (hx + m * 20 * s, y - 28 * s)], fill=(255, 140, 40), outline=OUTL)
    d.ellipse([hx + m * 6 * s - 5 * s, y - 50 * s, hx + m * 6 * s + 5 * s, y - 40 * s], fill=OUTL)
    d.arc([x - 34 * s, y - 16 * s, x + 10 * s, y + 14 * s], 200, 340, fill=OUTL, width=max(2, int(3 * s)))

POND = (BOOTHX, FL - 40)
def duck_pos(k, t, n=5):
    a = t * 0.6 + k * 2 * math.pi / n; return POND[0] + 300 * math.cos(a), POND[1] - 70 + 40 * math.sin(a), math.sin(a) > 0
def duck_pond(d, t, n=5, front=False, frog_k=None):
    x, y = POND
    if not front:
        d.ellipse([x - 400, y - 150, x + 400, y + 40], fill=(255, 255, 255), outline=OUTL, width=6)
        d.ellipse([x - 370, y - 132, x + 370, y + 20], fill=(90, 175, 240))
        for k in range(4): d.arc([x - 250 + k * 130, y - 90 + 20 * (k % 2), x - 190 + k * 130, y - 70 + 20 * (k % 2)], 200, 340, fill=(255, 255, 255), width=4)
        order = sorted(range(n), key=lambda k: duck_pos(k, t, n)[1])
        for k in order:
            dx, dy, _ = duck_pos(k, t, n); col = (90, 200, 90) if frog_k == k else (255, 210, 40)
            if frog_k != k: duck(d, dx, dy, 0.9, col, math.cos(t * 0.6 + k * 2 * math.pi / n) > 0)
    else:
        d.chord([x - 400, y - 150, x + 400, y + 40], 0, 180, fill=(232, 52, 52), outline=OUTL, width=6)
        for k in range(8): d.chord([x - 400, y - 150, x + 400, y + 40], k * 22.5, k * 22.5 + 11, fill=(255, 255, 255))
        d.arc([x - 400, y - 150, x + 400, y + 40], 0, 180, fill=OUTL, width=6)

def fishing_pole(d, x0, y0, x1, y1, hook=True):
    d.line([(x0, y0), (x1, y1)], fill=OUTL, width=12); d.line([(x0, y0), (x1, y1)], fill=(200, 150, 100), width=7)
    return x1, y1

def bumper_car(d, x, base, s=1.0, tilt=0.0, t=0.0, col=(60, 130, 235), spark=True):
    """round fair bumper car; returns (antenna tip, seat point)."""
    ca, sa = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    def T(px, py): return (x + (px * ca - py * sa) * s, base + (px * sa + py * ca) * s)
    p0, p1 = T(-90, -170), T(-90, -560); d.line([p0, p1], fill=OUTL, width=int(12 * s)); d.line([p0, p1], fill=(200, 200, 210), width=int(6 * s))
    body = [T(170 * math.cos(a), -150 + 80 * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 20)] + [T(170, -90), T(-170, -90)]
    d.polygon(body, fill=col, outline=OUTL); d.line(body + body[:1], fill=OUTL, width=max(3, int(6 * s)))
    d.polygon([T(-120, -200), T(-40, -226), T(-40, -150), T(-120, -150)], fill=tuple(int(v * 0.75) for v in col))
    band = [T(-185, -110), T(185, -110), T(185, -40), T(-185, -40)]
    d.polygon(band, fill=(50, 50, 60), outline=OUTL); d.line(band + band[:1], fill=OUTL, width=max(3, int(5 * s)))
    for k in range(5): q = T(-150 + k * 75, -75); d.ellipse([q[0] - 8 * s, q[1] - 8 * s, q[0] + 8 * s, q[1] + 8 * s], fill=(255, 220, 60))
    for sx in (-1, 1): q = T(sx * 120, -20); d.ellipse([q[0] - 26 * s, q[1] - 20 * s, q[0] + 26 * s, q[1] + 20 * s], fill=(70, 70, 80), outline=OUTL, width=3)
    if spark:
        for k in range(6):
            a = k * math.pi / 3 + t * 9; d.line([p1, (p1[0] + 34 * s * math.cos(a), p1[1] + 34 * s * math.sin(a))], fill=(255, 220, 60), width=max(2, int(6 * s)))
    d.ellipse([p1[0] - 12 * s, p1[1] - 12 * s, p1[0] + 12 * s, p1[1] + 12 * s], fill=(255, 220, 60), outline=OUTL, width=3)
    return p1, T(20, -170)

def popcorn(d, x, y, r=14, seed=0):
    rnd = random.Random(seed)
    for k in range(4): a = k * math.pi / 2 + rnd.uniform(0, 1); d.ellipse([x + r * 0.5 * math.cos(a) - r * 0.6, y + r * 0.5 * math.sin(a) - r * 0.6, x + r * 0.5 * math.cos(a) + r * 0.6, y + r * 0.5 * math.sin(a) + r * 0.6], fill=(255, 250, 230), outline=(220, 190, 120), width=2)
    d.ellipse([x - r * 0.3, y - r * 0.3, x + r * 0.3, y + r * 0.3], fill=(255, 220, 120))
def popcorn_cart(d, x, base, full=True):
    d.rectangle([x - 130, base - 300, x + 130, base - 70], fill=(232, 52, 52), outline=OUTL, width=6)
    d.rectangle([x - 110, base - 470, x + 110, base - 300], fill=(220, 240, 255), outline=OUTL, width=6)
    if full:
        for k in range(30): popcorn(d, x - 90 + (k % 6) * 36, base - 320 - (k // 6) * 26, 14, k)
    d.polygon([(x - 150, base - 470), (x + 150, base - 470), (x + 110, base - 530), (x - 110, base - 530)], fill=(255, 205, 60), outline=OUTL)
    B.big_text(d, (x, base - 200), "POP!", 60, (255, 255, 255), 1.0)
    for sx in (-1, 1): d.ellipse([x + sx * 90 - 40, base - 90, x + sx * 90 + 40, base - 10], fill=(90, 90, 100), outline=OUTL, width=5)

def bouncy_castle(d, x, base, squish=0.0):
    h = 380 * (1 - 0.15 * squish); w = 520 * (1 + 0.06 * squish)
    d.rounded_rectangle([x - w / 2, base - h * 0.55, x + w / 2, base], radius=40, fill=(255, 120, 190), outline=OUTL, width=6)
    for k, sx in enumerate((-1, 1)):
        d.rounded_rectangle([x + sx * w / 2 - 60, base - h, x + sx * w / 2 + 60, base - 40], radius=50, fill=(80, 170, 240), outline=OUTL, width=6)
        d.ellipse([x + sx * w / 2 - 70, base - h - 50, x + sx * w / 2 + 70, base - h + 40], fill=(255, 205, 60), outline=OUTL, width=6)
    d.rounded_rectangle([x - w / 2 + 70, base - h * 0.55 - 60, x + w / 2 - 70, base - h * 0.55 + 20], radius=30, fill=(120, 210, 120), outline=OUTL, width=6)
    d.chord([x - 90, base - 200, x + 90, base + 20], 180, 360, fill=(255, 255, 255), outline=OUTL, width=5)

def dunk_tank(d, x, base, splash=0.0, seat=True):
    d.rectangle([x - 170, base - 330, x + 170, base], fill=(150, 215, 255), outline=OUTL, width=6)
    d.rectangle([x - 160, base - 260 - 20 * math.sin(splash * 10) * (1 - splash), x + 160, base - 8], fill=(80, 165, 240))
    for k in range(3): d.line([(x - 120 + k * 100, base - 250), (x - 80 + k * 100, base - 250)], fill=(255, 255, 255), width=5)
    d.rectangle([x - 170, base - 330, x + 170, base], outline=OUTL, width=6)
    if seat: d.rectangle([x - 120, base - 420, x + 40, base - 400], fill=(190, 140, 90), outline=OUTL, width=4)
    d.line([(x + 170, base - 470), (x + 170, base - 330)], fill=OUTL, width=8)
    for r, c in ((70, RED), (48, (255, 255, 255)), (26, RED)): d.ellipse([x + 300 - r, base - 470 - r, x + 300 + r, base - 470 + r], fill=c, outline=OUTL, width=4)
    d.line([(x + 170, base - 470), (x + 230, base - 470)], fill=OUTL, width=8)
    d.line([(x + 300, base - 400), (x + 300, base)], fill=OUTL, width=10)

def water_drops(d, x, y, tt, n=10, col=(90, 170, 240)):
    rnd = random.Random(5)
    for k in range(n):
        a = rnd.uniform(-2.8, -0.3); sp = rnd.uniform(300, 600); px = x + sp * math.cos(a) * tt; py = y + sp * math.sin(a) * tt + 900 * tt * tt
        d.ellipse([px - 12, py - 16, px + 12, py + 12], fill=col, outline=OUTL, width=2)

def firework(d, x, y, tt, col, n=14, R=170):
    if tt < 0 or tt > 1.6: return
    if tt < 0.4: d.line([(x, y + 400 * (1 - tt / 0.4)), (x, y + 400 * (1 - tt / 0.4) + 40)], fill=(255, 240, 200), width=6); return
    q = (tt - 0.4) / 1.2; r = R * ease(clamp(q * 1.4)); fade = 1 - q
    c = tuple(int(255 - (255 - v) * fade) for v in col)
    for k in range(n):
        a = k * 2 * math.pi / n; x0, y0 = x + r * 0.55 * math.cos(a), y + r * 0.55 * math.sin(a) + 40 * q * q
        x1, y1 = x + r * math.cos(a), y + r * math.sin(a) + 40 * q * q
        d.line([(x0, y0), (x1, y1)], fill=c, width=7); d.ellipse([x1 - 7, y1 - 7, x1 + 7, y1 + 7], fill=c)

def ferris_wheel(d, cx, cy, R, rot=0.0, n=8, gond=True, legs=True, sky=False):
    if legs:
        for sx in (-1, 1): d.polygon([(cx - 8, cy), (cx + 8, cy), (cx + sx * R * 0.55 + 12, FL - 80 if not sky else cy + R + 140), (cx + sx * R * 0.55 - 12, FL - 80 if not sky else cy + R + 140)], fill=(240, 240, 245), outline=OUTL)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=OUTL, width=14); d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(255, 255, 255), width=7)
    d.ellipse([cx - R * 0.6, cy - R * 0.6, cx + R * 0.6, cy + R * 0.6], outline=(255, 255, 255), width=4)
    for k in range(n * 2):
        a = rot + k * math.pi / n; d.line([(cx, cy), (cx + R * math.cos(a), cy + R * math.sin(a))], fill=(255, 255, 255), width=4)
    for k in range(n * 2):
        a = rot + k * math.pi / n; d.ellipse([cx + R * math.cos(a) - 7, cy + R * math.sin(a) - 7, cx + R * math.cos(a) + 7, cy + R * math.sin(a) + 7], fill=(255, 230, 120))
    d.ellipse([cx - 28, cy - 28, cx + 28, cy + 28], fill=(255, 205, 60), outline=OUTL, width=5)
    out = []
    if gond:
        for k in range(n):
            a = rot + k * 2 * math.pi / n; gx, gy = cx + R * math.cos(a), cy + R * math.sin(a)
            gs = R / 260.0; c = RC[k % len(RC)]
            d.line([(gx, gy), (gx, gy + 30 * gs)], fill=OUTL, width=4)
            d.pieslice([gx - 46 * gs, gy + 10 * gs, gx + 46 * gs, gy + 100 * gs], 0, 180, fill=c, outline=OUTL, width=4)
            d.rectangle([gx - 46 * gs, gy + 30 * gs, gx + 46 * gs, gy + 56 * gs], fill=c, outline=OUTL, width=3)
            out.append((gx, gy))
    return out

def tent(d, x, base, w, h, c1, c2):
    n = 8
    for k in range(n):
        x0 = x - w / 2 + k * w / n; c = c1 if k % 2 == 0 else c2
        d.polygon([(x, base - h), (x0, base - h * 0.45), (x0 + w / n, base - h * 0.45)], fill=c)
        d.rectangle([x0, base - h * 0.45, x0 + w / n, base], fill=c)
    d.polygon([(x, base - h), (x - w / 2, base - h * 0.45), (x + w / 2, base - h * 0.45)], outline=OUTL)
    d.line([(x, base - h), (x - w / 2, base - h * 0.45), (x + w / 2, base - h * 0.45), (x, base - h)], fill=OUTL, width=5)
    d.rectangle([x - w / 2, base - h * 0.45, x + w / 2, base], outline=OUTL, width=5)
    d.polygon([(x - 50, base), (x + 50, base), (x, base - h * 0.35)], fill=(80, 50, 60))
    d.line([(x, base - h), (x, base - h - 60)], fill=OUTL, width=5); d.polygon([(x, base - h - 60), (x + 50, base - h - 45), (x, base - h - 30)], fill=RED, outline=OUTL)

def bunting(d, x0, x1, y, n=12, sag=40):
    d.line([(x0 + (x1 - x0) * k / 20, y + sag * math.sin(math.pi * k / 20)) for k in range(21)], fill=OUTL, width=4)
    for k in range(n):
        q = (k + 0.5) / n; x = x0 + (x1 - x0) * q; yy = y + sag * math.sin(math.pi * q)
        d.polygon([(x - 28, yy), (x + 28, yy), (x, yy + 50)], fill=RC[k % len(RC)], outline=OUTL)

# ---------------- backgrounds ----------------
GROUND = 820
def make_fair(sunset=False):
    if sunset: img = B.gradient(W, H, (255, 150, 120), (255, 215, 160)).convert("RGB")
    else: img = B.gradient(W, H, (130, 200, 255), (225, 245, 255)).convert("RGB")
    d = ImageDraw.Draw(img)
    if sunset: d.ellipse([1380, 380, 1620, 620], fill=(255, 230, 140))
    else:
        for (x, y, s) in [(700, 110, 0.7), (1500, 90, 0.6)]: K.cloud(d, x, y, s)
    d.ellipse([-300, 600, 1200, 900], fill=(140, 200, 110) if not sunset else (150, 170, 110), outline=OUTL, width=4)
    d.ellipse([900, 620, 2300, 900], fill=(150, 210, 120) if not sunset else (160, 175, 115), outline=OUTL, width=4)
    ferris_wheel(d, 300, 330, 250, 0.2)
    tent(d, 820, GROUND, 380, 420, (232, 52, 52), (255, 255, 255))
    tent(d, 1560, GROUND, 440, 470, (60, 120, 230), (255, 220, 80))
    bunting(d, 0, 1000, 60, 12); bunting(d, 1000, W, 60, 10)
    d.rectangle([0, GROUND, W, H], fill=(120, 200, 95) if not sunset else (120, 165, 90)); d.line([(0, GROUND), (W, GROUND)], fill=OUTL, width=5)
    d.rectangle([0, 880, W, H], fill=(225, 195, 140) if not sunset else (205, 165, 120)); d.line([(0, 880), (W, 880)], fill=OUTL, width=4)
    for x in range(30, W, 180): d.ellipse([x, 940 + (x // 180 % 2) * 50, x + 40, 952 + (x // 180 % 2) * 50], fill=(205, 175, 120))
    if sunset:
        for k in range(30): x = 30 + k * 64; d.ellipse([x - 8, 70 + 30 * math.sin(math.pi * (x % 1000) / 1000) - 8, x + 8, 70 + 30 * math.sin(math.pi * (x % 1000) / 1000) + 8], fill=(255, 240, 160))
    return img
FAIR = make_fair()
FAIR_SUN = make_fair(True)

TILE_KIND = ["tents", "booths", "tents", "lights", "booths", "tents"]
def make_tile(kind, i):
    img = B.gradient(W, H, (130, 200, 255), (225, 245, 255)).convert("RGB"); d = ImageDraw.Draw(img)
    K.cloud(d, 300 + 400 * (i % 3), 120, 0.6)
    d.ellipse([-300, 600, 1200, 900], fill=(140, 200, 110), outline=OUTL, width=4); d.ellipse([900, 620, 2300, 900], fill=(150, 210, 120), outline=OUTL, width=4)
    if kind == "tents":
        tent(d, 450, GROUND, 400, 440, RC[i % 6], (255, 255, 255)); tent(d, 1400, GROUND, 460, 480, RC[(i + 2) % 6], (255, 240, 200))
    elif kind == "booths":
        for k, x in enumerate((350, 960, 1570)):
            d.rectangle([x - 200, 430, x + 200, GROUND], fill=(255, 245, 225), outline=OUTL, width=4)
            for j in range(6): d.polygon([(x - 220 + j * 73, 400), (x - 147 + j * 73, 400), (x - 183 + j * 73, 470)], fill=RC[(j + k) % 6], outline=OUTL)
            for j in range(3): d.ellipse([x - 120 + j * 100, 520, x - 60 + j * 100, 580], fill=RC[(j + k + 2) % 6], outline=OUTL, width=3)
    else:
        ferris_wheel(d, 960, 330, 260, 0.5 + i)
    bunting(d, 0, W, 60, 20)
    d.rectangle([0, GROUND, W, H], fill=(120, 200, 95)); d.line([(0, GROUND), (W, GROUND)], fill=OUTL, width=5)
    d.rectangle([0, 880, W, H], fill=(225, 195, 140)); d.line([(0, 880), (W, 880)], fill=OUTL, width=4)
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

def horn_sock(d, G, t, swing=0.0):
    hx, hy = S.gus_head(G["x"], G["feet"], G["s"], G.get("stretch", 0.0), G.get("mirror", False), t, G.get("wig", 1.0), G.get("lean", 0.0))
    s = G["s"]; side = -1 if G.get("mirror") else 1
    kx, ky = hx + side * 56 * 1.28 * s, hy - 162 * 1.28 * s
    sock(d, kx, ky + 6, 0.55 * s / 0.6, -side * 0.25 + 0.15 * math.sin(t * 2.6) + swing)
    return kx, ky
def sock(d, x, y, s=1.0, rot=0.0):
    c = (235, 70, 70); ca, sa = math.cos(rot), math.sin(rot)
    def T(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    leg = [T(-22, 0), T(22, 0), T(22, 70), T(-22, 70)]
    fx, fy = T(8, 82); r = 30 * s
    d.ellipse([fx - r - 4, fy - r * 0.7 - 4, fx + r + 4, fy + r * 0.7 + 4], fill=OUTL); d.ellipse([fx - r, fy - r * 0.7, fx + r, fy + r * 0.7], fill=c)
    d.polygon(leg, fill=c); d.line(leg[1:3], fill=OUTL, width=max(2, int(5 * s))); d.line([leg[3], leg[0]], fill=OUTL, width=max(2, int(5 * s)))
    for k in range(3): a, b = T(-22, 14 + k * 20), T(22, 14 + k * 20); d.line([a, b], fill=(255, 255, 255), width=max(2, int(8 * s)))
    a, b = T(-24, 0), T(24, 0); d.line([a, b], fill=OUTL, width=max(3, int(14 * s))); d.line([a, b], fill=(255, 255, 255), width=max(2, int(8 * s)))

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def mmm(seed=4): return K.word([(0, "u"), (1, "u")], [(0, 300), (0.5, 360), (1, 320)], 0.7, 0.4, seed)
def noise(dur, amp, seed=1, lp=0.9):
    rnd = np.random.default_rng(seed); x = rnd.standard_normal(int(dur * K.SR))
    y = np.zeros_like(x); acc = 0.0
    for i in range(0, len(x), 64):
        seg = x[i:i + 64]; acc = acc * lp + seg.mean() * (1 - lp); y[i:i + 64] = seg * 0.35 + acc * 3
    return y * amp / (np.abs(y).max() + 1e-9)
def clink(mix, st, amp=0.2): mix.tone(st, 1568.0, 0.25, amp * 0.6, "bell"); mix.tone(st + 0.03, 2093.0, 0.2, amp * 0.4, "bell")
def toss(mix, st, amp=0.1): mix.add(st, S.whoosh(0.35, amp, seed=int(st * 10) % 97))
def ding(mix, st, amp=0.3): mix.tone(st, 1046.5, 1.2, amp, "bell"); mix.tone(st, 1568.0, 1.0, amp * 0.5, "bell")
def quack(mix, st, amp=0.15): mix.add(st, S.whistle_slide(700, 500, 0.12, amp)); mix.add(st + 0.14, S.whistle_slide(700, 480, 0.12, amp))
def honk(mix, st, amp=0.18): mix.tone(st, 440, 0.18, amp, "toy"); mix.tone(st + 0.22, 440, 0.18, amp, "toy")
def popping(mix, st, dur, amp=0.25):
    rnd = random.Random(int(st))
    for k in range(int(dur * 14)): mix.pop(st + k / 14 + rnd.uniform(0, 0.05), amp * rnd.uniform(0.5, 1.0))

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
    ST.bed(mix, T, T + 12, "party", 0.34, 120); mix.chime(T + 0.3, (523.25, 659.25, 783.99, 1046.5), 0.1)
    mix.add(T + 2.4, B.word_yay(), 0.9, mouth="kid"); mix.chime(T + 8.6, (1046.5, 1318.5, 1568.0), 0.1); mix.boing(T + 10.8, 0.4)
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 120)
    for k in range(10): mix.tone(T + 1.6 + k * 0.25, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.1, "glock")
    mix.chime(T + 7.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.14); mix.add(T + 8.4, B.word_wow(), 0.8, mouth="kid")
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 2.6, "sneaky", 0.4)
    mix.add(T + 2.8, S.zoop(0.6, True, 0.3)); mix.pop(T + 3.4, 0.5); mix.chime(T + 3.8, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
    ST.bed(mix, T + 3.4, T + 14, "happy", 0.34, 118); S.zoop_sfx(mix, T + 3.6, 0.25)
    for k in range(4): mix.thud(T + 5.0 + k * 0.4, 0.15)
    mix.add(T + 6.8, B.word_yay(), 0.9, mouth="kid"); mix.add(T + 8.4, S.zoop(0.9, True, 0.22))
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["gus"] * 2 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] in (3,): mix.add(L["t0"], S.zoop(0.6, True, 0.12))
        if L["li"] == 6: popping(mix, L["t0"], 1.5, 0.15)
@a
def A_ducks(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.32, 112)
    for k, st in enumerate(DUCK_T): quack(mix, T + st, 0.14); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    mix.chime(T + 10.4, (1046.5, 1318.5, 1568.0, 2093.0), 0.12); mix.add(T + 11.2, B.word_yay(), 0.9, mouth="kid")
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + 12.0, "happy", 0.34, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    for (st, ln, _) in T1_RINGS: toss(mix, T + st, 0.14); clink(mix, T + (ln if ln else CROWN_U), 0.18)
    mix.boing(T + 7.0, 0.6); mix.add(T + 9.8, S.whistle_slide(500, 1500, 1.2, 0.1)); mix.add(T + 11.2, S.whistle_slide(1500, 500, 1.8, 0.1))
    ST.bed(mix, T + 12.0, T + 22, "happy", 0.3); mix.thud(T + CROWN_U, 0.4); mix.boing(T + CROWN_U, 0.4)
    mix.add(T + 15.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["E5", "D5", "C5"]): mix.tone(T + 18.6 + k * 0.4, NOTE[n], 0.4, 0.1, "flute")
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + 6.0, "happy", 0.34, 118); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(4): mix.thud(T + 2.0 + k * 0.9, 0.2); mix.add(T + 2.0 + k * 0.9, S.whistle_slide(300, 260, 0.4, 0.05))
    mix.add(T + 6.0, S.whoosh(0.5, 0.3, seed=11)); mix.kick(T + HIT_U, 0.7); mix.thud(T + HIT_U, 0.5)
    mix.add(T + HIT_U + 0.05, S.whistle_slide(400, 700, 0.4, 0.1)); mix.add(T + HIT_U + 0.5, S.whistle_slide(700, 300, 0.6, 0.1))
    mix.boing(T + 8.2, 0.8); ST.bed(mix, T + 8.2, T + 13.0, "chase", 0.36)
    for k in range(int((13.0 - 8.4) / 0.25)): mix.add(T + 8.4 + k * 0.25, S.whoosh(0.22, 0.12, seed=20 + k))
    mix.thud(T + 13.0, 0.6); mix.add(T + 13.0, S.whistle_slide(1400, 600, 0.8, 0.08))
    ST.bed(mix, T + 13.4, T + 20, "happy", 0.3); mix.add(T + 15.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.36, 120); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(4): mix.clap(T + 1.8 + k * 0.5, 0.45)
    for k in range(4): mix.kick(T + 5.8 + k * 0.5, 0.45); mix.thud(T + 5.8 + k * 0.5, 0.3)
    S.zoop_sfx(mix, T + 9.8, 0.3); mix.add(T + 10.6, B.word_yay(), 0.9, mouth="kid"); mix.chime(T + 12.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 3.0, "happy", 0.3); S.banner_sfx(mix, T + 0.2, 0.5); mix.boing(T + 1.8, 0.5); mix.add(T + 2.4, S.splash(0.6, 0.2, seed=3))
    ST.bed(mix, T + 3.0, T + 12.4, "sneaky", 0.45, 112)
    for k in range(5): quack(mix, T + 3.6 + k * 1.6, 0.08)
    mix.add(T + 11.6, S.whistle_slide(600, 1300, 0.3, 0.1)); mix.boing(T + 12.6, 0.7); mix.chime(T + 13.4, (1046.5, 1318.5, 1568.0), 0.1)
    ST.bed(mix, T + 13.0, T + 18, "happy", 0.3); mix.add(T + 15.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + 4.0, "happy", 0.34, 120); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(5): mix.tone(T + 3.6 + k * 0.12, 600 + 120 * k, 0.08, 0.1, "wood")
    mix.riser(T + 4.0, 3.0, 0.14)
    for k in range(int(3.0 / 0.2)): mix.tone(T + 4.0 + k * 0.2, 160 + 12 * k, 0.15, 0.06, "flute")
    mix.kick(T + PINK_U, 0.7); mix.add(T + PINK_U, S.whoosh(1.2, 0.45, seed=7)); mix.add(T + PINK_U, noise(0.8, 0.3, 9, 0.85))
    mix.add(T + PINK_U + 0.3, S.whistle_slide(500, 1400, 0.8, 0.1))
    ST.bed(mix, T + PINK_U + 0.4, T + 22, "party", 0.3, 120); mix.add(T + 10.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.add(T + 12.2, S.zoop(0.4, True, 0.15))
    for k in range(4): mix.add(T + LICK_U + k * 0.5, S.whistle_slide(900, 600, 0.2, 0.08)); mix.add(T + LICK_U + 0.1 + k * 0.5, mmm(10 + k), 0.4, mouth="gus")
    mix.chime(T + 17.4, (1318.5, 1568.0, 2093.0), 0.1)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 5.0, "happy", 0.34, 118); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.add(T + 5.2, S.whoosh(0.8, 0.3, seed=31)); mix.add(T + HOOK_SOCK, S.whistle_slide(800, 1600, 0.3, 0.12)); mix.pop(T + HOOK_SOCK, 0.5)
    for k in range(3): clink(mix, T + HOOK_SOCK + 0.4 + k * 0.2, 0.1); mix.thud(T + HOOK_SOCK + 0.8 + k * 0.2, 0.1)
    ST.bed(mix, T + 7.0, T + 18, "happy", 0.3); mix.add(T + SOCKNOSE_U - 0.6, S.whoosh(0.6, 0.25, seed=32)); mix.boing(T + SOCKNOSE_U, 0.5)
    mix.add(T + 12.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(T + 16.0, S.whistle_slide(600, 1200, 0.5, 0.08)); mix.pop(T + 16.8, 0.4)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.4)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 3.0 + k * 0.6, NOTE[n], 0.6, 0.1, "flute")
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100); S.banner_sfx(mix, T + 0.1, 0.5)
    for st in (3.4, 7.0, 10.8): mix.pop(T + st + 0.3, 0.3)
    mix.add(T + 7.8, S.whistle_slide(300, 500, 1.2, 0.05)); mix.add(T + 9.0, S.whistle_slide(500, 300, 1.2, 0.05))
    mix.add(T + 12.4, S.zoop(0.3, True, 0.12)); toss(mix, T + 12.6); clink(mix, T + DEMO_LAND, 0.3); mix.chime(T + DEMO_LAND + 0.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
    mix.add(T + 14.6, B.word_yay(), 0.9, mouth="kid"); mix.add(T + 19.2, S.zoop(0.4, True, 0.1))
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["papa", "gus", "papa", "kid", "papa", "all", "gus", "all"], chords=("C", "G", "F", "C"), style="bouncy")
    for st in RING_T: toss(mix, st - 0.6, 0.08); clink(mix, st, 0.15)
    ding(mix, RING_T[-1] + 0.3, 0.25)
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + 4.0, "party", 0.32, 120); mix.chime(T + 0.4, (1046.5, 1318.5, 1568.0, 2093.0), 0.14); mix.add(T + 1.2, B.word_yay(), 1.0, mouth="kid")
    mix.boing(T + 4.2, 0.5); mix.boing(T + 5.0, 0.5); ST.bed(mix, T + 4.4, T + 7.0, "sneaky", 0.36)
    honk(mix, T + 6.6); mix.add(T + 7.0, S.whistle_slide(300, 1200, 0.8, 0.12)); ST.bed(mix, T + 7.0, T + 18, "chase", 0.4)
    mix.thud(T + 7.8, 0.4); mix.add(T + 7.9, whoa(4), 0.7, mouth="gus"); honk(mix, T + 9.0)
    S.zoop_sfx(mix, T + 13.0, 0.3); mix.boing(T + 13.8, 0.5)
    for k in range(10): mix.thud(T + 15.0 + k * 0.3, 0.08)
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 48, "chase", 0.42)
    for k in range(int(48 / 0.3)): mix.thud(T + k * 0.3, 0.04)
    for k in range(6): honk(mix, T + 4.0 + k * 7.0, 0.12)
    mix.kick(T + POP_U, 0.6); popping(mix, T + POP_U, 2.4, 0.3)
    mix.boing(T + BOUNCE_U + PAPA_LAG, 1.0); mix.add(T + BOUNCE_U + PAPA_LAG, S.whistle_slide(400, 1600, 1.0, 0.12)); mix.boing(T + BOUNCE_U + PAPA_LAG + 2.2, 0.5)
    mix.add(T + DUNK_U + 0.9, S.splash(1.6, 0.55, seed=44)); mix.add(T + DUNK_U + 1.0, S.splat(0.3, seed=45))
    mix.add(T + DUNK_U + 2.4, S.whistle_slide(400, 1200, 0.4, 0.1)); mix.add(T + DUNK_U + 2.6, S.splash(0.6, 0.2, seed=46))
    mix.add(T + 41.2, S.zoop(0.8, True, 0.2)); mix.add(T + 42.4, S.whistle_slide(900, 400, 0.5, 0.1))
    mix.riser(T + 44.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
@a
def A_land(mix, T):
    ST.bed(mix, T, T + GRAB_U, "chase", 0.4); honk(mix, T + 0.6)
    mix.add(T + 1.8, S.zoop(1.0, True, 0.25)); mix.add(T + GRAB_U, S.whistle_slide(1200, 1800, 0.15, 0.15)); mix.boing(T + GRAB_U + 0.1, 0.9)
    for k in range(6): mix.tone(T + GRAB_U + 0.2 + k * 0.12, 300 - 30 * k, 0.1, 0.1, "wood")
    mix.add(T + LAUNCH_U, S.whistle_slide(500, 1600, 0.8, 0.12)); ST.bed(mix, T + GRAB_U + 1.0, T + 22, "happy", 0.34, 120)
    mix.add(T + STARBONK_U, S.whistle_slide(1200, 700, 0.3, 0.1)); mix.boing(T + STARBONK_U, 0.6)
    mix.chime(T + CATCH2_U, (1046.5, 1318.5, 1568.0, 2093.0), 0.14); mix.add(T + CATCH2_U + 0.2, B.word_yay(), 1.0, mouth="kid")
    mix.chime(T + 18.4, (1318.5, 1568.0, 2093.0), 0.1)
@a
def A_prize(mix, T):
    ST.bed(mix, T, T + 14, "calm", 0.34, 100); mix.chime(T + 2.4, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
    for k in range(6): mix.tone(T + 5.0 + k * 0.3, NOTE[["C6", "C6", "G5", "G5", "A5", "A5"][k]], 0.25, 0.1, "glock")
    S.zoop_sfx(mix, T + 9.2, 0.25)
@a
def A_ferris(mix, T):
    ST.bed(mix, T, T + 20, "calm", 0.36, 96); mix.add(T + 2.0, B.word_wow(), 0.8, mouth="kid"); S.zoop_sfx(mix, T + 4.4, 0.3)
    for k, st in enumerate(FW_T): mix.add(T + st, S.whistle_slide(400, 1200, 0.4, 0.06)); mix.kick(T + st + 0.4, 0.25); popping(mix, T + st + 0.45, 0.5, 0.12)
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    for k in range(int(TL.dur["party"] / 2.4)): mix.kick(T + 2.0 + k * 2.4 + 0.4, 0.15); popping(mix, T + 2.0 + k * 2.4 + 0.45, 0.4, 0.07)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); S.zoop_sfx(mix, e + 3.0, 0.3); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    S.zoop_sfx(mix, T + 9.0, 0.3)

MOUTH = {}

# ---------------- scene helpers ----------------
GBACK = FL - 230
def cast(sc, papa=True, kid=True, frog=True, star=True, gus=None):
    t = sc.t; br = math.sin(t * 2.2)
    if gus is None: gus = sc.te >= TL["meet"] + 7.0
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 620 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if gus: sc.actor("gus", "gus", GX, FL, GS, z=2, mirror=True, arm=30 + 10 * br, arm_l=-30, look=(-10, 4), wig=0.6)

def hop(u, f=8, amp=40): return FL - abs(math.sin(u * f)) * amp
def hand(a, left=False):
    ang = math.radians(a.get("arm_l" if left else "arm", -28 if left else 25)); sh = (245, 625) if left else (455, 625)
    ln = 130 if left else 140
    lx, ly = sh[0] + ln * math.sin(ang), sh[1] + ln * math.cos(ang)
    if a.get("mirror"): lx = 700 - lx
    return a["x"] - 350 * a["s"] + lx * a["s"], a["feet"] - 900 * a["s"] + ly * a["s"]
def papa_top(a): return a["x"], B.head_y(a["s"], a["feet"]) - 230 * a["s"]
def gus_tip(a, t, tongue=1.0):
    return S.gus_tongue_tip(a["x"], a["feet"], a["s"], a.get("stretch", 0.0), a.get("mirror", False), t, a.get("wig", 1.0), a.get("lean", 0.0), tongue)
def gus_top(a, t): return S.gus_head_top(a["x"], a["feet"], a["s"], a.get("stretch", 0.0), a.get("mirror", False), t, a.get("wig", 1.0), a.get("lean", 0.0))
def horns(G, t):
    hx, hy = S.gus_head(G["x"], G["feet"], G["s"], G.get("stretch", 0.0), G.get("mirror", False), t, G.get("wig", 1.0), G.get("lean", 0.0))
    s = G["s"]; return [(hx + sx * 56 * 1.28 * s, hy - 162 * 1.28 * s) for sx in (-1, 1)]
def reach(ax, ay, t, e=0.85, lean=0.6, wig=0.3, feet=FL, s=GS):
    st = clamp((feet - 950 + 548.1 * s / 0.6 - ay) / (270.0 * s / 0.6))
    tx, _ = S.gus_tongue_tip(0.0, feet, s, st, True, t, wig, lean, e)
    return ax - tx, st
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
def counter_ui(d, n, y=130, x=W / 2):
    d.rounded_rectangle([x - 150, y - 50, x + 150, y + 50], radius=40, fill=(255, 255, 255), outline=OUTL, width=6)
    ring(d, x - 80, y, RC[0], 34, 0.4, 10); B.big_text(d, (x + 40, y), f"{n}/10", 60, GREEN if n >= 10 else ORANGE, 1.0)
def heart(d, x, y, r, col=RED):
    d.ellipse([x - r, y - r * 0.8, x, y + r * 0.2], fill=col); d.ellipse([x, y - r * 0.8, x + r, y + r * 0.2], fill=col)
    d.polygon([(x - r * 0.95, y - r * 0.2), (x + r * 0.95, y - r * 0.2), (x, y + r)], fill=col)

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, gus=False)
    if 0.8 < u < 4.2: sc.A["kid"].update(arm=170, arm_l=-60, look=(30, -30), feet=hop(u, 7, 50), laugh=u > 2.4)
    if 4.4 < u < 8.0:
        sc.A["papa"].update(arm=170, arm_l=-30, look=(-30, -30), mirror=False)
        sc.ui.append(lambda img, d: S.ring(d, 300, 330, 280 + 8 * math.sin(u * 6), YEL, 10))
    if u > 8.0: sc.over.append(lambda img, d: [B.star(d, 200 + 300 * k, 140 + 40 * (k % 2), 14 + 8 * abs(math.sin(u * 4 + k)), YEL) for k in range(6)])
    if u > 10.6: sc.A["frog"].update(feet=FL + 5 - abs(math.sin((u - 10.6) * 5)) * 120)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 300, "Papa at the Fun Fair!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc):
    cast(sc, gus=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, gus=False)
    if u < 4.0: sc.A["papa"].update(arm=150, arm_l=-40)
    def f(img, d):
        if u > 1.4:
            for i in range(10):
                if u > 1.6 + i * 0.25:
                    k = pop(u - 1.6 - i * 0.25, 0.25); ring(d, W / 2 - 430 + 86 * (i + 0.5), 110, RC[i % 6], 34 * k + 1, 0.4, 10)
        if u > 4.0: B.big_text(d, (W / 2, 210), "10 RINGS = BIG STAR!", 100, RED, pop(u - 4.0, 0.3))
        if u > 7.4: S.ring(d, BOOTHX + 250, 400, 120 + 8 * math.sin(u * 7), YEL, 10)
    sc.ui.append(f)
    if 4.0 < u < 7.4: sc.A["kid"].update(arm=150, arm_l=-40, look=(30, -20))
    if u > 7.4: sc.A["kid"].update(arm=170, arm_l=-170, feet=hop(u), laugh=u > 8.6)
    if u > 9.6: sc.A["star"].update(x=BOOTHX + 80, feet=420, rot=u * 2)

GHID = 1560
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, gus=False)
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -30), brows=1 if u < 3.6 else 0)
    if 0.6 < u < 3.0: sc.A["kid"].update(arm=150, arm_l=-40)
    if u < 7.0:
        if u < 2.6: st = -1
        else: st = 1.0 - 0.12 * math.exp(-(u - 2.6) * 6) * math.cos((u - 2.6) * 20) if u < 5.0 else 1.0 - ease(clamp((u - 5.0) / 0.8))
        if st >= 0:
            gx = GHID + (0 if u < 5.0 else (GX - GHID) * ease(clamp((u - 5.0) / 2.0)))
            def g(img, d, st=st, gx=gx):
                S.gus(img, gx, FL - 60, GS, t, mirror=True, stretch=st, wig=0.4, look=(-12, 6), laugh=3.4 < u < 4.4,
                      mouth=B.mouth_at(MOUTH.get("gus"), t) if u > 3.6 else 0.0, arm=150 if u > 3.0 else 30, arm_l=-30)
                d = ImageDraw.Draw(img); horn_sock(d, dict(x=gx, feet=FL - 60, s=GS, stretch=st, mirror=True, wig=0.4), t)
                if u < 5.0: tent(d, 1560, GROUND, 440, 470, (60, 120, 230), (255, 220, 80))
            sc.back.append(g)
        if 2.6 < u < 4.4: sc.over.append(lambda img, d: B.star(d, GHID - 80, 120, 30 + 10 * math.sin(u * 20), YEL))
        if 1.0 < u < 2.6: sc.word("?", GHID, 220, 120, GUC, u - 1.0)
    else:
        G = sc.actor("gus", "gus", GX, FL, GS, z=2, mirror=True, arm=30, arm_l=-30, look=(-14, 4), wig=0.6, laugh=u > 12.6)
        if 8.4 < u < 11.4:
            k = ease(clamp((u - 8.4) / 0.6)) * (1 - ease(clamp((u - 10.8) / 0.6))); G.update(stretch=k, arm=160, look=(-30, -10))
        if 6.4 < u < 9.4: sc.A["kid"].update(arm=170, arm_l=-170, feet=hop(u), laugh=u > 7.0)
        if 8.6 < u < 10.6: sc.word("THE WHOLE FAIR!", 1000, 150, 90, GUC, u - 8.6)
    if 4.0 < u < 7.0: sc.ui.append(lambda img, d: ST.name_card(d, 960, 190, "GUS", "is here!", u - 4.0, GUC))

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, base in (("kid", 0), ("papa", 1), ("gus", 0.5)):
        A_ = sc.A[nm]
        A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi + base)) * 26)
        if nm != "gus": A_.update(tilt=6 * sw * (1 if nm == "kid" else -1))
    G = sc.A["gus"]
    if li in (2, 3) and L is not None:
        q = (t - L["t0"]) / (L["t1"] - L["t0"]); G.update(stretch=math.sin(math.pi * clamp(q)) if li == 3 else 0.3 * abs(sw))
    if li in (2, 3):
        for nm in ("kid", "papa"): sc.A[nm].update(arm=175, arm_l=-175, feet=FL - 20 * abs(math.sin(ph * math.pi)))
    if li == 6:
        q = t - L["t0"]; sc.over.append(lambda img, d: [popcorn(d, 300 + 160 * k + 30 * math.sin(q * 3 + k), 900 - 700 * ((q * 0.8 + k * 0.13) % 1.0), 16, k) for k in range(10)])
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    sc.A["star"].update(rot=ph * 0.8)
    if L is not None: sc.karaoke = L
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG!", sc.u + 0.5, RED, y=300))

DUCK_T = (3.4, 4.6, 5.8, 7.0, 8.2)
@v
def V_ducks(sc):
    u, t = sc.u, sc.t; cast(sc); sc.booth = "pond"; sc.pond_t = t
    sc.A["star"].update(x=900, feet=420)
    def f(img, d):
        for k, st in enumerate(DUCK_T):
            if u > st:
                dx, dy, _ = duck_pos(k, sc.pond_t, 5); kk = pop(u - st, 0.25)
                S.ring(d, dx, dy - 30, 70, YEL, 6) if u < st + 1.0 else None
                B.big_text(d, (dx, dy - 130), str(k + 1), int(80 * kk) + 1, ORANGE, 1.0)
        if u > 10.2: B.big_text(d, (W / 2, 120), "5 little ducks!", 110, ORANGE, pop(u - 10.2, 0.3))
    sc.over.append(f)
    for k, st in enumerate(DUCK_T):
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    if u > 10.4:
        for nm in ("kid", "papa", "gus"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)

# ---------------- TRY 1: throw fast ----------------
T1_RINGS = [(2.0, 2.6, "hornL"), (2.8, 3.4, "hornR"), (6.0, 6.6, "frog"), (9.6, None, "up")]
CROWN_U = 13.4
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; G = sc.A["gus"]; F = sc.A["frog"]
    if not sc.hook: badge_ui(sc, 1, "THROW FAST!")
    P.update(x=760)
    for (st, ln, kind) in T1_RINGS:
        if st - 0.4 < u < st + 0.2: P.update(arm=60 + 110 * clamp((u - st + 0.4) / 0.6), arm_l=-40, look=(30, -10))
    hx0, hy0 = hand(dict(P, arm=150))
    tgt = {"hornL": horns(G, t)[0], "hornR": horns(G, t)[1], "frog": (F["x"], F["feet"] - 60)}
    def f(img, d):
        for k, (st, ln, kind) in enumerate(T1_RINGS):
            if kind == "up":
                if st < u < CROWN_U:
                    hx, hy = papa_top(P)
                    if u < 11.2: x, y = hx0 + 60 * (u - st), hy0 - 900 * ease(clamp((u - st) / 1.6))
                    else: q = (u - 11.2) / (CROWN_U - 11.2); x, y = hx0 + 96 + (hx - hx0 - 96) * q, hy0 - 900 + (hy + 40 - hy0 + 900) * q * q
                    ring(d, x, y, RC[3], 46, 0.38, 12)
                continue
            if st < u < ln:
                x, y = arc((hx0, hy0), tgt[kind], (u - st) / (ln - st), 260); ring(d, x, y, RC[k], 40, 0.38 + 0.3 * math.sin(u * 20), 12)
    sc.over.append(f)
    sc.gusrings = sum(1 for (st, ln, kind) in T1_RINGS if ln and kind.startswith("horn") and u > ln)
    sc.frogring = u > 6.6
    if 6.6 < u < 8.4: F.update(feet=FL + 5 - abs(math.sin((u - 6.6) * 5)) * 120)
    if 3.4 < u < 6.0: G.update(brows=1, look=(0, -40), arm=150)
    if u > 9.8 and u < CROWN_U: P.update(look=(10, -50), arm=150, arm_l=-150)
    if 12.4 < u < CROWN_U: sc.A["kid"].update(arm=170, arm_l=-40, look=(30, -40))
    if u > CROWN_U:
        sc.papacrown = True
        if u < CROWN_U + 0.8: sc.word("BONK!", P["x"] + 180, 300, 100, RED, u - CROWN_U)
    if u > 15.6: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30))
    if u > 18.6:
        P.update(brows=2); sc.ui.append(lambda img, d: counter_ui(d, 0))

# ---------------- TRY 2: strength tester ----------------
HIT_U = 6.8
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; sc.booth = "tester"
    if not sc.hook: badge_ui(sc, 2, "MUSCLES!")
    P.update(x=920)
    ang = None
    if u < 1.2: pass
    elif u < 5.8: ang = -0.3 + 0.25 * math.sin(u * 5); P.update(arm=150, arm_l=-150, brows=1, feet=FL - 4 * abs(math.sin(u * 20)), tilt=4 * math.sin(u * 5))
    elif u < HIT_U: q = (u - 5.8) / (HIT_U - 5.8); ang = -0.3 - 2.2 * math.sin(math.pi * q * 0.5) + (2.6 + 0.3) * ease(clamp((q - 0.5) * 2)); P.update(arm=170 - 80 * q, arm_l=-170 + 80 * q)
    elif u < 8.2: ang = 1.9; P.update(arm=80, arm_l=-80, brows=1)
    elif u < 13.0:
        ang = 1.9 + (u - 8.2) * 12; P.update(mirror=int((u - 8.2) / 0.16) % 2 == 0, arm=100, arm_l=-100, mouth=0.9, feet=FL - 20 * abs(math.sin(u * 10)))
        sc.over.append(lambda img, d: ST.whoosh_lines(d, P["x"] - 200, 600, -1, 3, 100))
        if 8.4 < u < 9.6: sc.word("SPIN!", 920, 250, 120, PURP, u - 8.4)
    else:
        P.update(rot=-14, brows=1, x=900); hx, hy = papa_top(P); sc.over.append(lambda img, d: ST.dizzy(d, hx, hy - 30, t, 150, 5))
    if ang is not None:
        def m(img, d, ang=ang):
            a_ = hand(P); b_ = hand(P, True); mx, my = (a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2
            mallet(d, mx, my, ang + (math.pi if not P.get("mirror") and u > 8.2 else 0), 0.75)
        sc.over.append(m)
    else:
        sc.under.append(lambda img, d: mallet(d, 760, FL + 10, -1.5, 0.75))
    sc.puck = 0.0; sc.ding = 0.0
    if HIT_U < u < HIT_U + 1.6: q = u - HIT_U; sc.puck = max(0.0, 0.22 * math.sin(math.pi * clamp(q / 1.2)))
    if HIT_U < u < HIT_U + 0.8: sc.word("TINY!", BOOTHX - 200, 700, 90, GREEN, u - HIT_U)
    if u > 15.0: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160)

# ---------------- call & response ----------------
@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 150), "CLAP! CLAP!", 130, ORANGE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 150), "STOMP! STOMP!", 130, GREEN, pop(u - 5.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 150, "STRETCH UP!", 130, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "DO IT WITH US!", u + 0.6, PURP, y=300))
    if 1.6 < u < 4.4:
        c = abs(math.sin((u - 1.6) * math.pi * 2))
        for nm in ("kid", "papa", "gus"): sc.A[nm].update(arm=90 - 60 * c, arm_l=-90 + 60 * c, laugh=True)
    if 5.6 < u < 8.4:
        for k, nm in enumerate(("kid", "papa", "gus", "frog")): sc.A[nm].update(feet=FL - abs(math.sin((u - 5.6) * math.pi * 2 + k)) * 30)
        sc.shake = 3
    if 9.4 < u < 13.4:
        k = ease(clamp((u - 9.4) / 0.8)); sc.A["gus"].update(stretch=k, laugh=True, arm=170)
        for nm in ("kid", "papa"): sc.A[nm].update(arm=175, arm_l=-175, feet=FL - 30 * k, laugh=True)

# ---------------- froggy hides among the ducks ----------------
FROG_DUCK = 2
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; F = sc.A["frog"]; sc.booth = "pond"; sc.pond_t = t
    if u < 1.8: pass
    elif u < 2.4:
        dx, dy, _ = duck_pos(FROG_DUCK, t, 5); x, y = arc((FX, FL + 5), (dx, dy + 30), (u - 1.8) / 0.6, 300); F.update(x=x, feet=y)
    elif u < 11.0:
        dx, dy, _ = duck_pos(FROG_DUCK, t, 5); F.update(x=dx, feet=dy + 30, z=0, noshadow=True); sc.frog_duck = True
        if 8.4 < u < 11.0: sc.ui.append(lambda img, d: S.ring(d, dx, dy - 20, 90 + 8 * math.sin(u * 8), YEL, 10))
        if u < 3.0: sc.word("SPLASH!", dx, 600, 80, BLUE, u - 2.4)
    else:
        P.update(x=780)
        if u < 12.6: P.update(arm=130, arm_l=-40, look=(10, 10), brows=1); hx, hy = hand(P); F.update(x=hx, feet=hy + 40, z=5, noshadow=True)
        elif u < 13.4:
            hx, hy = hand(dict(P, arm=130)); tx, ty = papa_top(P); x, y = arc((hx, hy + 40), (tx, ty + 50), (u - 12.6) / 0.8, 200); F.update(x=x, feet=y, z=5, noshadow=True)
            P.update(brows=1, mouth=0.8)
        else:
            P.update(laugh=True); tx, ty = papa_top(P); F.update(x=tx, feet=ty + 50 - abs(math.sin(t * 4)) * 20, z=5, noshadow=True)
    if 4.6 < u < 8.4: P.update(look=(-30 if (u * 0.8) % 2 < 1 else 30, 10), x=PX - 50 * math.sin((u - 4.6) * 1.2))
    if 8.4 < u < 11.0: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, 20))
    if 12.6 < u < 13.4: sc.word("BOING!", 900, 300, 110, GREEN, u - 12.6)
    if u > 14.0: sc.A["kid"].update(laugh=True, feet=hop(u, 6, 30), arm=170, arm_l=-170)
    if u < 2.6: sc.ui.append(lambda img, d: S.banner(d, W, "WHERE'S FROGGY?", u + 0.4, GREEN, y=300))

# ---------------- TRY 3: cotton candy -> PINK PAPA ----------------
CANDYX = 1180
LICK_U = 13.4
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; G = sc.A["gus"]; sc.booth = "candy"
    if not sc.hook: badge_ui(sc, 3, "SNACK!")
    P.update(x=PX + (940 - PX) * ease(clamp((u - 0.8) / 1.2)))
    sc.knob = ease(clamp((u - 3.6) / 0.6)); sc.fluff = clamp((u - 4.0) / 3.0) if u < PINK_U else 0.0
    if 3.2 < u < 4.4: P.update(arm=100, arm_l=-40, look=(30, 0))
    if 4.4 < u < PINK_U:
        P.update(arm=150, arm_l=-150, brows=1, look=(30, -20)); sc.shake = 3 * clamp((u - 6.0))
        if u > 6.0: sc.A["kid"].update(arm=170, arm_l=-170, brows=1, feet=hop(u, 9, 20))
    if u >= PINK_U:
        q = u - PINK_U; sc.pink = u < 21.0
        if q < 0.6: sc.shake = 16 * (1 - q / 0.6)
        if q < 1.6 and not sc.hook: sc.word("FLUFF!", 1250, 260, 140, PINK, q)
        if q < 1.2:
            r = 100 + 500 * ease(clamp(q / 1.0))
            sc.over.append(lambda img, d: pink_fluff(d, CANDYX - 100, 500, r, t, 9) if q < 0.5 else None)
        P.update(arm=150, arm_l=-150, brows=1 if q < 2.5 else 0, mouth=0.9 if q < 2.0 else None, laugh=u > 16.6)
        if P.get("mouth") is None: P.pop("mouth", None)
        if u > 9.6: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 13.0 else FL)
        hx, hy = papa_top(P); gx, st = reach(hx + 40, hy + 40, 0.0, 0.9, 0.6, 0.0)
        if 12.0 < u < 17.0:
            k = ease(clamp((u - 12.0) / 0.8)) * (1 - ease(clamp((u - 16.0) / 1.0)))
            lick = 0.9 * abs(math.sin((u - LICK_U) * math.pi / 0.5)) if LICK_U < u < LICK_U + 2.0 else 0.0
            G.update(x=GX + (gx - GX) * k, stretch=st * k, lean=0.6 * k, wig=0.0, tongue=lick, laugh=u > LICK_U + 2.0, look=(-20, 10))
            if LICK_U < u < LICK_U + 2.0: sc.word("SLURP!", gx - 60, 160, 100, PURP, (u - LICK_U) % 0.5)
        if u > 17.4: P.update(arm=170, arm_l=-60, laugh=True)
        sc.over.append(lambda img, d: [pink_fluff(d, 300 + 330 * k + 40 * math.sin(t + k), 160 + 60 * math.sin(t * 0.7 + k * 2), 40, t, 20 + k) for k in range(5)] if q < 6 else None)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]; P.update(x=900)
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 200))

# ---------------- TRY 4: fishing pole -> Gus's sock ----------------
HOOK_SOCK = 6.4
SOCKNOSE_U = 10.0
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; G = sc.A["gus"]
    if not sc.hook: badge_ui(sc, 4, "FISHING POLE!")
    P.update(x=760, arm=150, arm_l=-120, look=(30, -20))
    hx, hy = hand(P); L = 640
    if u < 5.2: a = 0.9 + 0.08 * math.sin(u * 2)
    elif u < HOOK_SOCK: a = 0.9 + 0.55 * ease(clamp((u - 5.2) / (HOOK_SOCK - 5.2)))
    elif u < SOCKNOSE_U - 0.6: a = 1.45 - 0.1 * math.sin((u - HOOK_SOCK) * 3)
    elif u < SOCKNOSE_U: a = 1.45 - 0.9 * ease(clamp((u - SOCKNOSE_U + 0.6) / 0.6))
    else: a = 0.55 + 0.05 * math.sin(u * 2)
    tipx, tipy = hx + L * math.sin(a), hy - L * math.cos(a)
    hornR = horns(G, t)[0]
    def f(img, d):
        fishing_pole(d, hx, hy, tipx, tipy)
        lx, ly = tipx + 10 * math.sin(u * 3), tipy + 120
        if u < HOOK_SOCK - 0.3 or u > 16.8: d.line([(tipx, tipy), (lx, ly)], fill=OUTL, width=3); d.arc([lx - 14, ly - 6, lx + 14, ly + 22], 0, 200, fill=OUTL, width=5)
        if u < HOOK_SOCK: ring(d, lx, ly + 30, RC[1], 34, 0.4, 10)
        elif u < SOCKNOSE_U - 0.6:
            d.line([(tipx, tipy), (lx, ly)], fill=OUTL, width=3); sock(d, lx, ly, 0.9, 0.3 * math.sin(u * 5))
        elif u < SOCKNOSE_U:
            px, py = papa_top(P); q = (u - SOCKNOSE_U + 0.6) / 0.6; sock(d, lx + (px - lx) * q, ly + (py + 20 - ly) * q, 0.9, q * 6)
    sc.over.append(f)
    if HOOK_SOCK <= u < 16.8: sc.nosock = True
    if HOOK_SOCK < u < HOOK_SOCK + 1.2:
        sc.word("HOOKED!", 1400, 160, 100, ORANGE, u - HOOK_SOCK)
        sc.over.append(lambda img, d: [ring(d, BOOTHX - 300 + 30 * k, 300 + (FL - 300) * clamp((u - HOOK_SOCK) / 0.6) ** 2, RC[k], 34, 0.4, 10) for k in range(1)])
    if 7.0 < u < 11.0: G.update(brows=1, look=(-20, -40), arm=150, mouth=0.8 if u < 8.4 else None)
    if G.get("mouth") is None: G.pop("mouth", None)
    if SOCKNOSE_U <= u < 16.0: sc.sockhat = True
    if 12.0 < u: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 15 else FL)
    if 16.0 < u < 16.8:
        px, py = papa_top(P); q = (u - 16.0) / 0.8; kx, ky = horns(G, t)[0]
        sc.over.append(lambda img, d: sock(d, *arc((px, py + 20), (kx, ky + 6), q, 200), 0.9, q * 8))
    if u > 16.8: G.update(laugh=True)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760)
    sc.A["gus"].update(look=(-10, 20), lean=0.3)
    sc.A["kid"].update(brows=2, look=(20, 10), x=420, arm=120, arm_l=-30)
    sc.under.append(lambda img, d: [ring(d, 860 + 70 * k, FL + 30 + 8 * (k % 2), RC[k], 34, 0.4, 10) for k in range(4)])
    if u > 2.4: sc.ui.append(lambda img, d: counter_ui(d, 0))

# ---------------- lesson: slow and steady ----------------
DEMO_LAND = 13.6
STEPS = [("LOOK", 3.4, 6.0), ("BREATHE", 7.0, 9.6), ("GENTLE TOSS", 10.8, DEMO_LAND)]
@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; G = sc.A["gus"]
    P.update(x=760)
    def steps(img, d):
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 300 + k * 92; kk = pop(u - st, 0.3)
            d.rounded_rectangle([40, y - 38, 40 + 430 * kk, y + 38], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (90, y), str(k + 1), 56, ORANGE, kk); B.big_text(d, (270, y), lab, 48, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(415, y), (432, y + 18 * c), (460, y - 20 * c)], fill=GREEN, width=12)
    if u > 3.0: sc.ui.append(steps)
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "SLOW AND STEADY!", u + 0.5, GREEN, y=140))
    if 3.4 < u < 7.0:
        for nm in ("papa", "kid"): sc.A[nm].update(look=(40, -20))
        G.update(look=(-40, -10))
    if 7.0 < u < 10.4:
        br = math.sin((u - 7.0) * math.pi / 1.7)
        for nm in ("papa", "kid"): sc.A[nm].update(arm=60 + 80 * max(0, br), arm_l=-60 - 80 * max(0, br), tilt=3 * br)
        G.update(stretch=0.15 * max(0, br))
    nx, ny = bottle_neck(9)
    gx, st = reach(nx + 120, ny - 40, 0.0, 0.7, 0.5, 0.0)
    k = ease(clamp((u - 10.6) / 1.0)) * (1 - ease(clamp((u - 14.0) / 1.0)))
    if 10.6 < u < 15.0: G.update(x=GX + (gx - GX) * k, stretch=st * k, lean=0.5 * k, wig=0.0, tongue=0.7 * k if u < 12.6 else 0.0)
    if 11.4 < u < DEMO_LAND:
        if u < 12.6: tx, ty = gus_tip(dict(G), t, 0.7); rx, ry = tx, ty + 20
        else: tx, ty = gus_tip(dict(G, tongue=0.7), t, 0.7); rx, ry = arc((tx, ty + 20), (nx, ny + 6), (u - 12.6) / (DEMO_LAND - 12.6), 120)
        sc.over.append(lambda img, d: ring(d, rx, ry, RC[2], 34, 0.4, 10))
    if DEMO_LAND <= u < 19.4: sc.rings = [(9, RC[2])]
    if 19.4 <= u < 20.4:
        q = (u - 19.4) / 1.0; hx, hy = hand(dict(P, arm=150)); sc.over.append(lambda img, d: ring(d, *arc((nx, ny + 6), (hx, hy), q, 160), RC[2], 34, 0.4, 10))
    if u > DEMO_LAND:
        if u < DEMO_LAND + 1.0: sc.word("CLINK!", nx, ny - 120, 90, GREEN, u - DEMO_LAND)
        sc.A["kid"].update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 30) if u < 17 else FL)
    if u > 17.4: P.update(arm=150, arm_l=-40, look=(30, -10))

RING_T = []
for li, offs in ((0, (0.0, 1.0)), (2, (0.0, 1.0)), (3, (0.0, 0.5, 1.0)), (4, (0.0, 1.0)), (5, (0.0,))):
    for o in offs: RING_T.append(L2[li]["t0"] + o * 60 / BPM2)
RING_T.sort()
@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); P = sc.A["papa"]; b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L2, t)
    P.update(x=760, feet=FL - abs(math.sin(ph * math.pi)) * 10)
    for nm in ("kid", "gus"): sc.A[nm].update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 26)
    n = sum(1 for x in RING_T if t >= x); sc.rings = [(i, RC[i % 6]) for i in range(n)]
    hx0, hy0 = hand(dict(P, arm=150))
    for i, lt in enumerate(RING_T):
        if lt - 0.6 < t < lt:
            q = (t - lt + 0.6) / 0.6; P.update(arm=70 + 90 * q, arm_l=-40, look=(30, -10))
            nx, ny = bottle_neck(i); sc.over.append(lambda img, d, i=i, q=q, nx=nx, ny=ny: ring(d, *arc((hx0, hy0), (nx, ny + 6), q, 160), RC[i % 6], 34, 0.4, 10))
        if lt < t < lt + 1.0: sc.word(str(i + 1), bottle_neck(i)[0], bottle_neck(i)[1] - 90, 80, RC[i % 6], t - lt)
    sc.ui.append(lambda img, d: counter_ui(d, n))
    if n >= 10:
        sc.ding = clamp((t - RING_T[-1]) / 0.3) * (1 - clamp((t - RING_T[-1] - 2.0) / 1.0))
        for nm in ("kid", "papa", "gus"): sc.A[nm].update(arm=165, arm_l=-165, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    sc.A["star"].update(rot=ph * 0.8)
    if L is not None: sc.karaoke = L
    if u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "COUNT THE RINGS!", u + 0.5, ORANGE, y=380))

# ---------------- twist: Froggy takes the star and drives off ----------------
CARX0 = 1420
def car_seat(x, base, s=0.8, tilt=0.0):
    ca, sa = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    return x + (20 * ca + 170 * sa) * s, base + (20 * sa - 170 * ca) * s
def car_tip(x, base, s=0.8, tilt=0.0):
    ca, sa = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    return x + (-90 * ca + 560 * sa) * s, base + (-90 * sa - 560 * ca) * s
def car_with_frog(sc, x, base, tilt, t, s=0.8, star=True, frog=True, col=(60, 130, 235)):
    sc.under.append(lambda img, d: bumper_car(d, x, base, s, tilt, t, col))
    sx, sy = car_seat(x, base, s, tilt)
    if frog: sc.actor("frog", "frog", sx, sy + 10, FS, z=6, noshadow=True, rot=tilt)
    if star: sc.over.append(lambda img, d: star_prize(d, sx + 60, sy - 110 - 10 * abs(math.sin(t * 6)), 60, t, 0.2 * math.sin(t * 5)))

@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; G = sc.A["gus"]; Kd = sc.A["kid"]; F = sc.A["frog"]
    sc.prize = False
    # star flies from the booth to Barsy
    kh = hand(dict(Kd, arm=150, arm_l=-150))
    if u < 4.4:
        if u < 0.4: sx, sy = BOOTHX + 250, 400
        elif u < 1.2: sx, sy = arc((BOOTHX + 250, 400), (kh[0] + 40, kh[1] - 70), (u - 0.4) / 0.8, 260)
        else: sx, sy = kh[0] + 40, kh[1] - 70; Kd.update(arm=150, arm_l=-150, laugh=u < 3.4, feet=hop(u, 6, 30) if u < 3.4 else FL)
        sc.over.append(lambda img, d: star_prize(d, sx, sy, 70, t, 0.2 * math.sin(t * 4)))
        if u < 1.4: Kd.update(arm=150, arm_l=-150)
    carx, carb, tilt = CARX0, FL + 10, 0.0
    if u > 7.0:
        q = u - 7.0; carx = CARX0 + 500 * q + 300 * q * q; tilt = 8 * math.sin(q * 12)
    if u < 9.5: car_with_frog(sc, carx, carb, tilt, t, star=u > 5.6, frog=False)
    if 4.4 < u < 5.6:
        q = (u - 4.4) / 1.2
        if q < 0.4: fx, fy = arc((FX, FL + 5), (kh[0] + 40, kh[1] - 20), q / 0.4, 200)
        else: fx, fy = arc((kh[0] + 40, kh[1] - 20), car_seat(CARX0, FL + 10), (q - 0.4) / 0.6, 300)
        F.update(x=fx, feet=fy, z=6, noshadow=True)
        if q > 0.4: sc.over.append(lambda img, d: star_prize(d, fx + 40, fy - 120, 60, t, q * 6))
        else: sc.over.append(lambda img, d: star_prize(d, kh[0] + 40, kh[1] - 70, 70, t, 0.0))
        Kd.update(brows=1, arm=150, arm_l=-40, mouth=0.8)
        if q < 0.6: sc.word("MINE!", kh[0] + 120, 330, 100, GREEN, u - 4.4)
    elif u >= 5.6:
        if u < 9.5: sx, sy = car_seat(carx, carb, 0.8, tilt); F.update(x=sx, feet=sy + 10, z=6, noshadow=True, rot=tilt)
        else: F.update(nodraw=True, x=W + 300)
    if 6.4 < u < 9.6: sc.word("BEEP BEEP!", min(carx, 1500), 260, 100, BLUE, u - 6.4)
    if 7.6 < u < 9.0:
        q = (u - 7.6) / 1.4; G.update(feet=FL - 380 * math.sin(math.pi * q), arm=170, arm_l=-170, brows=1, mouth=0.9, noshadow=True)
        sc.word("WHOA!", 1590, 120, 100, GUC, u - 7.6)
    if 6.0 < u < 13.0: P.update(arm=170, arm_l=-60, look=(40, 0), brows=1)
    if u > 12.6: G.update(mirror=False, look=(20, 0))
    if 13.6 < u:
        gx = GX + (2500 - GX) * ease(clamp((u - 15.6) / 2.2))
        G.update(x=gx, feet=FL - (abs(math.sin(u * 8)) * 6 if u > 15.6 else 0), run=1.0 if u > 15.6 else 0.0, arm=60, arm_l=-60)
        if u < 14.4: kx, ky = arc((BX, FL), (gx - 110, GBACK), (u - 13.6) / 0.8, 260)
        else: kx, ky = gx - 110, GBACK - (abs(math.sin(u * 8)) * 10 if u > 15.6 else 0)
        Kd.update(x=kx, feet=ky, z=1, arm=150, arm_l=-150, noshadow=u > 14.0)
        if 13.6 < u < 14.6: sc.word("BOING!", BX + 300, 300, 90, GREEN, u - 13.6)
    if u > 15.0: P.update(x=PX + 1600 * ease(clamp((u - 15.0) / 2.0)), feet=hop(u, 9, 20), arm=170, arm_l=-170)
    if u > 15.0: sc.A["star"].update(x=620 + 1700 * ease(clamp((u - 15.4) / 2.0)))

# ---------------- chase through the fair ----------------
WX = 1330
PXC = 860
POP_U, BOUNCE_U, DUNK_U = 9.0, 21.0, 32.4
PAPA_LAG = (WX - PXC) / SPEED
def wx_of(u_event): return WX + SPEED * u_event
def chase_car(u):
    ph = u / 0.4; hopy = abs(math.sin(ph * math.pi)) * 24; x = WX
    if BOUNCE_U - 0.2 < u < BOUNCE_U + 0.8: hopy += 280 * math.sin(math.pi * (u - BOUNCE_U + 0.2))
    if 41.2 < u: x += 300 * ease(clamp((u - 41.2) / 0.8))
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.5))
    return x, FL + 10 - hopy, 6 * math.sin(ph * math.pi * 0.5)
def gus_runner(sc, x, u, t, **kw):
    g = dict(z=2, mirror=False, run=1.0, arm=60, arm_l=-60, look=(20, -6), wig=0.6); g.update(kw)
    sc.actor("gus", "gus", x, FL - abs(math.sin(u * 8)) * 6, GS, **g)
    sc.actor("kid", "kid", x - 110, GBACK - abs(math.sin(u * 8)) * 10, KS - 0.1, z=1, mirror=True, arm=150, arm_l=-150, look=(30, -20), noshadow=True)
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=150 + 25 * math.sin(u * 9), arm_l=-150 + 25 * math.sin(u * 9), brows=1, look=(30, -6), tilt=5 * math.sin(u * 9)); p.update(kw)
    return sc.actor("papa", "papa", PXC, hop(u, 9, 22), PS, **p)
POPS = [(random.Random(k).uniform(-1, 1), random.Random(k + 50).uniform(0.6, 1.0)) for k in range(40)]
def pop_burst(d, x0, y0, q):
    for k, (vx, vy) in enumerate(POPS):
        x = x0 + vx * 700 * q; y = y0 - 1100 * vy * q + 900 * q * q
        if y < FL + 40: popcorn(d, x, y, 16, k)

@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    x, base, tilt = chase_car(u); car_with_frog(sc, x, base, tilt, t)
    P = papa_runner(sc, u, mouth=0.9 if u < 4 else None)
    if P.get("mouth") is None: P.pop("mouth", None)
    # popcorn cart
    xp = wx_of(POP_U) + 150 - sc.scroll
    if -400 < xp < W + 400: sc.back.append(lambda img, d: popcorn_cart(d, xp, FL, u < POP_U))
    if POP_U < u < POP_U + 3.0:
        q = u - POP_U; sc.over.append(lambda img, d: pop_burst(d, xp, FL - 400, q))
        if q < 1.0: sc.word("POP! POP!", xp, 230, 120, ORANGE, q)
        sc.shake = 8 * max(0.0, 1 - q / 0.5)
    if POP_U + PAPA_LAG + 0.3 < u < DUNK_U + 0.9: sc.pophair = True
    # bouncy castle
    xc = wx_of(BOUNCE_U) - sc.scroll
    if -500 < xc < W + 500:
        sq = 0.0
        if BOUNCE_U - 0.2 < u < BOUNCE_U + 0.2: sq = 1 - abs(u - BOUNCE_U) / 0.2
        if BOUNCE_U + PAPA_LAG - 0.2 < u < BOUNCE_U + PAPA_LAG + 0.3: sq = 1 - abs(u - BOUNCE_U - PAPA_LAG) / 0.3
        sc.back.append(lambda img, d: bouncy_castle(d, xc, FL, sq))
    bu = BOUNCE_U + PAPA_LAG
    if bu < u < bu + 2.2:
        q = (u - bu) / 2.2; P.update(feet=FL - 560 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, rot=-360 * q if q < 0.6 else 0, noshadow=True)
        if q > 0.6: P.update(rot=0)
        sc.word("BOING!", PXC, 160, 130, GREEN, u - bu)
    if BOUNCE_U < u < BOUNCE_U + 0.8: sc.word("BOING!", x, 230, 100, GREEN, u - BOUNCE_U)
    # dunk tank
    xt = PXC + SPEED * (DUNK_U + 0.9) - sc.scroll
    if -500 < xt < W + 500:
        spl = clamp((u - DUNK_U - 0.9) / 1.4) if u > DUNK_U + 0.9 else 0.0
        sc.back.append(lambda img, d: dunk_tank(d, xt, FL, spl))
        if DUNK_U + 0.9 < u < DUNK_U + 2.6: sc.mid.append(lambda img, d: dunk_tank(d, xt, FL, spl, seat=False))
    if DUNK_U < u < DUNK_U + 0.9:
        q = (u - DUNK_U) / 0.9; P.update(feet=FL - 420 * math.sin(math.pi * q * 0.75) + 200 * q * q, arm=170, arm_l=-170, mouth=0.9, noshadow=True, rot=-30 * q)
    elif DUNK_U + 0.9 <= u < DUNK_U + 2.4:
        P.update(nodraw=True, x=xt)
        if u < DUNK_U + 2.2: sc.word("SPLASH!", xt, 300, 130, BLUE, u - DUNK_U - 0.9)
        q = u - DUNK_U - 0.9; sc.over.append(lambda img, d: water_drops(d, xt, FL - 330, q * 0.8, 14))
    elif DUNK_U + 2.4 <= u < DUNK_U + 3.4:
        q = (u - DUNK_U - 2.4) / 1.0; xs0 = PXC + SPEED * (DUNK_U + 0.9) - (DUNK_U + 2.4) * SPEED
        px_, py_ = arc((xs0, FL - 260), (PXC, FL), q, 380); P.update(x=px_, feet=py_, arm=170, arm_l=-170, mouth=0.9, noshadow=True)
    if u >= DUNK_U + 2.4: sc.wet = True
    # Gus tries to reach the car - and misses
    gx = 400; gkw = {}
    if 40.6 < u < 43.4:
        q = ease(clamp((u - 40.6) / 0.8)) * (1 - ease(clamp((u - 42.4) / 1.0))); gx += 300 * q
        gkw = dict(stretch=0.4 * q, lean=0.9 * q, tongue=q, look=(40, -10))
        if 41.8 < u < 43.0: sc.word("MISSED!", 1150, 260, 110, RED, u - 41.8)
    if u > 44.0: gx += 200 * clamp((u - 44) / 3)
    gus_runner(sc, gx, u, t, **gkw)
    sc.actor("star", "star", gx - 260 + 30 * math.sin(u * 2), 330 + 30 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 600, 1, 3, 120))
    if u < 3.0: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT CAR!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    x, base, tilt = chase_car(u + 2.0); car_with_frog(sc, min(x, WX + 300), base, tilt, t)
    papa_runner(sc, u); sc.wet = True; gus_runner(sc, 400, u, t)
    sc.veil = 0.55; sc.bubbles = False
    sc_img = []
    def icon(d, i, cx, cy, s):
        if i == 0: B.put(sc_img[0], "papa", 0.3 * s, cx, cy + 120 * s, arm=165, arm_l=-165)
        elif i == 1:
            L = S.gus_layer(0.22 * s, t, stretch=1.0, laugh=True); bb = L.getbbox(); L = L.crop((0, bb[1], L.width, L.height))
            sc_img[0].paste(L, (int(cx - L.width / 2), int(cy + 150 * s - L.height)), L)
        else: B.star(ImageDraw.Draw(sc_img[0]), cx, cy, 90 * s, YEL)
    def q(img, d):
        sc_img.clear(); sc_img.append(img)
        B.big_text(d, (W / 2, 120), "Who can stop the bumper car?", 90, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Papa"), ("B", "Gus's long neck"), ("C", "Little Star")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "Let's see!", 120, GREEN, pop((u - 8.0) % 1, 0.25)))

# ---------------- land: Gus grabs the antenna with his tongue ----------------
GRAB_U, LAUNCH_U, STARBONK_U, CATCH2_U = 3.0, 4.0, 9.0, 11.0
LCX = 1000
LTIP = car_tip(LCX, FL + 10, 0.8)
LGX, LGST = reach(LTIP[0], LTIP[1] + 6, 0.0, 0.6, 0.7, 0.0)
LPX, LKX = 600, 1560
def land_car(u):
    if u < GRAB_U:
        x = -300 + (LCX + 300) * (u / GRAB_U); return x, FL + 10 - abs(math.sin(u * 8)) * 16, 5 * math.sin(u * 8)
    q = u - GRAB_U; return LCX, FL + 10, 14 * math.exp(-q * 3) * math.cos(q * 14)
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.prize = False
    x, base, tilt = land_car(u)
    frog_in = u < 13.6
    car_with_frog(sc, x, base, tilt, t, star=u < LAUNCH_U, frog=frog_in)
    if not frog_in:
        if u < 14.4: fx, fy = arc(car_seat(LCX, FL + 10), (LCX - 260, FL + 5), (u - 13.6) / 0.8, 200)
        else: fx, fy = LCX - 260, FL + 5 - abs(math.sin(t * 4)) ** 4 * 40
        sc.actor("frog", "frog", fx, fy, FS, z=6, brows=2 if u < 17 else 0)
    st = 0.0; lean = 0.0; tg = 0.0
    if 1.4 < u < GRAB_U + 1.4:
        k = ease(clamp((u - 1.4) / 1.0)) * (1 - ease(clamp((u - GRAB_U - 0.6) / 0.8))); st = LGST * k; lean = 0.7 * k
        tg = 0.6 * ease(clamp((u - GRAB_U + 0.4) / 0.35)) * (1 - ease(clamp((u - GRAB_U - 0.5) / 0.3)))
    G = sc.actor("gus", "gus", LGX, FL, GS, z=2, mirror=True, stretch=st, lean=lean, wig=0.0, tongue=tg, look=(-20, 10) if u < 5 else (-10, 4),
                 arm=30, arm_l=-30, laugh=5.0 < u < 7.0 or 15.0 < u)
    if GRAB_U - 0.1 < u < GRAB_U + 1.2: sc.word("GOT IT!", LTIP[0] + 60, max(150, LTIP[1] - 140), 120, GUC, u - GRAB_U + 0.1)
    if u < 9.0: sc.actor("kid", "kid", LGX + 110, GBACK, KS - 0.1, z=1, mirror=False, arm=150, arm_l=-150, look=(-30, -10), noshadow=True)
    elif u < 9.8: kx, ky = arc((LGX + 110, GBACK), (LKX, FL), (u - 9.0) / 0.8, 200); sc.actor("kid", "kid", kx, ky, KS, z=3, mirror=False, arm=170, arm_l=-170)
    else: sc.actor("kid", "kid", LKX, hop(u, 7, 40) if 11.4 < u < 14.0 else FL, KS, z=3, mirror=False, arm=150 if u > CATCH2_U else 170, arm_l=-150 if u > CATCH2_U else -170, laugh=u > 11.4, look=(-20, -30))
    Kd = sc.A["kid"]
    px = -250 + (LPX + 250) * ease(clamp((u - 4.0) / 2.0))
    P = sc.actor("papa", "papa", px, hop(u, 9, 20) if u < 6.0 else FL, PS, z=4, mirror=True, arm=170, arm_l=-170, brows=1 if u < 10 else 0, laugh=u > 12.0, look=(20, -40))
    sc.wet = True
    if STARBONK_U < u < STARBONK_U + 1.6: P.update(brows=1, mouth=0.8, look=(0, -50)); hx, hy = papa_top(P); sc.over.append(lambda img, d: ST.dizzy(d, hx, hy - 30, t, 110, 4))
    if P.get("mouth") is None: P.pop("mouth", None)
    sc.actor("star", "star", 1760 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    # the prize star flies
    seat = car_seat(LCX, FL + 10); hx, hy = papa_top(dict(x=LPX, feet=FL, s=PS))
    kh = hand(dict(x=LKX, feet=FL, s=KS, arm=150, mirror=False))
    sp = None
    if LAUNCH_U <= u < STARBONK_U:
        q = (u - LAUNCH_U) / (STARBONK_U - LAUNCH_U)
        if q < 0.25: sp = arc((seat[0] + 60, seat[1] - 110), (850, 120), q / 0.25, 0)
        else: z = (q - 0.25) / 0.75; sp = (850 + (hx - 850) * z + 60 * math.sin(z * 9), 120 + (hy - 40 - 120) * z)
    elif STARBONK_U <= u < CATCH2_U: sp = arc((hx, hy - 40), (kh[0] + 20, kh[1] - 60), (u - STARBONK_U) / (CATCH2_U - STARBONK_U), 380)
    elif u >= CATCH2_U: sp = (kh[0] + 20, kh[1] - 60 - (abs(math.sin(u * 7)) * 40 if 11.4 < u < 14 else 0)); sc.kidstar = False
    if sp: sc.over.append(lambda img, d: star_prize(d, sp[0], sp[1], 64, t, u * 3 if u < CATCH2_U else 0.2 * math.sin(t * 3)))
    if LAUNCH_U < u < LAUNCH_U + 1.0: sc.word("WHEEE!", 850, 260, 100, PURP, u - LAUNCH_U)
    if STARBONK_U < u < STARBONK_U + 0.9: sc.word("BONK!", hx + 230, hy - 40, 110, RED, u - STARBONK_U)
    if CATCH2_U < u < CATCH2_U + 1.2: sc.word("CAUGHT IT!", LKX - 80, 200, 110, GREEN, u - CATCH2_U)
    if 15.0 < u: sc.over.append(lambda img, d: [heart(d, LGX - 120 + 90 * k, 160 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 2.0: sc.ui.append(lambda img, d: S.banner(d, W, "GRAB IT, GUS!", u + 0.4, RED, y=300))

@v
def V_prize(sc):
    u, t = sc.u, sc.t; cast(sc); sc.prize = False; sc.wet = u < 3.0
    Kd = sc.A["kid"]; St = sc.A["star"]; St.update(x=800, feet=330)
    sc.under.append(lambda img, d: bumper_car(d, 1180, FL + 10, 0.8, 0, t, spark=False))
    sc.A["frog"].update(x=1180, feet=car_seat(1180, FL + 10)[1] + 10, noshadow=True, z=6)
    kh = hand(dict(Kd, arm=150, arm_l=-150))
    if u < 1.6: sp = (kh[0] + 20, kh[1] - 60); Kd.update(arm=150, arm_l=-150)
    elif u < 2.4: sp = arc((kh[0] + 20, kh[1] - 60), (930, 300), (u - 1.6) / 0.8, 200)
    else: sp = (930 + 20 * math.sin(t * 2), 300 + 16 * math.sin(t * 3))
    sc.over.append(lambda img, d: star_prize(d, sp[0], sp[1], 64, t, 0.3 * math.sin(t * 2)))
    if u > 2.4:
        St.update(x=800 + 20 * math.sin(t * 2 + 1), feet=330 + 16 * math.sin(t * 3 + 1), rot=0.3 * math.sin(t * 4))
        sc.over.append(lambda img, d: [B.star(d, 860 + 160 * math.cos(t * 2 + k * 1.26), 280 + 100 * math.sin(t * 2 + k * 1.26), 14 + 6 * abs(math.sin(t * 5 + k)), YEL) for k in range(5)])
        for nm in ("kid", "papa"): sc.A[nm].update(laugh=True, arm=160, arm_l=-160)
    if 2.4 < u < 4.0: sc.word("TWO STARS!", 960, 160, 120, YEL, u - 2.4)
    if 9.0 < u < 12.0:
        k = ease(clamp((u - 9.0) / 0.6)) * (1 - ease(clamp((u - 11.4) / 0.6))); sc.A["gus"].update(stretch=k, arm=160, look=(-40, -20))

# ---------------- Ferris wheel at sunset ----------------
FCX, FCY, FR = 760, 470, 360
FW_T = (12.0, 13.2, 14.4, 15.6, 16.8)
FW_P = [(1720, 170, RED), (1560, 360, BLUE), (1800, 420, PURP), (260, 170, GREEN), (520, 110, ORANGE)]
def wheel_rot(u): return 1.5 * math.pi + 0.35 - 1.3 * (1 - ease(clamp(u / 5.0))) + 0.02 * u
@v
def V_ferris(sc):
    u, t = sc.u, sc.t; sc.bg = "sun"; sc.prize = False; sc.booth = None
    rot = wheel_rot(u)
    def wheel(img, d):
        gp = ferris_wheel(d, FCX, FCY, FR, rot, 8)
        gx, gy = gp[0]; gs = FR / 260.0
        B.put(img, "papa", 0.24, gx - 22 * gs, gy + 70 * gs, mirror=True, arm=150, arm_l=-150, laugh=u > 9.0)
        B.put(img, "kid", 0.2, gx + 26 * gs, gy + 66 * gs, mirror=True, arm=170, arm_l=-170, laugh=True, look=(20, -10))
        d = ImageDraw.Draw(img); c = RC[0]
        d.pieslice([gx - 46 * gs, gy + 10 * gs, gx + 46 * gs, gy + 100 * gs], 0, 180, fill=c, outline=OUTL, width=4)
        d.rectangle([gx - 46 * gs, gy + 30 * gs, gx + 46 * gs, gy + 56 * gs], fill=c, outline=OUTL, width=3)
        sc.gond = (gx, gy)
    sc.back.append(wheel)
    gx0, gy0 = FCX + FR * math.cos(rot), FCY + FR * math.sin(rot)
    st = ease(clamp((u - 3.6) / 1.2))
    G = sc.actor("gus", "gus", 1330, FL, GS, z=2, mirror=True, stretch=st, lean=0.3 * st, wig=0.3, look=(-30, -10), arm=150 if 4.4 < u < 7 else 30, arm_l=-30, laugh=u > 8.0)
    sc.actor("frog", "frog", 1600, FL + 5 - abs(math.sin(t * 4)) ** 4 * 60, FS, z=3)
    sc.actor("star", "star", 1100 + 60 * math.sin(t * 0.7), 300 + 20 * math.sin(t * 1.5), 50, z=4, rot=0.2 * math.sin(t * 2))
    sc.over.append(lambda img, d: star_prize(d, 1220 + 40 * math.sin(t * 0.7 + 1), 380 + 20 * math.sin(t * 1.3), 40, t, 0.2 * math.sin(t * 2)))
    # invisible speakers at the gondola so their bubbles point there
    sc.actor("papa", "papa", gx0 - 40, gy0 + 260, PS * 0.4, z=0, nodraw=True)
    sc.actor("kid", "kid", gx0 + 40, gy0 + 224, KS * 0.4, z=0, nodraw=True)
    if 4.6 < u < 7.0: sc.word("HI!", gx0 + 200, gy0 - 40, 100, GUC, u - 4.6)
    for k, st_ in enumerate(FW_T):
        x, y, c = FW_P[k]; sc.over.append(lambda img, d, x=x, y=y, c=c, st_=st_: firework(d, x, y, u - st_, c))
    if u > 17.5:
        for k in range(3):
            x, y, c = FW_P[k]; st_ = 17.5 + k * 0.6; sc.over.append(lambda img, d, x=x, y=y, c=c, st_=st_: firework(d, x - 200, y + 40, (u - st_) % 2.4, c))
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "UP, UP, UP!", u + 0.4, GUC, y=300))
    cz = ease(clamp((u - 1.0) / 2.0)) * (1 - ease(clamp((u - 10.0) / 2.0)))
    if cz > 0.01: sc.cam = (1 + 0.25 * cz, 960 + (gx0 + 200 - 960) * cz * 0.5, 540 + (gy0 + 200 - 540) * cz * 0.5)

@v
def V_party(sc):
    t, u = sc.t, sc.u; sc.bg = "sun"; sc.booth = None; cast(sc); sc.prize = False
    L = K.line_at(L3, t); li = L["li"] if L is not None else -1; b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    sc.under.append(lambda img, d: bunting(d, 500, 1500, 100, 11))
    for nm, x in (("kid", 260), ("papa", 640), ("gus", 1660)):
        a_ = sc.A[nm]; a_.update(x=x, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 40, laugh=True)
        if nm != "gus": a_.update(tilt=8 * sw)
    if L is not None and li in (1, 3, 7):
        q = (t - L["t0"]) / (L["t1"] - L["t0"]); sc.A["gus"].update(stretch=math.sin(math.pi * clamp(q)))
    sc.A["frog"].update(x=920, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.over.append(lambda img, d: star_prize(d, W / 2 + 300 * math.sin(t * 0.8 + 0.8), 330 + 20 * math.sin(t * 2), 44, t, ph * 0.5))
    if u > 2.0:
        k = int((u - 2.0) / 2.4); tt = (u - 2.0) - k * 2.4; x, y, c = FW_P[k % 5]
        sc.over.append(lambda img, d: firework(d, x, y, tt, c))
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 50, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "FUN FAIR PARTY!", u + 0.4, RED, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; sc.bg = "sun"; sc.booth = None; cast(sc); sc.prize = False
    sc.under.append(lambda img, d: bunting(d, 500, 1500, 100, 11))
    sc.A["gus"].update(x=1660); sc.A["papa"].update(x=640); sc.A["kid"].update(x=260); sc.A["frog"].update(x=920)
    for nm in ("papa", "kid", "gus"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Gus will be back! UP, UP, UP!", 80, GUC, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["gus"].update(stretch=math.sin(math.pi * (u - 9.0) / 2.0))

# ---------------- render ----------------
TESTX = 1150
def pop_hair(d, a, t):
    hx, hy = papa_top(a)
    for k in range(11):
        ang = math.pi + k * math.pi / 10; popcorn(d, hx + 95 * math.cos(ang), hy + 70 + 60 * math.sin(ang) + 2 * math.sin(t * 6 + k), 17, k)
def wet_drips(d, a, t):
    hx, hy = papa_top(a)
    for k in range(6):
        q = (t * 1.4 + k / 6) % 1.0; x = hx - 130 + 52 * k; y = hy + 120 + 380 * q
        d.ellipse([x - 7, y - 10, x + 7, y + 10], fill=(90, 170, 240), outline=(40, 110, 200))
    for (dx, dy) in ((-60, 60), (60, 70), (0, 40)): d.ellipse([hx + dx - 9, hy + dy - 12, hx + dx + 9, hy + dy + 12], fill=(120, 190, 250))

def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = te = TL[beat] + u
    sc.bg = "fair"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.booth = "ring"; sc.rings = None; sc.prize = True; sc.puck = 0.0; sc.ding = 0.0; sc.fluff = 0.0; sc.knob = 0.0; sc.pond_t = t
    sc.gusrings = 0; sc.frogring = False; sc.papacrown = False; sc.pink = False; sc.pophair = False; sc.wet = False
    sc.nosock = False; sc.sockhat = False; sc.frog_duck = False; sc.kidstar = False
    V[beat](sc)
    if sc.rings is None: sc.rings = [(i, RC[i % 6]) for i in range(10)] if te >= RING_T[-1] else []
    if sc.bg == "fair": img = FAIR.copy()
    elif sc.bg == "sun": img = FAIR_SUN.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    if sc.bg == "fair" and sc.booth:
        if sc.booth == "ring":
            booth(d, t, sc.rings, sc.prize)
            if sc.ding > 0: S.ring(d, BOOTHX + 250, 400, 110 + 30 * sc.ding, YEL, 10)
        elif sc.booth == "tester": tester(d, TESTX, FL, sc.puck, sc.ding)
        elif sc.booth == "candy": candy_cart(d, CANDYX, FL, sc.fluff, t, sc.knob)
        elif sc.booth == "pond":
            duck_pond(d, sc.pond_t, 5, False, FROG_DUCK if sc.frog_duck else None)
            if sc.frog_duck:
                dx, dy, _ = duck_pos(FROG_DUCK, sc.pond_t, 5); K.frog(img, dx, dy + 30, FS * 0.9); d = ImageDraw.Draw(img)
            duck_pond(d, sc.pond_t, 5, True)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and not a.get("nodraw") and not a.get("noshadow"):
            ST.shadow(d, a, FL + 4, (150, 120, 80))
    for a in acts:
        if a.get("nodraw"): continue
        if a["kind"] == "papa" and sc.pink: pink_back(d, a, t)
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            x, y = papa_top(a)
            if sc.papacrown: ring(d, x, y + 60, RC[3], 80, 0.36, 13)
            if sc.sockhat: sock(d, x - 10, y + 10, 1.1, 0.5 + 0.1 * math.sin(t * 3))
            if sc.pophair: pop_hair(d, a, t)
            if sc.pink: pink_papa(d, a, t)
            if sc.wet: wet_drips(d, a, t)
        if a["kind"] == "gus":
            if not sc.nosock and te >= TL["meet"] + 4.0: horn_sock(d, a, t)
            for k, (kx, ky) in enumerate(horns(a, t)[:sc.gusrings]): ring(d, kx, ky + 26, RC[k], 40, 0.42, 11)
        if a["kind"] == "frog" and sc.frogring: ring(d, a["x"], a["feet"] - 30, RC[2], 70, 0.4, 12)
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
                if who == "papa" and (sc.papacrown or sc.sockhat or sc.pink or sc.pophair): hy -= 80
                if who == "gus" and a_["x"] > W + 100: hx = W - 200
                if a_["x"] > W + 100 and who != "gus": hx = W - 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 960, 520
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "PINK PAPA!", PINK)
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
def _glow_bg(c0, c1, cx, cy):
    img = B.gradient(W, H, c0, c1).convert("RGB")
    rays = B.rays(W, H, (255, 255, 255), (255, 235, 245), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 1100, cy - 900, cx + 1100, cy + 900], fill=140)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(160))); return img
def _ground(d, y, c1=(120, 200, 95)):
    d.rectangle([0, y, W, H], fill=c1); d.line([(0, y), (W, y)], fill=OUTL, width=6)
def _gus(s, **kw): return S.gus_layer(s, 0.3, **kw).transpose(Image.FLIP_LEFT_RIGHT)

def thumb_a(path):
    """PINK PAPA! - the cotton-candy machine explodes, Papa is a giant pink fluff ball, Gus licks, Barsy laughs."""
    img = _glow_bg((255, 160, 210), (255, 235, 245), 900, 420); d = ImageDraw.Draw(img)
    _ground(d, 960, (255, 200, 225))
    candy_cart(d, 330, 1060, 1.0, 0.3, 1.0)
    for k in range(9): pink_fluff(d, 330 + 210 * math.cos(k * 0.8) * (1 + 0.1 * k), 560 - 40 * k + 50 * math.sin(k), 60 + 10 * (k % 3), 0.3, 30 + k)
    P = dict(x=940, feet=1180, s=1.0)
    pink_back(d, P, 0.3)
    _stick(img, B.char_layer("papa", 1.0, mirror=True, mouth=1.0, brows=1, arm=160, arm_l=-160, look=(10, -20)), 940, 1180, 14); d = ImageDraw.Draw(img)
    pink_papa(d, P, 0.3)
    gL = _gus(0.85, stretch=0.55, laugh=True, arm=160, arm_l=-30, lean=0.3, tongue=0.6); _stick(img, gL, 1640, 1300, 14); d = ImageDraw.Draw(img)
    horn_sock(d, dict(x=1640, feet=1300, s=0.85, stretch=0.55, mirror=True, wig=1.0, lean=0.3), 0.3)
    _stick(img, B.char_layer("kid", 0.56, mirror=True, laugh=True, arm=170, arm_l=-170), 1280, 1120, 12, rot=-6); d = ImageDraw.Draw(img)
    S.frog_sticker(img, 600, 1000, 0.5, -10); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["PINK", "PAPA!"], 400, 30, [160, 185], [(255, 255, 255), (255, 80, 170)])
    B.bubble(d, 1700, 90, "YUM!", PURP, 1.3)
    return S.thumb_save(img, path)

def thumb_b(path):
    """RING TOSS?! - rings fly everywhere: on Gus's horns, around Froggy, a crown on Papa."""
    img = _glow_bg((255, 210, 120), (255, 245, 215), 960, 420); d = ImageDraw.Draw(img)
    _ground(d, 960)
    for k in range(10): bottle(d, 760 + 110 * (k % 5), 960 - 10, ((120, 200, 140), (120, 180, 235), (255, 200, 120), (235, 150, 200))[k % 4]) if k < 5 else None
    P = dict(x=820, feet=1200, s=1.0)
    _stick(img, B.char_layer("papa", 1.0, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-60, look=(10, -40)), 820, 1200, 14); d = ImageDraw.Draw(img)
    x, y = papa_top(P); ring(d, x, y + 70, RC[3], 110, 0.36, 16)
    G = dict(x=1620, feet=1300, s=0.85, stretch=0.6, mirror=True, wig=1.0, lean=0.0)
    gL = _gus(0.85, stretch=0.6, laugh=True, arm=160, arm_l=-160); _stick(img, gL, 1620, 1300, 14); d = ImageDraw.Draw(img)
    for k, (kx, ky) in enumerate(horns(G, 0.3)): ring(d, kx, ky + 30, RC[k], 56, 0.42, 14)
    S.frog_sticker(img, 330, 1010, 0.62, -8); d = ImageDraw.Draw(img); ring(d, 330, 900, RC[2], 110, 0.4, 16)
    for k, (rx, ry, rr) in enumerate(((1200, 300, 60), (560, 420, 54), (1380, 560, 50), (1000, 180, 46))): ring(d, rx, ry, RC[(k + 3) % 6], rr, 0.45 + 0.2 * k, 14)
    S.thumb_words(d, ["RING", "TOSS?!"], 400, 30, [160, 185], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1700, 90, "OOPS!", RED, 1.3)
    return S.thumb_save(img, path)

def thumb_c(path):
    """RUNAWAY CAR! - Froggy zooms off in a bumper car with the big star, Papa chases, Gus runs with Barsy."""
    img = _glow_bg((140, 205, 255), (225, 245, 255), 1100, 420); d = ImageDraw.Draw(img)
    _ground(d, 940)
    for k in range(5): d.line([(1650 + 40 * k, 420 + 110 * k), (1860 + 40 * k, 420 + 110 * k)], fill=(255, 255, 255), width=16)
    bumper_car(d, 1300, 1000, 1.5, -10, 0.3)
    S.frog_sticker(img, 1310, 760, 0.66, 10); d = ImageDraw.Draw(img)
    star_prize(d, 1470, 520, 120, 0.3, 0.3)
    _stick(img, B.char_layer("papa", 0.8, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170, tilt=6), 780, 1150, 14); d = ImageDraw.Draw(img)
    pop_hair(d, dict(x=780, feet=1150, s=0.8), 0.3)
    gL = S.gus_layer(0.72, 0.2, run=1.0, mouth=1.0, arm=60, arm_l=-60, stretch=0.3, lean=0.6); _stick(img, gL, 320, 1150, 14); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.42, mirror=True, mouth=1.0, arm=170, arm_l=-170), 230, 900, 12, rot=6); d = ImageDraw.Draw(img)
    for k in range(10): popcorn(d, 900 + 90 * math.cos(k) * 4, 300 + 60 * math.sin(k * 2), 26, k)
    S.thumb_words(d, ["RUNAWAY", "CAR!"], 430, 30, [140, 175], [(255, 255, 255), (60, 130, 235)])
    B.bubble(d, 1680, 90, "BEEP BEEP!", RED, 1.1)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_a(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_fun_fair", (W, H))
