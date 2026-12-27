"""Papa's Bubble Bath Mix-Up! - 16:9 story cartoon, ~8:03 (2026-12-19, second long video of the day; Rory the Raccoon's
2nd story).  Setting: HOME - a sunny bathroom (bubble wallpaper, blue tiles, a big white clawfoot tub, shower, laundry
basket) and a scrolling chase through the house (hall, living room, laundry room).
Story: Barsy comes home all muddy -> "Bath time!" "No bath!" "BUBBLE bath!" "YAY!" -> PLAN: water, bubbles, ducky, scrub
= CLEAN -> knock knock: Rory sniffs in with Barsy's lost rubber ducky: "FOUND IT!" -> SONG 1 "Bubble Bath Song" -> Rory
sniffs out 5 rubber ducks -> TRY 1 the soap: Papa slips on the soap, spins across the floor... into the laundry basket =
BASKET PAPA (sock on his head) -> TRY 2 the shower hose goes WILD like a snake, sprays everything = WET PAPA (Rory finds the
tap) -> call & response (SPLISH, SPLASH, SCRUB!) -> Froggy hides in the bubbles -> TRY 3 the WHOLE bottle of bubble soap:
GLUG GLUG... a bubble MOUNTAIN swallows Papa = BUBBLE PAPA with a duck on his head (hook) -> sub BONK -> TRY 4 the giant
bubble wand: the bubble catches Papa and floats him to the ceiling... POP! SPLASH into the tub = TUB PAPA -> sad -> Rory:
a LITTLE soap / WARM water / SCRUB gently / RINSE -> SONG 2 "Ten Big Bubbles" -> TWIST: Froggy blows the wand and floats
away inside a giant bubble -> CHASE through the house (toy blocks HOP, rug SLIDE, drying rack DUCK, door BONK + sock hat;
Rory sniffs the trail) -> QUIZ "What makes bubbles?" -> the bubble POPS, Rory pulls a fluffy towel from his backpack and
catches Froggy -> Rory's backpack ducks ("Found it! Found it!") -> bubble dance -> reprise party -> outro.
Hook (first 5 s): BUBBLE PAPA! -> "How did THIS happen?!" -> "Earlier that day..."."""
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
FX, FS = 480, 0.5
RX, RS = 1830, 0.4             # Rory
TUBX, TUBY = 1350, 760         # tub centre x, rim y
KTX, KTF = 1290, FL - 30       # Barsy sitting in the tub (feet hidden)
KS = 0.62
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); TEAL = (20, 150, 145); PINK = (240, 100, 160); BROWN = (150, 95, 55); GOLD = (255, 200, 40)
ROR = (230, 110, 20); AQUA = (90, 190, 235); MUD = (125, 85, 50); WATER = (150, 205, 245)
WOOD = (190, 130, 75); WOOD2 = (150, 98, 55); WOOD3 = (205, 150, 100)
FOAM = (255, 255, 255); FOAM2 = (220, 235, 250)

mel = S.mel
SONG1 = [
    mel("Bub ~bles up and bub ~bles high,", "G5 E5 G5 E5 C6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Float a ~way in ~to the sky!", "F5 F5 E5 D5 E5 F5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Duck ~y swims and quacks hel ~lo,", "A5 G5 F5 E5 D5 E5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Splish and splash, a ~way we go!", "E5 D5 C5 D5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Scrub your toes and scrub your nose,", "G5 E5 G5 E5 C6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Sniff, sniff, where the bub ~ble goes!", "F5 F5 E5 D5 E5 F5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Warm and clean from head to toe,", "A5 A5 B5 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Bub ~ble bath, and here we go!", "G5 A5 G5 E5 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, bub ~bles in a row,", "C5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Three and four, now watch them grow!", "F5 F5 A5 A5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, float up to the sky,", "D5 D5 F5 F5 A5 G5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, so round and shy!", "E5 E5 G5 G5 C6 B5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, they float a ~way,", "C5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Pop, pop, pop! Hoo ~ray, hoo ~ray!", "F5 F5 A5 A5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Sniff like Ro ~ry, one, two, three,", "A5 G5 F5 E5 D5 E5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("TEN big bub ~bles pop with me!", "G5 G5 E5 C6 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Bub ~ble bath with Ro ~ry, oh!", "G5 A5 G5 E5 D5 D5 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 116, 108, 124
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 15.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 21.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 17.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 17.0), ("chase", 49.0),
         ("quiz", 15.0), ("land", 20.0), ("ducks", 15.0), ("dance", 15.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
GLUG_U, GROW_U, ENG_U, FIND_U, OUT_U = 1.4, 3.6, 5.6, 11.4, 14.0          # try3
HOOK_BEAT, HOOK_U = "try3", ENG_U + 1.4
SPEED = 450.0

DLG = [
    ("open", 0.8, "papa", "Barsy! You're all muddy!"), ("open", 3.6, "papa", "Bath time!"), ("open", 5.4, "kid", "No bath!"),
    ("open", 7.6, "papa", "A BUBBLE bath?"), ("open", 9.6, "kid", "YAY! Bubbles!"),
    ("plan", 0.6, "papa", "First, warm water..."), ("plan", 4.4, "kid", "...then BUBBLES!"), ("plan", 8.4, "star", "And a ducky!"),
    ("meet", 0.6, "kid", "Knock, knock! Who's there?"), ("meet", 4.4, "rory", "Sniff, sniff... FOUND IT!"),
    ("meet", 7.4, "rory", "Your rubber ducky was in the yard!"), ("meet", 11.0, "kid", "My ducky! Thank you, Rory!"),
    ("count", 0.6, "rory", "Sniff! More duckies!"), ("count", 9.0, "kid", "FIVE duckies!"),
    ("try1", 0.6, "papa", "I'll get the towel!"), ("try1", 2.2, "kid", "Papa, the soap!"), ("try1", 8.8, "kid", "Papa is in the basket!"),
    ("try1", 11.6, "rory", "A BASKET PAPA!"), ("try1", 14.6, "papa", "I meant to do that!"), ("try1", 17.6, "kid", "Silly Papa!"),
    ("try2", 0.6, "papa", "Now the shower!"), ("try2", 3.6, "kid", "The hose is wiggling!"), ("try2", 7.6, "papa", "Whoa! Stop, hose!"),
    ("try2", 11.0, "rory", "Sniff... the tap! FOUND IT!"), ("try2", 14.6, "kid", "Papa is all wet!"), ("try2", 17.6, "papa", "Drip, drip..."),
    ("callresp", 0.6, "rory", "Say it with me!"), ("callresp", 4.6, "rory", "Now SPLASH!"), ("callresp", 8.6, "kid", "And SCRUB!"),
    ("froggy", 1.2, "kid", "Where is Froggy?"), ("froggy", 4.4, "papa", "Froggy? Froggy!"), ("froggy", 7.4, "rory", "Sniff, sniff... the bubbles!"),
    ("froggy", 11.4, "frog", "Ribbit! Bubble frog!"), ("froggy", 14.0, "kid", "Froggy was in the bubbles!"),
    ("try3", 0.4, "papa", "MORE bubbles!"), ("try3", 2.4, "kid", "Not the whole bottle!"), ("try3", 7.4, "kid", "Where's Papa?!"),
    ("try3", 9.6, "rory", "Sniff, sniff..."), ("try3", 11.8, "rory", "FOUND HIM!"), ("try3", 14.6, "papa", "Pop! I'm here!"), ("try3", 18.4, "kid", "Bubble Papa!"),
    ("try4", 0.6, "papa", "The BIG bubble wand!"), ("try4", 3.6, "kid", "Papa, it's too big!"), ("try4", 6.6, "papa", "Whoa! I'm floating!"),
    ("try4", 11.4, "kid", "Papa is in my tub!"), ("try4", 14.4, "rory", "Sniff... a TUB Papa!"),
    ("sad", 1.0, "papa", "Bath time is too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "rory", "I found the bath rules!"), ("lesson", 3.6, "rory", "A little soap, warm water..."), ("lesson", 7.2, "rory", "...scrub, and rinse!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Little bubbles!"), ("lesson", 18.2, "rory", "Let's count them! Sniff!"),
    ("twist", 0.6, "kid", "Yay! I'm all clean!"), ("twist", 2.6, "frog", "Ribbit! My turn!"), ("twist", 5.6, "kid", "Froggy is in a bubble!"),
    ("twist", 8.6, "papa", "It's floating away!"), ("twist", 11.6, "rory", "I'll sniff the trail!"), ("twist", 13.8, "rory", "Follow me!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "rory", "Blocks! HOP!"), ("chase", 12.4, "kid", "The rug is slippery!"),
    ("chase", 16.6, "rory", "Wheee! Slide!"), ("chase", 22.0, "kid", "Socks! DUCK!"), ("chase", 27.4, "papa", "Phew!"),
    ("chase", 31.4, "rory", "The door! Look out!"), ("chase", 36.6, "papa", "A sock hat!"), ("chase", 39.4, "rory", "Sniff... a shortcut!"),
    ("chase", 46.0, "kid", "There it is!"),
    ("land", 0.8, "kid", "The bubble will pop!"), ("land", 3.6, "rory", "Sniff... FOUND IT!"), ("land", 7.4, "frog", "Ribbit! Soft towel!"),
    ("land", 10.8, "papa", "Hooray for Rory!"), ("land", 14.2, "kid", "Thank you, Rory!"),
    ("ducks", 0.6, "rory", "Duckies for everyone!"), ("ducks", 4.0, "rory", "Found it! Found it!"), ("ducks", 9.2, "kid", "A duck parade!"),
    ("ducks", 12.0, "papa", "Quack, quack!"),
    ("dance", 0.6, "papa", "Bubble dance! Pop!"), ("dance", 4.8, "kid", "Pop, pop, pop!"), ("dance", 9.2, "rory", "I popped ten!"),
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

def bub(d, x, y, r, a=1.0, shine=True):
    """a soap bubble: rainbow-ish rim + shine."""
    if r < 3: return
    d.ellipse([x - r, y - r, x + r, y + r], outline=(100, 165, 230), width=max(3, int(r * 0.09)))
    d.arc([x - r * 0.92, y - r * 0.92, x + r * 0.92, y + r * 0.92], 200, 260, fill=(250, 150, 210), width=max(2, int(r * 0.06)))
    d.arc([x - r * 0.92, y - r * 0.92, x + r * 0.92, y + r * 0.92], 20, 80, fill=(150, 230, 200), width=max(2, int(r * 0.05)))
    if shine: d.ellipse([x - r * 0.55, y - r * 0.6, x - r * 0.25, y - r * 0.3], fill=(255, 255, 255))

def big_bubble(img, x, y, r):
    """a giant see-through bubble over things."""
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); o = ImageDraw.Draw(ov)
    o.ellipse([x - r, y - r, x + r, y + r], fill=(200, 230, 255, 60))
    img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img); bub(d, x, y, r); return d

def foam(d, x, y, w, h, seed=1, t=0.0, n=None):
    rnd = random.Random(seed); n = n or int(w * h / 2600) + 6
    for k in range(n):
        px, py = x + rnd.uniform(-w / 2, w / 2), y + rnd.uniform(-h / 2, h / 2) * (1 - abs(rnd.uniform(-1, 1)) * 0.2); r = rnd.uniform(30, 62) * (1 + 0.04 * math.sin(t * 3 + k))
        d.ellipse([px - r, py - r, px + r, py + r], fill=FOAM if k % 3 else FOAM2, outline=(195, 215, 240), width=3)

def duck(d, x, y, s=1.0, mirror=False, col=YEL):
    m = -1 if mirror else 1
    d.ellipse([x - 70 * s, y - 34 * s, x + 70 * s, y + 40 * s], fill=col, outline=OUTL, width=max(2, int(5 * s)))
    d.polygon([(x - m * 70 * s, y - 10 * s), (x - m * 100 * s, y - 40 * s), (x - m * 62 * s, y + 8 * s)], fill=col, outline=OUTL)
    hx = x + m * 34 * s
    d.ellipse([hx - 40 * s, y - 100 * s, hx + 40 * s, y - 20 * s], fill=col, outline=OUTL, width=max(2, int(5 * s)))
    d.ellipse([hx + m * 8 * s - 8 * s, y - 76 * s, hx + m * 8 * s + 8 * s, y - 60 * s], fill=OUTL)
    bx = hx + m * 36 * s
    d.polygon([(bx, y - 64 * s), (bx + m * 40 * s, y - 56 * s), (bx, y - 44 * s)], fill=ORANGE, outline=OUTL)

def soap(d, x, y, s=1.0, rot=0.0):
    pts = [(-50, -24), (50, -24), (50, 24), (-50, 24)]; ca, sa = math.cos(rot), math.sin(rot)
    d.polygon([(x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s) for px, py in pts], fill=(255, 170, 200), outline=OUTL)
    d.ellipse([x - 20 * s, y - 10 * s, x + 6 * s, y + 6 * s], fill=(255, 210, 225))

def bottle(d, x, y, s=1.0, rot=0.0):
    L = Image.new("RGBA", (int(160 * s), int(300 * s)), (0, 0, 0, 0)); o = ImageDraw.Draw(L)
    o.rounded_rectangle([20 * s, 70 * s, 140 * s, 290 * s], radius=int(30 * s), fill=(120, 200, 255), outline=OUTL, width=max(2, int(5 * s)))
    o.rectangle([55 * s, 20 * s, 105 * s, 74 * s], fill=(255, 120, 170), outline=OUTL, width=max(2, int(4 * s)))
    o.ellipse([40 * s, 140 * s, 120 * s, 220 * s], fill=(255, 255, 255), outline=OUTL, width=max(2, int(3 * s)))
    bub(o, 80 * s, 180 * s, 26 * s, shine=False)
    L = L.rotate(rot, expand=True, resample=Image.BICUBIC); return L

def wand(d, x, y, s=1.0, rot=0.0, film=True):
    ca, sa = math.cos(rot), math.sin(rot); hx, hy = x + 200 * s * sa, y + 200 * s * ca
    d.line([(x, y), (hx, hy)], fill=(255, 120, 170), width=max(4, int(16 * s)))
    d.ellipse([x - 60 * s, y - 60 * s, x + 60 * s, y + 60 * s], outline=(255, 120, 170), width=max(4, int(14 * s)))
    if film: d.ellipse([x - 48 * s, y - 48 * s, x + 48 * s, y + 48 * s], outline=(190, 225, 255), width=3)

def laundry_basket(d, x, base, front=False, socks=True):
    if not front:
        d.ellipse([x - 160, base - 260, x + 160, base - 200], fill=(170, 120, 70), outline=OUTL, width=4)
        if socks:
            for k, c in enumerate((RED, BLUE, GREEN)): d.rounded_rectangle([x - 110 + 70 * k, base - 290, x - 60 + 70 * k, base - 220], radius=14, fill=c, outline=OUTL, width=3)
    else:
        d.polygon([(x - 160, base - 230), (x + 160, base - 230), (x + 130, base), (x - 130, base)], fill=(215, 170, 110), outline=OUTL)
        for k in range(1, 6): d.line([(x - 160 + 53 * k, base - 230), (x - 130 + 43 * k, base)], fill=(185, 135, 75), width=4)
        for k in range(1, 4): d.line([(x - 155 + 8 * k, base - 230 + 57 * k), (x + 155 - 8 * k, base - 230 + 57 * k)], fill=(185, 135, 75), width=4)
        d.ellipse([x - 160, base - 250, x + 160, base - 210], outline=OUTL, width=5)

def sock_hat(d, a, col=RED):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]) - 220 * s
    d.rounded_rectangle([x - 50, hy - 40, x + 50, hy + 20], radius=18, fill=col, outline=OUTL, width=4)
    d.rounded_rectangle([x + 20, hy - 40, x + 110, hy + 4], radius=18, fill=col, outline=OUTL, width=4)
    d.rectangle([x - 50, hy - 6, x + 50, hy + 12], fill=(255, 255, 255))

def drips(d, a, t, n=7):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    for k in range(n):
        q = (t * 1.2 + k / n) % 1.0; px = x + (k - n / 2) * 60 * s; py = hy - 120 * s + 600 * s * q
        d.ellipse([px - 9, py - 14, px + 9, py + 10], fill=(130, 195, 250), outline=(60, 130, 210), width=2)

def puddle(d, x, base, w=420):
    d.ellipse([x - w / 2, base - 30, x + w / 2, base + 30], fill=WATER, outline=(90, 150, 220), width=4)
    d.ellipse([x - w / 4, base - 16, x + w / 8, base + 4], fill=(200, 230, 255))

def puffs(d, x, y, q, n=9, R=200, col=(255, 255, 255)):
    for k in range(n):
        a = k * 2 * math.pi / n + 0.3; rr = R * (0.3 + q); px, py = x + rr * math.cos(a), y + rr * math.sin(a) * 0.6; r = 50 * (1 - 0.5 * q) + 16
        d.ellipse([px - r, py - r, px + r, py + r], fill=col, outline=(215, 220, 235), width=3)

def towel(d, x, y, w=300, h=200, col=(120, 200, 255)):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=30, fill=col, outline=OUTL, width=5)
    for k in range(3): d.line([(x - w / 2 + 20, y - h / 2 + 30 + 20 * k), (x + w / 2 - 20, y - h / 2 + 30 + 20 * k)], fill=(255, 255, 255), width=5)

