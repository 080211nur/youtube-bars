"""Papa's Toy Clean-Up Mix-Up! - 16:9 story cartoon, ~8:02 (2026-12-20, second long video of the day).
ZIGGY THE ZEBRA comes back (zig-zag... ZOOM! he cleans super fast).
Setting: HOME - a sunny American PLAYROOM full of toys (toy box, toy shelf with picture bins, window, door, rug) and a
scrolling chase through the house (hallway, kitchen, laundry room).
Story: the playroom is a MESS -> "Clean-up time!" -> PLAN: pick up / toy box / shelf / clean floor = CLEAN! -> ding-dong:
ZIGGY zooms in and picks up 3 toys in a blink -> SONG 1 "Clean-Up Zoom" -> Ziggy zooms 5 blocks into the box -> TRY 1 the
vacuum: too strong, the bag goes PUFF = DUSTY PAPA (ACHOO!) -> TRY 2 toss them in: the ball bounces back BONK, the rings
rain down = RING PAPA (a rainbow hat) -> call & response (PICK UP! PUT IN! CLEAN!) -> which one is the REAL Froggy? (two
plush frogs + Froggy) -> TRY 3 stuff EVERYTHING in the toy box and sit on the lid... BOING! toys rain down = TOY PAPA
(hook) -> sub BONK -> TRY 4 a toy skateboard: WHOA, Papa rides around the room into the plush pile = BUNNY HAT -> sad ->
Ziggy: ONE toy at a time / SORT by color / BOXES with pictures / TOGETHER! -> SONG 2 "Ten Little Toys" -> TWIST: Froggy
hops on the wind-up truck and it zooms out of the door -> CHASE through the house (laundry basket HOP, clothesline DUCK,
soapy floor SLIDE, door BONK + sock hat; Ziggy "Zig-zag... ZOOM!") -> QUIZ "Where do the blocks go?" -> Ziggy grabs the
truck, Froggy lands in the towels -> the room clean together, TA-DA -> robot dance -> reprise party -> outro.
Hook (first 5 s): TOY PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
ZX, ZS = 1500, 0.4
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); TEAL = (20, 150, 145); PINK = (240, 100, 160); BROWN = (150, 95, 55); GOLD = (255, 200, 40)
ZIG = (95, 165, 20); LIME = (120, 205, 35); WOOD = (175, 115, 65); WOOD2 = (140, 88, 48); DUST = (150, 150, 160)
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]

mel = S.mel
SONG1 = [
    mel("Toys are here and toys are there,", "C5 C5 E5 E5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Blocks and balls are ev ~ery ~where!", "D5 D5 F5 F5 E5 D5 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Pick them up and put a ~way,", "E5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Zig ~gy zooms to help to ~day!", "F5 E5 D5 E5 F5 G5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Ted ~dy bear goes on the shelf,", "A5 A5 G5 F5 E5 F5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Blocks go in the box them ~self!", "G5 G5 F5 E5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("One, two, three, the floor is clean,", "C5 D5 E5 C5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Clean ~est room you've ev ~er seen!", "E5 E5 D5 D5 G4 B4 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, toys go in the box,", "G5 G5 E5 E5 C5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, cars and build ~ing blocks!", "F5 F5 D5 D5 B4 C5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, balls are put a ~way,", "E5 E5 G5 G5 C6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Zig ~gy zig ~zags, hip hoo ~ray!", "G5 A5 G5 F5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, the books go back,", "A5 A5 F5 F5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten up on the rack!", "D5 E5 F5 G5 A5 B5 C6", ".5 .5 .5 .5 1 1 4"),
    mel("Ten lit ~tle toys, one, two, three,", "C6 A5 G5 E5 F5 D5 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Clean and tid ~y, look at me!", "C5 E5 G5 E5 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Clean ~up time with Zig ~gy, yay!", "E5 E5 D5 D5 G4 B4 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 108, 112, 120
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 15.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 21.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 17.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 17.0), ("chase", 47.0),
         ("quiz", 15.0), ("land", 18.0), ("clean", 18.0), ("robot", 14.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
STUFF_U, SIT_U, BURST_U, ZIG3_U, OFF_U = 1.4, 4.4, 7.6, 13.0, 14.6          # try3
HOOK_BEAT, HOOK_U = "try3", BURST_U + 1.3
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Uh-oh! Look at this mess!"), ("open", 3.6, "papa", "Clean-up time!"), ("open", 6.4, "kid", "So many toys!"),
    ("open", 9.2, "papa", "Easy! I'm super fast!"),
    ("plan", 0.6, "papa", "First, we pick up..."), ("plan", 4.4, "kid", "...then put them away!"), ("plan", 8.4, "star", "A clean room!"),
    ("meet", 0.8, "kid", "Ding-dong! Who's there?"), ("meet", 4.6, "ziggy", "Zig-zag... ZOOM!"),
    ("meet", 7.4, "ziggy", "Hi! I came to help!"), ("meet", 10.6, "kid", "Ziggy! You're so fast!"),
    ("count", 0.6, "ziggy", "Watch the blocks! ZOOM!"), ("count", 9.0, "kid", "FIVE blocks!"),
    ("try1", 0.6, "papa", "The vacuum! VROOM!"), ("try1", 5.2, "kid", "Papa, it's too strong!"), ("try1", 9.4, "papa", "Cough! Cough!"),
    ("try1", 11.6, "ziggy", "A DUSTY PAPA!"), ("try1", 16.2, "kid", "Bless you, Papa!"), ("try1", 18.4, "papa", "I meant to do that!"),
    ("try2", 0.6, "papa", "I'll toss them in!"), ("try2", 4.0, "kid", "Ouch! It came back!"), ("try2", 5.0, "papa", "Now the rings!"),
    ("try2", 11.4, "kid", "Papa is a rainbow!"), ("try2", 13.6, "ziggy", "A RING PAPA!"), ("try2", 16.6, "papa", "My rainbow hat!"),
    ("callresp", 0.6, "ziggy", "Clean with us!"), ("callresp", 4.6, "ziggy", "Now PUT IN!"), ("callresp", 8.6, "kid", "And CLEAN!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "ziggy", "He's with the toy frogs!"), ("froggy", 7.0, "ziggy", "Which one is REAL?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! It's me!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.4, "papa", "Everything in the box!"), ("try3", 4.0, "kid", "Papa, it's too full!"), ("try3", 5.4, "papa", "I'll sit on it!"),
    ("try3", 10.0, "kid", "Papa is a TOY PILE!"), ("try3", 12.4, "ziggy", "Zig-zag... I got it!"), ("try3", 15.6, "papa", "Phew! Thank you!"), ("try3", 18.6, "kid", "Teddy hat!"),
    ("try4", 0.6, "papa", "Now I'll clean the floor!"), ("try4", 2.6, "kid", "Papa, the skateboard!"), ("try4", 10.0, "kid", "A bunny hat!"),
    ("try4", 12.4, "ziggy", "Papa is fast like me!"), ("try4", 15.4, "papa", "Wheee... ouch!"),
    ("sad", 1.0, "papa", "Cleaning is too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "ziggy", "I know clean-up tricks!"), ("lesson", 3.6, "ziggy", "One at a time, sort them..."), ("lesson", 7.2, "ziggy", "...boxes with pictures!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "ziggy", "Let's count toys!"),
    ("twist", 0.6, "kid", "Almost done!"), ("twist", 2.6, "frog", "Ribbit! Truck ride!"), ("twist", 5.6, "kid", "Froggy! The truck!"),
    ("twist", 8.6, "papa", "It's driving away!"), ("twist", 11.6, "ziggy", "I'm the fastest!"), ("twist", 13.8, "ziggy", "Follow me!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "ziggy", "A basket! HOP!"), ("chase", 12.4, "kid", "Socks!"),
    ("chase", 16.6, "ziggy", "DUCK!"), ("chase", 22.0, "kid", "Soapy floor! Uh-oh!"), ("chase", 27.4, "papa", "Slippy!"),
    ("chase", 31.4, "ziggy", "The door! Look out!"), ("chase", 36.6, "papa", "A sock hat!"), ("chase", 39.4, "ziggy", "Zig-zag... ZOOM!"),
    ("chase", 44.0, "kid", "There it is!"),
    ("land", 0.8, "kid", "Go, Ziggy, go!"), ("land", 2.4, "ziggy", "Got the truck!"), ("land", 5.8, "frog", "Ribbit! Towel jump!"),
    ("land", 10.8, "papa", "Hooray for Ziggy!"), ("land", 14.2, "kid", "Thank you, Ziggy!"),
    ("clean", 0.6, "ziggy", "Now, all together!"), ("clean", 4.0, "kid", "I'll do the blocks!"), ("clean", 9.0, "papa", "I'll do the balls!"),
    ("clean", 13.4, "kid", "The room is CLEAN!"),
    ("robot", 1.8, "papa", "Robot dance! Beep boop!"), ("robot", 5.0, "kid", "Beep boop!"), ("robot", 9.2, "ziggy", "Zig-zag robot!"),
]
DLGT = ST.dialogue_times(TL, DLG)
def _clip(D):
    D = [list(x) for x in D]
    for i, a in enumerate(D):
        for b in D[i + 1:]:
            if b[0] < a[1] and a[4] == b[4] and a[2] != b[2]: a[1] = b[0] - 0.05
    return [tuple(x) for x in D]
DLGT = _clip(DLGT)

# ---------------- toys ----------------
def heart(d, x, y, r, col=RED):
    d.ellipse([x - r, y - r, x, y], fill=col, outline=OUTL, width=3); d.ellipse([x, y - r, x + r, y], fill=col, outline=OUTL, width=3)
    d.polygon([(x - r + 2, y - r * 0.35), (x + r - 2, y - r * 0.35), (x, y + r * 0.9)], fill=col)

def block(d, x, y, s=1.0, col=RED, letter="A", rot=0.0):
    """y = bottom."""
    r = 40 * s; ca, sa = math.cos(rot), math.sin(rot); cy = y - r
    pts = [(x + (px * ca - py * sa), cy + (px * sa + py * ca)) for px, py in ((-r, -r), (r, -r), (r, r), (-r, r))]
    d.polygon(pts, fill=col, outline=OUTL); d.line(pts + [pts[0]], fill=OUTL, width=max(2, int(5 * s)))
    B.big_text(d, (x, cy), letter, int(46 * s), (255, 255, 255), 1.0)

def ball(d, x, y, r=40, col=RED, rot=0.0):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=OUTL, width=max(2, int(r / 8)))
    a = rot; d.arc([x - r, y - r * 0.4, x + r, y + r * 0.4], 0 + math.degrees(a), 180 + math.degrees(a), fill=(255, 255, 255), width=max(2, int(r / 5)))
    d.ellipse([x - r * 0.5, y - r * 0.7, x - r * 0.2, y - r * 0.4], fill=(255, 255, 255))

def teddy(d, x, base, s=1.0, col=(185, 125, 70)):
    def E(cx, cy, r, c=col): d.ellipse([x + (cx - r) * s, base + (cy - r) * s, x + (cx + r) * s, base + (cy + r) * s], fill=c, outline=OUTL, width=max(2, int(4 * s)))
    E(-40, -30, 26); E(40, -30, 26); E(0, -70, 56); E(-58, -84, 18); E(58, -84, 18)
    E(-50, -175, 26); E(50, -175, 26); E(0, -140, 62); E(0, -122, 24, (240, 205, 160))
    d.ellipse([x - 24 * s, base - 158 * s, x - 12 * s, base - 146 * s], fill=OUTL); d.ellipse([x + 12 * s, base - 158 * s, x + 24 * s, base - 146 * s], fill=OUTL)
    d.ellipse([x - 8 * s, base - 132 * s, x + 8 * s, base - 120 * s], fill=OUTL)
    d.polygon([(x - 22 * s, base - 88 * s), (x, base - 78 * s), (x + 22 * s, base - 88 * s), (x + 22 * s, base - 70 * s), (x, base - 80 * s), (x - 22 * s, base - 70 * s)], fill=RED, outline=OUTL)

def bunny(d, x, base, s=1.0, col=(250, 220, 235)):
    def E(cx, cy, rx, ry): d.ellipse([x + (cx - rx) * s, base + (cy - ry) * s, x + (cx + rx) * s, base + (cy + ry) * s], fill=col, outline=OUTL, width=max(2, int(4 * s)))
    E(-22, -190, 16, 50); E(22, -190, 16, 50); E(0, -60, 52, 58); E(0, -130, 52, 46)
    d.ellipse([x - 22 * s, base - 140 * s, x - 10 * s, base - 128 * s], fill=OUTL); d.ellipse([x + 10 * s, base - 140 * s, x + 22 * s, base - 128 * s], fill=OUTL)
    d.ellipse([x - 7 * s, base - 120 * s, x + 7 * s, base - 110 * s], fill=PINK)

def car(d, x, base, s=1.0, col=BLUE):
    d.rounded_rectangle([x - 70 * s, base - 70 * s, x + 70 * s, base - 22 * s], radius=int(14 * s), fill=col, outline=OUTL, width=max(2, int(5 * s)))
    d.rounded_rectangle([x - 36 * s, base - 108 * s, x + 30 * s, base - 66 * s], radius=int(12 * s), fill=(200, 230, 255), outline=OUTL, width=max(2, int(5 * s)))
    for sx in (-40, 40): d.ellipse([x + (sx - 20) * s, base - 42 * s, x + (sx + 20) * s, base - 2 * s], fill=OUTL); d.ellipse([x + (sx - 8) * s, base - 30 * s, x + (sx + 8) * s, base - 14 * s], fill=(200, 200, 200))

def rings(d, x, base, s=1.0, n=5):
    cols = [RED, ORANGE, YEL, GREEN, BLUE, PURP]
    d.rectangle([x - 8 * s, base - (40 + 34 * n) * s, x + 8 * s, base], fill=WOOD, outline=OUTL, width=2)
    for k in range(n):
        w = (64 - 8 * k) * s; y = base - 20 * s - 34 * k * s
        d.ellipse([x - w, y - 18 * s, x + w, y + 18 * s], fill=cols[k], outline=OUTL, width=max(2, int(4 * s)))
    d.ellipse([x - 16 * s, base - (52 + 34 * n) * s, x + 16 * s, base - (20 + 34 * n) * s], fill=RED, outline=OUTL, width=2)

def ring(d, x, y, w, col, s=1.0):
    d.ellipse([x - w, y - 22 * s, x + w, y + 22 * s], outline=OUTL, width=max(10, int(34 * s)))
    d.ellipse([x - w + 3, y - 22 * s + 3, x + w - 3, y + 22 * s - 3], outline=col, width=max(6, int(26 * s)))

def duck(d, x, y, s=1.0, col=YEL):
    d.ellipse([x - 50 * s, y - 24 * s, x + 50 * s, y + 30 * s], fill=col, outline=OUTL, width=max(2, int(4 * s)))
    d.ellipse([x + 4 * s, y - 72 * s, x + 60 * s, y - 16 * s], fill=col, outline=OUTL, width=max(2, int(4 * s)))
    d.polygon([(x + 56 * s, y - 48 * s), (x + 88 * s, y - 40 * s), (x + 56 * s, y - 32 * s)], fill=ORANGE, outline=OUTL)
    d.ellipse([x + 30 * s, y - 56 * s, x + 42 * s, y - 44 * s], fill=OUTL)

def toy_box(d, x, base, s=1.0, lid=0.0, shake=0.0):
    """lid 0 closed .. 1 wide open (flipped up behind)."""
    w, h = 170 * s, 200 * s; x += shake
    if lid > 0.02:
        a = lid * 1.9; lx0, ly0 = x - w, base - h
        pts = [(lx0, ly0), (x + w, ly0), (x + w, ly0 - 50 * s * math.sin(a) - 30 * s), (lx0, ly0 - 50 * s * math.sin(a) - 30 * s)]
        lh = 60 * s * math.sin(a) + 10
        d.polygon([(lx0, ly0), (x + w, ly0), (x + w + 10, ly0 - lh * 2.2), (lx0 - 10, ly0 - lh * 2.2)], fill=(90, 160, 220), outline=OUTL)
    d.rectangle([x - w, base - h, x + w, base], fill=(120, 190, 240), outline=OUTL, width=max(3, int(7 * s)))
    d.rectangle([x - w, base - h, x + w, base - h + 34 * s], fill=(90, 160, 220), outline=OUTL, width=max(3, int(5 * s)))
    for k in range(3): B.star(d, x - 90 * s + 90 * k * s, base - 80 * s, 26 * s, [YEL, PINK, (255, 255, 255)][k])
    B.big_text(d, (x, base - 150 * s), "TOYS", int(52 * s), RED, 1.0)
    if lid <= 0.02: d.rectangle([x - w - 10, base - h - 26 * s, x + w + 10, base - h + 4], fill=(90, 160, 220), outline=OUTL, width=max(3, int(6 * s)))

def vacuum(d, x, base, s=1.0, t=0.0, on=False, nx=None, ny=None, bag=1.0):
    """canister vacuum at x with a hose to the nozzle (nx, ny)."""
    j = (2 * math.sin(t * 60)) if on else 0
    r = 70 * s * bag; cy = base - 80 * s + j
    d.ellipse([x - 120 * s, cy - r, x + 120 * s, cy + r * 0.9], fill=(230, 70, 90), outline=OUTL, width=max(3, int(6 * s)))
    d.ellipse([x - 60 * s, cy - r * 0.8, x + 40 * s, cy - r * 0.3], fill=(255, 150, 160))
    for sx in (-80, 80): d.ellipse([x + (sx - 22) * s, base - 44 * s, x + (sx + 22) * s, base], fill=OUTL)
    if nx is not None:
        pts = [(x + 100 * s, cy - 30 * s)]
        for k in range(1, 8):
            q = k / 7; pts.append((x + 100 * s + (nx - x - 100 * s) * q, cy - 30 * s + (ny - cy + 30 * s) * q - 120 * math.sin(math.pi * q) + 8 * math.sin(t * 20 + k) * on))
        d.line(pts, fill=OUTL, width=max(8, int(26 * s)), joint="curve"); d.line(pts, fill=(120, 120, 135), width=max(5, int(16 * s)), joint="curve")
        d.polygon([(nx - 60 * s, ny + 20 * s), (nx + 60 * s, ny + 20 * s), (nx + 40 * s, ny - 6 * s), (nx - 40 * s, ny - 6 * s)], fill=(90, 90, 105), outline=OUTL)

def skateboard(d, x, y, s=1.0, rot=0.0, col=ORANGE):
    ca, sa = math.cos(rot), math.sin(rot)
    def R(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    pts = [R(-120, -10), R(120, -10), R(140, -26), R(150, -6), R(130, 8), R(-130, 8), R(-150, -6), R(-140, -26)]
    d.polygon(pts, fill=col, outline=OUTL); d.line(pts + [pts[0]], fill=OUTL, width=max(3, int(5 * s)))
    for px in (-80, 80):
        c = R(px, 26); d.ellipse([c[0] - 18 * s, c[1] - 18 * s, c[0] + 18 * s, c[1] + 18 * s], fill=YEL, outline=OUTL, width=3)

def truck(d, x, base, s=1.0, t=0.0, key=0.0):
    d.rounded_rectangle([x - 110 * s, base - 110 * s, x + 30 * s, base - 30 * s], radius=int(10 * s), fill=YEL, outline=OUTL, width=max(3, int(6 * s)))
    d.rounded_rectangle([x + 20 * s, base - 140 * s, x + 110 * s, base - 30 * s], radius=int(16 * s), fill=RED, outline=OUTL, width=max(3, int(6 * s)))
    d.rounded_rectangle([x + 40 * s, base - 124 * s, x + 96 * s, base - 84 * s], radius=int(8 * s), fill=(200, 230, 255), outline=OUTL, width=3)
    for sx in (-70, 70):
        d.ellipse([x + (sx - 30) * s, base - 60 * s, x + (sx + 30) * s, base], fill=OUTL)
        a = t * 12; cx_, cy_ = x + sx * s, base - 30 * s
        d.line([(cx_ - 14 * s * math.cos(a), cy_ - 14 * s * math.sin(a)), (cx_ + 14 * s * math.cos(a), cy_ + 14 * s * math.sin(a))], fill=(200, 200, 200), width=4)
    kx, ky = x - 110 * s, base - 80 * s; a = key
    d.line([(kx, ky), (kx - 30 * s, ky)], fill=(160, 160, 170), width=6)
    d.ellipse([kx - 50 * s, ky - 22 * s * abs(math.cos(a)) - 2, kx - 30 * s, ky + 22 * s * abs(math.cos(a)) + 2], fill=(200, 200, 210), outline=OUTL, width=3)

def basket(d, x, base, s=1.0, towels=True):
    if towels:
        for k, c in enumerate(((255, 180, 200), (170, 210, 255), (255, 235, 150))):
            d.ellipse([x - 120 * s + 80 * k * s, base - 190 * s, x - 20 * s + 80 * k * s, base - 110 * s], fill=c, outline=OUTL, width=3)
    d.polygon([(x - 150 * s, base - 150 * s), (x + 150 * s, base - 150 * s), (x + 120 * s, base), (x - 120 * s, base)], fill=(230, 210, 170), outline=OUTL)
    for k in range(5): d.line([(x - 140 * s + 2, base - 120 * s + 28 * k * s), (x + 140 * s - 2, base - 120 * s + 28 * k * s)], fill=(190, 160, 110), width=max(2, int(5 * s)))
    d.line([(x - 150 * s, base - 150 * s), (x + 150 * s, base - 150 * s), (x + 120 * s, base), (x - 120 * s, base), (x - 150 * s, base - 150 * s)], fill=OUTL, width=max(3, int(5 * s)))

def sock(d, x, y, s=1.0, col=(255, 120, 160), rot=0.0):
    ca, sa = math.cos(rot), math.sin(rot)
    def R(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    pts = [R(-30, -90), R(10, -90), R(10, -20), R(60, -10), R(60, 20), R(-30, 20)]
    d.polygon(pts, fill=col, outline=OUTL); d.line(pts + [pts[0]], fill=OUTL, width=max(3, int(5 * s)))
    for k in range(2): d.line([R(-30, -70 + 16 * k), R(10, -70 + 16 * k)], fill=(255, 255, 255), width=max(3, int(6 * s)))

def dust_cloud(d, x, y, q, n=14, seed=3):
    rnd = random.Random(seed)
    for k in range(n):
        a = rnd.uniform(0, 2 * math.pi); rr = rnd.uniform(0.2, 1.0) * (120 + 380 * q); r = (40 + 50 * rnd.random()) * (0.5 + q) * (1 - 0.5 * clamp(q - 0.6))
        px, py = x + rr * math.cos(a), y + rr * math.sin(a) * 0.7
        d.ellipse([px - r, py - r, px + r, py + r], fill=(205, 205, 212), outline=(160, 160, 172), width=3)

def dust_bunnies(d, a, t, k=1.0):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    for j, (dx, dy, r) in enumerate(((-90, -200, 30), (40, -230, 36), (110, -170, 26), (-140, -120, 22))):
        if j / 4 >= k: continue
        px, py = x + dx * s, hy + dy * s
        d.ellipse([px - r, py - r, px + r, py + r], fill=(195, 195, 205), outline=(140, 140, 150), width=3)
        for m in range(6): aa = m * 1.05 + t; d.line([(px, py), (px + r * 1.3 * math.cos(aa), py + r * 1.3 * math.sin(aa))], fill=(150, 150, 160), width=2)

def ring_hat(d, a, n=3):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 220 * s
    for k in range(n): ring(d, x, top + 40 * s - 44 * k * s, (150 - 26 * k) * s, [RED, YEL, BLUE, GREEN][k], s)

def toy_pile(d, x, base, s=1.0, k=1.0, t=0.0):
    """the pile of toys around Papa's legs (TOY PAPA)."""
    rnd = random.Random(11)
    for j in range(18):
        if j / 18 >= k: continue
        px = x + rnd.uniform(-260, 260) * s; py = base + 20 - rnd.uniform(0, 190) * s * (1 - abs(px - x) / (300 * s))
        kind = j % 5
        if kind == 0: block(d, px, py + 40, 0.9, RC[j % 6], "ABC"[j % 3], rnd.uniform(-0.4, 0.4))
        elif kind == 1: ball(d, px, py, 34, RC[(j + 2) % 6])
        elif kind == 2: car(d, px, py + 40, 0.7, RC[(j + 1) % 6])
        elif kind == 3: duck(d, px, py + 10, 0.7)
        else: block(d, px, py + 40, 0.8, RC[(j + 4) % 6], "123"[j % 3], rnd.uniform(-0.5, 0.5))

