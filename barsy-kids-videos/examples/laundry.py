"""Papa's Laundry Day Mix-Up! — 16:9 STORY cartoon, ~8.1 min (2026-12-15, second long video of the day).
GUS THE GIRAFFE returns (debuted the same day in apples.py) and is looking for his lost STRIPED SOCK (it hangs on his own
horn the whole time - sharp-eyed kids can spot it; the reveal comes at the end).
Setting: a bright LAUNDRY ROOM at home (window, a front-loading washing machine with a round glass door and a big red STOP
button, a high shelf with the soap box, the front door at the right), then a scrolling chase through the house (hallway,
living room with a sofa, kitchen, playroom) and the living room for the ending.
Story: a MOUNTAIN of clothes -> PLAN (wash, dry, fold, match) -> DING-DONG: Gus's head comes in first, "I lost my striped
sock!" -> SONG 1 "Wash, Wash, Swish, Swish" -> SORT by color -> TRY 1 push ALL the clothes in: the door POPS, sock ears ->
TRY 2 the WHOLE box of soap: FOAM FLOOD, Papa is a foam snowman, Gus's head pokes out of the foam (hook) -> call & response
"POP the bubbles!" -> FROGGY hides in the green socks -> TRY 3 folding the big sheet: Papa is a (friendly) GHOST -> sub BONK
-> TRY 4 matching socks wrong (quiz) -> sad -> Gus: step by step (small load, ONE scoop, close, START) -> SONG 2 "Side by
Side" (pairs of socks on the line, count 1..5 pairs) -> TWIST: Papa turns the knob to SUPER SPIN, the washer wobbles and HOPS
out of the room -> CHASE through the house (sofa boing, kitchen pots, block tower, Papa slides on the soapy floor, Froggy
rides the washer) -> QUIZ "Who can press STOP?" -> Gus stretches over the sofa and presses STOP with his nose (BOOP!), clean
clothes rain down -> THE SOCK: it was on Gus's horn all along! -> SOCK PUPPET show -> reprise party -> outro.
Hook (first 5 s): FOAM FLOOD -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
PX, PS = 720, 0.74
BX, KS = 300, 0.62
FX, FS = 480, 0.5
GX, GS = 1590, 0.6
WMX = 1210                        # washing machine centre x
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); GUC = (215, 135, 15)
CC = {"r": (235, 70, 70), "b": (70, 130, 235), "y": (255, 205, 50), "g": (80, 190, 90), "p": (165, 100, 215), "o": (255, 150, 50)}

mel = S.mel
SONG1 = [
    mel("Wash, wash, swish, swish, round and round!", "C5 C5 E5 E5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Bub ~bles mak ~ing a hap ~py sound!", "D5 D5 E5 F5 E5 D5 B4 C5", ".5 .5 .5 .5 1 .5 .5 4"),
    mel("Shirts and socks and pants, hoo ~ray!", "E5 E5 F5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Clean clothes, clean clothes, ev ~ery day!", "G5 E5 G5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 4"),
    mel("Wash, wash, swish, swish, round and round!", "C5 C5 E5 E5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Spin ~ning, spin ~ning, up and down!", "D5 E5 D5 E5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Fold them, fold them, nice and neat,", "E5 E5 F5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Match the socks for hap ~py feet!", "G5 E5 G5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("Red sock, red sock, side by side,", "C5 E5 C5 E5 G5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("That's ONE pair! Swing them wide!", "A5 A5 G5 E5 D5 C5", "1 .5 .5 1 1 4"),
    mel("Blue sock, blue sock, side by side,", "D5 F5 D5 F5 A5 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("That's TWO pairs! Swing them wide!", "B5 B5 A5 F5 E5 D5", "1 .5 .5 1 1 4"),
    mel("Yel ~low, yel ~low, side by side,", "C5 E5 C5 E5 G5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("That's THREE pairs! Swing them wide!", "A5 A5 G5 E5 D5 C5", "1 .5 .5 1 1 4"),
    mel("Green and pur ~ple, four and five!", "E5 E5 F5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Match ~ing socks make us smile!", "D5 E5 D5 B4 D5 C5", "1 .5 .5 1 1 4"),
]
SONG3 = [
    mel("Wash, wash, swish, swish, round and round!", "C5 C5 E5 E5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Bub ~bles mak ~ing a hap ~py sound!", "D5 D5 E5 F5 E5 D5 B4 C5", ".5 .5 .5 .5 1 .5 .5 4"),
    mel("Shirts and socks and pants, hoo ~ray!", "E5 E5 F5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Clean clothes, clean clothes, hip hoo ~ray!", "G5 E5 G5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 4"),
    mel("Wash, wash, swish, swish, round and round!", "C5 C5 E5 E5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Spin ~ning, spin ~ning, up and down!", "D5 E5 D5 E5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Fold them, fold them, nice and neat,", "E5 E5 F5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Thank you, Gus, for help ~ing me!", "G5 E5 G5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 4"),
]
BPM1, BPM2, BPM3 = 120, 112, 126
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("door", 14.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("sort", 16.0), ("try1", 20.0), ("try2", 22.0), ("callresp", 14.0), ("froggy", 18.0), ("try3", 20.0), ("bonk", 3.4),
         ("try4", 18.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 18.0), ("chase", 48.0),
         ("quiz", 15.0), ("land", 22.0), ("sock", 14.0), ("puppets", 20.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 18.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
FOAM_U = 7.0                     # u in try2 when the foam bursts out
HOOK_BEAT, HOOK_U = "try2", FOAM_U + 2.2
SPEED = 440.0

DLG = [
    ("open", 1.0, "kid", "Papa! A MOUNTAIN of clothes!"), ("open", 4.6, "papa", "It's laundry day! Easy peasy!"),
    ("open", 8.0, "star", "Wash, wash, wash!"), ("open", 10.6, "frog", "Ribbit!"),
    ("plan", 0.6, "papa", "Here's our plan!"), ("plan", 7.6, "kid", "Let's go!"),
    ("door", 0.6, "kid", "Who's at the door?"), ("door", 3.6, "gus", "UP, UP, UP! Hi, friends!"), ("door", 6.6, "kid", "Gus is back! Hooray!"),
    ("door", 8.8, "gus", "I lost my striped sock!"), ("door", 11.6, "papa", "We'll find it, Gus!"),
    ("sort", 0.6, "star", "First, sort the colors!"), ("sort", 7.6, "kid", "Where does BLUE go?"), ("sort", 12.8, "gus", "Great sorting!"),
    ("try1", 0.6, "papa", "All the clothes go IN!"), ("try1", 4.6, "papa", "Push, push, PUSH!"), ("try1", 9.4, "kid", "Uh-oh, Papa!"),
    ("try1", 13.0, "kid", "Papa has SOCK EARS!"), ("try1", 16.4, "papa", "Do I look silly?"),
    ("try2", 0.6, "papa", "Now the SOAP!"), ("try2", 3.2, "papa", "More soap, more clean!"), ("try2", 6.0, "kid", "Papa, that's TOO much!"),
    ("try2", 11.6, "gus", "UP, UP, UP! I'm up here!"), ("try2", 14.6, "kid", "Papa is a BUBBLE snowman!"), ("try2", 18.4, "papa", "Bub-bub-bubbles!"),
    ("callresp", 0.6, "kid", "Can you say BUBBLES?"), ("callresp", 4.8, "kid", "Louder! BUBBLES!"), ("callresp", 8.6, "gus", "Now POP them with me!"),
    ("froggy", 2.6, "frog", "Ribbit! Hide and seek!"), ("froggy", 5.0, "papa", "Where did Froggy go?"), ("froggy", 8.4, "kid", "I see him! Do YOU?"),
    ("froggy", 11.0, "papa", "A green sock?"), ("froggy", 14.0, "kid", "It's FROGGY!"),
    ("try3", 0.6, "papa", "Now we FOLD the sheet!"), ("try3", 7.4, "kid", "Papa? Where are you?"), ("try3", 10.2, "papa", "BOO! I'm a ghost!"),
    ("try3", 13.4, "kid", "A silly ghost! Ha ha!"), ("try3", 16.8, "papa", "Oops! The washer!"),
    ("try4", 0.6, "papa", "Let's match the socks!"), ("try4", 4.2, "papa", "Red and blue! A match!"), ("try4", 7.4, "kid", "No, Papa! Not a match!"),
    ("try4", 10.0, "kid", "Which sock matches RED?"), ("try4", 15.6, "papa", "Red and red! Oh!"),
    ("sad", 1.0, "papa", "The laundry is a big mess..."), ("sad", 4.8, "gus", "And my sock is still lost..."),
    ("lesson", 0.6, "gus", "Let's go step by step!"), ("lesson", 3.4, "gus", "A SMALL load. One, two, three!"), ("lesson", 8.2, "gus", "ONE scoop of soap."),
    ("lesson", 12.6, "gus", "Close the door... click!"), ("lesson", 15.4, "kid", "Press START!"), ("lesson", 18.6, "papa", "Swish, swish! It works!"),
    ("twist", 0.6, "papa", "Let's make it FASTER!"), ("twist", 3.4, "papa", "SUPER SPIN!"), ("twist", 6.6, "kid", "The washer is DANCING!"),
    ("twist", 10.4, "papa", "Come back, washer!"), ("twist", 13.0, "gus", "Hop on, Barsy! UP, UP, UP!"),
    ("chase", 2.4, "papa", "Stop, washer! STOP!"), ("chase", 9.0, "kid", "Boing! The sofa!"), ("chase", 16.4, "papa", "Not the pots!"),
    ("chase", 22.4, "kid", "Froggy is riding it!"), ("chase", 27.6, "papa", "Whoa! Slippery soap!"), ("chase", 34.0, "kid", "The block tower!"),
    ("chase", 40.4, "gus", "I can reach it!"), ("chase", 44.0, "kid", "Go, Gus, go!"),
    ("land", 0.8, "kid", "Press the STOP button!"), ("land", 3.4, "gus", "UP, UP, UP... BOOP!"), ("land", 7.6, "papa", "It stopped! Hooray!"),
    ("land", 11.4, "kid", "Clean clothes rain!"), ("land", 15.0, "papa", "Thank you, Gus!"),
    ("sock", 0.6, "gus", "But where is my sock?"), ("sock", 3.4, "kid", "Gus! Look UP!"), ("sock", 6.0, "kid", "It's on your HORN!"),
    ("sock", 9.4, "gus", "It was on me ALL day!"), ("sock", 11.8, "papa", "Ha ha ha!"),
    ("puppets", 0.6, "kid", "Sock puppet show!"), ("puppets", 3.4, "papa", "Hello! I'm Mister Sock!"), ("puppets", 7.2, "kid", "And I'm Little Sock!"),
    ("puppets", 11.0, "gus", "Bravo! Bravo!"), ("puppets", 14.6, "papa", "Thank you, thank you!"),
]
DLGT = ST.dialogue_times(TL, DLG)

# ---------------- drawing: props ----------------
def shirt(d, x, y, s=1.0, col="b", rot=0.0):
    c = CC.get(col, col) if isinstance(col, str) else col
    ca, sa = math.cos(rot), math.sin(rot)
    pts = [(-60, -50), (-25, -62), (25, -62), (60, -50), (95, -10), (70, 12), (48, -8), (48, 62), (-48, 62), (-48, -8), (-70, 12), (-95, -10)]
    P = [(x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s) for px, py in pts]
    d.polygon(P, fill=c, outline=OUTL); d.line(P + P[:1], fill=OUTL, width=max(2, int(5 * s)))
    cx, cy = x + (0 * ca - -60 * sa) * s, y + (0 * sa + -60 * ca) * s
    d.ellipse([cx - 18 * s, cy - 10 * s, cx + 18 * s, cy + 14 * s], fill=tuple(int(v * 0.8) for v in c))

def sock(d, x, y, s=1.0, col="r", rot=0.0, stripes=False):
    """sock hanging from its top at (x, y); rot rotates around the top."""
    c = CC.get(col, col) if isinstance(col, str) else col
    ca, sa = math.cos(rot), math.sin(rot)
    def T(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    leg = [T(-22, 0), T(22, 0), T(22, 70), T(-22, 70)]
    d.polygon(leg, fill=c); d.ellipse([T(-24, 46)[0] - 0, T(-24, 46)[1] - 0, T(-24, 46)[0] + 0, T(-24, 46)[1] + 0], fill=c)
    fx, fy = T(8, 82); r = 30 * s
    d.ellipse([fx - r - 4, fy - r * 0.7 - 4, fx + r + 4, fy + r * 0.7 + 4], fill=OUTL); d.ellipse([fx - r, fy - r * 0.7, fx + r, fy + r * 0.7], fill=c)
    d.polygon(leg, fill=c); d.line(leg[1:3], fill=OUTL, width=max(2, int(5 * s))); d.line([leg[3], leg[0]], fill=OUTL, width=max(2, int(5 * s)))
    if stripes:
        for k in range(3): a, b = T(-22, 14 + k * 20), T(22, 14 + k * 20); d.line([a, b], fill=(255, 255, 255), width=max(2, int(8 * s)))
    a, b = T(-24, 0), T(24, 0); d.line([a, b], fill=OUTL, width=max(3, int(14 * s))); d.line([a, b], fill=(255, 255, 255), width=max(2, int(8 * s)))
    hx, hy = T(16, 88); d.ellipse([hx - 9 * s, hy - 7 * s, hx + 9 * s, hy + 7 * s], fill=tuple(int(v * 0.8) for v in c))

def pants(d, x, y, s=1.0, col="b", rot=0.0):
    c = CC.get(col, col) if isinstance(col, str) else col
    ca, sa = math.cos(rot), math.sin(rot)
    pts = [(-50, -60), (50, -60), (56, 70), (14, 70), (0, -10), (-14, 70), (-56, 70)]
    P = [(x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s) for px, py in pts]
    d.polygon(P, fill=c, outline=OUTL); d.line(P + P[:1], fill=OUTL, width=max(2, int(5 * s)))

CLOTH = [("s", "r"), ("p", "b"), ("k", "y"), ("s", "g"), ("k", "r"), ("s", "y"), ("p", "o"), ("k", "b"), ("s", "p"), ("k", "g")]
def cloth(d, kind, x, y, s, col, rot=0.0):
    if kind == "s": shirt(d, x, y, s, col, rot)
    elif kind == "p": pants(d, x, y, s, col, rot)
    else: sock(d, x, y - 40 * s, s, col, rot)

def laundry_pile(d, x, base, s=1.0, n=12):
    rnd = random.Random(2)
    d.rounded_rectangle([x - 150 * s, base - 150 * s, x + 150 * s, base], radius=int(26 * s), fill=(110, 170, 230), outline=OUTL, width=6)
    for k in range(4): d.line([(x - 120 * s + k * 80 * s, base - 130 * s), (x - 120 * s + k * 80 * s, base - 20 * s)], fill=(80, 140, 200), width=6)
    for k in range(n):
        kk, c = CLOTH[k % len(CLOTH)]; cloth(d, kk, x + rnd.uniform(-120, 120) * s, base - 150 * s - rnd.uniform(0, 140) * s * (n / 12), 0.9 * s, c, rnd.uniform(-0.8, 0.8))

def soap_box(d, x, y, s=1.0, tilt=0.0, open_=False):
    ca, sa = math.cos(tilt), math.sin(tilt)
    def T(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    box = [T(-60, -80), T(60, -80), T(60, 80), T(-60, 80)]
    d.polygon(box, fill=(255, 120, 170), outline=OUTL); d.line(box + box[:1], fill=OUTL, width=max(3, int(6 * s)))
    c = T(0, 10); d.ellipse([c[0] - 40 * s, c[1] - 40 * s, c[0] + 40 * s, c[1] + 40 * s], fill=(255, 255, 255), outline=OUTL, width=3)
    for (bx, by, r) in ((-12, 0, 14), (14, 14, 10), (8, -18, 8)):
        p = T(bx, by + 10); d.ellipse([p[0] - r * s, p[1] - r * s, p[0] + r * s, p[1] + r * s], outline=(100, 170, 240), width=3)
    tl = T(-30, -80); B.big_text(d, T(0, -50), "SOAP", int(30 * s) + 1, (255, 255, 255), 1.0)

def bubble_(d, x, y, r):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(235, 248, 255), outline=(120, 170, 220), width=max(2, int(r * 0.08)))
    d.ellipse([x - r * 0.55, y - r * 0.6, x - r * 0.15, y - r * 0.25], fill=(255, 255, 255))

def foam(d, level, t, x0=0, x1=W, seed=3):
    """white foam filling the room up to y = level (with puffy top)."""
    if level >= FL + 60: return
    rnd = random.Random(seed)
    d.rectangle([x0, level + 30, x1, H], fill=(250, 252, 255))
    for k in range(int((x1 - x0) / 70) + 2):
        x = x0 + k * 70 + rnd.uniform(-20, 20); r = rnd.uniform(50, 80); y = level + 25 + 12 * math.sin(t * 2 + k)
        d.ellipse([x - r - 4, y - r - 4, x + r + 4, y + r + 4], fill=(170, 200, 230))
    for k in range(int((x1 - x0) / 70) + 2):
        rnd2 = random.Random(seed + k)
        x = x0 + k * 70 + rnd.uniform(-20, 20) * 0; r = rnd2.uniform(50, 80); y = level + 25 + 12 * math.sin(t * 2 + k)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(250, 252, 255))
    for k in range(18):
        bx = x0 + rnd.uniform(0, x1 - x0); by = rnd.uniform(level + 60, H); r = rnd.uniform(10, 26)
        d.ellipse([bx - r, by - r, bx + r, by + r], outline=(185, 210, 235), width=3)

def float_bubbles(d, t, n=16, seed=5, y0=900, x0=0, x1=W, rate=1.0):
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(x0, x1) + 40 * math.sin(t * 1.5 + k); sp = rnd.uniform(70, 160) * rate; r = rnd.uniform(14, 40)
        y = y0 - ((t * sp + rnd.uniform(0, 900)) % 1000)
        bubble_(d, x, y, r)

def washer(d, x, base, s=1.0, spin=0.0, load=0, door=0.0, tilt=0.0, shake=0.0, foam_k=0.0, btn=0.0, knob=0.0, go=0.0, spin_on=False, t=0.0, scale_x=1.0):
    """front-loading washer. door 0 closed .. 1 open (swings left). btn = STOP button glow. knob 0..1 (SUPER SPIN at 1)."""
    w, h = 340 * s * scale_x, 420 * s; x += shake * math.sin(t * 60); top = base - h
    ca, sa = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    def T(px, py): return (x + px * ca - (py) * sa, base + px * sa + py * ca)
    body = [T(-w / 2, 0), T(w / 2, 0), T(w / 2, -h), T(-w / 2, -h)]
    d.polygon(body, fill=(245, 248, 252), outline=OUTL); d.line(body + body[:1], fill=OUTL, width=max(3, int(7 * s)), joint="curve")
    pl = [T(-w / 2, -h), T(w / 2, -h), T(w / 2, -h + 80 * s), T(-w / 2, -h + 80 * s)]
    d.polygon(pl, fill=(215, 225, 240)); d.line(pl[2:] , fill=OUTL, width=max(2, int(5 * s)))
    kx, ky = T(-120 * s, -h + 40 * s); r = 24 * s
    d.ellipse([kx - r, ky - r, kx + r, ky + r], fill=(180, 190, 210), outline=OUTL, width=4)
    a = math.radians(-120 + 240 * knob + tilt); d.line([(kx, ky), (kx + r * 0.85 * math.sin(a), ky - r * 0.85 * math.cos(a))], fill=OUTL, width=5)
    gx_, gy_ = T(-55 * s, -h + 40 * s); r = (20 + 5 * go) * s
    if go > 0: d.ellipse([gx_ - r - 12 * go, gy_ - r - 12 * go, gx_ + r + 12 * go, gy_ + r + 12 * go], fill=(200, 255, 170))
    d.ellipse([gx_ - r, gy_ - r, gx_ + r, gy_ + r], fill=(60, 200, 90), outline=OUTL, width=4)
    dx_, dy_ = T(30 * s, -h + 40 * s); d.rounded_rectangle([dx_ - 38 * s, dy_ - 18 * s, dx_ + 38 * s, dy_ + 18 * s], radius=int(6 * s), fill=(60, 80, 90))
    if knob > 0.95: B.big_text(d, (dx_, dy_), "MAX", int(22 * s) + 1, (255, 90, 90), 1.0)
    elif spin_on: B.big_text(d, (dx_, dy_), "ON", int(22 * s) + 1, (120, 255, 140), 1.0)
    bx_, by_ = T(115 * s, -h + 40 * s); r = (26 + 6 * btn) * s
    if btn > 0: d.ellipse([bx_ - r - 14 * btn, by_ - r - 14 * btn, bx_ + r + 14 * btn, by_ + r + 14 * btn], fill=(255, 220, 120))
    d.ellipse([bx_ - r, by_ - r, bx_ + r, by_ + r], fill=(230, 40, 50), outline=OUTL, width=5)
    B.big_text(d, (bx_, by_ + 46 * s), "STOP", int(20 * s) + 1, (230, 40, 50), 1.0)
    cx, cy = T(0, -h * 0.42); R = 120 * s
    d.ellipse([cx - R - 18 * s, cy - R - 18 * s, cx + R + 18 * s, cy + R + 18 * s], fill=(200, 205, 215), outline=OUTL, width=6)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(170, 220, 250), outline=OUTL, width=4)
    if load > 0:
        for k in range(min(load, 8)):
            a = spin + k * 2 * math.pi / min(load, 8); rr = R * 0.55
            px, py = cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.9 + R * 0.25
            c = CC["rbygpo"[k % 6]]; d.ellipse([px - 34 * s, py - 24 * s, px + 34 * s, py + 24 * s], fill=c, outline=OUTL, width=3)
    if foam_k > 0:
        for k in range(10):
            a = spin * 0.5 + k * 0.63; rr = R * 0.6 * ((k % 3) / 3 + 0.3)
            px, py = cx + rr * math.cos(a), cy + rr * math.sin(a); r2 = 20 * s * foam_k + 6
            d.ellipse([px - r2, py - r2, px + r2, py + r2], fill=(250, 252, 255))
    d.arc([cx - R * 0.7, cy - R * 0.75, cx + R * 0.3, cy + R * 0.2], 200, 260, fill=(255, 255, 255), width=max(3, int(10 * s)))
    if door > 0.02:     # open door: a ring swung to the left
        ox = cx - R * 2.0 * door; d.ellipse([ox - R * 0.4 - 18 * s, cy - R - 18 * s, ox + R * 0.4 + 18 * s, cy + R + 18 * s], fill=(200, 205, 215), outline=OUTL, width=6)
        d.ellipse([ox - R * 0.28, cy - R * 0.85, ox + R * 0.28, cy + R * 0.85], fill=(170, 220, 250), outline=OUTL, width=4)
    for fx_ in (-w / 2 + 30 * s, w / 2 - 30 * s):
        p = T(fx_, 0); d.rectangle([p[0] - 18 * s, p[1], p[0] + 18 * s, p[1] + 12 * s], fill=(90, 90, 100))
    return cx, cy

def wm_button(x, base, s=1.0): return x + 115 * s, base - 420 * s + 40 * s
def wm_start(x, base, s=1.0): return x - 55 * s, base - 420 * s + 40 * s
def wm_door(x, base, s=1.0): return x, base - 420 * s * 0.42

def sheet_ghost(d, x, feet, s=1.0, t=0.0, wave=0.0):
    """Papa under a big white bed sheet (friendly ghost, eye holes)."""
    h = 560 * s; w = 330 * s; top = feet - h
    pts = [(x - w * 0.3, top + 40 * s)]
    for k in range(13):
        a = math.pi * k / 12; pts.append((x - w * 0.42 * math.cos(a), top + 120 * s - 120 * s * math.sin(a)))
    pts = [(x - w * 0.5 - 10 * math.sin(t * 3), feet - 30 * s), (x - w * 0.46, top + 160 * s)] + pts[1:] + [(x + w * 0.46, top + 160 * s), (x + w * 0.5 + 10 * math.sin(t * 3 + 1), feet - 30 * s)]
    for k in range(6):
        fx = x + w * 0.5 - k * w / 5; pts.append((fx, feet - 30 * s + 20 * s * math.sin(t * 5 + k)))
    d.polygon(pts, fill=(252, 252, 255), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=max(3, int(7 * s)))
    for sx in (-1, 1): d.ellipse([x + sx * 50 * s - 24 * s, top + 120 * s, x + sx * 50 * s + 24 * s, top + 170 * s], fill=OUTL)
    d.ellipse([x - 30 * s, top + 200 * s, x + 30 * s, top + 250 * s + 20 * s * wave], fill=OUTL)

def sock_puppet(d, x, y, s=1.0, col="r", t=0.0, talk=0.0, stripes=False):
    c = CC.get(col, col); mo = 14 * talk * s
    d.rounded_rectangle([x - 50 * s, y - 40 * s, x + 50 * s, y + 160 * s], radius=int(40 * s), fill=c, outline=OUTL, width=5)
    if stripes:
        for k in range(3): d.line([(x - 48 * s, y + 70 * s + k * 26 * s), (x + 48 * s, y + 70 * s + k * 26 * s)], fill=(255, 255, 255), width=int(10 * s))
    d.ellipse([x - 54 * s, y - 70 * s - mo, x + 54 * s, y + 10 * s - mo], fill=c, outline=OUTL, width=5)
    d.chord([x - 40 * s, y - 20 * s - mo, x + 40 * s, y + 20 * s + mo], 0, 180, fill=(150, 40, 70), outline=OUTL, width=4)
    for sx in (-1, 1):
        ex, ey = x + sx * 22 * s, y - 52 * s - mo
        d.ellipse([ex - 16 * s, ey - 16 * s, ex + 16 * s, ey + 16 * s], fill=(255, 255, 255), outline=OUTL, width=3)
        d.ellipse([ex - 7 * s + 4 * math.sin(t * 3), ey - 7 * s, ex + 7 * s + 4 * math.sin(t * 3), ey + 7 * s], fill=OUTL)

def clothesline(d, x0, x1, y, sag=40):
    pts = [(x0 + (x1 - x0) * k / 20, y + sag * math.sin(math.pi * k / 20)) for k in range(21)]
    d.line(pts, fill=OUTL, width=6); d.line(pts, fill=(250, 250, 250), width=2)
    for x in (x0, x1): d.rectangle([x - 10, y - 30, x + 10, FL], fill=(190, 140, 90), outline=OUTL, width=4)
    return pts
def line_y(x, x0, x1, y, sag=40): return y + sag * math.sin(math.pi * clamp((x - x0) / (x1 - x0)))

def pin(d, x, y): d.rectangle([x - 6, y - 16, x + 6, y + 12], fill=(220, 170, 110), outline=OUTL, width=2)

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def noise(dur, amp, seed=1, lp=0.9):
    rnd = np.random.default_rng(seed); x = rnd.standard_normal(int(dur * K.SR))
    y = np.zeros_like(x); acc = 0.0
    for i in range(0, len(x), 64):
        seg = x[i:i + 64]; acc = acc * lp + seg.mean() * (1 - lp); y[i:i + 64] = seg * 0.35 + acc * 3
    return y * amp / (np.abs(y).max() + 1e-9)
def swish(mix, st, dur=1.0, amp=0.08):
    for k in range(int(dur * 4)): mix.add(st + k * 0.25, noise(0.22, amp * (0.6 + 0.4 * (k % 2)), 80 + k, 0.85))
def gurgle(mix, st, dur=2.0, amp=0.1):
    rnd = random.Random(int(st * 10))
    for k in range(int(dur * 7)): mix.add(st + k / 7 + rnd.uniform(0, 0.05), S.whistle_slide(rnd.uniform(300, 600), rnd.uniform(700, 1100), 0.08, amp))
def bpop(mix, st, amp=0.35): mix.pop(st, amp); mix.add(st, S.whistle_slide(1400, 2200, 0.06, amp * 0.3))
def clang(mix, st, amp=0.3):
    for f in (523.0, 784.0, 1046.0): mix.tone(st, f * random.Random(int(st * 7)).uniform(0.97, 1.03), 0.5, amp * 0.3, "bell")
    mix.thud(st, amp * 0.5)
def beep(mix, st, f=1320.0, amp=0.15): mix.tone(st, f, 0.12, amp, "toy")
def ding_dong(mix, st): mix.tone(st, 784.0, 0.7, 0.2, "bell"); mix.tone(st + 0.5, 622.25, 0.9, 0.2, "bell")
def hum(mix, st, dur, amp=0.05, f=110.0):
    for k in range(int(dur / 0.5)): mix.tone(st + k * 0.5, f + 4 * (k % 2), 0.55, amp, "flute")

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
    ST.bed(mix, T, T + 12, "happy", 0.35, 120); mix.chime(T + 0.3, (523.25, 659.25, 783.99, 1046.5), 0.1)
    mix.add(T + 2.4, B.word_wow(), 0.8, mouth="kid"); swish(mix, T + 8.0, 1.5, 0.06); mix.boing(T + 10.8, 0.4)
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 120)
    for k, st in enumerate(PLAN_T): mix.pop(T + st, 0.5); mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.2, 0.12, "glock")
    mix.chime(T + 6.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.12); mix.add(T + 8.2, B.word_yay(), 0.9, mouth="kid")
@a
def A_door(mix, T):
    ding_dong(mix, T + 0.1); ST.bed(mix, T + 1.2, T + 3.0, "sneaky", 0.35)
    mix.add(T + DOOR_OPEN, S.whistle_slide(300, 260, 0.5, 0.08)); mix.add(T + 3.0, S.zoop(0.6, True, 0.25)); mix.pop(T + 3.5, 0.4)
    ST.bed(mix, T + 3.0, T + 14, "happy", 0.34, 118); S.zoop_sfx(mix, T + 3.7, 0.25)
    for k in range(4): mix.thud(T + 4.2 + k * 0.45, 0.12)
    mix.add(T + 7.0, B.word_yay(), 0.9, mouth="kid"); mix.add(T + 9.6, S.whistle_slide(900, 600, 0.6, 0.06))
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["gus"] * 2 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] in (0, 4): swish(mix, L["t0"], 2.0, 0.05)
        if L["li"] in (3, 7): mix.add(L["t0"], S.zoop(0.5, True, 0.12))
@a
def A_sort(mix, T):
    ST.bed(mix, T, T + 16, "happy", 0.32, 116)
    for st, _, _ in SORT_ITEMS: mix.add(T + st, S.whoosh(0.3, 0.12, seed=int(st * 10))); mix.pop(T + st + 0.6, 0.35)
    for k in range(3): mix.tone(T + 9.0 + k, 880, 0.2, 0.12, "toy")
    mix.add(T + 12.0, S.whoosh(0.3, 0.15, seed=9)); mix.chime(T + 12.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.12); mix.add(T + 12.6, B.word_yay(), 0.9, mouth="kid")
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + 9.8, "happy", 0.34, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    for st in THROWS: mix.add(T + st, S.whoosh(0.3, 0.12, seed=int(st * 10))); mix.add(T + st + 0.45, noise(0.08, 0.12, int(st * 10), 0.6))
    for k in range(7): mix.thud(T + 4.8 + k * 0.45, 0.2); mix.tone(T + 4.8 + k * 0.45, 200 + 15 * k, 0.08, 0.08, "wood")
    for k in range(6): mix.tone(T + 8.2 + k * 0.28, 150 + 30 * k, 0.12, 0.08, "pluck")
    mix.boing(T + POP1_U, 1.0); mix.kick(T + POP1_U, 0.6); mix.add(T + POP1_U, S.whoosh(0.8, 0.35, seed=5))
    for k in range(2): mix.add(T + POP1_U + 0.7 + k * 0.25, S.whistle_slide(1200, 500, 0.3, 0.1)); mix.pop(T + POP1_U + 1.0 + k * 0.25, 0.4)
    ST.bed(mix, T + 11.0, T + 20, "happy", 0.3); mix.add(T + 13.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.boing(T + 17.4 + k * 0.4, 0.2)
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + FOAM_U, "happy", 0.34, 120); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.add(T + 1.6, S.whistle_slide(600, 1100, 0.4, 0.08)); mix.pop(T + 2.3, 0.3)
    for k in range(20): mix.add(T + 3.4 + k * 0.13, noise(0.1, 0.06, 100 + k, 0.5))
    gurgle(mix, T + 4.4, 2.6, 0.06); mix.riser(T + 5.0, 2.0, 0.12)
    for k in range(8): mix.tone(T + 6.0 + k * 0.12, 220 + 40 * (k % 2), 0.1, 0.08, "wood")
    mix.kick(T + FOAM_U, 0.7); mix.add(T + FOAM_U, S.whoosh(1.2, 0.45, seed=7)); mix.add(T + FOAM_U, S.splash(1.4, 0.35, seed=8))
    ST.bed(mix, T + FOAM_U + 0.4, T + 20.4, "party", 0.32, 120); gurgle(mix, T + FOAM_U + 0.2, 3.0, 0.08)
    mix.add(T + 8.1, S.whistle_slide(500, 1300, 1.0, 0.1))
    for st in (9.6, 12.8, 16.4): bpop(mix, T + st, 0.25)
    S.zoop_sfx(mix, T + 11.4, 0.3); mix.add(T + 15.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    bpop(mix, T + KIDPOP_U, 0.6); mix.add(T + KIDPOP_U + 0.1, S.whistle_slide(1200, 500, 0.5, 0.1))
    mix.add(T + 20.4, S.whoosh(1.2, 0.25, up=False, seed=12)); gurgle(mix, T + 20.4, 1.4, 0.07)
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.36, 120); S.banner_sfx(mix, T + 0.1, 0.4)
    for st in (2.2, 3.0): mix.add(T + st, B.word_yay(), 0.5, mouth="kid")
    for k, st in enumerate(POPS): bpop(mix, T + st, 0.45); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.2, 0.1, "glock")
    mix.chime(T + 13.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 3.0, "happy", 0.3); S.banner_sfx(mix, T + 0.2, 0.5); mix.boing(T + 1.8, 0.5)
    ST.bed(mix, T + 3.0, T + 12.4, "sneaky", 0.45, 112)
    mix.add(T + 11.6, S.whistle_slide(600, 1300, 0.3, 0.1)); mix.boing(T + 12.6, 0.7); mix.chime(T + 13.4, (1046.5, 1318.5, 1568.0), 0.1)
    ST.bed(mix, T + 13.0, T + 18, "happy", 0.3); mix.add(T + 15.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + 5.6, "happy", 0.34, 118); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(6): mix.add(T + 2.0 + k * 0.6, noise(0.25, 0.1, 120 + k, 0.8))
    mix.add(T + FLAP_U, S.whoosh(0.9, 0.35, seed=21)); mix.add(T + FLAP_U + 0.4, S.whistle_slide(1300, 500, 0.9, 0.1))
    ST.bed(mix, T + 6.6, T + 10.0, "sneaky", 0.4, 100); mix.add(T + 7.0, S.whistle_slide(900, 1100, 2.0, 0.04))
    mix.add(T + 10.6, S.whistle_slide(400, 900, 0.6, 0.1)); mix.boing(T + 11.0, 0.4)
    ST.bed(mix, T + 11.4, T + 17.2, "happy", 0.32, 112); mix.add(T + 13.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.thud(T + GBONK_U, 0.7); mix.tone(T + GBONK_U, 300, 0.15, 0.2, "wood"); mix.add(T + GBONK_U + 0.1, S.whistle_slide(1500, 700, 0.6, 0.1))
    mix.add(T + GBONK_U + 0.4, S.whoosh(0.6, 0.2, up=False, seed=22)); ST.bed(mix, T + 18, T + 20, "happy", 0.25)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 7.4, "happy", 0.34, 120); S.banner_sfx(mix, T + 0.2, 0.5); mix.pop(T + 2.0, 0.3); mix.pop(T + 2.4, 0.3)
    mix.chime(T + 5.0, (1046.5, 1318.5), 0.08); mix.tone(T + 7.7, 160, 0.4, 0.18, "toy"); mix.tone(T + 8.1, 140, 0.5, 0.18, "toy")
    ST.bed(mix, T + 9.6, T + 15.0, "sneaky", 0.42, 104)
    for k in range(3): mix.tone(T + 12.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 15.0, 1760, 0.4, 0.15, "toy"); mix.chime(T + 15.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
    ST.bed(mix, T + 15.2, T + 18, "happy", 0.32); mix.add(T + 16.6, B.word_yay(), 0.9, mouth="kid")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.4)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 3.0 + k * 0.6, NOTE[n], 0.6, 0.1, "flute")
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "happy", 0.34, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    for k, st in enumerate(SMALL_T): mix.add(T + st, S.whoosh(0.3, 0.12, seed=40 + k)); mix.tone(T + st + 0.5, NOTE[["C5", "E5", "G5"][k]], 0.25, 0.12, "glock")
    mix.add(T + 9.0, S.whistle_slide(900, 1300, 0.3, 0.08))
    for k in range(5): mix.add(T + 9.6 + k * 0.1, noise(0.08, 0.05, 140 + k, 0.5))
    mix.chime(T + 10.4, (1318.5, 1568.0), 0.08)
    mix.tone(T + CLICK_U, 900, 0.06, 0.2, "wood"); mix.tone(T + CLICK_U + 0.06, 1300, 0.05, 0.15, "wood")
    mix.boing(T + START_U - 0.5, 0.4); beep(mix, T + START_U); beep(mix, T + START_U + 0.18, 1760)
    swish(mix, T + START_U + 0.4, 5.0, 0.05); mix.chime(T + 19.4, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["kid", "gus"] * 4, chords=("C", "G", "F", "C"), style="bouncy")
    for st, _ in PAIR_T: mix.pop(st, 0.4); mix.tone(st, 1568.0, 0.15, 0.08, "glock")
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + 3.0, "happy", 0.32, 116)
    for k in range(5): mix.tone(T + 2.8 + k * 0.12, 600 + 120 * k, 0.08, 0.1, "wood")
    mix.add(T + 3.4, S.whistle_slide(400, 1600, 0.8, 0.12)); hum(mix, T + 3.6, 4.0, 0.06, 90)
    for k in range(14): mix.tone(T + 4.0 + k * 0.25, 140 + 10 * (k % 3), 0.1, 0.1 + 0.01 * k, "wood")
    ST.bed(mix, T + 6.0, T + 18, "chase", 0.38)
    for k in range(int((10.4 - 6.0) / 0.4)): mix.thud(T + 6.0 + k * 0.4, 0.3); mix.boing(T + 6.0 + k * 0.4, 0.15)
    mix.boing(T + 8.6, 0.5); S.zoop_sfx(mix, T + 13.0, 0.3); mix.boing(T + 13.8, 0.5)
    for k in range(8): mix.thud(T + 15.0 + k * 0.3, 0.08)
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 48, "chase", 0.42)
    for k in range(int(48 / 0.45)): mix.thud(T + k * 0.45, 0.12); mix.tone(T + k * 0.45, 130, 0.06, 0.05, "wood")
    mix.boing(T + SOFA_U, 0.9); mix.boing(T + SOFA_U + PAPA_LAG, 0.6)
    for k in range(4): clang(mix, T + POTS_U + k * 0.18, 0.3 - 0.05 * k)
    mix.add(T + POTS_U + 0.2, S.whistle_slide(800, 1500, 0.6, 0.1)); clang(mix, T + POTS_U + 1.4, 0.4)
    mix.add(T + 22.6, S.whistle_slide(700, 1400, 0.5, 0.1))
    mix.add(T + SLIP_U, S.whistle_slide(1600, 400, 1.2, 0.12)); mix.add(T + SLIP_U, S.whoosh(1.2, 0.3, seed=50))
    for k in range(5): bpop(mix, T + SLIP_U + 0.2 * k, 0.2)
    mix.thud(T + BLOCK_U, 0.6); mix.add(T + BLOCK_U, noise(0.6, 0.3, 61, 0.6))
    for k in range(8): mix.tone(T + BLOCK_U + 0.3 + k * 0.12, 500 + 50 * (k % 4), 0.06, 0.1, "wood")
    mix.add(T + CATCH_U - 0.3, S.zoop(0.3, True, 0.12)); mix.tone(T + CATCH_U, 700, 0.06, 0.12, "wood")
    mix.add(T + 40.6, S.zoop(0.8, True, 0.2)); mix.add(T + 42.0, S.whistle_slide(900, 400, 0.5, 0.1))
    mix.riser(T + 44.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
@a
def A_land(mix, T):
    ST.bed(mix, T, T + STOP_U, "chase", 0.4)
    for k in range(int(STOP_U / 0.4)): mix.thud(T + k * 0.4, 0.2)
    mix.add(T + 2.2, S.zoop(1.0, True, 0.25)); beep(mix, T + STOP_U, 1500, 0.2); mix.pop(T + STOP_U, 0.6)
    mix.add(T + STOP_U + 0.1, S.whistle_slide(900, 200, 0.8, 0.1))
    mix.boing(T + OPEN2_U, 0.9); mix.add(T + OPEN2_U, S.whoosh(1.0, 0.4, seed=70))
    ST.bed(mix, T + OPEN2_U, T + 22, "party", 0.34, 124)
    for k in range(10): mix.add(T + OPEN2_U + 1.2 + k * 0.25, noise(0.1, 0.06, 200 + k, 0.7))
    mix.add(T + 8.2, whoa(5), 0.8, mouth="papa"); mix.add(T + 12.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.chime(T + 15.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
@a
def A_sock(mix, T):
    ST.bed(mix, T, T + 3.2, "sneaky", 0.36, 104); mix.add(T + 3.6, S.whistle_slide(500, 1300, 0.5, 0.1))
    ST.bed(mix, T + 3.4, T + 14, "happy", 0.34, 118); mix.chime(T + 6.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.14)
    mix.add(T + 7.0, B.word_wow(), 0.8, mouth="kid"); mix.add(T + 10.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_puppets(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.34, 108); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(3): mix.boing(T + 2.0 + k * 0.3, 0.25)
    for k in range(10): mix.clap(T + 11.0 + k * 0.25, 0.25)
    mix.chime(T + 14.6, (1046.5, 1318.5, 1568.0), 0.1); mix.add(T + 17.0, B.word_yay(), 0.9, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); S.zoop_sfx(mix, e + 3.0, 0.3); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    S.zoop_sfx(mix, T + 9.0, 0.3)

MOUTH = {}

# ---------------- backgrounds ----------------
FLOOR_Y = 870
DOOR = (1700, 170, 1915, FLOOR_Y)
SHELF_Y = 300
SOAP0 = (1330, SHELF_Y - 66)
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
def _clock(d, x, y, r=60):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255), outline=OUTL, width=6)
    for k in range(12): a = k * math.pi / 6; d.ellipse([x + 0.8 * r * math.sin(a) - 4, y - 0.8 * r * math.cos(a) - 4, x + 0.8 * r * math.sin(a) + 4, y - 0.8 * r * math.cos(a) + 4], fill=OUTL)
    d.line([(x, y), (x, y - r * 0.6)], fill=OUTL, width=6); d.line([(x, y), (x + r * 0.45, y + 10)], fill=OUTL, width=6)

def make_room():
    img = B.gradient(W, H, (205, 235, 250), (175, 220, 245)).convert("RGB"); d = ImageDraw.Draw(img)
    for x in range(0, W, 90): d.line([(x, 0), (x, FLOOR_Y)], fill=(195, 228, 247), width=30)
    d.rectangle([0, 680, W, FLOOR_Y], fill=(250, 250, 252)); d.line([(0, 680), (W, 680)], fill=OUTL, width=4)
    for x in range(40, W, 200): d.rectangle([x, 710, x + 150, FLOOR_Y - 30], outline=(215, 220, 230), width=4)
    _floor(d, FLOOR_Y, (170, 205, 230), (150, 185, 215))
    _window(d, 130, 150, 450, 450)
    _clock(d, 700, 170, 58)
    d.rectangle([1000, SHELF_Y, 1440, SHELF_Y + 22], fill=(190, 140, 90), outline=OUTL, width=4)
    for x in (1040, 1400): d.polygon([(x - 10, SHELF_Y + 22), (x + 10, SHELF_Y + 22), (x + 10, SHELF_Y + 70)], fill=(160, 115, 70), outline=OUTL)
    for k, c in enumerate(((255, 150, 170), (120, 200, 240), (255, 220, 120))):   # folded towels
        d.rounded_rectangle([1060, SHELF_Y - 30 - 30 * k, 1200, SHELF_Y - 2 - 30 * k], radius=8, fill=c, outline=OUTL, width=3)
    x0, y0, x1, y1 = DOOR
    d.rectangle([x0 - 18, y0 - 18, x1 + 18, y1], fill=(255, 255, 255), outline=OUTL, width=5)
    sky = B.gradient(int(x1 - x0), int(y1 - y0), (120, 195, 255), (210, 240, 255)).convert("RGB"); img.paste(sky, (x0, y0)); d = ImageDraw.Draw(img)
    d.rectangle([x0, y1 - 200, x1, y1], fill=(120, 200, 95))
    d.rectangle([x0, y0, x1, y1], outline=OUTL, width=4)
    return img
ROOM = make_room()

def door_panel(d, k):
    """the front door: k=0 closed, 1 wide open (swung against the wall)."""
    x0, y0, x1, y1 = DOOR; w = (x1 - x0) * (1 - 0.82 * ease(clamp(k)))
    d.rectangle([x0, y0, x0 + w, y1], fill=(240, 110, 80), outline=OUTL, width=5)
    if w > 80:
        for (a, b) in ((0.12, 0.42), (0.55, 0.88)): d.rectangle([x0 + w * 0.18, y0 + (y1 - y0) * a, x0 + w * 0.82, y0 + (y1 - y0) * b], outline=(200, 80, 60), width=5)
        d.ellipse([x0 + w * 0.82 - 14, (y0 + y1) / 2 - 14, x0 + w * 0.82 + 14, (y0 + y1) / 2 + 14], fill=(255, 210, 80), outline=OUTL, width=3)

def sofa(d, x, base, s=1.0, col=(90, 150, 230), front=True):
    w = 560 * s; c2 = tuple(int(v * 0.82) for v in col)
    d.rounded_rectangle([x - w / 2, base - 330 * s, x + w / 2, base - 120 * s], radius=int(50 * s), fill=c2, outline=OUTL, width=6)
    for k in range(3): d.rounded_rectangle([x - w / 2 + 70 * s + k * 145 * s, base - 300 * s, x - w / 2 + 200 * s + k * 145 * s, base - 150 * s], radius=int(30 * s), fill=col, outline=OUTL, width=4)
    d.rounded_rectangle([x - w / 2 + 30 * s, base - 170 * s, x + w / 2 - 30 * s, base - 50 * s], radius=int(30 * s), fill=col, outline=OUTL, width=6)
    for sx in (-1, 1):
        d.rounded_rectangle([x + sx * w / 2 - 60 * s, base - 230 * s, x + sx * w / 2 + 60 * s, base - 40 * s], radius=int(40 * s), fill=c2, outline=OUTL, width=6)
        d.rectangle([x + sx * (w / 2 - 40 * s) - 14 * s, base - 40 * s, x + sx * (w / 2 - 40 * s) + 14 * s, base], fill=(140, 95, 60), outline=OUTL, width=3)

def lamp(d, x, base):
    d.line([(x, base), (x, base - 420)], fill=OUTL, width=10); d.ellipse([x - 60, base - 20, x + 60, base + 6], fill=(120, 90, 70), outline=OUTL, width=4)
    d.polygon([(x - 90, base - 400), (x + 90, base - 400), (x + 60, base - 520), (x - 60, base - 520)], fill=(255, 225, 130), outline=OUTL)
    d.line([(x - 90, base - 400), (x + 90, base - 400), (x + 60, base - 520), (x - 60, base - 520), (x - 90, base - 400)], fill=OUTL, width=5)
def frame_pic(d, x, y, kind=0, w=150, h=120):
    d.rectangle([x - w / 2 - 12, y - h / 2 - 12, x + w / 2 + 12, y + h / 2 + 12], fill=(200, 150, 90), outline=OUTL, width=4)
    d.rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], fill=(255, 250, 235))
    if kind == 0: B.star(d, x, y, 40, YEL)
    elif kind == 1:
        d.ellipse([x - 40, y - 30, x, y + 10], fill=RED); d.ellipse([x, y - 30, x + 40, y + 10], fill=RED); d.polygon([(x - 38, y - 2), (x + 38, y - 2), (x, y + 40)], fill=RED)
    else:
        d.polygon([(x - 60, y + 50), (x - 10, y - 20), (x + 30, y + 50)], fill=(120, 190, 120)); d.ellipse([x + 20, y - 40, x + 55, y - 5], fill=(255, 205, 60))

LIV_SOFA = 1120
def make_living():
    img = B.gradient(W, H, (255, 236, 200), (255, 222, 175)).convert("RGB"); d = ImageDraw.Draw(img)
    for x in range(0, W, 120): d.line([(x, 0), (x, FLOOR_Y)], fill=(255, 230, 190), width=40)
    _floor(d, FLOOR_Y, (205, 150, 100), (185, 130, 85))
    d.ellipse([LIV_SOFA - 620, FLOOR_Y + 20, LIV_SOFA + 620, FLOOR_Y + 190], fill=(150, 205, 180), outline=OUTL, width=5)
    d.ellipse([LIV_SOFA - 540, FLOOR_Y + 40, LIV_SOFA + 540, FLOOR_Y + 170], outline=(255, 255, 255), width=4)
    _window(d, 160, 170, 470, 460, (120, 200, 240))
    for k, (x, y) in enumerate(((900, 240), (1120, 190), (1340, 240))): frame_pic(d, x, y, k)
    lamp(d, 1640, FLOOR_Y)
    return img
LIVING = make_living()

# chase strip through the house: each tile is one room
TILE_KIND = ["hall", "living", "hall", "kitchen", "kitchen", "hall", "hall", "play", "play", "hall", "living", "hall", "living", "hall"]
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
        for k, x in enumerate(range(200, 700, 120)): d.ellipse([x, 340, x + 80, 420], fill=(CC["rbygp"[k % 5]]), outline=OUTL, width=3)
        for k, x in enumerate(range(1200, 1700, 120)): d.rectangle([x, 350, x + 70, 420], fill=(CC["ygbrp"[k % 5]]), outline=OUTL, width=3)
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

# ---------------- more props ----------------
def pot(d, x, y, r=50, rot=0.0, col=(170, 175, 190)):
    ca, sa = math.cos(rot), math.sin(rot)
    def T(px, py): return (x + px * ca - py * sa, y + px * sa + py * ca)
    body = [T(-r, -r * 0.5), T(r, -r * 0.5), T(r * 0.9, r * 0.5), T(-r * 0.9, r * 0.5)]
    d.polygon(body, fill=col, outline=OUTL); d.line(body + body[:1], fill=OUTL, width=4)
    for sx in (-1, 1): a_, b_ = T(sx * r, -r * 0.3), T(sx * r * 1.35, -r * 0.3); d.line([a_, b_], fill=OUTL, width=8)
    a_, b_ = T(-r * 1.1, -r * 0.5), T(r * 1.1, -r * 0.5); d.line([a_, b_], fill=OUTL, width=10); d.line([a_, b_], fill=(210, 215, 225), width=4)
def pot_cart(d, x, base, n=4):
    d.rectangle([x - 110, base - 180, x + 110, base - 160], fill=(190, 140, 90), outline=OUTL, width=4)
    for sx in (-1, 1): d.line([(x + sx * 95, base - 160), (x + sx * 95, base - 10)], fill=OUTL, width=8)
    for sx in (-1, 1): d.ellipse([x + sx * 95 - 14, base - 24, x + sx * 95 + 14, base + 4], fill=(80, 80, 90))
    for k in range(n): pot(d, x - 10 + 12 * (k % 2), base - 210 - k * 52, 56 - 6 * k, 0.0, ((170, 175, 190), (230, 120, 80), (170, 175, 190), (120, 170, 230))[k])
def soap_puddle(d, x, base=FL + 20, t=0.0):
    d.ellipse([x - 190, base - 30, x + 190, base + 30], fill=(200, 235, 255), outline=(120, 170, 220), width=4)
    for k in range(6): bubble_(d, x - 150 + k * 60, base - 20 - 14 * abs(math.sin(t * 3 + k)), 16 + 6 * (k % 2))
def block(d, x, y, sz, col, rot=0.0, letter=None):
    ca, sa = math.cos(rot), math.sin(rot); h = sz / 2
    P = [(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in ((-h, -h), (h, -h), (h, h), (-h, h))]
    d.polygon(P, fill=col, outline=OUTL); d.line(P + P[:1], fill=OUTL, width=4)
    if letter: B.big_text(d, (x, y), letter, int(sz * 0.6), (255, 255, 255), 1.0)
TOWER = [(0, "r", "A"), (1, "b", "B"), (2, "y", "C"), (3, "g", "1"), (4, "p", "2"), (5, "o", "3")]
def block_tower(d, x, base, sz=90):
    for (k, c, L) in TOWER: block(d, x + 6 * math.sin(k), base - sz / 2 - k * sz, sz, CC[c], 0.0, L)

def mess(d, seed=11):
    rnd = random.Random(seed)
    for k in range(12):
        kk, c = CLOTH[k % len(CLOTH)]; x = rnd.choice([rnd.uniform(380, 640), rnd.uniform(820, 1000), rnd.uniform(1420, 1520)]); y = FL + rnd.uniform(-20, 60)
        cloth(d, kk, x, y, 0.75, c, rnd.uniform(-1.4, 1.4))

def kid_bubble(img, d, x, y, r, t, kw=None):
    L = B.char_layer("kid", 0.42, mirror=True, **(kw or dict(laugh=True, arm=170, arm_l=-170)))
    bb = L.getbbox(); L = L.crop(bb) if bb else L
    img.paste(L, (int(x - L.width / 2), int(y - L.height / 2 + 10)), L); d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([x - r, y - r, x + r, y + r], fill=(200, 235, 255, 60), outline=(120, 170, 220, 255), width=6)
    d.ellipse([x - r * 0.65, y - r * 0.7, x - r * 0.3, y - r * 0.4], fill=(255, 255, 255, 220))
    d.arc([x - r * 0.85, y - r * 0.85, x + r * 0.85, y + r * 0.85], 200, 250, fill=(255, 255, 255, 220), width=8)
    return ImageDraw.Draw(img)

def foam_snowman(d, P, t):
    x, f = P["x"], P["feet"]
    for (dy, r, dx) in ((140, 185, 0),):
        y = f - dy; rr = r + 6 * math.sin(t * 3 + dy)
        for k in range(10):
            a = 2 * math.pi * k / 10; bx, by = x + dx + rr * 0.78 * math.cos(a), y + rr * 0.78 * math.sin(a)
            d.ellipse([bx - rr * 0.38 - 4, by - rr * 0.38 - 4, bx + rr * 0.38 + 4, by + rr * 0.38 + 4], fill=(170, 200, 230))
        d.ellipse([x + dx - rr, y - rr, x + dx + rr, y + rr], fill=(250, 252, 255))
        for k in range(10):
            a = 2 * math.pi * k / 10; bx, by = x + dx + rr * 0.78 * math.cos(a), y + rr * 0.78 * math.sin(a)
            d.ellipse([bx - rr * 0.38, by - rr * 0.38, bx + rr * 0.38, by + rr * 0.38], fill=(250, 252, 255))
    for k in range(3): d.ellipse([x - 12, f - 230 + k * 60 - 12, x + 12, f - 230 + k * 60 + 12], fill=OUTL)
    hx, hy = papa_top(P)
    for (dx, dy, r) in ((-40, 10, 46), (30, -6, 52), (0, -40, 44)): d.ellipse([hx + dx - r, hy + dy - r, hx + dx + r, hy + dy + r], fill=(250, 252, 255), outline=(170, 200, 230), width=3)

def horn_sock(d, G, t, swing=0.0):
    hx, hy = S.gus_head(G["x"], G["feet"], G["s"], G.get("stretch", 0.0), G.get("mirror", False), t, G.get("wig", 1.0), G.get("lean", 0.0))
    s = G["s"]; side = -1 if G.get("mirror") else 1
    kx, ky = hx + side * 56 * 1.28 * s, hy - 162 * 1.28 * s
    sock(d, kx, ky + 6, 0.55 * s / 0.6, "r", -side * 0.25 + 0.15 * math.sin(t * 2.6) + swing, stripes=True)
    return kx, ky

# ---------------- scene helpers ----------------
BASKX = 900
GBACK = FL - 230                  # Barsy's feet when riding on Gus's back
def cast(sc, papa=True, kid=True, frog=True, star=True, gus=None):
    t = sc.t; br = math.sin(t * 2.2)
    if gus is None: gus = sc.te >= TL["door"] + 6.0
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 620 + 30 * math.sin(t * 0.9), 250 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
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
def reach(ax, ay, t, e=0.85, lean=0.6, wig=0.3, feet=FL, s=GS):
    """mirrored Gus: (gx, stretch) so that his tongue tip (tongue=e) touches (ax, ay)."""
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

def pile_n(te):
    if te < TL["try1"] + THROWS[0]: return 14
    if te < TL["try1"] + 5.0: return max(0, 14 - 2 * sum(1 for x in THROWS if te >= TL["try1"] + x))
    if te < TL["lesson"]: return 0
    if te < TL["song2"]: return 6 - sum(1 for x in SMALL_T if te >= TL["lesson"] + x)
    return 0
def is_mess(te): return TL["try1"] + POP1_U + 1.0 <= te < TL["lesson"]
def soap_on_shelf(te): return te < TL["try2"] + 1.6 or te >= TL["lesson"]

def heart(d, x, y, r, col=RED):
    d.ellipse([x - r, y - r * 0.8, x, y + r * 0.2], fill=col); d.ellipse([x, y - r * 0.8, x + r, y + r * 0.2], fill=col)
    d.polygon([(x - r * 0.95, y - r * 0.2), (x + r * 0.95, y - r * 0.2), (x, y + r)], fill=col)

def thought(d, x, y, r, tt, content=None):
    k = pop(tt, 0.3)
    if k <= 0.02: return
    for (dx, dy, rr) in ((r * 0.9, r * 1.1, 14), (r * 1.2, r * 1.45, 9)): d.ellipse([x + dx - rr * k, y + dy - rr * k, x + dx + rr * k, y + dy + rr * k], fill=(255, 255, 255), outline=OUTL, width=3)
    for (dx, dy, rr) in ((-r * 0.6, 0, 0.6), (r * 0.6, 0, 0.6), (0, -r * 0.45, 0.62), (0, r * 0.4, 0.6), (0, 0, 0.8)):
        d.ellipse([x + dx * k - r * rr * k - 4, y + dy * k - r * rr * k - 4, x + dx * k + r * rr * k + 4, y + dy * k + r * rr * k + 4], fill=OUTL)
    for (dx, dy, rr) in ((-r * 0.6, 0, 0.6), (r * 0.6, 0, 0.6), (0, -r * 0.45, 0.62), (0, r * 0.4, 0.6), (0, 0, 0.8)):
        d.ellipse([x + dx * k - r * rr * k, y + dy * k - r * rr * k, x + dx * k + r * rr * k, y + dy * k + r * rr * k], fill=(255, 255, 255))
    if content and k > 0.6: content(d, x, y, k)

def sock_ears(d, P, t):
    hx, hy = papa_top(P)
    for sx, c in ((-1, "b"), (1, "y")): sock(d, hx + sx * 55, hy + 70, 0.75, c, math.pi + sx * 0.45 + 0.08 * math.sin(t * 7 + sx))

def tub(d, x, base, col, n=0, s=1.0, glow=0.0):
    c = CC[col]
    if glow > 0: d.rounded_rectangle([x - 120 * s - 14 * glow, base - 140 * s - 14 * glow, x + 120 * s + 14 * glow, base + 14 * glow], radius=int(30 * s), fill=(255, 245, 160))
    for k in range(n): cloth(d, "sk"[k % 2], x - 50 * s + 50 * s * (k % 3), base - 130 * s - 16 * (k // 3), 0.7 * s, col, 0.4 * ((k % 3) - 1))
    d.rounded_rectangle([x - 120 * s, base - 140 * s, x + 120 * s, base], radius=int(26 * s), fill=c, outline=OUTL, width=6)
    d.rounded_rectangle([x - 95 * s, base - 115 * s, x + 95 * s, base - 70 * s], radius=int(12 * s), fill=tuple(min(255, v + 50) for v in c))

# ---------------- beats ----------------
PLAN_T = (1.6, 2.8, 4.0, 5.2)
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, gus=False)
    if 0.8 < u < 4.4: sc.A["kid"].update(arm=170, arm_l=-60, look=(30, -30), feet=hop(u, 7, 50), laugh=u > 2.6)
    if 4.6 < u < 8.0: sc.A["papa"].update(arm=160, arm_l=-160, laugh=u > 5.8)
    if 8.0 < u < 10.4:
        sc.wm.update(spin=t * 3, load=6)
        sc.over.append(lambda img, d: float_bubbles(d, t, 10, 7, 800, 1050, 1380, 1.2))
    if u > 10.6: sc.A["frog"].update(feet=FL + 5 - abs(math.sin((u - 10.6) * 5)) * 120)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 300, "Papa's Laundry Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc):
    cast(sc, gus=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_icon(img, d, i, x, y, k):
    if i == 0: washer(d, x, y + 90 * k, 0.4 * k, sc_t[0] * 3, 4, spin_on=True); float_bubbles(d, sc_t[0], 4, 3, y, x - 60, x + 60)
    elif i == 1:
        for a in range(8): an = a * math.pi / 4 + sc_t[0]; d.line([(x + 60 * k * math.cos(an), y + 60 * k * math.sin(an)), (x + 90 * k * math.cos(an), y + 90 * k * math.sin(an))], fill=(255, 190, 40), width=8)
        d.ellipse([x - 50 * k, y - 50 * k, x + 50 * k, y + 50 * k], fill=(255, 215, 70), outline=OUTL, width=5)
    elif i == 2:
        for j, c in enumerate("rby"): d.rounded_rectangle([x - 70 * k, y + 40 * k - j * 34 * k, x + 70 * k, y + 70 * k - j * 34 * k], radius=8, fill=CC[c], outline=OUTL, width=4)
    else:
        sock(d, x - 30 * k, y - 60 * k, 0.9 * k, "g", 0.15); sock(d, x + 30 * k, y - 60 * k, 0.9 * k, "g", 0.15)
sc_t = [0.0]
@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, gus=False); sc_t[0] = t
    if u < 6.0: sc.A["papa"].update(arm=150, arm_l=-60)
    def f(img, d):
        if u > 0.8: B.big_text(d, (W / 2, 100), "OUR PLAN:", 90, RED, pop(u - 0.8, 0.3))
        for i, (st, lab, col) in enumerate(zip(PLAN_T, ("WASH", "DRY", "FOLD", "MATCH"), (BLUE, ORANGE, PURP, GREEN))):
            if u < st: continue
            x = W / 2 + (i - 1.5) * 330; y = 330 + 8 * math.sin(t * 3 + i); k = pop(u - st, 0.3)
            d.rounded_rectangle([x - 140 * k, y - 140 * k, x + 140 * k, y + 140 * k], radius=int(40 * k) + 1, fill=(255, 255, 255), outline=OUTL, width=6)
            plan_icon(img, d, i, x, y - 10, k)
            B.big_text(d, (x, y + 185), lab, int(60 * k) + 1, col, 1.0)
            if i < 3 and u > st + 0.4: B.big_text(d, (x + 165, y), ">", 60, OUTL, 1.0)
    sc.ui.append(f)
    if u > 7.6: sc.A["kid"].update(arm=160, arm_l=-160, feet=hop(u), laugh=u > 8.6)
    if u > 8.4: sc.A["papa"].update(arm=150, arm_l=-150, laugh=True)

DOOR_OPEN = 2.0
@v
def V_door(sc):
    u, t = sc.u, sc.t; cast(sc, gus=False)
    sc.door = ease(clamp((u - DOOR_OPEN) / 0.6)) * (1 - ease(clamp((u - 9.0) / 0.6)))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -10), brows=1 if u < 3.6 else 0)
    if 0.6 < u < 3.0: sc.A["kid"].update(arm=100, arm_l=-40)
    if u > 2.8:
        q = ease(clamp((u - 2.8) / 2.6)); gx = 1980 + (GX - 1980) * q
        lean = 1.0 - ease(clamp((u - 4.0) / 1.6))
        G = sc.actor("gus", "gus", gx, FL - (abs(math.sin(u * 7)) * 8 if u < 6.0 else 0), GS, z=2, mirror=True, lean=lean, wig=0.6, look=(-14, 4),
                     arm=150 if 3.6 < u < 6.4 else 30, arm_l=-30, laugh=6.0 < u < 7.0, stretch=0.25 * math.sin(math.pi * clamp((u - 3.6) / 1.2)))
        if 8.8 < u < 11.4:
            G.update(brows=1, look=(-6, 10), lean=0.25)
            def tc(d, x, y, k): sock(d, x - 10, y - 55 * k, 1.1 * k, "r", 0.2, True); B.big_text(d, (x + 60 * k, y - 10), "?", int(80 * k) + 1, RED, 1.0)
            sc.ui.append(lambda img, d: thought(d, 1170, 330, 120, u - 8.8, tc))
    if 4.6 < u < 7.8: sc.ui.append(lambda img, d: ST.name_card(d, 960, 190, "GUS", "is back!", u - 4.6, GUC))
    if 6.6 < u < 9.4: sc.A["kid"].update(arm=170, arm_l=-170, feet=hop(u), laugh=u > 7.4, brows=0)
    if 3.6 < u < 5.4: sc.word("UP, UP, UP!", 1250, 230, 100, GUC, u - 3.6)
    if u > 11.6: sc.A["papa"].update(arm=150, arm_l=-40)

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    sc.wm.update(spin=t * 4, load=6, foam_k=0.4, spin_on=True, tilt=2 * sw)
    sc.over.append(lambda img, d: float_bubbles(d, t, 14, 9, 900))
    for nm, base in (("kid", 0), ("papa", 1), ("gus", 0.5)):
        A_ = sc.A[nm]
        A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi + base)) * 26)
        if nm != "gus": A_.update(tilt=6 * sw * (1 if nm == "kid" else -1))
    G = sc.A["gus"]
    if li in (2, 3, 6, 7) and L is not None:
        q = (t - L["t0"]) / (L["t1"] - L["t0"]); G.update(stretch=0.85 * math.sin(math.pi * clamp(q)) if li in (3, 7) else 0.25 * abs(sw))
    if li in (2, 3, 6, 7):
        for nm in ("kid", "papa"): sc.A[nm].update(arm=175, arm_l=-175, feet=FL - 20 * abs(math.sin(ph * math.pi)))
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    sc.A["star"].update(rot=ph * 0.8)
    if L is not None: sc.karaoke = L
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG!", sc.u + 0.5, RED, y=300))

SORT_ITEMS = [(2.0, "s", "r"), (2.8, "k", "b"), (3.6, "p", "y"), (4.4, "k", "r"), (5.2, "s", "y"), (6.0, "p", "b")]
TUBX = {"r": 470, "b": 720, "y": 970}
TUBB = FL + 100
@v
def V_sort(sc):
    u, t = sc.u, sc.t; cast(sc); sc.A["frog"].update(x=1150, feet=FL - 420 - abs(math.sin(t * 1.3)) ** 8 * 30)
    if u < 3.0: sc.A["star"].update(x=300, feet=330)
    def f(img, d):
        for c in "rby":
            n = sum(1 for (st, _, cc) in SORT_ITEMS if cc == c and u > st + 0.6) + (1 if c == "b" and u > 12.6 else 0)
            glow = (0.5 + 0.5 * math.sin(u * 8)) if 8.4 < u < 12.0 else 0.0
            tub(d, TUBX[c], TUBB, c, n, 0.9, glow)
        for (st, kk, c) in SORT_ITEMS:
            if st < u < st + 0.6:
                x, y = arc((BASKX, FL - 260), (TUBX[c], TUBB - 160), (u - st) / 0.6, 220); cloth(d, kk, x, y, 0.8, c, (u - st) * 6)
        if 7.6 < u < 12.6:
            if u < 12.0: x, y = W / 2 + 300, 380 + 14 * math.sin(t * 4)
            else: x, y = arc((W / 2 + 300, 380), (TUBX["b"], TUBB - 160), (u - 12.0) / 0.6, 160)
            shirt(d, x, y, 1.2 * pop(u - 7.6, 0.3), "b", 0.2 * math.sin(t * 3))
        if 9.0 < u < 12.0: B.big_text(d, (W / 2 + 560, 380), str(3 - int(u - 9.0)), 140, GREEN, pop((u - 9.0) % 1, 0.25))
        for c in "rby": B.big_text(d, (TUBX[c], TUBB - 80), {"r": "RED", "b": "BLUE", "y": "YELLOW"}[c], 40, (255, 255, 255), 1.0)
    sc.over.append(f)
    if 0 < u < 7.0: sc.A["papa"].update(arm=90 + 60 * abs(math.sin(u * 4)), arm_l=-40)
    if u > 12.6:
        sc.word("YES!", TUBX["b"], 640, 110, GREEN, u - 12.6)
        for nm in ("kid", "papa", "gus"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        sc.A["kid"].update(feet=hop(u))

THROWS = (1.8, 2.3, 2.8, 3.3, 3.8, 4.3)
POP1_U = 10.0
DOORC = (WMX, FL - 176)
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]
    if not sc.hook: badge_ui(sc, 1, "ALL IN!")
    if u < 4.6:
        sc.wm["door"] = ease(clamp((u - 1.0) / 0.5))
        if 1.6 < u < 4.6: P.update(arm=60 + 100 * abs(math.sin((u - 1.6) * math.pi / 0.5)), arm_l=-60, look=(30, 0))
        def f(img, d):
            for k, st in enumerate(THROWS):
                if st < u < st + 0.45:
                    kk, c = CLOTH[k]; x, y = arc((BASKX, FL - 260), DOORC, (u - st) / 0.45, 200); cloth(d, kk, x, y, 0.7, c, (u - st) * 8)
        sc.over.append(f); sc.wm["load"] = sum(1 for x in THROWS if u > x + 0.45)
    elif u < POP1_U:
        P.update(x=PX + (1000 - PX) * ease(clamp((u - 4.6) / 0.4)), arm=80, arm_l=-80, brows=1, look=(30, 0))
        sc.wm.update(load=8, door=1 - ease(clamp((u - 4.8) / 3.0)), shake=2 + 2 * clamp((u - 8.0) / 2.0), scale_x=1 + 0.08 * clamp((u - 8.0) / 2.0) * (1 + 0.3 * math.sin(u * 30)))
        if u > 4.8: P.update(x=1000 - 20 * abs(math.sin((u - 4.8) * 4)))
        def f2(img, d):
            for k in range(4):
                a = -0.8 + k * 0.55; cloth(d, "skps"[k], DOORC[0] + 130 * math.cos(a), DOORC[1] + 130 * math.sin(a), 0.7, "rbyg"[k], a + 1.5)
        if u > 7.0: sc.over.append(f2)
        if u > 8.6: sc.A["kid"].update(brows=1, arm=60, arm_l=-60)
        if 4.8 < u < 7.6: sc.word("PUSH!", 980, 330, 100, ORANGE, (u - 4.8) % 1.0)
    else:
        q = u - POP1_U; sc.wm.update(load=0, door=1.0)
        P.update(x=1000 - 260 * ease(clamp(q / 0.6)), rot=-25 * math.sin(math.pi * clamp(q / 0.8)), brows=1, mouth=0.8 if q < 1.5 else None, arm=150, arm_l=-150)
        if P.get("mouth") is None: P.pop("mouth", None)
        if q < 0.6: sc.shake = 14 * (1 - q / 0.6)
        if q < 2.0: sc.word("SPROING!", 1250, 330, 130, RED, q)
        def burst(img, d):
            rnd = random.Random(5)
            for k in range(14):
                kk, c = CLOTH[k % len(CLOTH)]; vx = rnd.uniform(-900, 900); vy = rnd.uniform(600, 1100)
                x = DOORC[0] + vx * q; y = DOORC[1] - vy * q + 1100 * q * q
                if y < FL + 60 and q < 1.4: cloth(d, kk, x, y, 0.75, c, q * rnd.uniform(-8, 8))
            if q < 0.8:
                for (sx, c) in ((-1, "b"), (1, "y")):
                    hx, hy = papa_top(sc.A["papa"]); x, y = arc(DOORC, (hx + sx * 55, hy + 70), q / 0.8, 300); sock(d, x, y, 0.75, c, q * 10)
        if q < 1.4: sc.over.append(burst)
        if q > 0.8: sc.sockears = True
        if q > 1.0: sc.A["kid"].update(arm=170, arm_l=-60, laugh=u > 13.6, brows=0, feet=hop(u, 7, 30) if u > 13.6 else FL)
        if 16.4 < u < 18.6: P.update(tilt=10 * math.sin(u * 10), arm=150, arm_l=-40)

FOAM_U = 7.0
KIDPOP_U = 19.0
FOAM_TOP = 860
def foam_level(te):
    u = te - TL["try2"]
    if u < FOAM_U: return FL + 80
    if u < 20.4: return FL + 80 - (FL + 80 - FOAM_TOP) * ease(clamp((u - FOAM_U) / 2.0))
    return FOAM_TOP + (FL + 80 - FOAM_TOP) * ease(clamp((u - 20.4) / 1.4))
def kid_bub(u, t):
    if u < 10.0: q = ease(clamp((u - 8.0) / 2.0)); return BX + (520 - BX) * q, 700 - 320 * q
    return 520 + 90 * math.sin((u - 10.0) * 0.9), 380 + 30 * math.sin((u - 10.0) * 1.7)
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; G = sc.A["gus"]
    if not sc.hook: badge_ui(sc, 2, "SOAP!")
    P.update(x=PX + (1000 - PX) * ease(clamp((u - 0.6) / 0.8)), look=(30, -20))
    lvl = foam_level(sc.te)
    if u < FOAM_U:
        if 1.4 < u < 2.4: P.update(arm=170, arm_l=-30, look=(30, -40))
        if u > 1.6:
            hx, hy = hand(P)
            if u < 2.3: bx, by = arc(SOAP0, (hx, hy - 40), (u - 1.6) / 0.7, 60); tilt = 0.0
            else: bx, by = 1120, 440; tilt = -2.4 * ease(clamp((u - 2.8) / 0.6)); P.update(arm=150, arm_l=-150)
            if u > 2.3: P.update(arm=150)
            sc.over.append(lambda img, d: soap_box(d, bx, by, 0.8, tilt))
            if 3.4 < u < 6.4:
                def powder(img, d):
                    rnd = random.Random(int(t * 20))
                    for k in range(30): y = 470 + rnd.uniform(0, 70); x = 1100 + rnd.uniform(-20, 20); d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(255, 255, 255), outline=(180, 200, 220))
                sc.over.append(powder)
        sc.wm.update(load=3, spin=t * 3, foam_k=clamp((u - 4.0) / 2.8), shake=4 * clamp((u - 6.0) / 1.0), spin_on=u > 3.0)
        if u > 6.0: sc.A["kid"].update(arm=170, arm_l=-170, brows=1, feet=hop(u, 9, 20))
    else:
        q = u - FOAM_U; sc.wm.update(load=3, door=1.0, foam_k=1.0, spin=t * 3)
        if q < 0.6: sc.shake = 16 * (1 - q / 0.6)
        if q < 2.2 and not sc.hook: sc.word("FOAM!", 1210, 330, 140, BLUE, q)
        if q < 2.0:
            r = 120 + 500 * ease(clamp(q / 1.6))
            sc.over.append(lambda img, d: [bubble_(d, DOORC[0] + r * 0.7 * math.cos(k * 1.1 + q), DOORC[1] + r * 0.5 * math.sin(k * 1.3), 60 + 30 * (k % 3)) for k in range(9)])
        if u > 7.6 and u < 20.4: sc.snow = True
        P.update(arm=150, arm_l=-150, brows=1, mouth=0.9 if q < 2 else None, look=(10, -10))
        if P.get("mouth") is None: P.pop("mouth", None)
        if 8.0 < u < KIDPOP_U:
            bx, by = kid_bub(u, t); sc.A["kid"].update(x=bx, feet=by + 240, nodraw=True)
            sc.over.append(lambda img, d: kid_bubble(img, d, bx, by, 150, t, dict(laugh=u > 14.0, arm=170, arm_l=-170, mouth=B.mouth_at(MOUTH.get("kid"), t))))
        elif KIDPOP_U <= u < 20.4:
            bx, by = kid_bub(KIDPOP_U, t); qq = u - KIDPOP_U
            sc.A["kid"].update(x=bx, feet=min(lvl + 60, by + 240 + 900 * qq * qq), arm=170, arm_l=-170, laugh=True)
            if qq < 0.8: sc.word("POP!", bx, by - 120, 110, PURP, qq)
        elif u >= 20.4: sc.A["kid"].update(x=520, laugh=True)
        sc.A["frog"].update(feet=min(FL + 5, lvl + 40) - abs(math.sin(t * 4)) * 30)
        if 11.4 < u < 14.6: G.update(stretch=0.7 * ease(clamp((u - 11.4) / 0.4)) * (1 - ease(clamp((u - 14.0) / 0.6))), laugh=u > 12.4, arm=150)
        if u > 9.0: sc.gusfoam = u < 20.6
        if u > 14.6 and u < 18.0: sc.A["kid"].update(laugh=True)
        if 18.4 < u < 20.4:
            hx, hy = papa_top(P); sc.over.append(lambda img, d: float_bubbles(d, t, 6, 33, hy + 80, hx + 20, hx + 160, 0.7))
        if 20.4 < u < 21.8: sc.word("WHOOSH!", 960, 300, 110, BLUE, u - 20.4)
    sc.foam = lvl

POPS = (9.8, 10.6, 11.4, 12.2, 13.0)
BUBS = [(520, 330), (760, 240), (1000, 340), (1240, 250), (1450, 360)]
@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.under.append(lambda img, d: float_bubbles(d, t, 10, 21, 900))
    def f(img, d):
        for k, (x, y) in enumerate(BUBS):
            if u < POPS[k]: bubble_(d, x + 20 * math.sin(t * 1.3 + k), y + 18 * math.sin(t * 1.7 + k), 70 + 6 * math.sin(t * 3 + k))
            elif u < POPS[k] + 1.6:
                q = u - POPS[k]
                for j in range(8): a = j * math.pi / 4; d.line([(x + 60 * math.cos(a) * (1 + q), y + 60 * math.sin(a) * (1 + q)), (x + 90 * math.cos(a) * (1 + q), y + 90 * math.sin(a) * (1 + q))], fill=(120, 180, 240), width=6)
                B.big_text(d, (x, y), str(k + 1), 110, ORANGE, pop(q, 0.25))
        if 1.4 < u < 4.6: B.big_text(d, (W / 2, 110), "Say: BUBBLES!", 110, BLUE, pop(u - 1.4, 0.3))
        if 5.4 < u < 8.6: B.rainbow_text(d, W / 2, 110, "LOUDER: BUBBLES!!", 120, pop(u - 5.4, 0.3))
    sc.over.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, PURP, y=300))
    for k, st in enumerate(POPS):
        if st - 0.3 < u < st + 0.4: sc.A["kid"].update(arm=170, arm_l=-40, feet=hop(u - st + 0.3, 6, 60), look=(20, -40))
        if st < u < st + 0.6: sc.word("POP!", BUBS[k][0], BUBS[k][1] - 130, 80, PURP, u - st)
    if 2.0 < u < 3.6 or 6.0 < u < 7.6:
        for nm in ("kid", "papa", "gus"): sc.A[nm].update(arm=170, arm_l=-170, mouth=0.9)
    if u > 13.4:
        for nm in ("kid", "papa", "gus"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)

GSX = 560
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; F = sc.A["frog"]
    def pile(img, d):
        for k in range(7): sock(d, GSX - 90 + 30 * k, FL - 70 + 10 * (k % 2), 0.8, "g", 1.6 * (1 if k % 2 else -1) + 0.2 * k)
    if u < 1.8: pass
    elif u < 2.4: x, y = arc((FX, FL + 5), (GSX, FL + 30), (u - 1.8) / 0.6, 220); F.update(x=x, feet=y)
    elif u < 11.0:
        F.update(x=GSX, feet=FL + 30); sc.mid.append(pile)
        if 8.4 < u < 11.0: sc.ui.append(lambda img, d: S.ring(d, GSX, FL - 60, 110 + 8 * math.sin(u * 8), YEL, 10))
    else:
        sc.mid.append(pile)
        if u < 12.6:
            P.update(x=PX - 80, arm=130, arm_l=-40, look=(-20, 10), brows=1); hx, hy = hand(P); F.update(x=hx, feet=hy + 40, z=5)
        elif u < 13.4:
            P.update(x=PX - 80); hx, hy = hand(dict(P, arm=130)); tx, ty = papa_top(P); x, y = arc((hx, hy + 40), (tx, ty + 50), (u - 12.6) / 0.8, 200); F.update(x=x, feet=y, z=5)
            P.update(brows=1, mouth=0.8)
        else:
            P.update(x=PX - 80, laugh=True); tx, ty = papa_top(P); F.update(x=tx, feet=ty + 50 - abs(math.sin(t * 4)) * 20, z=5, noshadow=True)
    if 4.6 < u < 8.4:
        P.update(look=(-30 if (u * 0.8) % 2 < 1 else 30, 10), x=PX - 60 * math.sin((u - 4.6) * 1.2))
    if 8.4 < u < 11.0: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, 20))
    if 12.6 < u < 13.4: sc.word("BOING!", GSX + 80, 300, 110, GREEN, u - 12.6)
    if u > 14.0: sc.A["kid"].update(laugh=True, feet=hop(u, 6, 30), arm=170, arm_l=-170)
    if u < 2.6: sc.ui.append(lambda img, d: S.banner(d, W, "WHERE'S FROGGY?", u + 0.4, GREEN, y=300))

FLAP_U = 5.6
GBONK_U = 17.2
def ghost_x(u):
    if u < 10.2: return 760 + 120 * math.sin((u - 6.6) * 1.1)
    if u < 14.6: return 760 + 120 * math.sin((10.2 - 6.6) * 1.1)
    x0 = 760 + 120 * math.sin((10.2 - 6.6) * 1.1); return x0 + (918 - x0) * ease(clamp((u - 14.6) / (GBONK_U - 14.6)))
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]
    if not sc.hook: badge_ui(sc, 3, "FOLD!")
    Kd.update(x=BX + 120 * ease(clamp((u - 0.8) / 0.8)))
    if u < FLAP_U:
        P.update(x=760, arm=110 + 30 * math.sin(u * 6), arm_l=-40); Kd.update(arm=110 - 30 * math.sin(u * 6), arm_l=-40)
        if u > 1.4:
            def sheet(img, d):
                a, b = hand(Kd), hand(P); pts = []
                for k in range(13):
                    q = k / 12; x = a[0] + (b[0] - a[0]) * q; y = a[1] + (b[1] - a[1]) * q + 60 * math.sin(math.pi * q) + 30 * math.sin(u * 8 + q * 6) * math.sin(math.pi * q)
                    pts.append((x, y))
                bot = [(x, y + 260 + 15 * math.sin(u * 6 + x * 0.02)) for (x, y) in reversed(pts)]
                d.polygon(pts + bot, fill=(250, 250, 255), outline=OUTL); d.line(pts + bot + pts[:1], fill=OUTL, width=5)
                for k in range(4): d.line([(pts[3 * k][0], pts[3 * k][1] + 20), (bot[12 - 3 * k][0], bot[12 - 3 * k][1] - 20)], fill=(200, 215, 240), width=4)
            sc.over.append(sheet)
    elif u < 6.6:
        q = (u - FLAP_U); P.update(x=760, arm=170, arm_l=-170, brows=1, mouth=0.8)
        if q < 0.5: cx, cy, ww = 620 + 140 * q / 0.5, 500 - 300 * ease(q / 0.5), 420 + 200 * q
        else: z = ease((q - 0.5) / 0.5); cx, cy, ww = 760, 200 + 380 * z, 620 - 200 * z
        sc.over.append(lambda img, d: d.polygon([(cx - ww / 2, cy - 60), (cx + ww / 2, cy - 70), (cx + ww / 2 + 30 * math.sin(u * 10), cy + 300), (cx - ww / 2 - 20, cy + 300)], fill=(250, 250, 255), outline=OUTL))
        if q < 0.6: sc.word("WHOOSH!", 760, 160, 100, BLUE, q)
    elif u < GBONK_U + 0.2:
        P.update(x=ghost_x(u)); sc.ghost = dict(wave=1.0 if 10.2 < u < 11.4 else 0.0, bob=10 * math.sin(u * 4))
        Kd.update(look=(30, -10), brows=1 if u < 13.4 else 0)
        if 10.3 < u < 12.0: Kd.update(feet=hop(u - 10.3, 5, 90), shock=True, arm=170, arm_l=-170)
        if 10.2 < u < 11.6: sc.word("BOO!", ghost_x(u) + 330, 430, 130, PURP, u - 10.2)
        if u > 13.4: Kd.update(laugh=True, arm=150, arm_l=-150)
    else:
        q = u - GBONK_U; P.update(x=918, brows=1, rot=8 * math.sin(q * 12) * math.exp(-q * 2))
        if q < 0.8: sc.ghost = dict(wave=0.0, drop=q / 0.8)
        if q < 0.7: sc.shake = 12 * (1 - q / 0.7)
        if q < 1.6: sc.word("BONK!", 1250, 230, 120, RED, q)
        hx, hy = papa_top(P); sc.over.append(lambda img, d: ST.dizzy(d, hx, hy - 30, t, 150, 5))
        sc.over.append(lambda img, d: d.ellipse([918 - 220, FL - 30, 918 + 220, FL + 40], fill=(250, 250, 255), outline=OUTL, width=4) if q > 0.8 else None)
        Kd.update(laugh=True)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]; P.update(x=918)
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 200))

@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]
    if not sc.hook: badge_ui(sc, 4, "MATCH!")
    P.update(x=820)
    right_col = "b" if u < 15.6 else "r"
    if u > 2.0:
        P.update(arm=95 + 10 * math.sin(u * 3), arm_l=-95 - 10 * math.sin(u * 3), laugh=4.6 < u < 7.2 or u > 15.8)
        def socks(img, d):
            a = hand(P); b = hand(P, True)
            sock(d, b[0], b[1] - 10, 0.9, "r", 0.1 * math.sin(t * 3)); sock(d, a[0], a[1] - 10, 0.9, right_col, -0.1 * math.sin(t * 3))
        sc.over.append(socks)
    if 7.6 < u < 9.6:
        def X(img, d):
            k = pop(u - 7.6, 0.25); x, y = P["x"], 720
            for sgn in (-1, 1): d.line([(x - 120 * k, y - 120 * k * sgn), (x + 120 * k, y + 120 * k * sgn)], fill=OUTL, width=40); d.line([(x - 120 * k, y - 120 * k * sgn), (x + 120 * k, y + 120 * k * sgn)], fill=RED, width=26)
        sc.ui.append(X); sc.A["kid"].update(arm=170, arm_l=-60, brows=1)
    if 10.0 < u < 15.4:
        sc.veil = 0.55; sc.bubbles = u < 10.3
        def icon(d, i, cx, cy, s): sock(d, cx - 10, cy - 70 * s, 1.4 * s, "bry"[i], 0.1)
        def q(img, d):
            B.big_text(d, (W / 2, 110), "Which sock matches RED?", 92, RED, pop(u - 10.0, 0.3))
            sock(d, 170, 400, 1.8, "r", 0.1 * math.sin(t * 3))
            ST.quiz_cards(img, d, W, 470, [("A", "Blue"), ("B", "Red"), ("C", "Yellow")], u - 10.6, 1 if u > 15.0 else None, icon, cw=380)
            if 12.0 < u < 15.0: B.big_text(d, (W / 2, 930), str(3 - int(u - 12.0)), 120, GREEN, pop((u - 12.0) % 1, 0.25))
        sc.ui.append(q)
    if u > 15.6:
        sc.word("MATCH!", P["x"], 300, 120, GREEN, u - 15.6)
        sc.A["kid"].update(arm=160, arm_l=-160, laugh=True, feet=hop(u))

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760)
    sc.A["gus"].update(brows=2, look=(-10, 20), lean=0.4)
    sc.A["kid"].update(brows=2, look=(20, 10))
    sc.A["frog"].update(feet=FL + 5)
    if u > 2.4: sc.ui.append(lambda img, d: ST.caption(d, W, "What a big mess...", u - 2.4, 120, size=60, t_left=9 - u))

SMALL_T = (4.6, 5.4, 6.2)
CLICK_U = 13.2
START_U = 16.0
STEPS = [("SMALL LOAD", 3.4, 6.8), ("ONE SCOOP", 8.2, 10.4), ("CLOSE", 12.6, CLICK_U), ("START", 15.4, START_U)]
@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; G = sc.A["gus"]; Kd = sc.A["kid"]
    sc.wm.update(door=1 - ease(clamp((u - (CLICK_U - 0.5)) / 0.5)), load=sum(1 for x in SMALL_T if u > x + 0.5))
    if u > START_U: sc.wm.update(spin=t * 4, foam_k=0.35, spin_on=True, go=max(0.0, 1 - (u - START_U) / 1.0))
    def f(img, d):
        for k, (st, x) in enumerate(zip(SMALL_T, (0, 1, 2))):
            if st < u < st + 0.5:
                kk, c = CLOTH[k + 3]; x_, y_ = arc((BASKX, FL - 200), DOORC, (u - st) / 0.5, 200); cloth(d, kk, x_, y_, 0.75, c, (u - st) * 8)
            if st + 0.3 < u < st + 1.2: B.big_text(d, (DOORC[0] - 80 + 80 * k, 360), str(k + 1), 110, ORANGE, pop(u - st - 0.3, 0.25))
        if 8.8 < u < 10.4:
            q = clamp((u - 8.8) / 0.8); x, y = arc((SOAP0[0], SOAP0[1] - 20), (1100, 520), q, 120)
            d.pieslice([x - 34, y - 30, x + 34, y + 30], 0, 180, fill=(255, 205, 60), outline=OUTL, width=4); d.line([(x + 30, y), (x + 70, y - 30)], fill=OUTL, width=8)
            if q > 0.95:
                for k in range(6): d.ellipse([1100 + (k - 3) * 10 - 5, 540 + 12 * k - 5, 1100 + (k - 3) * 10 + 5, 540 + 12 * k + 5], fill=(255, 255, 255), outline=(180, 200, 220))
    sc.over.append(f)
    def steps(img, d):
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 260 + k * 92; kk = pop(u - st, 0.3)
            d.rounded_rectangle([40, y - 38, 40 + 430 * kk, y + 38], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (90, y), str(k + 1), 56, ORANGE, kk); B.big_text(d, (270, y), lab, 48, BLUE, kk)
            if u > ok:
                c = pop(u - ok, 0.25); d.line([(415, y), (432, y + 18 * c), (460, y - 20 * c)], fill=GREEN, width=12)
    if u > 1.0: sc.ui.append(steps)
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "STEP BY STEP!", u + 0.5, GREEN, y=130))
    if 7.6 < u < 10.6:
        gx, st = reach(SOAP0[0] + 30, SOAP0[1] + 10, 0.0, 0.7, 0.6, 0.0)
        k = ease(clamp((u - 7.6) / 0.8)) * (1 - ease(clamp((u - 9.8) / 0.8)))
        G.update(x=GX + (gx - GX) * k, stretch=st * k, lean=0.6 * k, wig=0.0, tongue=0.7 * clamp((u - 8.2) / 0.4) * (1 - clamp((u - 8.8) / 0.3)))
    if 11.8 < u < CLICK_U: P.update(x=PX + (960 - PX) * ease(clamp((u - 11.8) / 0.6)), arm=90, arm_l=-40)
    if u >= CLICK_U:
        P.update(x=960 - (960 - 820) * ease(clamp((u - CLICK_U - 0.4) / 0.8)))
        if u < CLICK_U + 1.0: sc.word("CLICK!", 1210, 360, 100, BLUE, u - CLICK_U)
    if 13.0 < u < 15.6: Kd.update(x=BX + (1090 - BX) * ease(clamp((u - 13.0) / 2.2)), feet=hop(u, 9, 10))
    if u >= 15.6:
        Kd.update(x=1090, arm=120 if u < START_U + 0.5 else 170, arm_l=-40, look=(30, -20), feet=hop(u - 15.6, 6, 70) if u < START_U + 0.5 else FL)
        if START_U < u < START_U + 1.0: sc.word("BEEP!", 1150, 420, 90, GREEN, u - START_U)
    if u > 19.4:
        sc.word("IT WORKS!", 1480, 120, 120, GREEN, u - 19.4)
        for nm in ("kid", "papa", "gus"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)

LINE = (150, 1000, 160, 30)
PAIR_X = (250, 420, 590, 760, 920)
PAIR_C = "rbygp"
PAIR_T = [(L2[1]["t0"], 0), (L2[3]["t0"], 1), (L2[5]["t0"], 2), (L2[6]["t0"], 3), ((L2[6]["t0"] + L2[6]["t1"]) / 2, 4)]
def draw_line(d, t, n, sw=0.0):
    x0, x1, y, sag = LINE; clothesline(d, x0, x1, y, sag)
    for k in range(n):
        x = PAIR_X[k]
        for dx in (-26, 26):
            yy = line_y(x + dx, x0, x1, y, sag); sock(d, x + dx, yy, 0.8, PAIR_C[k], 0.25 * sw * math.sin(k)); pin(d, x + dx, yy)
@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L2, t); li = L["li"] if L is not None else -1
    sc.wm.update(door=1.0)
    n = sum(1 for st, _ in PAIR_T if t >= st); sc.pairs = (n, sw)
    for nm, base in (("kid", 0), ("papa", 1), ("gus", 0.5)):
        A_ = sc.A[nm]; A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi + base)) * 26)
        if nm != "gus": A_.update(tilt=6 * sw)
    for st, k in PAIR_T:
        if st < t < st + 1.6:
            sc.word(f"{k + 1} PAIR{'S' if k else ''}!", PAIR_X[k], 355, 76, CC[PAIR_C[k]], t - st)
            sc.over.append(lambda img, d, k=k, st=st: B.star(d, PAIR_X[k], 360, 30 * pop(t - st, 0.3) * (1 - clamp((t - st - 1) / 0.5)), YEL))
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    sc.A["star"].update(rot=ph * 0.8, x=1250 + 80 * math.sin(t), feet=220)
    if li in (1, 3, 5, 7) and L is not None:
        q = (t - L["t0"]) / (L["t1"] - L["t0"]); sc.A["gus"].update(stretch=0.6 * math.sin(math.pi * clamp(q)))
    if L is not None: sc.karaoke = L
    if u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "COUNT THE PAIRS!", u + 0.5, ORANGE, y=300))

# ---------------- twist: SUPER SPIN, the washer hops away ----------------
def wm_twist(u, t):
    x = WMX; base = FL; tilt = 0.0; shake = 0.0
    if u > 4.0: shake = 6 * clamp((u - 4.0) / 2.0)
    if u > 6.0:
        ph = (u - 6.0) / 0.4; base = FL - abs(math.sin(ph * math.pi)) * 70; tilt = 8 * math.sin(ph * math.pi)
    if u > 8.0: x = WMX + (2300 - WMX) * ease(clamp((u - 8.0) / 2.4))
    return x, base, tilt, shake
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; G = sc.A["gus"]; Kd = sc.A["kid"]; F = sc.A["frog"]
    sc.pairs = (5, 0.0)
    x, base, tilt, shake = wm_twist(u, t)
    sc.wm.update(x=x, base=base, tilt=tilt, shake=shake, knob=ease(clamp((u - 2.8) / 0.6)), spin=t * (4 + 10 * clamp((u - 3.4) / 1.0)), load=5, spin_on=True)
    sc.door = ease(clamp((u - 7.4) / 0.5))
    if u < 3.6: P.update(x=PX + (1000 - PX) * ease(clamp((u - 1.0) / 1.4)), arm=100 if u > 2.6 else 30, arm_l=-30, look=(30, -10))
    else: P.update(x=1000, arm=160, arm_l=-160, brows=1, mouth=0.8 if u < 4.6 else None)
    if P.get("mouth") is None: P.pop("mouth", None)
    if 3.4 < u < 5.0: sc.word("SUPER SPIN!", 1330, 180, 110, RED, u - 3.4)
    if 8.4 < u < 9.6:
        q = (u - 8.4) / 1.2; G.update(feet=FL - 470 * math.sin(math.pi * q), arm=170, arm_l=-170, brows=1, mouth=0.9, noshadow=True)
        sc.word("WHOA!", 1590, 120, 100, GUC, u - 8.4)
    if 6.6 < u < 8.4: sc.word("DANCING!", 1210, 260, 110, PURP, u - 6.6); Kd.update(laugh=True, arm=170, arm_l=-170)
    if u > 8.0:
        if u < 8.8: fx, fy = arc((FX, FL + 5), (x, base - 420), (u - 8.0) / 0.8, 250)
        else: fx, fy = x, base - 420
        F.update(x=fx, feet=fy, z=6, noshadow=True)
    if 10.4 < u < 15.0: P.update(arm=170, arm_l=-60, look=(40, 0))
    if u > 12.6: G.update(mirror=False, look=(20, 0))
    if 13.6 < u:
        gx = GX + (2500 - GX) * ease(clamp((u - 15.6) / 2.2))
        G.update(x=gx, feet=FL - (abs(math.sin(u * 8)) * 6 if u > 15.6 else 0), run=1.0 if u > 15.6 else 0.0, arm=60, arm_l=-60)
        if u < 14.4: kx, ky = arc((BX, FL), (gx - 110, GBACK), (u - 13.6) / 0.8, 260)
        else: kx, ky = gx - 110, GBACK - (abs(math.sin(u * 8)) * 10 if u > 15.6 else 0)
        Kd.update(x=kx, feet=ky, z=1, arm=150, arm_l=-150, noshadow=u > 14.0)
        if 13.6 < u < 14.6: sc.word("BOING!", BX + 300, 300, 90, GREEN, u - 13.6)
    if u > 15.0: P.update(x=1000 + 1300 * ease(clamp((u - 15.0) / 2.0)), feet=hop(u, 9, 20), arm=170, arm_l=-170)

# ---------------- chase through the house ----------------
WX = 1330
PXC = 860
SOFA_U, POTS_U, SLIP_U, BLOCK_U = 8.0, 15.0, 27.6, 34.0
PAPA_LAG = (WX - PXC) / SPEED
CATCH_U = BLOCK_U + 1.6
def wx_of(u_event): return WX + SPEED * u_event
def chase_wm(u):
    ph = u / 0.45; hopy = abs(math.sin(ph * math.pi)) * 50; x = WX
    if SOFA_U < u < SOFA_U + 1.0: hopy += 240 * math.sin(math.pi * (u - SOFA_U))
    if u > 41.2: x += 320 * ease(clamp((u - 41.2) / 1.0))
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.5))
    return x, FL - hopy, 8 * math.sin(ph * math.pi * 0.5)
def gus_runner(sc, x, u, t, **kw):
    g = dict(z=2, mirror=False, run=1.0, arm=60, arm_l=-60, look=(20, -6), wig=0.6); g.update(kw)
    sc.actor("gus", "gus", x, FL - abs(math.sin(u * 8)) * 6, GS, **g)
    sc.actor("kid", "kid", x - 110, GBACK - abs(math.sin(u * 8)) * 10, KS - 0.1, z=1, mirror=True, arm=150, arm_l=-150, look=(30, -20), noshadow=True)
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=150 + 25 * math.sin(u * 9), arm_l=-150 + 25 * math.sin(u * 9), brows=1, look=(30, -6), tilt=5 * math.sin(u * 9)); p.update(kw)
    return sc.actor("papa", "papa", PXC, hop(u, 9, 22), PS, **p)
def washer_rider(sc, x, base, tilt, t, u):
    sc.wm.update(x=x, base=base, tilt=tilt, s=0.85, load=5, spin=t * 10, spin_on=True, knob=1.0)
    sc.actor("frog", "frog", x + math.sin(math.radians(tilt)) * 300, base - 420 * 0.85 - abs(math.sin(u * 6)) * 10, FS, z=6, noshadow=True, rot=tilt)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    x, base, tilt = chase_wm(u); washer_rider(sc, x, base, tilt, t, u)
    P = papa_runner(sc, u, mouth=0.9 if u < 4 else None)
    if P.get("mouth") is None: P.pop("mouth", None)
    if SOFA_U + PAPA_LAG < u < SOFA_U + PAPA_LAG + 1.0: P.update(feet=FL - 200 * math.sin(math.pi * (u - SOFA_U - PAPA_LAG)), arm=170, arm_l=-170, mouth=0.9)
    # props in the world
    xs = wx_of(SOFA_U) - sc.scroll
    if -500 < xs < W + 500: sc.back.append(lambda img, d: sofa(d, xs, FL + 10, 0.75, (230, 110, 110)))
    xp = wx_of(POTS_U) - sc.scroll - 60
    if -400 < xp < W + 400: sc.back.append(lambda img, d: pot_cart(d, xp, FL, 4 if u < POTS_U else 0))
    xsl = PXC + SPEED * SLIP_U - sc.scroll
    if -400 < xsl < W + 400: sc.back.append(lambda img, d: soap_puddle(d, xsl, FL + 20, t))
    xb = wx_of(BLOCK_U) - sc.scroll + 60
    if u < BLOCK_U and xb < W + 400: sc.back.append(lambda img, d: block_tower(d, xb, FL))
    for k, ue in enumerate((SOFA_U, SOFA_U + PAPA_LAG)):
        if ue < u < ue + 0.8: sc.word("BOING!", (x, PXC)[k], 230, 120, GREEN, u - ue)
    if POTS_U < u < POTS_U + 1.6:
        q = u - POTS_U; sc.shake = 10 * max(0.0, 1 - q / 0.6)
        def pots(img, d, q=q):
            for k in range(3): pot(d, x - 40 + (300 + 150 * k) * q, FL - 260 - 700 * q + 900 * q * q - 60 * k, 50 - 6 * k, q * 8 * (1 if k % 2 else -1), ((230, 120, 80), (170, 175, 190), (120, 170, 230))[k])
        sc.over.append(pots); sc.word("CLANG!", x, 250, 130, ORANGE, q)
        hx, hy = papa_top(P)
        if q < 1.4: px_, py_ = arc((x - 60, FL - 300), (hx, hy + 30), q / 1.4, 380); sc.over.append(lambda img, d: pot(d, px_, py_, 70, q * 9))
    if POTS_U + 1.4 <= u < SLIP_U + 0.3: sc.pothat = True
    if SLIP_U < u < SLIP_U + 1.8:
        q = (u - SLIP_U) / 1.8
        P.update(x=PXC + 260 * math.sin(math.pi * q), rot=-70 * math.sin(math.pi * q), feet=FL - 40 * math.sin(math.pi * q), mouth=0.9, arm=170, arm_l=-170)
        sc.word("WHEEE!", 1150, 170, 110, BLUE, u - SLIP_U)
        if q < 0.6:
            hx, hy = papa_top(dict(P, rot=0)); z = q / 0.6
            sc.over.append(lambda img, d: pot(d, hx - 400 * z, hy - 500 * z + 900 * z * z, 70, z * 12))
    if BLOCK_U < u < BLOCK_U + 1.6:
        q = u - BLOCK_U; sc.shake = 10 * max(0.0, 1 - q / 0.5)
        def blocks(img, d, q=q):
            rnd = random.Random(8)
            for (k, c, L) in TOWER[1:]:
                vx = rnd.uniform(-200, 700); vy = rnd.uniform(500, 900)
                block(d, x + 60 + vx * q, FL - 45 - k * 90 - vy * q + 1100 * q * q, 90, CC[c], q * rnd.uniform(-6, 6), L)
        sc.over.append(blocks); sc.word("CRASH!", x, 260, 130, RED, q)
    gx = 470 + 40 * math.sin(u * 0.6)
    gkw = {}
    if BLOCK_U + 0.3 < u < CATCH_U + 0.8:
        G0 = dict(x=gx, feet=FL, s=GS, stretch=0.35, lean=0.8, mirror=False, wig=0.6)
        tx, ty = gus_tip(G0, t, 1.0)
        if u < CATCH_U: bx, by = arc((x + 60, FL - 100), (tx, ty), (u - BLOCK_U - 0.3) / (CATCH_U - BLOCK_U - 0.3), 380)
        else: bx, by = tx, ty
        tg = ease(clamp((u - CATCH_U + 0.5) / 0.4)) * (1 - ease(clamp((u - CATCH_U - 0.4) / 0.4)))
        gkw = dict(stretch=0.35, lean=0.8, tongue=tg, look=(40, -10))
        if u < CATCH_U + 0.4: sc.over.append(lambda img, d: block(d, bx, by, 80, CC["r"], u * 6, "A"))
        if CATCH_U < u < CATCH_U + 0.8: sc.word("GOT IT!", gx + 80, 130, 100, GUC, u - CATCH_U)
    if 40.4 < u < 43.4:
        q = ease(clamp((u - 40.4) / 1.0)) * (1 - ease(clamp((u - 42.2) / 1.0))); gx += 420 * q
        gkw = dict(stretch=0.45 * q, lean=0.9 * q, tongue=q, look=(40, -10))
        if 41.4 < u < 42.6: sc.word("MISSED!", 1150, 260, 110, RED, u - 41.4)
    if u > 44.0: gx += 200 * clamp((u - 44) / 3)
    gus_runner(sc, gx, u, t, **gkw)
    sc.actor("star", "star", gx - 260 + 30 * math.sin(u * 2), 330 + 30 * math.sin(u * 3), 50, z=4, rot=u * 2)
    if 22.4 < u < 24.6: sc.word("YEE-HAW!", x, 200, 110, GREEN, u - 22.4); sc.A["frog"].update(rot=20 * math.sin(u * 8))
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 600, 1, 3, 120))
    if u < 3.0: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT WASHER!", u + 0.3, RED, y=300))
    if u > 44.0: sc.ui.append(lambda img, d: ST.caption(d, W, "To the living room!", u - 44.0, 1000, size=60))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    x, base, tilt = chase_wm(u + 2.0); washer_rider(sc, WX, base, tilt, t, u)
    papa_runner(sc, u); gus_runner(sc, 600, u, t)
    sc.veil = 0.55
    sc_img = []
    def icon(d, i, cx, cy, s):
        if i == 0: B.put(sc_img[0], "papa", 0.3 * s, cx, cy + 120 * s, arm=165, arm_l=-165)
        elif i == 1:
            L = S.gus_layer(0.22 * s, t, stretch=1.0, laugh=True); bb = L.getbbox(); L = L.crop((0, bb[1], L.width, L.height))
            sc_img[0].paste(L, (int(cx - L.width / 2), int(cy + 150 * s - L.height)), L)
        else: K.frog(sc_img[0], cx, cy + 110 * s, 0.4 * s)
    def q(img, d):
        sc_img.clear(); sc_img.append(img)
        B.big_text(d, (W / 2, 120), "Who can press STOP?", 100, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Papa"), ("B", "Gus's long neck"), ("C", "Froggy")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "Let's see!", 120, GREEN, pop((u - 8.0) % 1, 0.25)))

# ---------------- land: Gus BOOPs the STOP button over the sofa ----------------
STOP_U = 3.4
OPEN2_U = 4.6
STOPX = 620
LWS = 1.0
APEX = 380                        # the washer's big bounce: the STOP button is up high at STOP_U
LBTN = wm_button(STOPX, FL - APEX, LWS)
LGX, LGST = reach(LBTN[0], LBTN[1] - 4, 0.0, 0.6, 0.7, 0.0)
def land_wm(u):
    if u < 2.4:
        x = -300 + (STOPX + 300) * (u / 2.4); ph = u / 0.45
        return x, FL - abs(math.sin(ph * math.pi)) * 50, 8 * math.sin(ph * math.pi * 0.5)
    if u < STOP_U: q = (u - 2.4) / (STOP_U - 2.4); return STOPX, FL - APEX * math.sin(q * math.pi / 2), -6 * q
    if u < STOP_U + 0.3: return STOPX, FL - APEX, -6
    if u < STOP_U + 0.7: q = (u - STOP_U - 0.3) / 0.4; return STOPX, FL - APEX * (1 - q * q), -6 * (1 - q)
    q = u - STOP_U - 0.7; return STOPX, FL, 5 * math.exp(-q * 4) * math.cos(q * 18)
LCLOTH = [(k, random.Random(30 + k).uniform(-700, 900), random.Random(60 + k).uniform(-260, -40)) for k in range(14)]
def clean_rain(d, u, t, land_only=False):
    rnd = random.Random(3)
    for k, vx, yl in LCLOTH:
        kk, c = CLOTH[k % len(CLOTH)]; q = u - OPEN2_U - 0.1 * (k % 4)
        if q < 0: continue
        x0, y0 = STOPX, FL - 176 * LWS
        xe = x0 + vx; ye = FL + 40 + yl * 0.3
        if q < 0.7: x, y = x0 + (xe - x0) * 0.4 * q / 0.7, y0 - (620 + 120 * (k % 3)) * ease(q / 0.7); rot = q * 5
        else:
            z = clamp((q - 0.7) / (6.0 + 0.3 * (k % 5))); ytop = y0 - 620 - 120 * (k % 3)
            x = x0 + (xe - x0) * (0.4 + 0.6 * z) + 60 * math.sin(q * 3 + k); y = ytop + (ye - ytop) * z; rot = 0.6 * math.sin(q * 2.5 + k) * (1 - z)
        if land_only and q < 6.7 + 0.3 * (k % 5): continue
        cloth(d, kk, x, y, 0.8, c, rot)
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "living"
    x, base, tilt = land_wm(u)
    sc.wm.update(x=x, base=base, tilt=tilt, s=LWS, load=5, spin=t * (10 if u < STOP_U else 0), spin_on=u < STOP_U, knob=1.0 if u < STOP_U else 0.0,
                 btn=max(0.0, 1 - abs(u - STOP_U - 0.3) / 0.6), door=ease(clamp((u - OPEN2_U) / 0.2)))
    sc.sofafront = True
    if STOP_U + 0.7 < u < STOP_U + 1.4: sc.word("THUD!", STOPX, 380, 90, ORANGE, u - STOP_U - 0.7)
    if u < OPEN2_U: sc.actor("frog", "frog", x + math.sin(math.radians(tilt)) * 260, base - 420 * LWS, FS, z=6, noshadow=True, rot=tilt)
    else:
        fx, fy = arc((STOPX, FL - 420 * LWS), (980, FL + 5), (u - OPEN2_U) / 0.8, 200)
        sc.actor("frog", "frog", fx if u < OPEN2_U + 0.8 else 980, fy if u < OPEN2_U + 0.8 else FL + 5 - abs(math.sin(t * 4)) ** 4 * 40, FS, z=6)
    st = 0.0; lean = 0.0; tg = 0.0
    if 2.2 < u < 4.6:
        k = ease(clamp((u - 2.2) / 1.1)) * (1 - ease(clamp((u - STOP_U + 0.2) / 0.9))); st = LGST * k; lean = 0.7 * k
        tg = 0.6 * ease(clamp((u - STOP_U + 0.4) / 0.35)) * (1 - ease(clamp((u - STOP_U - 0.15) / 0.3)))
    G = sc.actor("gus", "gus", LGX, FL, GS, z=2, mirror=True, stretch=st, lean=lean, wig=0.0, tongue=tg, look=(-20, 10) if u < 5 else (-10, 4),
                 arm=30, arm_l=-30, laugh=5.0 < u < 7.0 or 15.0 < u)
    if u < 9.0: sc.actor("kid", "kid", LGX + 110, GBACK, KS - 0.1, z=1, mirror=False, arm=150, arm_l=-150, look=(-30, -10), noshadow=True)
    elif u < 9.8: kx, ky = arc((LGX + 110, GBACK), (1520, FL), (u - 9.0) / 0.8, 200); sc.actor("kid", "kid", kx, ky, KS, z=3, mirror=False, arm=170, arm_l=-170)
    else: sc.actor("kid", "kid", 1520, hop(u, 7, 40) if 11.0 < u < 14.0 else FL, KS, z=3, mirror=False, arm=170, arm_l=-170 if u < 14 else -40, laugh=u > 12.4, look=(-20, -30))
    px = -250 + (360 + 250) * ease(clamp((u - 4.0) / 2.0))
    P = sc.actor("papa", "papa", px, hop(u, 9, 20) if u < 6.0 else FL, PS, z=4, mirror=True, arm=170, arm_l=-170, brows=1 if u < 7.6 else 0, laugh=u > 9.0, look=(20, -30))
    sc.actor("star", "star", 1700 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if STOP_U - 0.1 < u < STOP_U + 1.2: sc.word("BOOP!", LBTN[0] + 40, max(160, LBTN[1] - 120), 120, RED, u - STOP_U + 0.1)
    if OPEN2_U < u < OPEN2_U + 1.2: sc.shake = 8 * (1 - (u - OPEN2_U) / 1.2)
    sc.over.append(lambda img, d: clean_rain(d, u, t))
    if u > 8.0: sc.shirthat = True
    if 15.0 < u: sc.over.append(lambda img, d: [heart(d, LGX - 120 + 90 * k, 160 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 2.0: sc.ui.append(lambda img, d: S.banner(d, W, "STOP!", u + 0.4, RED, y=300))

@v
def V_sock(sc):
    u, t = sc.u, sc.t; sc.bg = "living"; cast(sc)
    sc.wm.update(x=STOPX, s=LWS, door=1.0); sc.cleanfloor = True; sc.sofafront = True
    G = sc.A["gus"]; G.update(x=LGX, wig=0.3); Kd = sc.A["kid"]; Kd.update(x=1520, mirror=False)
    sc.A["papa"].update(x=360); sc.A["frog"].update(x=250); sc.A["star"].update(x=1700, feet=250)
    if u < 3.4: G.update(look=(-30 if (u * 1.2) % 2 < 1 else 20, 30), brows=1)
    if 3.4 < u < 9.4: Kd.update(arm=175, arm_l=-40, look=(20, -40), feet=hop(u, 6, 30) if u < 5 else FL)
    if 4.0 < u < 9.4: G.update(look=(0, -40), brows=1)
    z = ease(clamp((u - 3.6) / 1.2)) * (1 - ease(clamp((u - 9.0) / 1.0)))
    if z > 0.01:
        hx, hy = gus_top(G, t); sc.cam = (1 + 0.6 * z, 960 + (hx - 960) * z, 540 + (hy + 80 - 540) * z)
    if 5.6 < u < 10.0:
        def rg(img, d):
            kx, ky = horn_sock(ImageDraw.Draw(Image.new("RGB", (1, 1))), G, t)
            S.ring(d, kx, ky + 60, 70 + 6 * math.sin(u * 8), YEL, 8)
        sc.over.append(rg)
    if 6.4 < u < 8.4: sc.word("FOUND IT!", 960, 200, 120, RED, u - 6.4)
    if u > 9.4:
        G.update(laugh=True, arm=150); Kd.update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30)); sc.A["papa"].update(laugh=True, arm=150, arm_l=-150)

def bunting(d, x0, x1, y, n=9):
    d.line([(x0, y), ((x0 + x1) / 2, y + 40), (x1, y)], fill=OUTL, width=4)
    for k in range(n):
        q = (k + 0.5) / n; x = x0 + (x1 - x0) * q; yy = y + 40 * (1 - abs(2 * q - 1))
        d.polygon([(x - 34, yy), (x + 34, yy), (x, yy + 60)], fill=CC["rbygpo"[k % 6]], outline=OUTL)
@v
def V_puppets(sc):
    u, t = sc.u, sc.t; sc.bg = "living"; cast(sc, gus=True)
    sc.wm.update(x=STOPX - 250, s=LWS, door=1.0); sc.sofafront = True; sc.cleanfloor = True
    sc.A["papa"].update(x=980, arm=170, arm_l=-30); sc.A["kid"].update(x=1280, feet=FL - 140, arm=170, arm_l=-30, noshadow=True)
    G = sc.A["gus"]; G.update(x=1720, look=(-20, 0)); sc.A["frog"].update(x=260); sc.A["star"].update(x=400, feet=360)
    sc.under.append(lambda img, d: bunting(d, 700, 1540, 200))
    if 11.0 < u < 14.0: G.update(arm=60 + 80 * abs(math.sin(u * 8)), laugh=True)
    bow = 40 * math.sin(math.pi * clamp((u - 14.6) / 1.2)) if 14.6 < u < 15.8 else 0
    def pup(img, d):
        mp = B.mouth_at(MOUTH.get("papa"), t); mk = B.mouth_at(MOUTH.get("kid"), t)
        sock_puppet(d, 900, 470 + bow + 10 * math.sin(t * 4), 1.15, "r", t, mp)
        sock_puppet(d, 1380, 500 + bow + 10 * math.sin(t * 4 + 1), 0.95, "b", t, mk)
    sc.mid.append(pup)
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "SOCK PUPPET SHOW!", u + 0.4, PURP, y=320))
    if 11.0 < u < 13.0: sc.word("BRAVO!", 1650, 160, 100, GUC, u - 11.0)

@v
def V_party(sc):
    t, u = sc.t, sc.u; sc.bg = "living"; cast(sc); sc.cleanfloor = True
    L = K.line_at(L3, t); li = L["li"] if L is not None else -1; b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    sc.wm.update(x=1250, s=0.8, tilt=8 * sw, base=FL - abs(math.sin(ph * math.pi)) * 30, door=0.0, spin=t * 4, load=5, spin_on=True)
    sc.under.append(lambda img, d: bunting(d, 600, 1600, 120, 11))
    for nm, x in (("kid", 260), ("papa", 640), ("gus", 1660)):
        a_ = sc.A[nm]; a_.update(x=x, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 40, laugh=True)
        if nm != "gus": a_.update(tilt=8 * sw)
    if L is not None and li in (1, 3, 7):
        q = (t - L["t0"]) / (L["t1"] - L["t0"]); sc.A["gus"].update(stretch=math.sin(math.pi * clamp(q)))
    sc.A["frog"].update(x=920, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.over.append(lambda img, d: float_bubbles(d, t, 12, 41, 900))
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 50, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "LAUNDRY PARTY!", u + 0.4, RED, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; sc.bg = "living"; cast(sc); sc.cleanfloor = True
    sc.wm.update(x=1250, s=0.8)
    sc.under.append(lambda img, d: bunting(d, 600, 1600, 120, 11))
    sc.A["gus"].update(x=1660); sc.A["papa"].update(x=640); sc.A["kid"].update(x=260); sc.A["frog"].update(x=920)
    for nm in ("papa", "kid", "gus"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Gus will be back! UP, UP, UP!", 80, GUC, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["gus"].update(stretch=math.sin(math.pi * (u - 9.0) / 2.0))

# ---------------- frame ----------------
def gus_foam_hat(d, G, t):
    hx, hy = gus_top(G, t)
    for (dx, dy, r) in ((-40, 50, 44), (30, 40, 50), (0, 10, 46)): d.ellipse([hx + dx - r, hy + dy - r, hx + dx + r, hy + dy + r], fill=(250, 252, 255), outline=(170, 200, 230), width=3)

def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = te = TL[beat] + u
    sc.bg = "room"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0; sc.door = 0.0
    sc.wm = dict(x=WMX, base=FL, s=1.0, spin=0.0, load=0, door=0.0, tilt=0.0, shake=0.0, foam_k=0.0, btn=0.0, knob=0.0, go=0.0, spin_on=False, scale_x=1.0)
    sc.sockears = False; sc.snow = False; sc.foam = FL + 80; sc.gusfoam = False; sc.ghost = None; sc.pothat = False; sc.shirthat = False
    sc.sofafront = False; sc.pairs = None; sc.cleanfloor = False
    V[beat](sc)
    if sc.bg == "room": img = ROOM.copy()
    elif sc.bg == "living": img = LIVING.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    if sc.bg == "room":
        door_panel(d, sc.door)
        if soap_on_shelf(te): soap_box(d, SOAP0[0], SOAP0[1], 0.8)
        if is_mess(te): mess(d)
        if sc.pairs is None and TL["song2"] <= te < TL["chase"]: sc.pairs = (5, 0.0)
        if sc.pairs: draw_line(d, t, *sc.pairs)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    if sc.bg == "living" and not sc.sofafront: sofa(d, LIV_SOFA, FL)
    if sc.bg == "living" and sc.cleanfloor: clean_rain(d, 99.0, t)
    if sc.wm is not None and sc.wm.get("x", 0) < W + 400:
        wm = dict(sc.wm); x, base = wm.pop("x"), wm.pop("base"); washer(d, x, base, t=t, **wm)
    if sc.bg == "room" and beat not in ("chase", "quiz"): laundry_pile(d, BASKX, FL, 0.8, pile_n(te))
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and not a.get("nodraw") and not (sc.ghost and a["kind"] == "papa"):
            ST.shadow(d, a, FL + 4, (140, 175, 205) if sc.bg == "room" else (170, 120, 80))
    for a in acts:
        if a.get("nodraw"): continue
        if sc.ghost is not None and a["kind"] == "papa":
            g = sc.ghost
            if g.get("drop") is None: sheet_ghost(d, a["x"], a["feet"] + g.get("bob", 0) * 0, 1.15, t, g.get("wave", 0.0)); continue
            img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
            q = g["drop"]; sheet_ghost(d, a["x"], a["feet"] + 600 * q * q, 1.15 * (1 - 0.3 * q), t, 0.0); continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.sockears: sock_ears(d, a, t)
            if sc.snow: foam_snowman(d, a, t)
            if sc.pothat: x, y = papa_top(a); pot(d, x, y + 50, 70, 0.15 * math.sin(t * 9))
            if sc.shirthat: x, y = papa_top(a); shirt(d, x, y + 50, 0.9, "g", 0.3)
        if a["kind"] == "gus":
            if te >= TL["door"] + 2.8: horn_sock(d, a, t)
            if sc.gusfoam: gus_foam_hat(d, a, t)
    for f in sc.mid: f(img, d); d = ImageDraw.Draw(img)
    if sc.sofafront: sofa(d, LIV_SOFA, FL)
    if sc.foam < FL + 60: foam(d, sc.foam, t)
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
                if who == "papa" and (sc.sockears or sc.pothat or sc.shirthat or sc.snow): hy -= 70
                if who == "papa" and sc.ghost: hy = cmap(a_["x"], a_["feet"] - 660)[1]
                if who == "gus" and a_["x"] > W + 100: hx = W - 200
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 900, 520
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "FOAM FLOOD!", BLUE)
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
    rays = B.rays(W, H, (255, 255, 255), (220, 240, 255), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 1100, cy - 900, cx + 1100, cy + 900], fill=140)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(160))); return img
def _gus_head_layer(s, **kw):
    gL = S.gus_layer(s, 0.3, **kw).transpose(Image.FLIP_LEFT_RIGHT); return gL

def thumb_a(path):
    """FOAM FLOOD! - the washer blasts foam, Papa is a foam snowman, Barsy floats in a giant bubble, Gus with a foam hat laughs."""
    img = _glow_bg((120, 190, 245), (215, 240, 255), 900, 420); d = ImageDraw.Draw(img)
    washer(d, 520, 980, 1.25, 0.6, 4, 1.0, -6, 0, 1.0, 0.0, 1.0, spin_on=True, t=0.3)
    for k in range(12): bubble_(d, 560 + 120 * math.cos(k * 0.9) * (1 + k * 0.12), 560 - 30 * k + 40 * math.sin(k), 50 + 8 * (k % 4))
    P = dict(x=960, feet=1160, s=1.0)
    _stick(img, B.char_layer("papa", 1.0, mirror=True, mouth=1.0, brows=1, arm=160, arm_l=-160, look=(10, -20)), 960, 1160, 14); d = ImageDraw.Draw(img)
    foam_snowman(d, P, 0.3)
    gL = _gus_head_layer(0.85, stretch=0.55, laugh=True, arm=160, arm_l=-30, lean=0.2); _stick(img, gL, 1640, 1300, 14); d = ImageDraw.Draw(img)
    G = dict(x=1640, feet=1300, s=0.85, stretch=0.55, mirror=True, wig=1.0, lean=0.2)
    horn_sock(d, G, 0.3); gus_foam_hat(d, G, 0.3)
    foam(d, 975, 0.3)
    d = kid_bubble(img, d, 1330, 600, 170, 0.3, dict(laugh=True, arm=170, arm_l=-170))
    S.frog_sticker(img, 330, 900, 0.5, -10); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["FOAM", "FLOOD!"], 400, 30, [150, 175], [(255, 255, 255), (60, 140, 255)])
    B.bubble(d, 1680, 90, "BUBBLES!", PURP, 1.15)
    return S.thumb_save(img, path)

def thumb_b(path):
    """RUNAWAY WASHER! - the washing machine hops through the house with Froggy riding it, Papa chases with a pot on his head,
    Gus runs with Barsy on his back."""
    img = _glow_bg((255, 215, 160), (255, 240, 210), 1100, 420); d = ImageDraw.Draw(img)
    _floor(d, 900, (205, 150, 100), (185, 130, 85))
    for k in range(5): d.line([(1650 + 40 * k, 420 + 110 * k), (1860 + 40 * k, 420 + 110 * k)], fill=(255, 255, 255), width=16)
    washer(d, 1250, 960, 1.2, 0.6, 5, 0.0, 10, 0, 0.0, 0.0, 1.0, spin_on=True, t=0.3)
    S.frog_sticker(img, 1210, 470, 0.6, 12); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.78, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170, tilt=6), 780, 1130, 14); d = ImageDraw.Draw(img)
    pot(d, 780, B.head_y(0.78, 1130) - 140, 85, 0.25)
    gL = S.gus_layer(0.75, 0.2, run=1.0, mouth=1.0, arm=60, arm_l=-60, stretch=0.3, lean=0.6); _stick(img, gL, 330, 1150, 14); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.44, mirror=True, mouth=1.0, arm=170, arm_l=-170), 240, 900, 12, rot=6); d = ImageDraw.Draw(img)
    for k, (x, y) in enumerate(((1560, 300), (1000, 420), (1600, 640))): sock(d, x, y, 1.1, "rby"[k], k * 1.3)
    S.thumb_words(d, ["RUNAWAY", "WASHER!"], 430, 30, [140, 165], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1700, 90, "STOP!", RED, 1.25)
    return S.thumb_save(img, path)

def thumb_c(path):
    """SOCK EARS! - clothes explode out of the washer, two socks land on Papa's head like bunny ears, Barsy and Gus laugh."""
    img = _glow_bg((255, 190, 210), (255, 235, 240), 760, 420); d = ImageDraw.Draw(img)
    _floor(d, 900, (170, 205, 230), (150, 185, 215))
    washer(d, 520, 960, 1.15, 0.6, 0, 1.0, -8, 0, 0.0, t=0.3)
    rnd = random.Random(7)
    for k in range(12):
        kk, c = CLOTH[k % len(CLOTH)]; a = rnd.uniform(-2.6, -0.4); r = rnd.uniform(250, 560)
        cloth(d, kk, 520 + r * math.cos(a), 700 + r * math.sin(a) * 0.9, 1.0, c, rnd.uniform(-1, 1))
    P = dict(x=1060, feet=1250, s=1.0)
    _stick(img, B.char_layer("papa", 1.0, mirror=False, mouth=1.0, brows=1, arm=150, arm_l=-150, look=(-10, -20)), 1060, 1250, 14); d = ImageDraw.Draw(img)
    hx, hy = papa_top(P)
    for sx, c in ((-1, "b"), (1, "y")): sock(d, hx + sx * 75, hy + 90, 1.05, c, math.pi + sx * 0.4)
    gL = _gus_head_layer(0.8, stretch=0.6, laugh=True, arm=160, arm_l=-160); _stick(img, gL, 1680, 1250, 14); d = ImageDraw.Draw(img)
    horn_sock(d, dict(x=1680, feet=1250, s=0.8, stretch=0.6, mirror=True, wig=1.0, lean=0.0), 0.3)
    _stick(img, B.char_layer("kid", 0.56, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SOCK", "EARS?!"], 400, 30, [150, 175], [(255, 255, 255), (255, 200, 40)])
    B.bubble(d, 1700, 90, "SPROING!", RED, 1.1)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_a(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_laundry_day", (W, H))