def splash_drops(d, x, y, q, n=12, R=360, col=WATER):
    if q < 0 or q > 1: return
    for k in range(n):
        a = math.pi * (0.05 + 0.9 * k / (n - 1)); r = 60 + R * q
        px, py = x + r * math.cos(a), y - r * math.sin(a) * 0.9 + 300 * q * q; rr = 22 * (1 - q) + 6
        d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=col, outline=(80, 150, 220), width=2)

# ---------------- bathroom ----------------
DOORX = 150
def tub_back(d, water=True):
    d.ellipse([TUBX - 380, TUBY - 50, TUBX + 380, TUBY + 50], fill=(235, 240, 248), outline=OUTL, width=6)
    if water: d.ellipse([TUBX - 350, TUBY - 34, TUBX + 350, TUBY + 34], fill=WATER)
def tub_front(d, foamk=1.0, t=0.0, seed=4):
    d.polygon([(TUBX - 380, TUBY), (TUBX + 380, TUBY), (TUBX + 340, TUBY + 160), (TUBX - 340, TUBY + 160)], fill=(250, 252, 255))
    d.chord([TUBX - 380, TUBY - 50 + 30, TUBX + 380, TUBY + 230], 0, 180, fill=(250, 252, 255), outline=OUTL, width=6)
    d.line([(TUBX - 380, TUBY), (TUBX - 372, TUBY + 80)], fill=OUTL, width=6); d.line([(TUBX + 380, TUBY), (TUBX + 372, TUBY + 80)], fill=OUTL, width=6)
    d.arc([TUBX - 380, TUBY - 50, TUBX + 380, TUBY + 50], 0, 180, fill=OUTL, width=6)
    for sx in (-1, 1):
        fx = TUBX + sx * 270; d.ellipse([fx - 40, FL - 40, fx + 40, FL + 20], fill=GOLD, outline=OUTL, width=4)
    d.ellipse([TUBX - 220, TUBY + 60, TUBX - 80, TUBY + 100], fill=(235, 242, 252))
    if foamk > 0.02:
        rnd = random.Random(seed)
        for k in range(int(16 * foamk) + 2):
            px = TUBX - 330 + 660 * rnd.random(); py = TUBY - 10 - 50 * foamk * rnd.random(); r = (26 + 26 * rnd.random()) * (0.6 + 0.4 * foamk) * (1 + 0.05 * math.sin(t * 3 + k))
            d.ellipse([px - r, py - r, px + r, py + r], fill=FOAM if k % 3 else FOAM2, outline=(195, 215, 240), width=3)

def make_bath():
    img = Image.new("RGB", (W, H), (255, 245, 220)); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 440], fill=(250, 240, 215))
    rnd = random.Random(3)
    for k in range(40):
        x, y, r = rnd.uniform(0, W), rnd.uniform(20, 420), rnd.uniform(10, 26); d.ellipse([x - r, y - r, x + r, y + r], outline=(190, 220, 240), width=3)
    for j in range(8):
        for i in range(25):
            c = (175, 222, 238) if (i + j) % 2 == 0 else (200, 235, 245)
            d.rectangle([i * 80, 440 + j * 50, i * 80 + 80, 490 + j * 50], fill=c, outline=(160, 205, 225), width=2)
    d.rectangle([0, 432, W, 446], fill=(255, 255, 255), outline=OUTL, width=3)
    # door (left)
    d.rectangle([DOORX - 120, 200, DOORX + 120, 830], fill=WOOD3, outline=OUTL, width=6); d.ellipse([DOORX + 70, 520, DOORX + 96, 546], fill=GOLD, outline=OUTL)
    for j in range(2): d.rectangle([DOORX - 90, 240 + 290 * j, DOORX + 90, 480 + 290 * j - 30], outline=WOOD2, width=5)
    # window
    d.rectangle([420, 120, 760, 380], fill=(255, 255, 255), outline=OUTL, width=6); d.rectangle([436, 136, 744, 364], fill=(140, 200, 250))
    d.ellipse([620, 160, 700, 240], fill=(255, 235, 120)); K.cloud(d, 520, 260, 0.35)
    d.line([(590, 136), (590, 364)], fill=(255, 255, 255), width=8)
    for sx in (-1, 1): d.polygon([(590 + sx * 190, 110), (590 + sx * 120, 110), (590 + sx * 150, 400), (590 + sx * 210, 400)], fill=(255, 170, 200), outline=OUTL)
    # mirror + shelf
    d.rounded_rectangle([830, 150, 1030, 380], radius=90, fill=(220, 240, 255), outline=OUTL, width=6); d.line([(880, 210), (920, 180)], fill=(255, 255, 255), width=8)
    d.rectangle([1080, 330, 1340, 350], fill=WOOD, outline=OUTL, width=3)
    for k, c in enumerate(((255, 120, 170), (120, 200, 255), (150, 220, 120), (255, 200, 80))):
        d.rounded_rectangle([1100 + 60 * k, 250 - 10 * (k % 2), 1140 + 60 * k, 330], radius=10, fill=c, outline=OUTL, width=3)
    # towel bar
    d.line([(1760, 470), (1900, 470)], fill=(180, 185, 200), width=10); towel(d, 1830, 560, 130, 170, (255, 200, 90))
    # shower
    d.line([(1560, 160), (1560, 640)], fill=(180, 185, 200), width=14); d.line([(1560, 160), (1480, 160)], fill=(180, 185, 200), width=14)
    d.chord([1400, 130, 1520, 220], 0, 180, fill=(200, 205, 220), outline=OUTL, width=4)
    d.ellipse([1540, 600, 1580, 640], fill=(200, 205, 220), outline=OUTL, width=3)
    # floor
    d.rectangle([0, 830, W, H], fill=(245, 248, 255)); d.line([(0, 830), (W, 830)], fill=OUTL, width=5)
    for i in range(0, W, 120):
        for j, y in enumerate(range(830, H, 70)):
            if (i // 120 + j) % 2 == 0: d.rectangle([i, y, i + 120, y + 70], fill=(200, 220, 245))
    d.ellipse([500, 960, 1000, 1060], fill=(255, 190, 210), outline=OUTL, width=4)   # bath mat
    return img
BATH = make_bath()

# ---------------- the house strip for the chase ----------------
def wall(d, c0, c1):
    for k in range(0, W, 80): d.rectangle([k, 0, k + 40, 820], fill=c0); d.rectangle([k + 40, 0, k + 80, 820], fill=c1)
def floor(d, y=830, col=(205, 150, 100)):
    d.rectangle([0, y - 22, W, y + 4], fill=(255, 255, 255), outline=OUTL, width=3)
    d.rectangle([0, y + 4, W, H], fill=col); d.line([(0, y + 4), (W, y + 4)], fill=OUTL, width=4)
    for k in range(5): d.line([(0, y + 40 + 52 * k), (W, y + 40 + 52 * k)], fill=tuple(int(v * 0.88) for v in col), width=3)
def sun_window(d, x0, y0, x1, y1):
    d.rectangle([x0 - 14, y0 - 14, x1 + 14, y1 + 14], fill=(255, 255, 255), outline=OUTL, width=5)
    d.rectangle([x0, y0, x1, y1], fill=(140, 200, 250)); d.chord([x0 - 60, y1 - 60, x1 + 60, y1 + 80], 180, 360, fill=(120, 200, 110))
    K.cloud(d, (x0 + x1) / 2 - 60, y0 + 80, 0.3); d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(255, 255, 255), width=8)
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
        sun_window(d, 300, 200, 700, 520)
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
        sun_window(d, 1200, 200, 1600, 480)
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