# the MESS: (kind, x, y, colour index, extra)
_rnd = random.Random(5)
MESS = []
for i, x in enumerate((90, 230, 380, 560, 830, 990, 1360, 1660, 1830, 150, 470, 900, 1290, 1560)):
    kind = ["block", "ball", "car", "book", "block", "duck", "ball", "block", "car", "rings", "block", "ball", "book", "car"][i]
    MESS.append((kind, x, 880 + (i % 3) * 22, i % 6, _rnd.uniform(-0.5, 0.5)))
BIN_X = [1560, 1700, 1840]; BIN_Y = 812; TBX = 1180
def target(kind):
    return {"block": (BIN_X[0], BIN_Y - 40), "ball": (BIN_X[1], BIN_Y - 40), "car": (BIN_X[2], BIN_Y - 40)}.get(kind, (TBX, FL - 200))
def draw_toy(d, kind, x, y, ci, rot=0.0):
    if kind == "block": block(d, x, y + 10, 0.8, RC[ci], "ABCXYZ"[ci], rot)
    elif kind == "ball": ball(d, x, y - 24, 32, RC[ci], rot)
    elif kind == "car": car(d, x, y + 12, 0.6, RC[ci])
    elif kind == "book":
        d.polygon([(x - 50, y - 8), (x + 50, y - 18), (x + 56, y + 6), (x - 44, y + 16)], fill=RC[ci], outline=OUTL); d.line([(x - 46, y + 10), (x + 54, y)], fill=(255, 255, 255), width=4)
    elif kind == "duck": duck(d, x, y - 10, 0.6)
    elif kind == "rings": rings(d, x, y + 14, 0.6, 4)
def mess(d, t, clean0=None, dur=11.0):
    """all the toys on the floor; with clean0 they fly one by one to their bins (clean beat)."""
    for i, (kind, x, y, ci, rot) in enumerate(MESS):
        if clean0 is None: draw_toy(d, kind, x, y, ci, rot); continue
        t0 = clean0 + i * dur / len(MESS); q = clamp((t - t0) / 0.6)
        if q >= 1: continue
        tx, ty = target(kind); px = x + (tx - x) * ease(q); py = y + (ty - y) * q - 260 * math.sin(math.pi * q)
        draw_toy(d, kind, px, py, ci, rot * (1 - q) + q * 6)

# ---------------- the playroom ----------------
def wall(d, c0=(222, 244, 236), c1=(210, 236, 226)):
    for k in range(0, W, 80): d.rectangle([k, 0, k + 40, 820], fill=c0); d.rectangle([k + 40, 0, k + 80, 820], fill=c1)
def floor(d, y=830, col=(215, 165, 115)):
    d.rectangle([0, y - 22, W, y + 4], fill=(255, 255, 255), outline=OUTL, width=3)
    d.rectangle([0, y + 4, W, H], fill=col); d.line([(0, y + 4), (W, y + 4)], fill=OUTL, width=4)
    for k in range(5): d.line([(0, y + 40 + 52 * k), (W, y + 40 + 52 * k)], fill=tuple(int(v * 0.88) for v in col), width=3)
    for k in range(14): d.line([(k * 150 + 75 * (k % 2), y + 40), (k * 150 + 75 * (k % 2), H)], fill=tuple(int(v * 0.9) for v in col), width=2)
def shelf(d, tidy=False):
    d.rectangle([1480, 470, 1910, 830], fill=WOOD, outline=OUTL, width=6)
    d.rectangle([1496, 486, 1894, 640], fill=(235, 220, 195), outline=OUTL, width=3); d.rectangle([1496, 656, 1894, 814], fill=(235, 220, 195), outline=OUTL, width=3)
    for k, (bx, col) in enumerate(zip(BIN_X, (RED, BLUE, GREEN))):
        d.rounded_rectangle([bx - 62, 700, bx + 62, 812], radius=10, fill=col, outline=OUTL, width=5)
        d.rounded_rectangle([bx - 36, 722, bx + 36, 776], radius=8, fill=(255, 255, 255), outline=OUTL, width=3)
        if k == 0: block(d, bx, 772, 0.42, YEL, "A")
        elif k == 1: ball(d, bx, 750, 20, ORANGE)
        else: car(d, bx, 774, 0.36, RED)
        if tidy:
            if k == 0:
                for j in range(3): block(d, bx - 34 + 34 * j, 704, 0.4, RC[j], "")
            elif k == 1:
                for j in range(3): ball(d, bx - 34 + 34 * j, 690, 18, RC[j + 2])
            else: car(d, bx, 706, 0.4, BLUE)
    teddy(d, 1560, 636, 0.6); rings(d, 1700, 636, 0.6, 4)
    for k in range(4): d.rectangle([1780 + 26 * k, 548, 1802 + 26 * k, 636], fill=RC[k], outline=OUTL, width=2)
def make_room(tidy=False):
    img = Image.new("RGB", (W, H), (222, 244, 236)); d = ImageDraw.Draw(img); wall(d)
    # door (left)
    d.rectangle([40, 340, 280, 830], fill=WOOD, outline=OUTL, width=6)
    for j in range(2): d.rectangle([70, 370 + 230 * j, 250, 560 + 230 * j - 20], outline=WOOD2, width=5)
    d.ellipse([230, 600, 256, 626], fill=YEL, outline=OUTL)
    # window
    d.rectangle([540, 130, 940, 470], fill=(255, 255, 255), outline=OUTL, width=6)
    d.rectangle([560, 150, 920, 450], fill=(140, 205, 255))
    K.cloud(d, 660, 230, 0.5, (255, 255, 255)); d.ellipse([820, 180, 890, 250], fill=YEL, outline=OUTL, width=3)
    d.rectangle([560, 380, 920, 450], fill=(120, 200, 110))
    d.line([(740, 150), (740, 450)], fill=(255, 255, 255), width=10); d.line([(560, 300), (920, 300)], fill=(255, 255, 255), width=10)
    for sx, xx in ((-1, 520), (1, 960)):
        d.polygon([(xx - 50, 110), (xx + 50, 110), (xx + 30 * sx + 30, 520), (xx - 30 + 30 * sx, 520)], fill=(255, 185, 90), outline=OUTL)
    d.rectangle([480, 96, 1000, 116], fill=WOOD2, outline=OUTL, width=3)
    # pictures + bunting
    d.rectangle([1100, 170, 1320, 340], fill=(255, 250, 235), outline=WOOD2, width=12); heart(d, 1210, 260, 50, PINK)
    for k in range(9):
        x0 = 1040 + 100 * k; d.polygon([(x0, 60), (x0 + 80, 60), (x0 + 40, 130)], fill=RC[k % 6], outline=OUTL)
    d.line([(1030, 60), (1930, 60)], fill=OUTL, width=4)
    shelf(d, tidy)
    floor(d)
    d.ellipse([560, 905, 1560, 1060], fill=(120, 190, 240), outline=OUTL, width=5); d.ellipse([640, 925, 1480, 1040], fill=(170, 215, 250))
    return img
ROOM = make_room(); ROOM_TIDY = make_room(True)