def blocks(d, x, base):
    cols = [RED, BLUE, YEL, GREEN, PURP, ORANGE]
    for j, (dx, lv) in enumerate([(-90, 0), (0, 0), (90, 0), (-45, 1), (45, 1), (0, 2)]):
        bx, by = x + dx, base - 80 * lv
        d.rectangle([bx - 40, by - 80, bx + 40, by], fill=cols[j], outline=OUTL, width=5)
        B.big_text(d, (bx, by - 40), "ABCDEF"[j], 44, (255, 255, 255), 1.0)
def rug(d, x, base, w=560):
    d.polygon([(x - w / 2, base), (x + w / 2, base), (x + w / 2 - 50, base - 60), (x - w / 2 + 50, base - 60)], fill=(230, 100, 110), outline=OUTL)
    d.polygon([(x - w / 2 + 40, base - 12), (x + w / 2 - 40, base - 12), (x + w / 2 - 70, base - 48), (x - w / 2 + 70, base - 48)], outline=(255, 220, 120), fill=None)
def rack(d, x, base):
    for sx in (-1, 1): d.line([(x + sx * 200, base), (x + sx * 160, base - 520)], fill=(200, 205, 215), width=14); d.line([(x + sx * 200, base), (x + sx * 160, base - 520)], fill=OUTL, width=2)
    d.line([(x - 170, base - 490), (x + 170, base - 490)], fill=(200, 205, 215), width=12)
    for k in range(5):
        sx_ = x - 130 + 65 * k; col = [RED, BLUE, YEL, GREEN, PINK][k]
        d.polygon([(sx_ - 18, base - 490), (sx_ + 18, base - 490), (sx_ + 18, base - 390), (sx_ + 40, base - 370), (sx_ + 40, base - 346), (sx_ - 18, base - 346)], fill=col, outline=OUTL)
def door_frame(d, x, base):
    d.rectangle([x - 150, base - 700, x + 150, base], outline=WOOD2, width=26); d.rectangle([x - 150, base - 700, x + 150, base], outline=OUTL, width=4)

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def sniff(mix, st, amp=0.18, n=3, found=True): S.rory_sniff_sfx(mix, st, amp, n, found)
def chimes(mix, st, amp=0.12): mix.chime(st, (1046.5, 1318.5, 1568.0, 2093.0), amp)
def swish(mix, st, amp=0.12, up=True): mix.add(st, S.whoosh(0.35, amp, False, seed=int(st * 13) % 97)); mix.add(st, S.whistle_slide(900 if up else 1300, 1300 if up else 900, 0.3, amp * 0.3))
def bonk(mix, st, amp=0.7): S.hit(mix, st, amp); mix.thud(st, amp * 0.7); mix.boing(st + 0.05, amp * 0.5)
def plop(mix, st, amp=0.3): mix.pop(st, amp); mix.tone(st, 420, 0.08, amp * 0.3, "pluck")
def bpop(mix, st, amp=0.25): mix.pop(st, amp); mix.tone(st, 1400, 0.05, amp * 0.25, "pluck")
def splash(mix, st, amp=0.5): mix.add(st, S.whoosh(0.6, amp, False, seed=21)); mix.thud(st, amp * 0.6); mix.pop(st + 0.05, amp * 0.5)
def squeak(mix, st, amp=0.08): mix.add(st, S.whistle_slide(1700, 2300, 0.12, amp))
def quack(mix, st, amp=0.1):
    for k in range(2): mix.add(st + k * 0.22, S.whistle_slide(700, 560, 0.14, amp)); mix.tone(st + k * 0.22, 560, 0.12, amp * 0.5, "toy")
def glug(mix, st, n=4, amp=0.16):
    for k in range(n): mix.tone(st + k * 0.3, 260 - 20 * k, 0.16, amp, "wood"); mix.pop(st + k * 0.3 + 0.05, amp * 0.5)
def spray(mix, st, dur, amp=0.1):
    for k in range(int(dur / 0.1)): mix.add(st + k * 0.1, S.whoosh(0.12, amp, False, seed=k + 70))
def knock(mix, st, amp=0.3):
    for k in range(3): mix.tone(st + k * 0.22, 180, 0.08, amp, "wood"); mix.thud(st + k * 0.22, amp * 0.4)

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
    ST.bed(mix, T, T + 12, "happy", 0.34, 116); mix.boing(T + 5.4, 0.3)
    for k in range(5): bpop(mix, T + 7.8 + k * 0.25, 0.15)
    mix.add(T + 10.0, B.word_yay(), 0.9, mouth="kid"); chimes(mix, T + 10.4, 0.1)
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 100)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    quack(mix, T + 8.8, 0.1); chimes(mix, T + 10.0, 0.12)
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 3.4, "sneaky", 0.34); knock(mix, T + 0.4, 0.3); knock(mix, T + 2.2, 0.3)
    mix.tone(T + 3.4, 400, 0.4, 0.06, "wood"); sniff(mix, T + 3.8, 0.2, 3, True); quack(mix, T + 5.4, 0.1)
    ST.bed(mix, T + 3.6, T + 15, "happy", 0.34, 116); mix.add(T + 11.8, B.word_yay(), 0.9, mouth="kid"); chimes(mix, T + 12.6, 0.12)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["rory"] * 2 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] in (0, 1): [bpop(mix, L["t0"] + 2.0 + k * 0.3, 0.06) for k in range(3)]
        if L["li"] == 2: quack(mix, L["t0"] + 3.0, 0.06)
        if L["li"] == 5: sniff(mix, L["t0"] + 3.0, 0.1, 2, False)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k, st in enumerate(COUNT_C): sniff(mix, T + st - 0.6, 0.1, 2, False); squeak(mix, T + st, 0.1); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
SLIP_U, LAND1_U = 3.0, 6.6
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + SLIP_U, "happy", 0.32, 116); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(4): mix.tone(T + 0.8 + k * 0.5, 300, 0.06, 0.06, "wood")
    squeak(mix, T + SLIP_U, 0.15); mix.add(T + SLIP_U, S.whistle_slide(400, 1400, LAND1_U - SLIP_U, 0.1)); mix.add(T + SLIP_U + 0.2, whoa(), 0.8, mouth="papa")
    ST.bed(mix, T + SLIP_U, T + LAND1_U, "chase", 0.3)
    for k in range(6): swish(mix, T + SLIP_U + 0.2 + k * 0.55, 0.06, k % 2 == 0)
    mix.thud(T + LAND1_U, 0.6); S.hit(mix, T + LAND1_U, 0.5); mix.boing(T + LAND1_U + 0.1, 0.4)
    ST.bed(mix, T + LAND1_U + 0.6, T + 21, "happy", 0.3, 116); mix.add(T + 9.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 18.8 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
ON_U, WILD_U, OFF_U = 2.4, 3.4, 11.6
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + WILD_U, "happy", 0.32, 116); S.banner_sfx(mix, T + 0.2, 0.5); mix.tone(T + ON_U, 900, 0.08, 0.1, "wood")
    spray(mix, T + ON_U, OFF_U - ON_U, 0.1); ST.bed(mix, T + WILD_U, T + OFF_U, "chase", 0.32)
    for k in range(7): mix.add(T + WILD_U + k * 1.1, S.whistle_slide(500 + 100 * (k % 3), 1200, 0.4, 0.05))
    mix.add(T + 7.4, whoa(), 0.8, mouth="papa")
    sniff(mix, T + 10.6, 0.18, 3, True); mix.tone(T + OFF_U, 700, 0.1, 0.12, "wood")
    ST.bed(mix, T + OFF_U + 0.4, T + 21, "happy", 0.3, 112); mix.add(T + 15.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(5): mix.tone(T + 17.0 + k * 0.4, 1400 - 80 * k, 0.06, 0.05, "glock")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.36, 120); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(3): splash(mix, T + 1.6 + k * 0.8, 0.2)
    for k in range(3): splash(mix, T + 5.6 + k * 0.8, 0.25)
    for k in range(8): mix.add(T + 9.6 + k * 0.3, S.whoosh(0.2, 0.08, False, seed=k + 5))
    mix.add(T + 12.8, B.word_yay(), 1.0, mouth="kid")
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 0.6, 0.4); plop(mix, T + 1.4, 0.3)
    sniff(mix, T + 7.0, 0.18, 4, False)
    for k in range(5): bpop(mix, T + 8.4 + k * 0.4, 0.12)
    mix.pop(T + 10.8, 0.6); chimes(mix, T + 11.0, 0.12); mix.add(T + 14.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + GLUG_U, "happy", 0.34, 120); S.banner_sfx(mix, T + 0.1, 0.5)
    glug(mix, T + GLUG_U, 6, 0.18); mix.riser(T + GROW_U, ENG_U - GROW_U, 0.14)
    for k in range(12): bpop(mix, T + GROW_U + k * 0.17, 0.08)
    mix.add(T + ENG_U, S.whoosh(1.0, 0.6, False, seed=17)); mix.thud(T + ENG_U, 0.5); S.hit(mix, T + ENG_U, 0.4)
    ST.bed(mix, T + ENG_U + 0.6, T + FIND_U, "sneaky", 0.32, 100)
    sniff(mix, T + 9.6, 0.18, 4, False); sniff(mix, T + FIND_U, 0.2, 2, True)
    mix.pop(T + OUT_U, 0.6); mix.boing(T + OUT_U + 0.05, 0.4); quack(mix, T + OUT_U + 0.6, 0.12)
    ST.bed(mix, T + OUT_U + 0.4, T + 22, "happy", 0.3, 116); mix.add(T + 16.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 20.0 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
BLOW_U, LIFT_U, POP4_U, TUB4_U = 1.6, 4.6, 8.4, 9.2
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + LIFT_U, "happy", 0.32, 116); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.add(T + BLOW_U, S.whoosh(1.8, 0.25, False, seed=9)); mix.add(T + BLOW_U, S.whistle_slide(300, 700, 2.6, 0.06))
    mix.boing(T + LIFT_U, 0.4); mix.add(T + LIFT_U, S.whistle_slide(500, 1500, POP4_U - LIFT_U, 0.08)); ST.bed(mix, T + LIFT_U, T + POP4_U, "sneaky", 0.3, 96)
    mix.pop(T + POP4_U, 0.9); mix.add(T + POP4_U, S.whistle_slide(1500, 400, TUB4_U - POP4_U, 0.12)); splash(mix, T + TUB4_U, 0.7)
    ST.bed(mix, T + TUB4_U + 0.6, T + 19, "happy", 0.3, 116); mix.add(T + 12.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); sniff(mix, T + 13.8, 0.1, 2, False)
    quack(mix, T + 16.4, 0.1)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("A LITTLE soap", 1.0, 3.0), ("WARM water", 3.6, 5.0), ("SCRUB, scrub", 5.4, 7.0), ("RINSE off!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100); sniff(mix, T + 0.2, 0.12, 2, True)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    for k in range(3): bpop(mix, T + 15.6 + k * 0.5, 0.15)
    sniff(mix, T + 19.2, 0.12, 2, False)
GL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): GL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["rory"] * 2 + ["all"] * 6, chords=("C", "F", "G", "C"))
    for k, ht in enumerate(GL_T): bpop(mix, ht, 0.08); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