TILE_KIND = ["hall", "kitchen", "laundry", "hall", "kitchen", "laundry"]
def make_tile(kind, i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    if kind == "kitchen":
        wall(d, (255, 245, 225), (250, 236, 212))
        d.rectangle([0, 560, W, 830], fill=(250, 250, 245), outline=OUTL, width=4); d.rectangle([0, 540, W, 566], fill=(170, 130, 90), outline=OUTL, width=3)
        for k in range(8): d.rectangle([20 + 240 * k, 590, 230 + 240 * k, 800], fill=(255, 190, 120), outline=OUTL, width=4); d.ellipse([200 + 240 * k, 690, 214 + 240 * k, 704], fill=OUTL)
        for k in range(4): d.rectangle([60 + 480 * k, 120, 360 + 480 * k, 330], fill=(255, 190, 120), outline=OUTL, width=4); d.line([(210 + 480 * k, 120), (210 + 480 * k, 330)], fill=OUTL, width=3)
        d.rectangle([1500, 300, 1700, 830], fill=(245, 245, 250), outline=OUTL, width=5); d.line([(1500, 500), (1700, 500)], fill=OUTL, width=4)
        floor(d, 830, (225, 225, 235))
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
HALL = make_tile("hall", 0)

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def achoo(seed=4): return K.word([(0, "a"), (0.45, "a"), (0.6, "u"), (1, "u")], [(0, 300), (0.45, 420), (0.6, 260), (1, 200)], 0.8, 0.7, seed)
def zoom(mix, st, amp=0.2, dur=0.7): S.ziggy_zoom_sfx(mix, st, amp, dur)
def chimes(mix, st, amp=0.12): mix.chime(st, (1046.5, 1318.5, 1568.0, 2093.0), amp)
def bonk(mix, st, amp=0.7): S.hit(mix, st, amp); mix.thud(st, amp * 0.7); mix.boing(st + 0.05, amp * 0.5)
def plop(mix, st, amp=0.3): mix.pop(st, amp); mix.tone(st, 420, 0.08, amp * 0.3, "pluck")
def clack(mix, st, amp=0.12): mix.tone(st, 520, 0.06, amp, "wood"); mix.thud(st, amp * 0.4)
def hum(mix, a, b, amp=0.05):
    t = a
    while t < b: mix.tone(t, 110, 0.26, amp, "bass"); mix.tone(t, 220, 0.26, amp * 0.4, "pluck"); t += 0.25
def squeak(mix, st, amp=0.1): mix.add(st, S.whistle_slide(1400, 1900, 0.12, amp))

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
    ST.bed(mix, T, T + 12, "happy", 0.32, 112); mix.add(T + 1.6, whoa(2), 0.5, mouth="kid")
    for k in range(4): clack(mix, T + 6.8 + 0.3 * k, 0.08)
    mix.add(T + 10.2, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 100)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 4.0, "sneaky", 0.34)
    mix.tone(T + 0.6, 660, 0.4, 0.14, "bell"); mix.tone(T + 1.0, 523, 0.6, 0.14, "bell")
    mix.tone(T + 3.4, 300, 0.2, 0.1, "wood")
    zoom(mix, T + 3.8, 0.22, 0.8)
    for k in range(3): plop(mix, T + 4.2 + 0.25 * k, 0.25)
    mix.add(T + 4.9, S.whistle_slide(1600, 500, 0.4, 0.1)); mix.thud(T + 5.0, 0.3)
    ST.bed(mix, T + 5.0, T + 15, "happy", 0.34, 116); mix.add(T + 11.6, B.word_yay(), 0.9, mouth="kid"); chimes(mix, T + 12.2, 0.12)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["ziggy"] * 2 + ["all"] * 4, chords=("C", "G", "F", "C"))
    for L in L1:
        if L["li"] == 3: zoom(mix, L["t0"] + 3.0, 0.08, 0.5)
        if L["li"] == 5: [clack(mix, L["t0"] + 2.6 + k * 0.3, 0.08) for k in range(3)]
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
CNT_SRC = [880, 1040, 600, 1360, 1660]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k, st in enumerate(COUNT_C): zoom(mix, T + st - 0.6, 0.08, 0.4); clack(mix, T + st, 0.2); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
VAC_U, STRONG_U, BLOW_U, ACHOO_U = 1.6, 5.0, 7.6, 14.4
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + VAC_U, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    hum(mix, T + VAC_U, T + BLOW_U, 0.06); mix.riser(T + STRONG_U, BLOW_U - STRONG_U, 0.12)
    for k in range(4): plop(mix, T + 2.2 + 0.6 * k, 0.12)
    ST.bed(mix, T + STRONG_U, T + BLOW_U, "chase", 0.3)
    mix.add(T + BLOW_U, S.whoosh(1.2, 0.6, False, seed=12)); S.hit(mix, T + BLOW_U, 0.6); mix.thud(T + BLOW_U, 0.5)
    for k in range(3): mix.tone(T + 9.4 + 0.4 * k, 260, 0.12, 0.08, "wood")
    ST.bed(mix, T + BLOW_U + 1.4, T + 21, "happy", 0.3, 112); mix.add(T + 11.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.add(T + ACHOO_U - 0.6, achoo(), 0.9, mouth="papa"); mix.add(T + ACHOO_U, S.whoosh(0.6, 0.4, False, seed=3))
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.2 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
TOSS1, BOUNCE1, BONK1, TOSS2, RING_T = 1.8, 2.6, 3.4, 5.6, (7.4, 7.7, 8.0)
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + 21, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.add(T + TOSS1, S.whoosh(0.5, 0.2, True, seed=4)); mix.boing(T + BOUNCE1, 0.5); bonk(mix, T + BONK1, 0.6)
    mix.add(T + TOSS2, S.whistle_slide(400, 1200, 0.9, 0.1))
    for k, rt in enumerate(RING_T): mix.tone(rt, NOTE[["C6", "E6", "G6"][k]], 0.2, 0.12, "glock"); mix.thud(rt, 0.2)
    mix.add(T + 10.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.0 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(3): plop(mix, T + 1.6 + k * 0.9, 0.18)
    for k in range(3): clack(mix, T + 5.6 + k * 0.9, 0.18)
    chimes(mix, T + 10.0, 0.12); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
FRX = [960, 1180, 1400]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    squeak(mix, T + 10.6, 0.12); mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12); mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + SIT_U, "happy", 0.34, 116); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(8): clack(mix, T + STUFF_U + 0.35 * k, 0.1)
    mix.boing(T + SIT_U, 0.4); ST.bed(mix, T + SIT_U + 0.3, T + BURST_U, "sneaky", 0.34, 100)
    for k in range(int((BURST_U - SIT_U - 0.6) / 0.3)): mix.tone(T + SIT_U + 0.6 + k * 0.3, 200 + 30 * (k % 2), 0.08, 0.1, "wood")
    mix.riser(T + SIT_U + 1.0, BURST_U - SIT_U - 1.0, 0.12)
    mix.boing(T + BURST_U, 0.9); S.hit(mix, T + BURST_U, 0.6); mix.add(T + BURST_U + 0.1, whoa(), 0.8, mouth="papa")
    for k in range(12): clack(mix, T + BURST_U + 0.4 + 0.14 * k, 0.14)
    ST.bed(mix, T + BURST_U + 2.2, T + ZIG3_U, "happy", 0.3, 112); mix.add(T + 10.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    zoom(mix, T + ZIG3_U - 0.6, 0.2, 0.7)
    for k in range(6): plop(mix, T + ZIG3_U + 0.25 * k, 0.15)
    chimes(mix, T + OFF_U + 0.2, 0.12); ST.bed(mix, T + OFF_U + 0.4, T + 22, "happy", 0.3, 116)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 20.2 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
STEP_U, CRASH_U = 3.4, 8.0
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + STEP_U, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.add(T + STEP_U, whoa(7), 0.8, mouth="papa"); ST.bed(mix, T + STEP_U, T + CRASH_U, "chase", 0.36)
    for k in range(int((CRASH_U - STEP_U) / 0.2)): mix.tone(T + STEP_U + k * 0.2, 150 + 20 * (k % 3), 0.18, 0.05, "bass")
    bonk(mix, T + CRASH_U, 0.8); mix.add(T + CRASH_U + 0.2, S.whoosh(0.6, 0.3, False, seed=6))
    for k in range(3): mix.thud(T + CRASH_U + 0.5 + 0.3 * k, 0.2); squeak(mix, T + CRASH_U + 0.5 + 0.3 * k, 0.06)
    ST.bed(mix, T + CRASH_U + 1.4, T + 19, "happy", 0.3, 116); mix.add(T + 10.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("ONE at a time", 1.0, 3.0), ("SORT by color", 3.6, 5.0), ("BOXES with pictures", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100); zoom(mix, T + 0.2, 0.1, 0.5)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    zoom(mix, T + 18.8, 0.1, 0.5)
GL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): GL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["ziggy"] * 2 + ["all"] * 6, chords=("F", "C", "G", "C"))
    for k, ht in enumerate(GL_T): clack(mix, ht, 0.12); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPC_U, ROLLC_U = 3.0, 4.2
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + ROLLC_U, "happy", 0.32, 112)
    mix.boing(T + HOPC_U, 0.5); plop(mix, T + HOPC_U + 0.7, 0.3)
    for k in range(4): mix.tone(T + ROLLC_U - 1.0 + 0.2 * k, 900 + 100 * k, 0.05, 0.08, "toy")
    mix.add(T + ROLLC_U, S.whistle_slide(300, 900, 0.8, 0.1))
    ST.bed(mix, T + ROLLC_U + 0.4, T + 17, "chase", 0.34); zoom(mix, T + 11.4, 0.18, 0.6); zoom(mix, T + 14.6, 0.16, 0.6)
BASK_U, LINE_U, SOAP_U, DOOR_U = 8.0, 17.0, 26.0, 32.0
WX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (WX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.6)): mix.tone(T + k * 0.6, 200 + 30 * (k % 2), 0.05, 0.035, "wood")
    bu = BASK_U + PAPA_LAG; mix.boing(T + bu, 0.5)
    gu = LINE_U + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25)); mix.tone(T + gu + 0.1, 700, 0.1, 0.1, "wood")
    tu = SOAP_U + PAPA_LAG; mix.add(T + tu, S.whistle_slide(500, 1300, 1.0, 0.1)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    for k in range(5): mix.pop(T + tu + 0.3 + 0.2 * k, 0.12)
    su = DOOR_U + PAPA_LAG; bonk(mix, T + su, 0.7)
    zoom(mix, T + 39.6, 0.22, 0.8); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
JUMP_U, GRAB_U, STOP_U = 1.0, 2.2, 5.0
BSKX = 1500
@a
def A_land(mix, T):
    ST.bed(mix, T, T + GRAB_U, "chase", 0.4)
    zoom(mix, T + JUMP_U - 0.4, 0.22, 0.8); mix.pop(T + GRAB_U, 0.5); chimes(mix, T + GRAB_U + 0.2, 0.12)
    mix.boing(T + STOP_U + 0.3, 0.5); mix.thud(T + STOP_U + 0.9, 0.3)
    ST.bed(mix, T + STOP_U + 1.4, T + 18, "happy", 0.3, 116); mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
CLEAN0, CLEAND = 1.4, 11.0
@a
def A_clean(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.32, 112)
    for i in range(len(MESS)):
        st = T + CLEAN0 + i * CLEAND / len(MESS); mix.add(st, S.whoosh(0.3, 0.08, True, seed=i + 2)); clack(mix, st + 0.6, 0.12)
        mix.tone(st + 0.6, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5"][i % 7]] * (2 if i >= 7 else 1), 0.15, 0.08, "glock")
    mix.gong(T + 13.0, 0.15); chimes(mix, T + 13.2, 0.14); mix.add(T + 13.6, B.word_yay(), 1.0, mouth="kid"); mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_robot(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(28): mix.tone(T + 0.5 * k, [880, 1320][k % 2], 0.06, 0.05, "toy")
    zoom(mix, T + 9.0, 0.16, 0.6); mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "G", "F", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); zoom(mix, e + 3.0, 0.16, 0.6); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    zoom(mix, T + 9.0, 0.16, 0.6)

MOUTH = {}

# ---------------- scene helpers ----------------
def cast(sc, papa=True, kid=True, frog=True, star=True, zig=None):
    t = sc.t; br = math.sin(t * 2.2)
    if zig is None: zig = sc.te >= TL["meet"] + 4.9
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 1150 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if zig: sc.actor("ziggy", "ziggy", ZX, FL, ZS, z=3, arm=30 + 8 * br, arm_l=-30, look=(-12, 4), mirror=True)

def hop(u, f=8, amp=40): return FL - abs(math.sin(u * f)) * amp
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

def zig_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=True); k.update(kw)
    return sc.actor("ziggy", "ziggy", x, feet, ZS, **k)
def cheer(sc, nm, u): sc.A[nm].update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 30))
def zz_trail(d, x0, x1, y, q=1.0, col=LIME):
    if x1 == x0: return
    pts = []; n = 10
    for j in range(n + 1):
        f = j / n
        if f > q: break
        pts.append((x0 + (x1 - x0) * f, y + (40 if j % 2 else -40)))
    if len(pts) > 1: d.line(pts, fill=(255, 255, 255), width=22, joint="curve"); d.line(pts, fill=col, width=12, joint="curve")
def zoom_to(sc, u, u0, u1, x0, x1, feet=FL, **kw):
    q = clamp((u - u0) / max(0.01, u1 - u0)); x = x0 + (x1 - x0) * ease(q)
    f = feet - (30 * abs(math.sin(q * math.pi * 6)) if 0 < q < 1 else 0); moving = 0 < q < 1
    kw2 = dict(run=1.0 if moving else 0.0, zoom=1.0 if moving else 0.0, mirror=x1 < x0, arm=60 if moving else 30, arm_l=-60 if moving else -30); kw2.update(kw)
    z = zig_at(sc, x, f, **kw2)
    if moving: sc.under.append(lambda img, d: zz_trail(d, x0, x, FL - 60, 1.0))
    return z
def box_under(sc, lid=0.0, shake=0.0): sc.under.append(lambda img, d: toy_box(d, TBX, FL + 10, 1.0, lid, shake))

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, zig=False); Kd = sc.A["kid"]; P = sc.A["papa"]; box_under(sc)
    if u < 3.4: Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.8 if u > 0.8 else None, look=(30, 20))
    if Kd.get("mouth") is None: Kd.pop("mouth", None)
    if 3.6 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True)
    if 6.4 < u < 9.0: Kd.update(arm=170, arm_l=-170, brows=1)
    if u > 9.2: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 210, "Clean-Up Time!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)
    if 1.0 < u < 3.0: sc.word("MESS!", 1250, 420, 140, RED, u - 1.0)
    if 6.6 < u < 8.6: sc.word("SO MANY!", 1250, 420, 120, ORANGE, u - 6.6)

@v
def V_sub(sc): cast(sc, zig=False); box_under(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0: block(d, cx - 18, cy + 30, 0.5, RED, "A"); ball(d, cx + 22, cy + 8, 20, BLUE)
        elif k == 1: toy_box(d, cx, cy + 36, 0.3)
        elif k == 2:
            d.rectangle([cx - 44, cy - 40, cx + 44, cy + 40], fill=WOOD, outline=OUTL, width=3); d.line([(cx - 44, cy), (cx + 44, cy)], fill=OUTL, width=3)
        elif k == 3:
            d.line([(cx + 30, cy - 46), (cx - 6, cy + 18)], fill=WOOD2, width=8); d.polygon([(cx - 30, cy + 10), (cx + 14, cy + 22), (cx + 4, cy + 44), (cx - 40, cy + 34)], fill=YEL, outline=OUTL)
        else:
            for j in range(3): B.star(d, cx - 30 + 30 * j, cy - 10 + 20 * (j % 2), 18, YEL)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        B.big_text(d, (cx, cy + 100), ["PICK UP", "TOY BOX", "SHELF", "SWEEP", "CLEAN!"][k], 36, BLUE if k < 4 else ORANGE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, zig=False); box_under(sc)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1360, 380, 1000, 330, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=230)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1360, 650), "= CLEAN!", 100, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