FBLOW_U, FLOAT_U = 3.0, 4.4
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + FLOAT_U, "happy", 0.32, 116)
    mix.boing(T + 2.4, 0.4); mix.add(T + FBLOW_U, S.whoosh(1.2, 0.25, False, seed=9)); mix.add(T + FBLOW_U, S.whistle_slide(300, 800, 1.4, 0.06))
    mix.add(T + FLOAT_U, S.whistle_slide(600, 1200, 2.4, 0.08)); ST.bed(mix, T + FLOAT_U + 0.4, T + 17, "chase", 0.36); sniff(mix, T + 11.6, 0.18, 3, False)
BLK_U, RUG_U, RACK_U, DOOR_U = 8.0, 17.0, 26.0, 32.0
WX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (WX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 49, "chase", 0.42)
    for k in range(int(49 / 0.6)): mix.tone(T + k * 0.6, 200 + 30 * (k % 2), 0.05, 0.04, "wood")
    for k in range(int(49 / 3.0)): bpop(mix, T + 1.5 + k * 3.0, 0.05)
    bu = BLK_U + PAPA_LAG; mix.boing(T + bu, 0.5); mix.tone(T + bu + 0.3, 600, 0.1, 0.1, "wood")
    ru = RUG_U + PAPA_LAG; mix.add(T + ru, S.whistle_slide(700, 1300, 1.4, 0.1)); mix.add(T + ru, S.whoosh(1.4, 0.2, False, seed=3))
    du = RACK_U + PAPA_LAG; mix.add(T + du - 0.2, S.whoosh(0.4, 0.25)); mix.tone(T + du + 0.1, 700, 0.1, 0.1, "wood")
    nu = DOOR_U + PAPA_LAG; bonk(mix, T + nu, 0.7); mix.pop(T + nu + 0.5, 0.3)
    sniff(mix, T + 39.4, 0.2, 3, True); mix.riser(T + 45.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
POPL_U, TOWEL_U, CATCH_U = 2.4, 3.8, 5.2
@a
def A_land(mix, T):
    ST.bed(mix, T, T + POPL_U, "chase", 0.4); mix.pop(T + POPL_U, 0.9); mix.add(T + POPL_U, S.whistle_slide(1400, 500, CATCH_U - POPL_U, 0.1))
    sniff(mix, T + 3.2, 0.2, 2, True); mix.add(T + TOWEL_U, S.whoosh(0.4, 0.3)); mix.thud(T + CATCH_U, 0.3); mix.boing(T + CATCH_U + 0.05, 0.4)
    ST.bed(mix, T + CATCH_U + 0.6, T + 18, "happy", 0.3, 116); mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
DUCK_T = [4.0, 5.0, 6.0, 7.0, 8.0]
@a
def A_ducks(mix, T):
    ST.bed(mix, T, T + 15, "happy", 0.32, 112); sniff(mix, T + 1.4, 0.16, 3, False)
    for k, st in enumerate(DUCK_T): squeak(mix, T + st, 0.12); plop(mix, T + st + 0.6, 0.2); mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6", "E6"][k]], 0.2, 0.1, "glock")
    quack(mix, T + 9.6, 0.12); quack(mix, T + 12.4, 0.12)
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.36, 124)
    for k in range(18): bpop(mix, T + 1.0 + k * 0.6, 0.15)
    mix.add(T + 11.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); sniff(mix, e + 3.0, 0.16, 3, True); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    sniff(mix, T + 9.0, 0.16, 3, True)

MOUTH = {}

# ---------------- scene helpers ----------------
def cast(sc, papa=True, kid=True, frog=True, star=True, rory=None, tub=True):
    """tub=True: Barsy sits in the bathtub."""
    t = sc.t; br = math.sin(t * 2.2)
    if rory is None: rory = sc.te >= TL["meet"] + 3.6
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4))
    if kid:
        if tub: sc.actor("kid", "kid", KTX, KTF, KS, z=0, tub=True, noshadow=True, arm=110 + 15 * br, arm_l=-40, look=(-14, 4))
        else: sc.actor("kid", "kid", 300, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 1000 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if rory: sc.actor("rory", "rory", RX, FL, RS, z=3, arm=30 + 8 * br, arm_l=-30, look=(-12, 4), mirror=True)

def hop(u, f=8, amp=40, base=FL): return base - abs(math.sin(u * f)) * amp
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

def rory_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=True); k.update(kw)
    return sc.actor("rory", "rory", x, feet, RS, **k)

def kid_cheer(sc, u, laugh=True):
    k = sc.A["kid"]
    if k.get("tub"): k.update(arm=170, arm_l=-170, laugh=laugh, feet=hop(u, 6, 26, KTF))
    else: k.update(arm=170, arm_l=-170, laugh=laugh, feet=hop(u, 6, 30))

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, rory=False, tub=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    Kd.update(x=420, tint=(MUD, 0.45), look=(20, 0)); sc.mudkid = True; sc.tubfoam = 0.2
    P.update(x=820, mirror=True, look=(-20, 10), brows=1 if u < 3.0 else 0, arm=150 if 3.6 < u < 5.4 else 30)
    if 5.4 < u < 7.4: Kd.update(arm=60, arm_l=-60, brows=2, look=(-30, 0))
    if 7.6 < u < 9.6: P.update(arm=150, arm_l=-60, laugh=True); sc.over.append(lambda img, d: [bub(d, 1000 + 90 * k, 520 - 120 * ((u - 7.6) * 0.6 + k * 0.2) % 300, 26 + 8 * (k % 3)) for k in range(5)])
    if u > 9.6: kid_cheer(sc, u); P.update(laugh=True, arm=150, arm_l=-150)
    if 5.4 < u < 7.2: sc.word("NO BATH!", 420, 300, 100, BROWN, u - 5.4)
    if 9.6 < u < 11.6: sc.word("BUBBLES!", 1000, 300, 110, AQUA, u - 9.6)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 200, "Bubble Bath Day!", 130, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc):
    cast(sc, rory=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0:
            for j in range(3): d.ellipse([cx - 24 + 24 * j - 9, cy - 20 + 18 * (j % 2) - 14, cx - 24 + 24 * j + 9, cy - 20 + 18 * (j % 2) + 10], fill=AQUA, outline=OUTL, width=2)
        elif k == 1: bub(d, cx - 12, cy + 4, 26); bub(d, cx + 18, cy - 16, 16)
        elif k == 2: duck(d, cx, cy + 20, 0.42)
        elif k == 3: soap(d, cx, cy, 0.8, -0.3)
        else: heart(d, cx, cy + 6, 34, PINK)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        lab = ["WATER", "BUBBLES", "DUCKY", "SCRUB", "CLEAN!"][k]
        B.big_text(d, (cx, cy + 100), lab, 42, BLUE if k < 4 else ORANGE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, rory=False); sc.tubfoam = 0.3 + 0.7 * clamp((u - 4.4) / 1.0)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 760, 330, 1000, 320, step, u))
    sc.A["papa"].update(x=560, arm=150 if u > 0.6 else 30, arm_l=-40, look=(20, -30)); sc.A["kid"].update(look=(-30, -30))
    if u > 8.4: sc.ducky = True
    if u > 10.0:
        sc.ui.append(lambda img, d: B.big_text(d, (1560, 330), "= CLEAN!", 100, ORANGE, pop(u - 10.0, 0.3)))
        kid_cheer(sc, u)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, rory=False); P = sc.A["papa"]; Kd = sc.A["kid"]; sc.tubfoam = 1.0
    sc.door = clamp((u - 3.2) / 0.4)
    for st in (0.4, 2.2):
        if st < u < st + 1.0: sc.word("KNOCK! KNOCK!", DOORX + 260, 300, 80, WOOD2, u - st)
    Kd.update(look=(-40, -10)); P.update(look=(-40, 0), x=820)
    if u > 3.4:
        q = u - 3.4; rx = DOORX + 40 + 260 * ease(clamp(q / 1.0))
        kw = dict(sniff=1.0 if q < 1.2 else 0.0, laugh=1.2 < q < 2.4 or q > 8.0, arm=160 if 1.0 < q < 7.0 else 30, arm_l=-60, mirror=False, tailup=1.0 if q > 8.0 else 0.0, look=(14, 4))
        rory_at(sc, rx, FL, z=5, **kw)
        if 1.0 < q < 7.6: sc.over.append(lambda img, d: duck(d, rx + 130, FL - 300, 0.6))
        if 1.0 < q < 2.2: sc.word("FOUND IT!", rx + 330, 430, 100, ROR, q - 1.0)
        if q >= 7.6: sc.ducky = True
        if 7.0 < q < 7.6: dq = (q - 7.0) / 0.6; dx, dy = arc((rx + 130, FL - 300), (TUBX - 60, TUBY - 30), dq, 240); sc.over.append(lambda img, d: duck(d, dx, dy, 0.6))
        if q > 7.6: kid_cheer(sc, u)
        if q > 9.6: P.update(laugh=True, arm=150, arm_l=-150)
    if 5.0 < u < 8.4: sc.ui.append(lambda img, d: ST.name_card(d, 700, 190, "RORY", "the Raccoon!", u - 5.0, ROR))

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2); sc.tubfoam = 1.0; sc.ducky = True
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    Kd = sc.A["kid"]; Kd.update(arm=140 + 25 * sw, arm_l=-140 + 25 * sw, laugh=True, feet=KTF - abs(math.sin(ph * math.pi)) * 18)
    P = sc.A["papa"]; P.update(x=560, arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    R_ = sc.A["rory"]; R_.update(x=300, mirror=False, laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30, tailup=1.0)
    sc.A["frog"].update(x=880)
    if li == 5: R_.update(sniff=1.0, laugh=False)
    if li in (4, 6): P.update(arm=95 + 40 * math.sin(ph * math.pi * 2))
    def deco(img, d):
        for k in range(9):
            q = ((t * 0.12 + k / 9) % 1.0); x = 200 + 190 * k + 40 * math.sin(t + k); y = 860 - 760 * q
            bub(d, x, y, 22 + 10 * (k % 3))
        if li == 7:
            for k in range(5): heart(d, 500 + 230 * k, 300 - 30 * math.sin(t * 3 + k), 28)
    sc.over.append(deco)

CNT_X = [1080, 1220, 1360, 1500, 1640]
@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); R_ = sc.A["rory"]; sc.tubfoam = 1.0; sc.ducky = True
    sc.A["papa"].update(x=560, look=(30, 10)); R_.update(x=RX)
    def ducks(img, d):
        for k, st in enumerate(COUNT_C):
            if u < st: continue
            q = clamp((u - st) / 0.6); x, y = arc((RX - 60, FL - 260), (CNT_X[k], TUBY - 20 + 6 * math.sin(t * 3 + k)), q, 260)
            duck(d, x, y, 0.5, mirror=k % 2 == 0, col=[YEL, PINK, AQUA, GREEN, ORANGE][k])
    sc.mid.append(ducks)
    if any(st - 0.7 < u < st for st in COUNT_C): R_.update(sniff=1.0)
    elif any(st < u < st + 0.5 for st in COUNT_C): R_.update(arm=160, arm_l=-60, laugh=True)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), CNT_X[k], 520, 90, ROR, u - st)
        if st + 0.6 < u < st + 1.1: sc.A["kid"].update(arm=150, laugh=True)
    def ui(img, d):
        n = sum(1 for st in COUNT_C if u >= st)
        for k in range(5):
            x = 100 + k * 110
            d.ellipse([x - 40, 60, x + 40, 140], fill=(255, 240, 180) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: duck(d, x, 118, 0.38, col=[YEL, PINK, AQUA, GREEN, ORANGE][k])
        if u > 8.6: B.big_text(d, (W / 2, 240), "5 duckies!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        kid_cheer(sc, u); sc.A["papa"].update(arm=160, arm_l=-160, laugh=True)
        R_.update(laugh=True, arm=160, arm_l=-160, tailup=1.0)

# ---------------- TRY 1: the soap -> slide -> BASKET PAPA ----------------
BASKX = 330; SOAPX = 880
def t1_pos(u):
    if u < SLIP_U: return 640 + (SOAPX - 640) * clamp((u - 0.6) / (SLIP_U - 0.6)), FL, 0.0
    q = clamp((u - SLIP_U) / (LAND1_U - SLIP_U))
    return SOAPX + (BASKX - SOAPX) * ease(q), FL - 200 * math.sin(math.pi * q), -720 * q
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; R_ = sc.A["rory"]; sc.tubfoam = 1.0; sc.ducky = True
    badge_ui(sc, 1, "THE SOAP!", PINK, None if u < 18.6 else False)
    sc.A["frog"].update(x=600)
    sc.under.append(lambda img, d: laundry_basket(d, BASKX, FL + 20))
    if u < SLIP_U:
        x, f, r = t1_pos(u); P.update(x=x, mirror=False, look=(-10, 20), arm=60 + 20 * math.sin(u * 8), arm_l=-60, feet=FL - abs(math.sin(u * 6)) * 10)
        sc.under.append(lambda img, d: soap(d, SOAPX + 40, FL + 10, 1.0))
        if 2.2 < u: sc.A["kid"].update(arm=170, arm_l=-60, brows=1, mouth=0.8)
    elif u < LAND1_U:
        x, f, r = t1_pos(u); q = (u - SLIP_U) / (LAND1_U - SLIP_U)
        P.update(x=x, rot=r, cy=f - 300, feet=f, noshadow=True, arm=170, arm_l=-170, mouth=0.9, brows=1)
        sx = SOAPX + 40 + 900 * q
        if sx < W + 100: sc.over.append(lambda img, d: soap(d, sx, FL + 10 - 40 * abs(math.sin(q * 20)), 1.0, q * 12))
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x + 260 if q > 0.4 else x - 260, f - 300, 1 if q > 0.4 else -1, 3, 120))
        if q < 0.35: sc.word("SLIP!", SOAPX, 330, 130, PINK, u - SLIP_U)
        sc.A["kid"].update(arm=170, arm_l=-170, brows=1, mouth=0.9)
    else:
        q = u - LAND1_U
        P.update(x=BASKX, feet=FL - 40, arm=150, arm_l=-150, brows=1 if q < 3.0 else 0, laugh=q > 5.0, look=(10, 0), z=1)
        sc.basketpapa = True
        if q < 1.0: sc.word("PLOP!", BASKX + 300, 330, 130, ORANGE, q); sc.shake = 8 * (1 - q)
        if 1.2 < q < 4.4: sc.word("BASKET PAPA!", 700, 180, 120, ORANGE, q - 1.2)
        if q > 1.4: kid_cheer(sc, u)
        if q > 4.8: R_.update(laugh=True, arm=160, arm_l=-160, tailup=1.0)

# ---------------- TRY 2: the WILD shower hose -> WET PAPA ----------------
NOZX = 1100
def hose_tip(u, t):
    if u < WILD_U: return NOZX, FL - 330
    k = clamp((OFF_U - u) / 0.6) if u > OFF_U - 0.6 else 1.0
    return NOZX - 120 + 260 * math.sin(t * 3.1) * k, FL - 420 + 220 * math.sin(t * 4.7 + 1) * k
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; R_ = sc.A["rory"]; sc.tubfoam = 1.0; sc.ducky = True
    badge_ui(sc, 2, "THE SHOWER HOSE!", AQUA, None if u < 18.6 else False)
    sc.A["frog"].update(x=420)
    hx, hy = hose_tip(u, t)
    wet = clamp((u - 5.0) / 3.0)
    px = 860 + (60 * math.sin(t * 3.1) if WILD_U < u < OFF_U else 0)
    P.update(x=px, mirror=False, arm=95, arm_l=-60, look=(30, -20), brows=1 if u > WILD_U else 0, mouth=0.8 if WILD_U < u < OFF_U else None, tilt=10 * math.sin(t * 3.1) if WILD_U < u < OFF_U else 0)
    if P.get("mouth") is None: P.pop("mouth", None)
    if wet > 0: P.update(tint=(AQUA, 0.25 * wet)); sc.wetpapa = wet
    def hose(img, d):
        pts = [(1560, 620)]
        for k in range(1, 9):
            q = k / 8; pts.append((1560 + (hx - 1560) * q + 60 * math.sin(t * 6 + k) * q * (1 if WILD_U < u < OFF_U else 0.1), 620 + (hy - 620) * q + 140 * math.sin(math.pi * q)))
        d.line(pts, fill=(180, 185, 200), width=20); d.line(pts, fill=OUTL, width=3)
        d.ellipse([hx - 40, hy - 40, hx + 40, hy + 40], fill=(200, 205, 220), outline=OUTL, width=4)
        if ON_U < u < OFF_U:
            a = math.atan2(hy - (FL - 420), hx - NOZX) + math.pi * 0.5 * math.sin(t * 5)
            for j in range(4):
                for k in range(8):
                    qq = ((t * 2 + k / 8) % 1.0); dx, dy = math.cos(a + 0.12 * (j - 1.5)), math.sin(a + 0.12 * (j - 1.5))
                    px_, py_ = hx + dx * 500 * qq, hy + dy * 500 * qq + 200 * qq * qq
                    d.ellipse([px_ - 9, py_ - 9, px_ + 9, py_ + 9], fill=(150, 210, 255), outline=(80, 150, 220), width=2)
    sc.mid.append(hose)
    if WILD_U < u < WILD_U + 1.6: sc.word("WIGGLE! WIGGLE!", 1100, 200, 90, AQUA, u - WILD_U)
    if 5.0 < u < 6.6: sc.word("SPLISH!", 500, 300, 110, BLUE, u - 5.0)
    if 6.6 < u < 8.2: sc.word("SPLASH!", 1500, 300, 110, BLUE, u - 6.6)
    if u > WILD_U: sc.A["kid"].update(arm=170, arm_l=-170, brows=1 if u < OFF_U else 0, laugh=u > 12.0, mouth=0.9 if u < OFF_U else None)
    if sc.A["kid"].get("mouth") is None: sc.A["kid"].pop("mouth", None)
    if 9.6 < u < OFF_U: R_.update(x=RX - 260 * ease(clamp((u - 9.6) / 1.0)), run=1.0 if u < 10.6 else 0.0, sniff=1.0)
    elif u >= OFF_U: R_.update(x=RX - 260, arm=160, arm_l=-30, laugh=u > 12.4, tailup=1.0 if u > 12.4 else 0.0)
    if OFF_U < u < OFF_U + 1.2: sc.word("FOUND IT!", RX - 300, 250, 90, ROR, u - OFF_U)
    if u > OFF_U:
        sc.under.append(lambda img, d: puddle(d, px, FL + 20, 520))
        if 13.0 < u < 16.2: sc.word("WET PAPA!", 640, 220, 120, BLUE, u - 13.0)
        if u > 14.4: kid_cheer(sc, u)

# ---------------- call & response ----------------
@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); R_ = sc.A["rory"]; R_.update(x=300, mirror=False); sc.tubfoam = 1.0; sc.ducky = True
    sc.A["frog"].update(x=880)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 150), "SPLISH!", 150, AQUA, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 150), "SPLASH!", 150, BLUE, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 150, "SCRUB, SCRUB!", 150, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, PURP, y=300))
    for st in (1.6, 2.4, 3.2, 5.6, 6.4, 7.2):
        if st < u < st + 0.6: sc.over.append(lambda img, d, q=(u - st) / 0.6: splash_drops(d, TUBX - 60, TUBY - 20, q, 10, 260))
    if 1.4 < u < 8.4:
        for nm in ("papa", "rory"): sc.A[nm].update(arm=160 if int(u * 4) % 2 else 120, arm_l=-30, laugh=True)
        sc.A["kid"].update(arm=170 if int(u * 4) % 2 else 110, arm_l=-170 if int(u * 4) % 2 else -110, laugh=True)
    if 9.4 < u < 13.4:
        sw = math.sin(u * 12)
        for nm in ("papa", "rory", "kid"): sc.A[nm].update(arm=95 + 40 * sw, arm_l=-95 + 40 * sw, laugh=True)
        sc.over.append(lambda img, d: [bub(d, TUBX - 200 + 90 * k, TUBY - 100 - 60 * ((u * 1.2 + k * 0.3) % 2), 20 + 6 * (k % 3)) for k in range(6)])

# ---------------- Froggy hides in the bubbles ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; R_ = sc.A["rory"]; sc.tubfoam = 1.0; sc.ducky = True
    hide = (TUBX + 220, TUBY - 30)
    if u < 0.6: F.update(x=880)
    elif u < 1.4: fx, fy = arc((880, FL + 5), (hide[0], hide[1] + 40), (u - 0.6) / 0.8, 460); F.update(x=fx, feet=fy, z=6, noshadow=True)
    else: F.update(nodraw=True)
    if 1.4 < u < 2.0: sc.word("PLOP!", hide[0], 420, 80, GREEN, u - 1.4)
    if 1.4 < u < 10.8:
        sc.over.append(lambda img, d: foam(d, hide[0], hide[1] - 30, 260, 120, 9, t))
        if 3.0 < u: sc.over.append(lambda img, d: [d.ellipse([hide[0] - 30 + 40 * j - 12, hide[1] - 92 - 12, hide[0] - 30 + 40 * j + 12, hide[1] - 92 + 12], fill=(255, 255, 255), outline=OUTL, width=3) for j in range(2)] if int(u * 1.5) % 3 else None)
    if 3.6 < u < 7.4:
        sc.A["papa"].update(look=(-30 if (u * 0.8) % 2 < 1 else 30, 10), x=PX - 80 * math.sin((u - 3.6) * 1.2), brows=1)
        sc.A["kid"].update(look=(30, 10) if (u * 0.6) % 2 < 1 else (-30, 10))
        if u > 4.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Where is Froggy?", 110, GREEN, pop(u - 4.0, 0.3)))
    R_.update(x=RX - 60, sniff=1.0 if 7.0 < u < 10.8 else 0.0, laugh=u > 11.4, arm=150 if u > 11.4 else 30, arm_l=-150 if u > 11.4 else -30, tailup=1.0 if u > 11.4 else 0.0)
    if 8.0 < u < 10.8: sc.over.append(lambda img, d: S.ring(d, hide[0], hide[1] - 40, 160 + 8 * math.sin(u * 8), YEL, 10))
    if u > 10.8:
        q = u - 10.8; F.update(nodraw=False, x=hide[0], feet=hide[1] + 30 - 70 * ease(clamp(q / 0.3)), z=7, noshadow=True, s=0.42)
        if q < 1.0: sc.over.append(lambda img, d: puffs(d, hide[0], hide[1] - 60, q, 9, 160))
        if q < 1.2: sc.word("POP!", hide[0] - 380, 420, 110, GREEN, q)
        if u > 14.0: kid_cheer(sc, u)

# ---------------- TRY 3: the WHOLE bottle -> BUBBLE MOUNTAIN -> BUBBLE PAPA (hook) ----------------
P3X = 860
def mountain(d, k, t, x=1180, seed=6):
    if k <= 0: return
    rnd = random.Random(seed); n = int(70 * k) + 6
    for j in range(n):
        lv = rnd.random() ** 0.7; w = 900 * k * (1 - lv * 0.85); px = x + rnd.uniform(-w / 2, w / 2); py = FL - 20 - 620 * k * lv; r = (50 + 40 * rnd.random()) * (0.5 + 0.5 * k)
        r *= 1 + 0.04 * math.sin(t * 3 + j)
        d.ellipse([px - r, py - r, px + r, py + r], fill=FOAM if j % 3 else FOAM2, outline=(195, 215, 240), width=3)