MEETX = 1350
MEET_TOYS = [(380, 900, "ball", 1), (830, 902, "block", 4), (1660, 900, "car", 2)]
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, zig=False); P = sc.A["papa"]; Kd = sc.A["kid"]; box_under(sc, lid=clamp((u - 3.9) / 0.2) * (1 - clamp((u - 5.0) / 0.3)))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(-40, 0) if u < 4.0 else (40, 0), brows=1 if 0.6 < u < 4.9 else 0)
    if 0.6 < u < 2.0: sc.word("DING-DONG!", 300, 260, 110, PURP, u - 0.6)
    if u < 3.6:
        if u > 3.0: sc.under.append(lambda img, d: d.rectangle([40, 340, 280, 830], fill=(60, 40, 30)))
    if 3.6 <= u < 4.9:
        q = (u - 3.6) / 1.3; path = [(160, FL), (380, FL), (830, FL), (TBX - 60, FL), (1660, FL), (MEETX, FL)]
        i = min(len(path) - 2, int(q * (len(path) - 1))); f = q * (len(path) - 1) - i
        xs = path[i][0] + (path[i + 1][0] - path[i][0]) * f
        zig_at(sc, xs, FL - 30 * abs(math.sin(q * 18)), run=1.0, zoom=1.0, mirror=path[i + 1][0] < path[i][0], arm=60, arm_l=-60, z=6)
        sc.under.append(lambda img, d: zz_trail(d, 160, xs, FL - 60, 1.0)); sc.word("ZOOM!", 960, 300, 140, ZIG, u - 3.6)
    elif u >= 4.9:
        q = u - 4.9
        kw = dict(laugh=4.9 < u < 5.6 or 7.4 < u < 9.4 or u > 10.6, arm=160 if 4.9 < u < 7.4 else 95, arm_l=-60, tilt=-14 * (1 - clamp(q / 0.4)), wink=5.6 < u < 6.4)
        zig_at(sc, MEETX, FL, **kw)
        if q < 1.2: sc.word("ALL CLEAN?!", 960, 300, 110, ORANGE, q)
        if 5.0 < u < 8.6: sc.ui.append(lambda img, d: ST.name_card(d, 1330, 220, "ZIGGY", "the Zebra!", u - 5.0, ZIG))
        if u > 10.6: cheer(sc, "kid", u); P.update(laugh=True, arm=150, arm_l=-150)
    for k, (x, y, kind, ci) in enumerate(MEET_TOYS):
        gone = u > 3.6 + 1.3 * (k + 1) / 5 + 0.1
        if not gone: sc.under.append(lambda img, d, x=x, y=y, kind=kind, ci=ci: draw_toy(d, kind, x, y, ci))

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1; box_under(sc, lid=0.0)
    for nm, x in (("kid", 320), ("papa", 700)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    Z = sc.A["ziggy"]; Z.update(x=1450, laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    sc.A["frog"].update(x=1000, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li == 3: Z.update(x=1450 + 160 * math.sin(ph * math.pi), zoom=1.0, run=1.0, laugh=False)
    def deco(img, d):
        for k in range(5):
            x = 200 + 380 * k + 20 * math.sin(t * 2 + k); y = 330 + 40 * math.sin(t * 1.7 + k)
            if k % 2 == 0: block(d, x, y + 40, 0.8, RC[k], "ABC"[k % 3], 0.3 * math.sin(t * 2 + k))
            else: ball(d, x, y, 34, RC[k], t * 2)
        if li == 7:
            for k in range(5): heart(d, 500 + 230 * k, 300 - 30 * math.sin(t * 3 + k), 28)
    sc.under.append(deco)

@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); Z = sc.A["ziggy"]
    sc.A["papa"].update(x=560, look=(30, 10)); sc.A["kid"].update(x=240, look=(30, 10)); box_under(sc, lid=1.0 if 1.0 < u < 8.4 else 0.0)
    ts = [0.0, 1.0]; xs = [ZX, CNT_SRC[0] - 100]
    for k, st in enumerate(COUNT_C): ts += [st - 0.7, st - 0.4]; xs += [CNT_SRC[k] - 100, CNT_SRC[k] - 100]
    ts += [8.0, 9.0]; xs += [ZX, ZX]
    zx = float(np.interp(u, ts, xs)); moving = 1.0 < u < 9.0
    Z.update(x=zx, run=1.0 if moving else 0.0, zoom=1.0 if moving else 0.0, feet=FL - (30 * abs(math.sin(u * 18)) if moving else 0))
    def blocks(img, d):
        for k, st in enumerate(COUNT_C):
            q = clamp((u - st + 0.4) / 0.5)
            if q >= 1: continue
            x0 = CNT_SRC[k]; px = x0 + (TBX - x0) * ease(q); py = 900 + (FL - 230 - 900) * q - 260 * math.sin(math.pi * q)
            block(d, px, py, 0.9, RC[k], "ABCDE"[k], q * 6)
    sc.under.append(blocks)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), TBX, 520, 110, ZIG, u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    def ui(img, d):
        n = sum(1 for st in COUNT_C if u >= st)
        for k in range(5):
            x = 100 + k * 110
            d.ellipse([x - 40, 60, x + 40, 140], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: block(d, x, 130, 0.5, RC[k], "ABCDE"[k])
        if u > 8.6: B.big_text(d, (W / 2, 240), "5 blocks!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        Z.update(laugh=True, arm=160, arm_l=-160)

# ---------------- TRY 1: the vacuum -> DUSTY PAPA ----------------
VX = 1050
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Z = sc.A["ziggy"]; box_under(sc)
    badge_ui(sc, 1, "THE VACUUM!", PINK, None if u < 19.0 else False)
    Kd.update(x=230); sc.A["frog"].update(x=400); Z.update(x=1700)
    on = VAC_U < u < BLOW_U
    px = PX
    if STRONG_U < u < BLOW_U: px = PX + 140 * math.sin((u - STRONG_U) * 5)
    P.update(x=px, mirror=True, look=(30, 30), arm=95 + (20 * math.sin(u * 8) if on else 0), arm_l=-60)
    nx, ny = px + 230 + (40 * math.sin(u * 3) if on else 0), FL - 10
    if u < BLOW_U + 0.2:
        bag = 1.0 + (0.35 * clamp((u - STRONG_U) / (BLOW_U - STRONG_U)) if u > STRONG_U else 0)
        sc.under.append(lambda img, d: vacuum(d, VX, FL + 10, 1.0, t, on, nx, ny, bag))
    else: sc.under.append(lambda img, d: vacuum(d, VX, FL + 10, 1.0, t, False, nx, ny, 0.8))
    if 2.0 < u < 4.6:
        for k in range(4):
            q = clamp((u - 2.0 - 0.6 * k) / 0.6)
            if 0 < q < 1: sc.over.append(lambda img, d, q=q, k=k: block(d, nx + 160 - 160 * q, FL - 10 - 40 * q, 0.5 * (1 - q) + 0.1, RC[k], "ABCD"[k], q * 8))
    if on and u < STRONG_U: sc.word("VROOM!", 1150, 330, 110, PINK, u - VAC_U)
    if STRONG_U < u < BLOW_U:
        P.update(brows=1, mouth=0.9, arm=150, tilt=-10 * math.sin((u - STRONG_U) * 5))
        sc.word("TOO STRONG!", 960, 280, 110, RED, u - STRONG_U); Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
    if BLOW_U <= u < BLOW_U + 1.6:
        q = (u - BLOW_U) / 1.6; sc.over.append(lambda img, d: dust_cloud(d, px, FL - 300, q))
        if q < 0.6: sc.word("PUFF!", 960, 220, 160, (120, 120, 135), u - BLOW_U); sc.shake = 10 * (1 - q)
    if u >= BLOW_U + 1.0:
        dk = 1.0 if u < ACHOO_U else 1 - clamp((u - ACHOO_U) / 0.4)
        if dk > 0: P.update(tint=(DUST, 0.5 * dk)); sc.dusty = dk
        P.update(brows=1 if u < ACHOO_U else 0, arm=60, arm_l=-60)
        if 9.0 < u < 12.6: sc.word("DUSTY PAPA!", 1400, 200, 120, (120, 120, 135), u - 9.0)
        if u > 10.6: cheer(sc, "kid", u) if u < 13.0 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if ACHOO_U - 0.8 < u < ACHOO_U: P.update(mouth=0.5, look=(0, -30), tilt=-8)
        if ACHOO_U <= u < ACHOO_U + 1.4:
            P.update(mouth=1.0, tilt=10); sc.word("ACHOO!", px + 200, 300, 140, ORANGE, u - ACHOO_U)
            q = (u - ACHOO_U) / 1.4; sc.over.append(lambda img, d: dust_cloud(d, px, FL - 450, q * 0.8, 8, 9))
        if u > ACHOO_U + 1.4: P.update(laugh=u > 18.4, arm=150 if u > 18.4 else 60, arm_l=-150 if u > 18.4 else -60)
        if u > 15.0: Z.update(laugh=True, arm=160, arm_l=-160)

# ---------------- TRY 2: toss them in -> BONK, RING PAPA ----------------
P2X = 640
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Z = sc.A["ziggy"]
    badge_ui(sc, 2, "TOSS THEM IN!", BLUE, None if u < 19.0 else False); box_under(sc, lid=1.0 if u < 10 else 0.0)
    Kd.update(x=230); sc.A["frog"].update(x=400); Z.update(x=1700)
    P.update(x=P2X, mirror=True, look=(40, -10))
    hy = B.head_y(PS, FL)
    if u < TOSS1 + 0.2: P.update(arm=150 if u > TOSS1 - 0.6 else 60, arm_l=-60)
    if TOSS1 <= u < BONK1:
        if u < BOUNCE1: bx, by = arc((P2X + 120, hy), (TBX - 120, FL - 260), (u - TOSS1) / (BOUNCE1 - TOSS1), 260)
        else: bx, by = arc((TBX - 120, FL - 260), (P2X + 40, hy - 160), (u - BOUNCE1) / (BONK1 - BOUNCE1), 200)
        sc.over.append(lambda img, d: ball(d, bx, by, 44, RED, u * 8))
        if BOUNCE1 <= u < BOUNCE1 + 0.6: sc.word("BOING!", TBX - 120, 420, 110, BLUE, u - BOUNCE1)
    if BONK1 <= u < BONK1 + 1.8:
        q = u - BONK1; sc.over.append(lambda img, d: ball(d, P2X + 40 + 300 * q, hy - 160 + 500 * q * q, 44, RED, u * 8))
        if q < 1.0: sc.word("BONK!", P2X, 300, 130, ORANGE, q); sc.over.append(lambda img, d: ST.dizzy(d, P2X, hy - 200, t, 90, 4))
        P.update(brows=1, mouth=0.7)
    if 5.0 <= u < TOSS2 + 0.3: P.update(arm=170, arm_l=-60, laugh=False); sc.over.append(lambda img, d: rings(d, P2X + 150, hy - 190, 0.8, 3) if u < TOSS2 else None)
    if TOSS2 <= u < RING_T[-1] + 0.1:
        for k, rt in enumerate(RING_T):
            if u < rt:
                q = (u - TOSS2) / (rt - TOSS2); top_y = 150 + 40 * k
                ry = (hy - 190) + (top_y - hy + 190) * math.sin(math.pi * min(q, 0.5) * 1.0) if q < 0.5 else top_y + (hy - 230 - 44 * k - top_y) * ((q - 0.5) / 0.5) ** 2
                rx = P2X + 150 * (1 - q) + 60 * math.sin(q * 6 + k)
                sc.over.append(lambda img, d, rx=rx, ry=ry, k=k: ring(d, rx, ry, (150 - 26 * k) * PS, [RED, YEL, BLUE][k], PS))
        sc.word("WHEEE!", 960, 200, 110, PURP, u - TOSS2)
        P.update(look=(0, -40), arm=95, arm_l=-95)
    nring = sum(1 for rt in RING_T if u >= rt)
    if nring: sc.ringhat = nring
    if u >= RING_T[-1]:
        q = u - RING_T[-1]
        if 0.6 < q < 3.8: sc.word("RING PAPA!", 1150, 230, 130, PURP, q - 0.6)
        P.update(arm=150 if q > 2.0 else 60, arm_l=-150 if q > 2.0 else -60, laugh=q > 7.0, brows=1 if q < 2.0 else 0)
        if q > 2.4: cheer(sc, "kid", u) if q < 4.4 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 5.4: Z.update(laugh=True, arm=160, arm_l=-160)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); Z = sc.A["ziggy"]; Z.update(x=1350); box_under(sc, lid=1.0)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "PICK UP!", 160, BLUE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "PUT IN!", 160, RED, pop(u - 5.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 10))))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "CLEAN!", 170, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "CLEAN WITH US!", u + 0.6, ZIG, y=300))
    for nm in ("kid", "papa", "ziggy"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: a_.update(arm=95 + 50 * math.sin(u * 9), arm_l=-60, look=(0, 30), feet=FL - abs(math.sin(u * 5)) * 30)
        if 5.4 < u < 8.4: a_.update(arm=150, arm_l=-60, laugh=True, feet=FL - abs(math.sin(u * 6)) * 12)
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 5, 30))
    if 9.4 < u < 13.4: sc.over.append(lambda img, d: [B.star(d, 200 + 220 * k, 600 - 120 * ((u * 1.2 + k * 0.37) % 1), 26, YEL) for k in range(8)])