def papa_foam(d, a, t, k=1.0, seed=11):
    """BUBBLE PAPA: foam all over Papa, face peeking out, a ducky on top."""
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); rnd = random.Random(seed)
    for j in range(int(26 * k) + 2):
        ang = rnd.uniform(0, 2 * math.pi); rr = rnd.uniform(0.55, 1.0)
        px, py = x + 300 * s * rr * math.cos(ang), hy + 130 * s + 470 * s * rr * math.sin(ang) * 0.9
        if abs(px - x) < 150 * s and abs(py - hy - 20 * s) < 120 * s: continue
        r = (40 + 30 * rnd.random()) * s / 0.74 * (1 + 0.05 * math.sin(t * 3 + j))
        d.ellipse([px - r, py - r, px + r, py + r], fill=FOAM if j % 3 else FOAM2, outline=(195, 215, 240), width=3)
    for j in range(7):
        ang = math.pi * (1.05 + 0.9 * j / 6); px, py = x + 230 * s * math.cos(ang), hy - 60 * s + 200 * s * math.sin(ang); r = 58 * s / 0.74
        d.ellipse([px - r, py - r, px + r, py + r], fill=FOAM, outline=(195, 215, 240), width=3)
    duck(d, x + 10, hy - 300 * s, 0.6 * s / 0.74)
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; R_ = sc.A["rory"]; sc.tubfoam = 1.0; sc.ducky = True
    badge_ui(sc, 3, "MORE BUBBLES!", AQUA, None if u < 20.0 else False)
    sc.A["frog"].update(x=420); R_.update(x=300, mirror=False)
    mk = clamp((u - GROW_U) / (ENG_U - GROW_U)) * (1 - 0.75 * clamp((u - OUT_U) / 1.0))
    P.update(x=P3X, mirror=False, look=(30, -10))
    if u < GROW_U:
        P.update(arm=150, arm_l=-40, laugh=u < 2.0, brows=1 if u > 2.6 else 0)
        sc.over.append(lambda img, d: img.paste(L := bottle(d, 0, 0, 0.8, -100 * clamp((u - 1.0) / 0.4)), (int(P3X + 150), int(FL - 640)), L))
        if GLUG_U < u: sc.over.append(lambda img, d: [d.ellipse([P3X + 380 + 14 * math.sin(u * 9 + j) - 14, FL - 500 + 60 * j + 30 * ((u * 3) % 1) - 14, P3X + 380 + 14 * math.sin(u * 9 + j) + 14, FL - 500 + 60 * j + 30 * ((u * 3) % 1) + 14], fill=(170, 220, 255), outline=(90, 150, 220), width=2) for j in range(4)])
        if GLUG_U < u < GROW_U: sc.word("GLUG! GLUG!", 460, 260, 100, AQUA, u - GLUG_U)
        if u > 2.4: Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.8)
    elif u < ENG_U:
        P.update(arm=170, arm_l=-170, mouth=0.9, brows=1, x=P3X - 60 * (u - GROW_U))
        sc.word("UH-OH!", 960, 200, 120, RED, u - GROW_U)
        Kd.update(arm=170, arm_l=-170, mouth=0.9)
    else:
        q = u - ENG_U
        if u < FIND_U: P.update(nodraw=True)
        if u >= FIND_U and u < OUT_U: P.update(x=P3X - 120, nodraw=True)
        if u >= OUT_U:
            qq = u - OUT_U; P.update(x=P3X - 120, feet=FL - 120 * math.sin(math.pi * clamp(qq / 0.5)), arm=170, arm_l=-170, laugh=qq > 1.0, mouth=0.9 if qq < 1.0 else None, brows=0)
            if P.get("mouth") is None: P.pop("mouth", None)
            sc.bubblepapa = 1.0 if qq < 6.0 else 1.0 - clamp((qq - 6.0) / 1.0)
            if qq < 1.0: sc.over.append(lambda img, d: puffs(d, P3X - 120, FL - 400, qq, 10, 260))
            if 1.0 < qq < 4.4 and not sc.hook: sc.word("BUBBLE PAPA!", 960, 200, 120, AQUA, qq - 1.0)
            if qq > 1.2: kid_cheer(sc, u)
            if qq > 2.0: R_.update(laugh=True, arm=160, arm_l=-160, tailup=1.0)
        if 7.4 < u < FIND_U: Kd.update(look=(-40, 0), brows=1)
        if 9.0 < u < OUT_U:
            R_.update(x=300, sniff=1.0 if u < FIND_U + 0.6 else 0.0, arm=160 if u > FIND_U + 0.6 else 30, laugh=u > FIND_U + 0.6)
            if FIND_U < u < FIND_U + 1.4: sc.word("FOUND HIM!", 560, 170, 100, ROR, u - FIND_U)
    if mk > 0 and not sc.hook: (sc.mid if u < OUT_U else sc.under).append(lambda img, d: mountain(d, mk, t, P3X + 60))
    if sc.hook and u > ENG_U:
        P.update(nodraw=False, x=P3X - 60, feet=FL, arm=170, arm_l=-170, mouth=0.9, brows=1); sc.bubblepapa = 1.0; sc.hookmk = True

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]; sc.tubfoam = 1.0; sc.ducky = True
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 200))

# ---------------- TRY 4: the giant bubble wand -> floating Papa -> POP -> TUB PAPA ----------------
P4X = 760
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; R_ = sc.A["rory"]; sc.tubfoam = 0.8; sc.ducky = True
    badge_ui(sc, 4, "THE BIG WAND!", PINK, None if u < 17.0 else False)
    sc.A["frog"].update(x=330); R_.update(x=RX)
    if u < LIFT_U:
        grow = clamp((u - BLOW_U) / (LIFT_U - BLOW_U))
        P.update(x=P4X, mirror=False, arm=95, arm_l=-60, look=(30, 0), mouth=0.5 if u > BLOW_U else None, brows=1 if u > 3.4 else 0)
        if P.get("mouth") is None: P.pop("mouth", None)
        wx, wy = P4X + 250, FL - 520
        sc.over.append(lambda img, d: wand(d, wx, wy, 1.4, -0.4, film=grow < 0.05))
        if grow > 0.02:
            br = 60 + 340 * grow; bx = wx + 40 + br * 0.6 - 360 * clamp((u - 3.8) / 0.8)
            sc.over.append(lambda img, d: big_bubble(img, bx, FL - 450, br))
        if BLOW_U < u < BLOW_U + 1.6: sc.word("BLOW!", P4X + 520, 330, 110, PINK, u - BLOW_U)
        if u > 3.6: Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.8)
    elif u < POP4_U:
        q = (u - LIFT_U) / (POP4_U - LIFT_U); x = P4X + (TUBX - P4X) * ease(q); cy = FL - 330 - 280 * math.sin(math.pi * min(1.0, q * 1.3)) * 0.9 - 40 * math.sin(u * 3)
        P.update(x=x, rot=12 * math.sin(u * 2), cy=cy, feet=cy + 300, noshadow=True, arm=150, arm_l=-150, mouth=0.9 if q < 0.3 else 0.4, look=(0, 20))
        sc.over.append(lambda img, d: big_bubble(img, x, cy, 400))
        if q < 0.4: sc.word("FLOATING!", 1300, 180, 100, PINK, u - LIFT_U)
        Kd.update(look=(-20, -40), arm=170, arm_l=-170, laugh=q > 0.4)
    else:
        q = u - POP4_U
        if u < TUB4_U:
            qq = q / (TUB4_U - POP4_U); cy = (FL - 330 - 280 * math.sin(math.pi * 1.0) * 0.9) + (TUBY - 150 - (FL - 330)) * qq ** 2
            P.update(x=TUBX + 120, rot=0, cy=None, feet=cy + 300 + 200 * qq ** 2, noshadow=True, arm=170, arm_l=-170, mouth=0.9)
            if q < 0.6: sc.over.append(lambda img, d: puffs(d, TUBX + 120, FL - 500, q / 0.6, 12, 320, (220, 240, 255)))
            sc.word("POP!", TUBX - 420, 260, 140, PINK, q)
        else:
            qq = u - TUB4_U
            P.update(x=TUBX + 160, feet=FL + 30, tub=True, noshadow=True, arm=170, arm_l=-170, brows=1 if qq < 2.6 else 0, laugh=qq > 3.0, z=0)
            if qq < 1.0: sc.over.append(lambda img, d: splash_drops(d, TUBX + 100, TUBY - 20, qq, 14, 420)); sc.word("SPLASH!", 700, 300, 140, BLUE, qq); sc.shake = 8 * (1 - qq)
            if 1.0 < qq < 4.0: sc.word("TUB PAPA!", 760, 200, 120, BLUE, qq - 1.0)
            Kd.update(x=TUBX - 160, laugh=qq > 1.0, arm=170, arm_l=-170, brows=1 if qq < 1.0 else 0, feet=hop(u, 6, 20, KTF) if 1.0 < qq < 4.0 else KTF)
            if qq > 4.4: R_.update(laugh=True, arm=160, arm_l=-160, tailup=1.0)
    if P.get("cy") is None and "cy" in P: P.pop("cy")

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); sc.tubfoam = 0.5; sc.ducky = True
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760, tint=(AQUA, 0.15))
    sc.A["rory"].update(look=(-10, 20), brows=2, x=RX)
    sc.A["kid"].update(brows=2, look=(-20, 10), arm=110, arm_l=-30)
    sc.A["frog"].update(x=450)
    sc.under.append(lambda img, d: puddle(d, 760, FL + 20, 520))

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); R_ = sc.A["rory"]; P = sc.A["papa"]; Kd = sc.A["kid"]; sc.tubfoam = 0.4; sc.ducky = True
    R_.update(x=1000, arm=150, arm_l=-40, look=(-10, 10), mirror=True)
    P.update(x=560, look=(30, 10)); sc.A["frog"].update(x=330)
    def steps(img, d):
        if u > 10.6: return
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 96 + k * 82; kk = pop(u - st, 0.3)
            d.rounded_rectangle([30, y - 36, 30 + 580 * kk, y + 36], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (78, y), str(k + 1), 54, ORANGE, kk); B.big_text(d, (320, y), lab, 42, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(548, y), (565, y + 18 * c), (593, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    if u < 1.0: R_.update(sniff=1.0)
    if 1.0 < u < 3.6: R_.update(arm=60, arm_l=-170); sc.over.append(lambda img, d: soap(d, 1000 - 80, FL - 280, 0.7))
    elif 3.6 <= u < 5.4: R_.update(arm=95, arm_l=-95, laugh=True)
    elif 5.4 <= u < 7.4: R_.update(arm=95 + 40 * math.sin(u * 12), arm_l=-95 + 40 * math.sin(u * 12))
    elif 7.4 <= u < 10.6: R_.update(arm=160, arm_l=-160, laugh=True)
    if u > 11.0: kid_cheer(sc, u); P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if 15.0 < u < 18.0:
        sc.over.append(lambda img, d: wand(d, 820, FL - 560, 0.9, -0.4))
        sc.over.append(lambda img, d: [bub(d, 900 + 70 * k + 30 * (u - 15.0), FL - 600 - 60 * ((u - 15.0) * 0.8 + k * 0.4), 22 + 4 * k) for k in range(4)])
    if u > 18.2: R_.update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30), tailup=1.0)

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sc.tubfoam = 0.6; sc.ducky = True
    L = K.line_at(L2, t)
    n = sum(1 for x in GL_T if t >= x)
    P = sc.A["papa"]; P.update(x=640, mirror=False, arm=95, arm_l=-60, laugh=True, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.over.append(lambda img, d: wand(d, 890, FL - 560, 0.9, -0.4 + 0.1 * math.sin(ph * math.pi)))
    sc.A["rory"].update(x=260, mirror=False, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, tailup=1.0)
    sc.A["kid"].update(arm=140 + 20 * math.sin(ph * math.pi), arm_l=-140, laugh=True)
    sc.A["frog"].update(x=1000, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    XS = [960 + 90 * k for k in range(10)]
    def bubs(img, d):
        for k, ht in enumerate(GL_T):
            if t < ht: continue
            q = t - ht; x = XS[k] + 20 * math.sin(t * 2 + k); y = 500 - 30 * k % 120 - 40 * math.sin(t * 1.5 + k) - min(q, 2.0) * 60
            if t > L2[5]["t0"] and k < 10: continue
            bub(d, x, y, 44 + 8 * (k % 3))
    sc.over.append(bubs)
    for k, ht in enumerate(GL_T):
        if ht < t < ht + 1.2: sc.word(str(k + 1), XS[k], 260, 100, [RED, BLUE, YEL, GREEN, PURP][k % 5], t - ht)
    if L is not None and L["li"] == 5:
        for k in range(4): sc.word("POP!", 900 + 260 * k, 420 + 60 * (k % 2), 80, PINK, t - L["t0"] - 0.4 * k) if t - L["t0"] > 0.4 * k else None
    def ui(img, d):
        for k in range(10):
            x = W / 2 - 405 + k * 90
            d.ellipse([x - 34, 60, x + 34, 128], fill=(220, 240, 255) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: bub(d, x, 94, 22)
    sc.ui.append(ui)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy floats away in a giant bubble ----------------
def fbub(u):
    if u < FLOAT_U: return FX + 260, FL - 200, 60 + 140 * clamp((u - FBLOW_U) / (FLOAT_U - FBLOW_U))
    q = u - FLOAT_U; x = FX + 260 - 60 * q - 12 * q * q; y = FL - 200 - 260 * clamp(q / 2.0) + 30 * math.sin(q * 2)
    return x, y, 200
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; R_ = sc.A["rory"]; sc.tubfoam = 0.4; sc.ducky = True
    Kd.update(laugh=u < 2.0, arm=170 if u < 2.0 else 110, arm_l=-170 if u < 2.0 else -40)
    P.update(x=860); R_.update(x=RX)
    if u < FBLOW_U:
        F.update(x=FX, feet=hop(u, 5, 20) if u > 2.4 else FL)
        if u > 2.4: sc.over.append(lambda img, d: wand(d, FX + 120, FL - 220, 0.7, -0.6))
    else:
        bx, by, br = fbub(u)
        if bx > -br - 50:
            F.update(x=bx, feet=by + 110, z=6, noshadow=True, s=0.45, arm=0)
            sc.ui.insert(0, lambda img, d: big_bubble(img, bx, by, br))
        else: F.update(nodraw=True)
        if u < FLOAT_U: sc.over.append(lambda img, d: wand(d, FX + 120, FL - 220, 0.7, -0.6))
    if FLOAT_U < u < FLOAT_U + 1.6: sc.word("FLOAT AWAY!", 900, 220, 100, GREEN, u - FLOAT_U)
    if u > 5.0: P.update(arm=170, arm_l=-60, look=(-40, -10), brows=1, mirror=True); Kd.update(arm=150, arm_l=-40, brows=1, look=(-40, -10))
    if 11.0 < u < 13.4: R_.update(sniff=1.0, look=(-30, 0))
    if u > 13.4:
        P.update(x=860 - 1500 * ease(clamp((u - 14.4) / 2.0)), run=1.0, tilt=-8)
        R_.update(x=RX - 2300 * ease(clamp((u - 13.8) / 2.0)), run=1.0)
        if u > 14.6: Kd.update(tub=False, x=KTX - 1700 * ease(clamp((u - 14.8) / 2.0)), feet=FL, run=1.0, z=2, noshadow=False)
        sc.A["star"].update(x=1000 - 1400 * ease(clamp((u - 15.0) / 1.8)))

# ---------------- chase through the house ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_bub(u):
    x = WX + 40 * math.sin(u * 0.7); y = 470 + 50 * math.sin(u * 1.3)
    if u > 46.5: x += 900 * ease(clamp((u - 46.5) / 2.5))
    return x, y
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=95 + 10 * math.sin(u * 4), arm_l=-95 - 10 * math.sin(u * 4), brows=1, look=(30, -20), tilt=10 + 3 * math.sin(u * 4), run=1.0); p.update(kw)
    return sc.actor("papa", "papa", PXC + 30 * math.sin(u * 1.3), FL, PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=95 + 10 * math.sin(u * 4 + 1), arm_l=-95 - 10 * math.sin(u * 4 + 1), look=(30, -20), tilt=10, run=1.0); k.update(kw)
    return sc.actor("kid", "kid", KXC + 30 * math.sin(u * 1.3 + 1), FL, KS, **k)
def frog_bubble(sc, x, y, t):
    sc.actor("frog", "frog", x, y + 110, 0.45, z=6, noshadow=True)
    sc.ui.insert(0, lambda img, d: big_bubble(img, x, y, 200))
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    bx, by = chase_bub(u); frog_bubble(sc, bx, by, t)
    P = papa_runner(sc, u); Kd = kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(BLK_U); bu = BLK_U + PAPA_LAG
    if -600 < xb < W + 600: sc.back.append(lambda img, d: blocks(d, xb, FL + 10))
    if bu - 0.3 < u < bu + 0.9:
        q = (u - bu + 0.3) / 1.2; P.update(feet=FL - 300 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True); sc.word("HOP!", PXC, 200, 120, TEAL, u - bu + 0.3)
    kq = u - bu - 0.95
    if 0 < kq < 1.2: Kd.update(feet=FL - 280 * math.sin(math.pi * kq / 1.2), noshadow=True)
    xr = at(RUG_U); ru = RUG_U + PAPA_LAG
    if -600 < xr < W + 600: sc.back.append(lambda img, d: rug(d, xr, FL + 10, 760))
    if ru < u < ru + 1.6:
        P.update(run=0.0, tilt=-20, arm=150, arm_l=-150, mouth=0.9); sc.over.append(lambda img, d: ST.whoosh_lines(d, PXC - 260, FL - 200, -1, 3, 120))
        sc.word("SLIDE!", PXC + 160, 300, 120, PINK, u - ru)
    xd = at(RACK_U); du = RACK_U + PAPA_LAG
    if -600 < xd < W + 600: sc.mid.append(lambda img, d: rack(d, xd, FL + 10))
    if du - 0.5 < u < du + 0.6:
        P.update(feet=FL + 50, tilt=32, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 260, 120, RED, u - du + 0.5)
    kd = u - du - 0.8
    if -0.5 < kd < 0.6: Kd.update(feet=FL + 30, tilt=30)
    xn = at(DOOR_U); nu = DOOR_U + PAPA_LAG
    if -500 < xn < W + 500: sc.mid.append(lambda img, d: door_frame(d, xn + 160, FL + 10))
    if nu < u < nu + 1.2:
        P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("BONK!", PXC + 100, 260, 120, ORANGE, u - nu)
        if u - nu < 0.6: sc.over.append(lambda img, d: ST.dizzy(d, PXC, B.head_y(PS, FL) - 200, t, 90, 4))
    if u > nu + 0.5: sc.sockhat = True
    rx = PXC + 330 + 20 * math.sin(u * 2); rkw = dict(run=1.0, mirror=False, look=(20, 0), z=3)
    if 39.4 < u < 43.4:
        rkw.update(sniff=1.0 if u < 40.6 else 0.0); rx = PXC + 330 + 500 * ease(clamp((u - 40.6) / 1.6))
        if u < 41.0: sc.word("SNIFF, SNIFF!", 1450, 760, 90, ROR, u - 39.4)
    rory_at(sc, rx, FL, **rkw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT BUBBLE!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    bx, by = chase_bub(min(u + 2.0, 46.0)); frog_bubble(sc, bx, by, t)
    papa_runner(sc, u); kid_runner(sc, u); sc.sockhat = True
    rory_at(sc, PXC + 330, FL, run=1.0, mirror=False, z=3)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0: soap(d, cx, cy + 10, 1.4 * s); bub(d, cx + 50 * s, cy - 50 * s, 26 * s); bub(d, cx - 40 * s, cy - 60 * s, 18 * s)
        elif i == 1:
            for j in range(3): d.ellipse([cx - 70 * s + 50 * j * s, cy - 20 * s - 14 * (j % 2) * s, cx - 10 * s + 50 * j * s, cy + 30 * s], fill=(150, 150, 160), outline=OUTL, width=4)
        else:
            d.ellipse([cx - 50 * s, cy - 40 * s, cx + 50 * s, cy + 50 * s], fill=RED, outline=OUTL, width=4); d.line([(cx, cy - 40 * s), (cx + 8 * s, cy - 70 * s)], fill=(100, 65, 35), width=6)
            d.ellipse([cx + 8 * s, cy - 76 * s, cx + 44 * s, cy - 56 * s], fill=GREEN, outline=OUTL, width=2)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What makes bubbles?", 100, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Soap"), ("B", "Rocks"), ("C", "Apples")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "SOAP makes bubbles!", 120, GREEN, pop((u - 8.0) % 1, 0.25)))

# ---------------- land: POP -> Rory's fluffy towel ----------------
LBX, LBY = 1150, 380
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "living"; sc.sockhat = u < 10.0
    tx = 1150
    if u < POPL_U:
        bx = 1600 - 450 * ease(clamp(u / POPL_U)); by = LBY + 30 * math.sin(u * 2)
        sc.actor("frog", "frog", bx, by + 110, 0.45, z=6, noshadow=True)
        sc.ui.insert(0, lambda img, d: big_bubble(img, bx, by, 200))
    else:
        q = u - POPL_U
        if q < 0.6: sc.over.append(lambda img, d: puffs(d, LBX, LBY, q / 0.6, 12, 260, (220, 240, 255))); sc.word("POP!", LBX + 380, 250, 130, PINK, q)
        if u < CATCH_U: fy = LBY + 110 + (FL - 300 - LBY - 110) * ((u - POPL_U) / (CATCH_U - POPL_U)) ** 2; sc.actor("frog", "frog", LBX, fy, 0.45 if u < CATCH_U - 0.3 else FS, z=6, noshadow=True, rot=20 * math.sin(u * 10))
        else: sc.actor("frog", "frog", tx, FL - 120 - 60 * math.sin(math.pi * clamp((u - CATCH_U) / 0.5)), FS, z=7, noshadow=True)
        if u > TOWEL_U: sc.mid.append(lambda img, d: towel(d, tx, FL - 120 if u > CATCH_U else FL - 140, 420 if u > CATCH_U else 340 * clamp((u - TOWEL_U) / 0.4) + 10, 120, (255, 200, 230)))
        if CATCH_U < u < CATCH_U + 1.2: sc.word("CAUGHT!", 1150, 300, 110, ROR, u - CATCH_U)
    if u < TOWEL_U: rx = 1500 - 200 * ease(clamp(u / 1.5))
    else: rx = 1300
    rory_at(sc, rx, FL, mirror=True, arm=150 if u > TOWEL_U else 30, arm_l=-150 if u > TOWEL_U else -30, sniff=1.0 if 2.8 < u < TOWEL_U else 0.0, laugh=u > CATCH_U + 0.6, tailup=1.0 if u > CATCH_U else 0.0, run=1.0 if u < 1.5 else 0.0, z=5)
    if TOWEL_U < u < TOWEL_U + 1.0: sc.word("FOUND IT!", 1500, 420, 90, ROR, u - TOWEL_U)
    px = -300 + 840 * clamp((u - 6.0) / 2.0); kx = -500 + 760 * clamp((u - 6.4) / 2.0)
    sc.actor("papa", "papa", px, hop(u, 6, 30) if 9.6 < u < 12 else FL, PS, z=4, mirror=True, arm=170, arm_l=-170, laugh=u > 9.4, look=(30, -10), run=1.0 if u < 8.0 else 0.0)
    sc.actor("kid", "kid", kx, hop(u, 7, 40) if 9.6 < u < 13 else FL, KS, z=3, mirror=True, arm=170, arm_l=-170, laugh=u > 9.4, look=(30, -20), run=1.0 if u < 8.4 else 0.0)
    sc.actor("star", "star", 900 + 40 * math.sin(t), 160 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 13.0: sc.over.append(lambda img, d: [heart(d, 1050 + 90 * k, 560 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])

# ---------------- Rory's backpack ducks ----------------
@v
def V_ducks(sc):
    u, t = sc.u, sc.t; cast(sc); sc.tubfoam = 0.8; sc.ducky = True
    R_ = sc.A["rory"]; R_.update(x=1000, sniff=1.0 if 1.0 < u < 3.4 else 0.0, arm=150 if 4.0 < u < 8.6 else 30, arm_l=-30, laugh=u > 9.0, tailup=1.0 if u > 9.0 else 0.0)
    sc.A["papa"].update(x=560); sc.A["frog"].update(x=330)
    def dk(img, d):
        for k, st in enumerate(DUCK_T):
            if u < st: continue
            q = clamp((u - st) / 0.6); x, y = arc((1000, FL - 300), (TUBX - 280 + 140 * k, TUBY - 20 + 6 * math.sin(t * 3 + k) + (0 if q >= 1 else 0)), q, 260)
            if q >= 1: x += 30 * math.sin(t * 1.5 + k)
            duck(d, x, y, 0.5, mirror=k % 2 == 1, col=[YEL, PINK, AQUA, GREEN, ORANGE][k])
    sc.mid.append(dk)
    for k, st in enumerate(DUCK_T):
        if st < u < st + 1.0: sc.word("FOUND IT!", 1000, 300, 80, ROR, u - st)
    if u > 9.2:
        sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 180, "DUCK PARADE!", 130, pop(u - 9.2, 0.3)))
        kid_cheer(sc, u); sc.A["papa"].update(laugh=True, arm=170, arm_l=-170)