# ---------------- which one is the REAL Froggy? ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; Z = sc.A["ziggy"]; box_under(sc)
    sc.A["papa"].update(x=640, look=(40, 20)); Z.update(x=1700, look=(-30, 20)); sc.A["kid"].update(look=(40, 20))
    sc.under.append(lambda img, d: d.ellipse([FRX[0] - 150, FL - 30, FRX[2] + 150, FL + 50], fill=(255, 200, 220), outline=OUTL, width=4))
    sq = 10.4 < u < 11.0
    sc.actor("p1", "frog", FRX[0], FL + 5 - (30 if sq else 0), FS, z=2, tint=((95, 150, 95), 0.35))
    sc.actor("p3", "frog", FRX[2], FL + 5, FS, z=2, tint=((170, 225, 140), 0.35))
    def deco(img, d):
        bx, by = FRX[0], FL - 120
        d.polygon([(bx - 36, by - 20), (bx, by), (bx - 36, by + 20)], fill=PINK, outline=OUTL); d.polygon([(bx + 36, by - 20), (bx, by), (bx + 36, by + 20)], fill=PINK, outline=OUTL)
        d.ellipse([bx - 10, by - 10, bx + 10, by + 10], fill=RED, outline=OUTL, width=2)
        heart(d, FRX[2], FL - 40, 22, PINK)
        for k in range(4): d.line([(FRX[2] - 30 + 20 * k, FL - 70), (FRX[2] - 24 + 20 * k, FL - 60)], fill=OUTL, width=2)
    sc.mid.append(deco)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (FRX[1], FL + 5), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    else:
        F.update(x=FRX[1], feet=FL + 5 - (90 * math.sin(math.pi * clamp((u - 11.6) / 0.5)) if u > 11.6 else 0), z=2)
        if u > 11.6: sc.word("PEEK-A-BOO!", FRX[1], 470, 110, GREEN, u - 11.6)
    if 4.0 < u < 7.0: sc.word("FREEZE!", 1180, 300, 120, BLUE, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Which one is REAL?", 110, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, FRX[i], FL - 230, 90, [RED, BLUE, ORANGE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, 30))
    if sq: sc.word("SQUEAK!", FRX[0], 600, 100, PINK, u - 10.4)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: everything in the toy box -> BOING -> TOY PAPA (hook) ----------------
def papa3(u):
    """Papa's (x, feet) in try 3."""
    if u < SIT_U: return 820, FL
    if u < SIT_U + 0.5: return arc((820, FL), (TBX, FL - 200), (u - SIT_U) / 0.5, 160)
    if u < BURST_U: return TBX, FL - 200 + 8 * abs(math.sin(u * 9))
    if u < BURST_U + 1.0: return arc((TBX, FL - 200), (900, FL), (u - BURST_U) / 1.0, 420)
    return 900, FL
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Z = sc.A["ziggy"]
    badge_ui(sc, 3, "THE TOY BOX!", RED, None if u < 20.0 else False)
    Kd.update(x=220, look=(30, -10)); sc.A["frog"].update(x=400); Z.update(x=1720)
    px, pf = papa3(u)
    shake = 6 * math.sin(u * 40) if SIT_U + 0.5 < u < BURST_U else 0
    lid = 1.0 if STUFF_U < u < SIT_U else (0.0 if u < BURST_U else 1.0)
    box_under(sc, lid, shake)
    if STUFF_U < u < SIT_U:
        for k in range(8):
            q = clamp((u - STUFF_U - 0.35 * k) / 0.5)
            if 0 < q < 1:
                x0 = [450, 560, 980, 1400, 1300, 620, 1050, 1500][k]; tx, ty = TBX, FL - 200
                kx, ky = arc((x0, 900), (tx, ty), q, 220)
                sc.over.append(lambda img, d, kx=kx, ky=ky, k=k: draw_toy(d, ["block", "ball", "car", "duck", "block", "ball", "car", "block"][k], kx, ky, k % 6, q * 4))
        sc.over.append(lambda img, d: [draw_toy(d, ["block", "ball", "car"][j], TBX - 100 + 100 * j, FL - 200, j + 2) for j in range(3)])
        P.update(x=px, arm=95 + 40 * math.sin(u * 10), arm_l=-60, mirror=True, look=(40, 20))
        if u > 3.0: sc.word("TOO FULL!", TBX, 420, 110, RED, u - 3.0)
    elif u < SIT_U: P.update(x=px, arm=60, arm_l=-60, mirror=True)
    elif u < BURST_U:
        P.update(x=px, feet=pf, arm=150, arm_l=-150, brows=1, mouth=0.5, look=(0, 30), noshadow=True, z=6)
        if u > SIT_U + 1.0: sc.word("PUSH!", TBX, 300, 120, ORANGE, u - SIT_U - 1.0)
    elif u < OFF_U:
        P.update(x=px, feet=pf, arm=170, arm_l=-170, mouth=0.9, brows=1, z=6, noshadow=u < BURST_U + 1.0)
        if u < BURST_U + 0.8: sc.word("BOING!", TBX, 260, 160, RED, u - BURST_U); sc.shake = 10 * (1 - (u - BURST_U) / 0.8)
        # toys rain down, the pile grows around Papa
        q = clamp((u - BURST_U - 0.3) / 1.6)
        for j in range(10):
            fq = clamp((u - BURST_U - 0.1 - 0.15 * j) / 0.8)
            if 0 < fq < 1:
                fx = TBX + (900 - TBX) * fq + 120 * math.sin(j * 2.1); fy = FL - 200 - 600 * math.sin(math.pi * fq * 0.6) + 500 * fq * fq
                sc.over.append(lambda img, d, fx=fx, fy=fy, j=j: draw_toy(d, ["block", "ball", "car", "duck", "rings"][j % 5], fx, fy, j % 6, u * 3 + j))
        sc.toypile = q; sc.teddyhat = u > BURST_U + 1.2
        if u > BURST_U + 1.2: P.update(arm=150, arm_l=-150, brows=1, mouth=0.4)
        if BURST_U + 1.6 < u < BURST_U + 4.4 and not sc.hook: sc.word("TOY PAPA!", 1250, 230, 130, RED, u - BURST_U - 1.6)
        if u > BURST_U + 2.0: cheer(sc, "kid", u) if u < 11.6 else Kd.update(arm=150, arm_l=-150, laugh=True)
        if u > ZIG3_U - 1.0:
            zoom_to(sc, u, ZIG3_U - 1.0, ZIG3_U, 1720, 1240, arm=150, arm_l=-60, z=7)
            sc.toypile = 1 - clamp((u - ZIG3_U) / (OFF_U - ZIG3_U))
            if ZIG3_U < u: sc.word("ZIG-ZAG!", 1400, 330, 100, ZIG, u - ZIG3_U)
            if ZIG3_U < u < OFF_U:
                zx = 900 + 300 * math.sin((u - ZIG3_U) * 14); sc.A["ziggy"].update(x=zx, zoom=1.0, run=1.0)
    else:
        q = u - OFF_U; sc.teddyhat = True
        P.update(x=900, arm=150, arm_l=-150, laugh=q > 1.6, brows=1 if q < 1.0 else 0, mirror=True)
        zig_at(sc, 1240, FL, arm=170, arm_l=-60, laugh=True)
        if q < 1.0: sc.word("ALL CLEAN!", 1240, 330, 100, ZIG, q)
        if 3.4 < q < 6.4: sc.word("TEDDY HAT!", 640, 230, 110, BROWN, q - 3.4)
        if q > 3.8: cheer(sc, "kid", u)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]; box_under(sc); sc.teddyhat = True
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 300))