@v
def V_dance(sc):
    u, t = sc.u, sc.t; cast(sc, tub=False); sc.tubfoam = 0.8; sc.ducky = True
    sw = math.sin(u * 6)
    for nm, x in (("kid", 300), ("papa", 700)): sc.A[nm].update(x=x, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True, feet=FL - abs(math.sin(u * 6)) * 30)
    sc.A["rory"].update(x=1060, arm=150 - 25 * sw, arm_l=-150 - 25 * sw, laugh=True, feet=FL - abs(math.sin(u * 6 + 1)) * 30, tailup=1.0)
    sc.A["frog"].update(x=500, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    def bubs(img, d):
        for k in range(14):
            ph = (u * 0.5 + k / 14) % 1.0; x = 150 + 120 * k + 30 * math.sin(t + k); y = 900 - 700 * ph
            if (k + int(u * 1.7)) % 4 == 0 and ph > 0.4:
                for j in range(8): aa = j * math.pi / 4; d.line([(x + 20 * math.cos(aa), y + 20 * math.sin(aa)), (x + 44 * math.cos(aa), y + 44 * math.sin(aa))], fill=(120, 180, 240), width=5)
                continue
            bub(d, x, y, 26 + 8 * (k % 3))
    sc.over.append(bubs)
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "BUBBLE DANCE!", u + 0.4, PINK, y=300))
    if int(u * 1.7) % 3 == 0: sc.word("POP!", 300 + 400 * (int(u * 1.7) % 4), 260, 80, [PINK, AQUA, ORANGE, GREEN][int(u * 1.7) % 4], (u * 1.7) % 1)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc, tub=False); sc.tubfoam = 1.0; sc.ducky = True
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 300), ("papa", 680)):
        a_ = sc.A[nm]; a_.update(x=x + 60 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["rory"].update(x=1000 + 60 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 50, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True, tailup=1.0)
    sc.A["frog"].update(x=860, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    sc.over.append(lambda img, d: [bub(d, 200 + 220 * k + 30 * math.sin(t + k), 700 - 600 * ((t * 0.15 + k / 8) % 1.0), 24 + 6 * (k % 3)) for k in range(8)])
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "BUBBLE PARTY!", u + 0.4, PINK, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc, tub=False); sc.tubfoam = 1.0; sc.ducky = True
    sc.A["papa"].update(x=660); sc.A["kid"].update(x=300); sc.A["frog"].update(x=880)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["rory"].update(x=1060, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True, tailup=1.0)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Rory will be back! Sniff, sniff... FOUND IT!", 70, ROR, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["rory"].update(sniff=1.0, laugh=False)

# ---------------- render ----------------
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = te = TL[beat] + u
    sc.bg = "bath"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.tubfoam = 0.0; sc.ducky = False; sc.door = 0.0; sc.mudkid = False; sc.basketpapa = False; sc.wetpapa = 0.0
    sc.bubblepapa = 0.0; sc.sockhat = False; sc.hookmk = False
    V[beat](sc)
    if sc.bg == "bath": img = BATH.copy()
    elif sc.bg == "living": img = LIVING.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    if sc.bg == "bath":
        if sc.door > 0:
            d.rectangle([DOORX - 120, 200, DOORX + 120, 830], fill=(255, 240, 200), outline=OUTL, width=6)
            d.polygon([(DOORX - 120, 200), (DOORX - 120 - 100 * sc.door, 170), (DOORX - 120 - 100 * sc.door, 860), (DOORX - 120, 830)], fill=WOOD3, outline=OUTL)
        tub_back(d)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and a["feet"] <= FL + 60 and not a.get("nodraw") and not a.get("noshadow"):
            ST.shadow(d, a, FL + 4, (190, 200, 225) if sc.bg == "bath" else (150, 120, 90))
    def draw_one(img, a):
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.wetpapa > 0.3: drips(d, a, t)
            if sc.bubblepapa > 0.02: papa_foam(d, a, t, sc.bubblepapa)
            if sc.sockhat: sock_hat(d, a, RED)
            if sc.basketpapa: sock_hat(d, a, BLUE)
        if a["kind"] == "kid" and sc.mudkid:
            rnd = random.Random(3); hy = B.head_y(a["s"], a["feet"])
            for k in range(7): px, py = a["x"] + rnd.uniform(-150, 150) * a["s"] / 0.62, hy + rnd.uniform(-100, 400) * a["s"] / 0.62; r = rnd.uniform(14, 26); d.ellipse([px - r, py - r * 0.8, px + r, py + r * 0.8], fill=(95, 62, 36))
        return img
    for a in acts:
        if a.get("nodraw") or not a.get("tub"): continue
        img = draw_one(img, a); d = ImageDraw.Draw(img)
    if sc.bg == "bath":
        if sc.ducky: duck(d, TUBX + 200, TUBY - 30 + 6 * math.sin(t * 3), 0.55, mirror=True)
        tub_front(d, sc.tubfoam, t)
        if sc.hookmk: mountain(d, 0.55, t, 1500)
    for a in acts:
        if a.get("nodraw") or a.get("tub"): continue
        img = draw_one(img, a); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and sc.basketpapa: laundry_basket(d, BASKX, FL + 20, front=True)
    for f in sc.mid: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.over: r = f(img, d); d = r if isinstance(r, ImageDraw.ImageDraw) else ImageDraw.Draw(img)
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
                if a_.get("nodraw") and who == "frog": hx, hy = TUBX + 220, TUBY - 200
                elif a_.get("nodraw") and who == "papa": hx, hy = P3X, FL - 560
                elif who == "papa" and abs(a_.get("rot", 0.0)) > 30: hx, hy = a_["x"], a_.get("cy", FL - 300) - 200
                else: hx, hy = ST.head_top(a_)
                hx, hy = cmap(hx, hy)
                if beat.startswith("try") and not sc.hook and hy < 470: hx = min(hx, W - 530)
                if who == "papa" and (sc.sockhat or sc.basketpapa or sc.bubblepapa > 0.1): hy -= 80
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 860, 560
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "BUBBLE PAPA!", AQUA, rw_txt="Earlier that day...")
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
def _bath_bg(cx, cy):
    img = BATH.copy().filter(ImageFilter.GaussianBlur(3))
    rays = B.rays(W, H, (240, 250, 255), (190, 230, 255), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=150)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img

def thumb_a(path):
    """BUBBLE PAPA?! - Papa buried in a bubble mountain, only his shocked face + a duck on top, Barsy + Rory laughing."""
    img = _bath_bg(960, 560); d = ImageDraw.Draw(img)
    mountain(d, 1.0, 0.3, 980, 6)
    L = B.char_layer("papa", 0.95, mouth=1.0, brows=1, arm=175, arm_l=-175)
    _stick(img, L, 960, 1180, 14); d = ImageDraw.Draw(img)
    papa_foam(d, dict(x=960, feet=1180, s=0.95), 0.3, 1.0, 11)
    for k in range(18):
        px, py = 480 + 980 * (k / 17), 1110 - 90 * math.sin(math.pi * k / 17); r = 80 + 20 * (k % 3)
        d.ellipse([px - r, py - r, px + r, py + r], fill=FOAM if k % 3 else FOAM2, outline=(195, 215, 240), width=3)
    for k in range(10): bub(d, 300 + 150 * k, 300 + 120 * math.sin(k * 1.7), 30 + 10 * (k % 3))
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 250, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.rory_sticker(img, 0.52, 1680, 1080, 14, t=0.2, laugh=True, arm=165, arm_l=-165, tailup=1.0); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BUBBLE", "PAPA?!"], 330, 30, [170, 190], [(255, 255, 255), AQUA])
    B.bubble(d, 1700, 90, "POP!", PINK, 1.3)
    return S.thumb_save(img, path)

def thumb_b(path):
    """FLOATING PAPA - Papa inside a giant bubble floating over the tub, Barsy in the tub shocked, Rory pointing."""
    img = _bath_bg(960, 420); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.8, mouth=1.0, brows=1, arm=175, arm_l=-175), 980, 820, 14, rot=10); d = ImageDraw.Draw(img)
    d = big_bubble(img, 980, 520, 400)
    for k in range(12): bub(d, 250 + 130 * k, 900 - 200 * math.sin(k * 1.3) ** 2, 26 + 10 * (k % 3))
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170), 250, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.rory_sticker(img, 0.52, 1680, 1080, 14, t=0.2, mouth=1.0, shock=True, arm=165, arm_l=-60); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["FLOATING", "PAPA?!"], 330, 30, [120, 190], [(255, 255, 255), PINK])
    B.bubble(d, 1700, 90, "WHOA!", BLUE, 1.25)
    return S.thumb_save(img, path)

def thumb_c(path):
    """WILD HOSE! - the shower hose spraying Papa, water everywhere."""
    img = _bath_bg(960, 560); d = ImageDraw.Draw(img)
    L = ST.draw_actor  # noqa
    _stick(img, B.char_layer("papa", 0.95, mouth=1.0, brows=1, arm=175, arm_l=-60), 900, 1180, 14, rot=-8); d = ImageDraw.Draw(img)
    pts = [(1900, 300), (1650, 200), (1450, 380), (1300, 260)]; d.line(pts, fill=(180, 185, 200), width=40); d.line(pts, fill=OUTL, width=4)
    d.ellipse([1240, 200, 1360, 320], fill=(200, 205, 220), outline=OUTL, width=6)
    for j in range(5):
        for k in range(10):
            q = k / 10; px, py = 1280 - 420 * q - 20 * j, 280 + 80 * q + 60 * (j - 2) * q
            d.ellipse([px - 16, py - 16, px + 16, py + 16], fill=(150, 210, 255), outline=(80, 150, 220), width=2)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 250, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.rory_sticker(img, 0.52, 1680, 1080, 14, t=0.2, laugh=True, arm=165, arm_l=-165, tailup=1.0); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["WILD", "HOSE!"], 330, 30, [190, 190], [(255, 255, 255), BLUE])
    B.bubble(d, 1700, 90, "SPLASH!", AQUA, 1.15)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_a(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_bubble_bath_mix_up", (W, H))