# ---------------- TRY 4: the toy skateboard -> BUNNY HAT ----------------
PLX = 1720
def papa4(u):
    if u < STEP_U: return 560 + 140 * clamp(u / STEP_U), False
    q = (u - STEP_U)
    if q < 2.0: return 700 + 700 * ease(q / 2.0), False
    if q < 3.6: return 1400 - 1000 * ease((q - 2.0) / 1.6), True
    if q < 4.6: return 400 + (PLX - 140 - 400) * ease((q - 3.6) / 1.0), False
    return PLX - 140, False
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Z = sc.A["ziggy"]; box_under(sc)
    badge_ui(sc, 4, "THE SKATEBOARD!", ORANGE, None if u < 17.0 else False)
    Kd.update(x=200); sc.A["frog"].update(x=330); Z.update(x=1180, look=(30, 0))
    px, back = papa4(u)
    sc.under.append(lambda img, d: [bunny(d, PLX - 60, FL - 10, 0.9), teddy(d, PLX + 70, FL, 0.9), bunny(d, PLX + 160, FL + 10, 0.7, (220, 235, 255)), teddy(d, PLX + 10, FL + 20, 0.7, (240, 180, 120))])
    riding = STEP_U <= u < CRASH_U
    if u < STEP_U:
        P.update(x=px, mirror=True, arm=95, arm_l=-95, look=(30, 20))
        sc.over.append(lambda img, d: basket(d, px + 110, FL - 210, 0.6, False))
        sc.under.append(lambda img, d: skateboard(d, 860, FL - 6, 0.9))
        if u > 2.6: Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
    elif riding:
        P.update(x=px, feet=FL - 40, mirror=not back, arm=150, arm_l=-150, mouth=0.9, brows=1, tilt=12 * math.sin(u * 7), noshadow=False)
        sc.under.append(lambda img, d: skateboard(d, px, FL - 20, 1.0, 0.04 * math.sin(u * 7)))
        if u < STEP_U + 1.2: sc.word("WHOA!", px, 260, 130, ORANGE, u - STEP_U)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, px + (180 if back else -180), FL - 300, 1 if back else -1, 3, 120))
        Z.update(look=(int(30 * math.cos(u * 2)), 0))
    else:
        q = u - CRASH_U
        P.update(x=px, mirror=True, arm=150 if q > 3.0 else 60, arm_l=-60, brows=1 if q < 6 else 0, laugh=q > 8.0, tilt=-10 if q < 0.6 else 0)
        sc.under.append(lambda img, d: skateboard(d, px - 380 - 200 * clamp(q / 0.8), FL - 6, 1.0, 0.3 * clamp(q)))
        if q < 1.0: sc.word("CRASH!", PLX, 300, 140, RED, q); sc.shake = 10 * (1 - q)
        if q < 2.0: sc.over.append(lambda img, d: ST.dizzy(d, px, B.head_y(PS, FL) - 260, t, 90, 4))
        sc.bunnyhat = q > 0.4
        if 1.4 < q < 4.4: sc.word("BUNNY HAT!", 960, 230, 120, PINK, q - 1.4)
        if q > 2.0: cheer(sc, "kid", u) if q < 4.0 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 4.0: Z.update(laugh=True, arm=160, arm_l=-160)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); box_under(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760, feet=FL)
    sc.A["ziggy"].update(look=(-10, 20), brows=2, x=1300)
    sc.A["kid"].update(brows=2, look=(20, 10), x=440, arm=120, arm_l=-30); sc.A["frog"].update(x=230)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); Z = sc.A["ziggy"]; P = sc.A["papa"]; Kd = sc.A["kid"]; box_under(sc, lid=1.0 if 1.0 < u < 7.0 else 0.0)
    Z.update(x=1300, arm=150, arm_l=-40, look=(-10, 10)); P.update(x=800, look=(30, 10)); Kd.update(x=340)
    def steps(img, d):
        if u > 10.6: return
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 96 + k * 82; kk = pop(u - st, 0.3)
            d.rounded_rectangle([30, y - 36, 30 + 640 * kk, y + 36], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (78, y), str(k + 1), 54, ORANGE, kk); B.big_text(d, (350, y), lab, 40, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(608, y), (625, y + 18 * c), (653, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    if 1.0 < u < 3.6:
        q = clamp((u - 1.4) / 1.4); bx, by = arc((1240, FL - 200), (TBX, FL - 200), q, 200)
        sc.over.append(lambda img, d: block(d, bx, by, 0.9, RED, "A", q * 6)); Z.update(arm=110, arm_l=-30)
    elif 3.6 <= u < 5.4:
        Z.update(arm=95 + 40 * math.sin(u * 10), arm_l=-95, laugh=True)
        sc.over.append(lambda img, d: [ball(d, 1100 + 80 * j, 560, 30, [RED, RED, BLUE, BLUE][j]) for j in range(4)])
    elif 5.4 <= u < 7.4: Z.update(arm=170, arm_l=-60, look=(40, -40)); sc.word("PICTURES!", 1700, 420, 90, BLUE, u - 5.4)
    elif 7.4 <= u < 10.6: Z.update(arm=170, arm_l=-170, laugh=True)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: Z.update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30))

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; box_under(sc, lid=1.0)
    L = K.line_at(L2, t); n = sum(1 for x in GL_T if t >= x)
    for nm, x in (("kid", 300), ("papa", 640)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["ziggy"].update(x=1400, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20)
    sc.A["frog"].update(x=470, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    def toys10(img, d):
        for k, ht in enumerate(GL_T):
            q = clamp((t - ht + 0.5) / 0.5)
            if q >= 1: continue
            x0 = 200 + 160 * k; px, py = arc((x0, 1000), (TBX, FL - 200), q, 300)
            draw_toy(d, ["block", "ball", "car", "duck", "book"][k % 5], px, py, k % 6, q * 6)
        for k, ht in enumerate(GL_T):
            if t < ht - 0.5: draw_toy(d, ["block", "ball", "car", "duck", "book"][k % 5], 200 + 160 * k, 1000, k % 6)
    sc.mid.append(toys10)
    for k, ht in enumerate(GL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), TBX, 520, 110, [RED, BLUE, YEL, GREEN, PURP][k % 5], t - ht)
    def ui(img, d):
        for k in range(10):
            x = W / 2 - 405 + k * 90
            d.ellipse([x - 34, 60, x + 34, 128], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: block(d, x, 114, 0.42, RC[k % 6], "")
    sc.ui.append(ui)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy rides the wind-up truck away ----------------
TRX = 1150
def truck_x(u): return TRX + (0 if u < ROLLC_U else 70 * (u - ROLLC_U) ** 2 + 90 * (u - ROLLC_U))
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; Z = sc.A["ziggy"]; box_under(sc)
    Z.update(x=1700); x = truck_x(u)
    if u < 2.0: cheer(sc, "kid", u)
    elif HOPC_U <= u < HOPC_U + 0.9:
        fx, fy = arc((FX, FL + 5), (x - 40, FL - 120), (u - HOPC_U) / 0.9, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    if x < W + 400:
        key = (u - 3.2) * 8 if u > 3.2 else 0.0
        sc.mid.append(lambda img, d: truck(d, x, FL + 10, 1.0, t * (1 if u > ROLLC_U else 0), key))
        if u > HOPC_U + 0.9: F.update(x=x - 40, feet=FL - 120 + 4 * math.sin(t * 10), z=0, noshadow=True, s=0.45)
        if u > ROLLC_U: sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 220, FL - 100, 1, 2, 100))
        if 3.2 < u < ROLLC_U: sc.word("CLICK, CLICK...", x, 560, 80, PURP, u - 3.2)
    else: F.update(nodraw=True)
    if ROLLC_U < u < ROLLC_U + 1.4: sc.word("VROOOM!", 1400, 300, 130, RED, u - ROLLC_U)
    if u > 5.4: P.update(arm=170, arm_l=-60, look=(40, -10), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -10), laugh=False)
    if 11.6 < u < 14.0: Z.update(arm=170, arm_l=-60, laugh=True)
    if u > 14.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=1150 + 900 * ease(clamp((u - 15.4) / 2.0)))
        Z.update(x=1700 + 500 * ease(clamp((u - 14.4) / 1.0)), run=1.0, zoom=1.0, mirror=False)

# ---------------- chase through the house ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_truck(u):
    x = WX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=95 + 10 * math.sin(u * 4), arm_l=-95 - 10 * math.sin(u * 4), brows=1, look=(30, -20), tilt=10 + 3 * math.sin(u * 4), run=1.0); p.update(kw)
    return sc.actor("papa", "papa", PXC + 30 * math.sin(u * 1.3), FL - abs(math.sin(u * 5)) * 14, PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=95 + 10 * math.sin(u * 4 + 1), arm_l=-95 - 10 * math.sin(u * 4 + 1), look=(30, -20), tilt=10, run=1.0); k.update(kw)
    return sc.actor("kid", "kid", KXC + 30 * math.sin(u * 1.3 + 1), FL - abs(math.sin(u * 5 + 1)) * 14, KS, **k)
def frog_truck(sc, x, t):
    sc.mid.append(lambda img, d: truck(d, x, FL + 10, 1.0, t, t * 6))
    sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 220, FL - 100, 1, 2, 100))
    return sc.actor("frog", "frog", x - 40, FL - 120 + 4 * math.sin(t * 10), 0.45, z=0, noshadow=True)
def clothesline(d, x, t):
    d.line([(x - 400, 560), (x + 400, 560)], fill=OUTL, width=4)
    for k in range(5):
        sx = x - 320 + 160 * k; sock(d, sx, 650 + 6 * math.sin(t * 3 + k), 1.0, RC[k], 0.1 * math.sin(t * 3 + k))
        d.rectangle([sx - 10, 552, sx + 4, 576], fill=(255, 210, 120), outline=OUTL, width=2)
    for sx in (x - 420, x + 420): d.line([(sx, 540), (sx, FL + 10)], fill=WOOD2, width=12)
def soap_puddle(d, x, t):
    d.ellipse([x - 260, FL - 20, x + 260, FL + 40], fill=(200, 235, 255), outline=(140, 190, 230), width=4)
    for k in range(9):
        bx = x - 220 + 55 * k; by = FL - 30 - 20 * ((t * 1.5 + k * 0.3) % 1) * 3; r = 14 + 6 * (k % 3)
        d.ellipse([bx - r, by - r, bx + r, by + r], outline=(150, 200, 240), width=3, fill=(240, 250, 255))
    d.rectangle([x + 280, FL - 110, x + 360, FL + 10], fill=(120, 170, 230), outline=OUTL, width=5)
    d.line([(x + 320, FL - 110), (x + 300, FL - 400)], fill=WOOD2, width=10)
def door_swing(d, x, k):
    w = 260 * (1 - 0.8 * k)
    d.polygon([(x, 330), (x + w, 330 + 40 * k), (x + w, 830 - 40 * k), (x, 830)], fill=WOOD, outline=OUTL)
    d.line([(x, 330), (x + w, 330 + 40 * k), (x + w, 830 - 40 * k), (x, 830), (x, 330)], fill=OUTL, width=6)
    d.ellipse([x + w * 0.8 - 12, 580 - 12, x + w * 0.8 + 12, 580 + 12], fill=YEL, outline=OUTL)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    sx = chase_truck(u); frog_truck(sc, sx, t)
    P = papa_runner(sc, u); Kd = kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(BASK_U); bu = BASK_U + PAPA_LAG
    if -600 < xb < W + 600: sc.back.append(lambda img, d: basket(d, xb, FL + 10, 1.0))
    if bu - 0.3 < u < bu + 0.9:
        q = (u - bu + 0.3) / 1.2; P.update(feet=FL - 300 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True); sc.word("HOP!", PXC, 200, 120, TEAL, u - bu + 0.3)
    kq = u - bu - 0.95
    if 0 < kq < 1.2: Kd.update(feet=FL - 280 * math.sin(math.pi * kq / 1.2), noshadow=True)
    xg = at(LINE_U); gu = LINE_U + PAPA_LAG
    if -600 < xg < W + 600: sc.mid.append(lambda img, d: clothesline(d, xg, t))
    if gu - 0.5 < u < gu + 0.6:
        P.update(feet=FL + 50, tilt=32, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 230, 120, RED, u - gu + 0.5)
    kd = u - gu - 0.95
    if -0.5 < kd < 0.6: Kd.update(feet=FL + 30, tilt=30)
    xw = at(SOAP_U); tu = SOAP_U + PAPA_LAG
    if -600 < xw < W + 600: sc.back.append(lambda img, d: soap_puddle(d, xw, t))
    if tu - 0.2 < u < tu + 1.6:
        P.update(tilt=-20 * math.sin((u - tu) * 6), arm=170, arm_l=-170, mouth=0.9, feet=FL - 10)
        if u < tu + 1.4: sc.word("SLIDE!", PXC + 200, 240, 120, BLUE, u - tu + 0.2)
        sc.over.append(lambda img, d: [d.ellipse([PXC - 200 + 80 * k - 16, FL - 60 - 40 * ((u * 2 + k * 0.3) % 1) * 3 - 16, PXC - 200 + 80 * k + 16, FL - 60 - 40 * ((u * 2 + k * 0.3) % 1) * 3 + 16], outline=(150, 200, 240), width=3, fill=(240, 250, 255)) for k in range(6)])
    xs = at(DOOR_U); su = DOOR_U + PAPA_LAG
    if -500 < xs < W + 500:
        dk = clamp((u - su + 0.6) / 0.5)
        sc.mid.append(lambda img, d: door_swing(d, xs + 100, dk))
    if su < u < su + 1.2:
        P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("BONK!", PXC + 100, 260, 120, ORANGE, u - su)
        if u - su < 0.6: sc.over.append(lambda img, d: ST.dizzy(d, PXC, B.head_y(PS, FL) - 200, t, 90, 4))
    if u > su + 0.5: sc.sockhat = True
    zx = PXC + 330 + 20 * math.sin(u * 2); zkw = dict(run=1.0, zoom=1.0, mirror=False, z=3)
    if 39.4 < u:
        zx = PXC + 330 + (WX + 230 - PXC - 330) * ease(clamp((u - 39.6) / 1.2)) + 20 * math.sin(u * 2); zkw["z"] = 7
        if u < 41.0: sc.word("ZIG-ZAG... ZOOM!", 1300, 250, 90, ZIG, u - 39.4)
        if u < 42.0: sc.under.append(lambda img, d: zz_trail(d, PXC + 330, zx, FL - 60, 1.0))
    zig_at(sc, zx, FL - abs(math.sin(u * 9)) * 20, **zkw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT TRUCK!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    sx = min(chase_truck(min(u + 2.0, 44.0)), WX + 300); frog_truck(sc, sx, t)
    papa_runner(sc, u); kid_runner(sc, u); sc.sockhat = True
    zig_at(sc, PXC + 330, FL, run=1.0, zoom=1.0, mirror=False, z=3)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0: toy_box(d, cx, cy + 70 * s, 0.5 * s)
        elif i == 1:
            d.rounded_rectangle([cx - 50 * s, cy - 80 * s, cx + 50 * s, cy + 80 * s], radius=int(10 * s), fill=(245, 245, 250), outline=OUTL, width=4)
            d.line([(cx - 50 * s, cy - 20 * s), (cx + 50 * s, cy - 20 * s)], fill=OUTL, width=4); d.line([(cx + 36 * s, cy - 60 * s), (cx + 36 * s, cy - 36 * s)], fill=OUTL, width=5)
        else:
            d.chord([cx - 80 * s, cy - 60 * s, cx + 80 * s, cy + 60 * s], 0, 180, fill=(250, 250, 255), outline=OUTL, width=4)
            d.line([(cx - 80 * s, cy), (cx + 80 * s, cy)], fill=OUTL, width=4)
            for j in range(4): d.ellipse([cx - 50 * s + 30 * j * s, cy - 24 * s, cx - 30 * s + 30 * j * s, cy - 4 * s], fill=(210, 230, 250), outline=(150, 190, 230))
    def q(img, d):
        B.big_text(d, (W / 2, 120), "Where do the blocks go?", 90, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Toy box"), ("B", "Fridge"), ("C", "Bathtub")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "In the TOY BOX!", 110, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "hall"
    if u < GRAB_U: bx = 600 + 500 * u / GRAB_U
    elif u < STOP_U: q = (u - GRAB_U) / (STOP_U - GRAB_U); bx = 1100 + (BSKX - 420 - 1100) * (1 - (1 - q) ** 2)
    else: bx = BSKX - 420
    sc.under.append(lambda img, d: basket(d, BSKX, FL + 10, 1.0, True))
    sc.mid.append(lambda img, d: truck(d, bx, FL + 10, 1.0, t if u < STOP_U else 0.0, t * 6 if u < STOP_U else 0.0))
    top = (bx - 40, FL - 120)
    if u < STOP_U + 0.3: sc.actor("frog", "frog", top[0], top[1], 0.45, z=0, noshadow=True)
    else:
        q = u - STOP_U - 0.3; fx, fy = arc(top, (BSKX, FL - 170), clamp(q / 0.6), 260)
        sc.actor("frog", "frog", fx, fy if q < 0.6 else FL - 170 - 30 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45 if q < 0.6 else FS, z=6, noshadow=True)
        if 0.6 < q < 1.8: sc.word("FLOP!", 1100, 300, 110, PINK, q - 0.6)
        if 1.8 < q < 3.8: sc.word("SOFT LANDING!", 960, 300, 100, GREEN, q - 1.8)
    if u < GRAB_U:
        zx = 200 + (bx - 200 - 200) * ease(u / GRAB_U); zig_at(sc, zx, FL - 30 * abs(math.sin(u * 16)), mirror=False, run=1.0, zoom=1.0, arm=60, arm_l=-60, z=7)
        sc.under.append(lambda img, d: zz_trail(d, 0, zx, FL - 60, 1.0))
    else: zig_at(sc, bx - 230, FL, mirror=False, arm=95 if u < STOP_U else 150, arm_l=-95 if u < STOP_U else -150, laugh=u > STOP_U + 1.0, tilt=15 if u < STOP_U else 0, z=7)
    if GRAB_U < u < GRAB_U + 1.2: sc.word("GOT IT!", 1100, 380, 100, ZIG, u - GRAB_U)
    px = -300 + 860 * clamp((u - 7.0) / 2.0); kx = -500 + 760 * clamp((u - 7.4) / 2.0)
    sc.actor("papa", "papa", px, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -10), run=1.0 if u < 9.0 else 0.0)
    sc.actor("kid", "kid", kx, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=3, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -20), run=1.0 if u < 9.4 else 0.0)
    sc.sockhat = u < 11.0
    sc.actor("star", "star", 1200 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 1400 + 90 * k, 600 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "GO, ZIGGY, GO!", u + 0.6, ZIG, y=300))

@v
def V_clean(sc):
    u, t = sc.u, sc.t; cast(sc); sc.messclean = CLEAN0
    sc.A["papa"].update(x=560); sc.A["kid"].update(x=260); sc.A["ziggy"].update(x=1300); sc.A["frog"].update(x=420)
    box_under(sc, lid=1.0 if u < 12.6 else 0.0)
    if u < 12.6:
        for nm in ("kid", "papa", "ziggy"): sc.A[nm].update(arm=95 + 45 * math.sin(u * 9 + len(nm)), arm_l=-60, look=(30, 20) if nm != "ziggy" else (-30, 20))
        for j, (lab, st) in enumerate((("ONE AT A TIME!", 3.0), ("SORT BY COLOR!", 5.6), ("BOXES!", 8.2), ("TOGETHER!", 10.4))):
            if st < u < st + 1.8: sc.word(lab, 960, 230, 100, [BLUE, RED, ORANGE, ZIG][j], u - st)
    else:
        for nm in ("kid", "papa", "ziggy"): cheer(sc, nm, u)
        sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 180, "TA-DA!", 160, pop(u - 12.8, 0.3)))
        sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (u - 12.8) * 0.6, 40, seed=3))
        sc.over.append(lambda img, d: [B.star(d, 300 + 330 * k, 520 + 60 * math.sin(u * 3 + k), 30 * pop(u - 12.8 - 0.1 * k, 0.3) + 1, YEL) for k in range(5)])

@v
def V_robot(sc):
    u, t = sc.u, sc.t; cast(sc); sc.tidy = True; box_under(sc)
    for i, (nm, x) in enumerate((("kid", 300), ("papa", 700), ("ziggy", 1150))):
        st = int(u * 2 + i) % 4
        arms = [(170, -30), (95, -95), (30, -170), (95, -95)][st]
        sc.A[nm].update(x=x, arm=arms[0], arm_l=arms[1], laugh=True, tilt=[-8, 0, 8, 0][st], feet=FL - (14 if st % 2 else 0))
    sc.A["frog"].update(x=880, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "ROBOT DANCE!", u + 0.4, BLUE, y=300))
    for j, st in enumerate((2.0, 5.0, 8.0, 11.0)):
        if st < u < st + 1.4: sc.word("BEEP BOOP!", 1400, 200, 110, BLUE, u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc); sc.tidy = True; box_under(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 300), ("papa", 700)):
        a_ = sc.A[nm]; a_.update(x=x + 60 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["ziggy"].update(x=1400 + 80 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 50, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True)
    sc.A["frog"].update(x=900, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.over.append(lambda img, d: ball(d, 300 + 1300 * ((t * 0.12) % 1), 220 + 60 * abs(math.sin(t * 2.5)), 40, RC[int(t) % 6], t * 3))
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "CLEAN-UP PARTY!", u + 0.4, PINK, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); sc.tidy = True; box_under(sc)
    sc.A["papa"].update(x=660); sc.A["kid"].update(x=300); sc.A["frog"].update(x=880)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["ziggy"].update(x=1150, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Ziggy will be back! Zig-zag... ZOOM!", 70, ZIG, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["ziggy"].update(zoom=1.0, laugh=False, arm=60, arm_l=-60)

# ---------------- render ----------------
def teddy_hat(d, a):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 200 * s; teddy(d, x + 10, top + 30, 0.75)
def bunny_hat(d, a):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 205 * s; bunny(d, x - 10, top + 40, 0.8)
def sock_hat(d, a):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 215 * s; sock(d, x, top + 20, 1.3, (255, 120, 160), -0.4)
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = TL[beat] + u
    sc.bg = "room"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0; sc.tidy = beat in ("robot", "party", "outro")
    sc.dusty = 0.0; sc.ringhat = 0; sc.toypile = 0.0; sc.teddyhat = False; sc.bunnyhat = False; sc.sockhat = False; sc.messclean = None
    V[beat](sc)
    if sc.bg == "room": img = (ROOM_TIDY if sc.tidy else ROOM).copy()
    elif sc.bg == "hall": img = HALL.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    if sc.bg == "room" and not sc.tidy:
        if sc.messclean is not None: mess(d, u, sc.messclean, CLEAND)
        else: mess(d, u)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and a["feet"] <= FL + 20 and not a.get("nodraw") and not a.get("noshadow"):
            ST.shadow(d, a, FL + 4, (170, 120, 80))
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.dusty > 0: dust_bunnies(d, a, t, sc.dusty)
            if sc.ringhat: ring_hat(d, a, sc.ringhat)
            if sc.toypile > 0: toy_pile(d, a["x"], FL + 10, 1.0, sc.toypile, t)
            if sc.teddyhat: teddy_hat(d, a)
            if sc.bunnyhat: bunny_hat(d, a)
            if sc.sockhat: sock_hat(d, a)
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
                hx, hy = ST.head_top(a_); hx, hy = cmap(hx, hy)
                if beat.startswith("try") and not sc.hook and hy < 470: hx = min(hx, W - 530)
                if who == "papa" and (sc.ringhat or sc.teddyhat or sc.bunnyhat or sc.sockhat): hy -= 120
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 950, 560
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "TOY PAPA!", RED, rw_txt="Earlier that morning...")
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
def _room_bg(cx, cy, blur=3):
    img = ROOM.copy(); d = ImageDraw.Draw(img); mess(d, 0.0)
    img = img.filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 225, 150), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=140)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img

def thumb_a(path):
    """TOY PAPA?! - Papa buried in a mountain of toys with a teddy on his head, toys flying out of the box."""
    img = _room_bg(960, 560); d = ImageDraw.Draw(img)
    toy_box(d, 1420, 1000, 1.6, 1.0)
    for j, (x, y) in enumerate(((1300, 380), (1500, 300), (1650, 450), (1200, 260))):
        draw_toy(d, ["block", "ball", "car", "duck"][j], x, y, j + 1, 0.5 * j)
    _stick(img, B.char_layer("papa", 0.95, arm=170, arm_l=-170, mouth=1.0, brows=1, mirror=True), 820, 1150, 14); d = ImageDraw.Draw(img)
    a = dict(x=820, feet=1150, s=0.95)
    toy_pile(d, 820, 1100, 1.5, 1.0); teddy(d, 830, B.head_y(0.95, 1150) - 200 * 0.95 + 30, 0.95)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.ziggy_sticker(img, 0.5, 1700, 1080, 14, t=0.3, run=1.0, zoom=1.0, arm=60, arm_l=-60, mouth=0.9, mirror=True); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["TOY", "PAPA?!"], 330, 30, [190, 190], [(255, 255, 255), RED])
    B.bubble(d, 1640, 90, "BOING!", RED, 1.1)
    return S.thumb_save(img, path)

def thumb_b(path):
    """DUSTY PAPA - grey dust cloud explosion from the vacuum, Papa grey with dust bunnies."""
    img = _room_bg(960, 520); d = ImageDraw.Draw(img)
    dust_cloud(d, 900, 600, 0.9, 18, 5)
    L = B.char_layer("papa", 0.95, mouth=1.0, brows=1, arm=175, arm_l=-175)
    arr = np.array(L).astype(np.float32); arr[..., :3] = arr[..., :3] * 0.5 + np.array(DUST, np.float32) * 0.5; L = Image.fromarray(arr.astype(np.uint8))
    _stick(img, L, 900, 1180, 14); d = ImageDraw.Draw(img)
    dust_bunnies(d, dict(x=900, feet=1180, s=0.95), 0.3)
    vacuum(d, 1450, 1060, 1.5, 0.0, False, 1150, 1000, 1.4)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["DUSTY", "PAPA?!"], 330, 30, [190, 190], [(255, 255, 255), (120, 120, 135)])
    B.bubble(d, 1700, 90, "ACHOO!", ORANGE, 1.2)
    return S.thumb_save(img, path)

def thumb_c(path):
    """RING PAPA - rainbow rings stacked on Papa's head, ball bonk, Ziggy laughing."""
    img = _room_bg(1000, 540); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.95, laugh=True, arm=150, arm_l=-150, mirror=True), 900, 1180, 14); d = ImageDraw.Draw(img)
    ring_hat(d, dict(x=900, feet=1180, s=0.95), 3)
    for k in range(3): ring(d, 1300 + 120 * k, 260 + 60 * k, 80, [GREEN, PURP, ORANGE][k], 0.7)
    S.ziggy_sticker(img, 0.55, 1650, 1080, 14, t=0.2, laugh=True, arm=170, arm_l=-60); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["RAINBOW", "PAPA?!"], 330, 30, [170, 190], [(255, 255, 255), PURP])
    B.bubble(d, 1700, 90, "WHEEE!", PURP, 1.2)
    return S.thumb_save(img, path)

def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_toy_clean_up_mix_up", (W, H))
