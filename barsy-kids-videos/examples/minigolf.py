"""Papa's Mini Golf Mix-Up! — 16:9 STORY cartoon, ~8.1 min (2026-12-17, third long video of the day: a special place).
DOTTIE THE LADYBUG comes back as the family's caddy ("Dot, dot, ZOOM!").
Setting: a sunny outdoor MINI GOLF park (green carpet lanes, a castle hole, an apple tree, a pond hole, a big red windmill),
a scrolling chase through the park.
Story: "Let's play MINI GOLF!" -> PLAN: ball, club, tap, hole, flag = HOLE IN ONE -> Dottie zooms in and lands on the flag
("I'll be your caddy!") -> SONG 1 "Mini Golf Day" -> COUNT 5 holes -> TRY 1 the castle: Papa swings BIG, the ball bounces
off the wall: BOING-BOING-BONK on his head -> TRY 2 the club flies out of his hands into the apple tree; he shakes the tree:
APPLES! (APPLE PAPA) -> call & response (TAP like me, say FORE!, wiggle like a windmill) -> FROGGY hides in the cup: the ball
keeps popping out -> TRY 3 the pond: SPLOOSH, Papa slips off a lily pad: LILY PAD PAPA -> sub BONK -> TRY 4 the windmill:
his club snags a blade and Papa goes round and round: WINDMILL PAPA (hook) -> sad -> Dottie: "LOOK, AIM, little TAP, WAIT for
the windmill!" -> SONG 2 "Ten Little Taps" (count 1..10 taps, the ball drops in) -> TWIST: Froggy jumps on the golf ball and it
rolls down the hill -> CHASE through the park (drawbridge DUCK, loop-the-loop Papa, pond lily-pad hops, sand trap; Dottie
is too slow) -> QUIZ "Who can stop the ball?" -> Dottie pulls the flag out of the cup: PLINK! Froggy is safe -> Papa's
windmill hole, the lesson way: HOLE IN ONE! -> gold medals -> reprise party -> outro.
Hook (first 5 s): WINDMILL PAPA -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
HX = 1640                         # the hole cup on the main lane
OBX = 1220                        # the obstacle on the main lane
TEE = 860                         # where the ball sits before a swing
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); TEAL = (20, 150, 145); DRED = (215, 35, 50); PINK = (240, 100, 160); GOLD = (250, 190, 40)
LANE = (70, 175, 90); LANE2 = (55, 150, 75); RAIL = (180, 120, 70); WOOD2 = (140, 88, 48); WATER = (90, 170, 230)
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]

mel = S.mel
SONG1 = [
    mel("Sun ~ny day, we grab a club,", "C5 C5 E5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Lit ~tle ball goes rub ~a ~dub!", "D5 D5 F5 A5 G5 F5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Dot, dot, ZOOM! I hold the flag,", "E5 E5 G5 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Wig ~gle, wig ~gle, zig and zag!", "A5 G5 F5 E5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Through the cas ~tle, round the mill,", "C5 C5 E5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("O ~ver bridge and up the hill,", "D5 D5 F5 A5 G5 F5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Mi ~ni golf is so much fun,", "E5 E5 G5 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Play to ~geth ~er in the sun!", "A5 G5 F5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One lit ~tle tap, then two taps,", "G4 A4 B4 C5 D5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Roll, lit ~tle ball, no big snaps!", "E5 F5 G5 E5 C5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Three and four, a gen ~tle push,", "G4 A4 B4 C5 D5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Five and six, past the green bush!", "E5 F5 G5 E5 C5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, a tap, tap, tap,", "C5 D5 E5 F5 G5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine, so close, now give a clap!", "A5 G5 F5 E5 D5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("TEN lit ~tle taps, in it goes,", "G4 A4 B4 C5 D5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("PLINK! Hoo ~ray from head to toes!", "E5 F5 G5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Thank you, Dot ~tie, Dot, dot, ZOOM!", "A5 G5 F5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 120, 112, 128
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 13.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 21.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 18.0), ("try3", 21.0), ("bonk", 3.4),
         ("try4", 22.0), ("sad", 9.0), ("lesson", 23.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 17.0), ("chase", 48.0),
         ("quiz", 15.0), ("land", 21.0), ("final", 17.0), ("medals", 14.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
SNAG_U = 6.0                      # try4: the club snags the windmill blade
HOOK_BEAT, HOOK_U = "try4", SNAG_U + 2.2
SPEED = 470.0

DLG = [
    ("open", 2.6, "kid", "Papa, look! MINI GOLF!"), ("open", 5.4, "papa", "Let's play MINI GOLF!"), ("open", 8.8, "kid", "YAY! Mini golf!"),
    ("plan", 0.6, "papa", "A ball and a club..."), ("plan", 4.4, "kid", "...tap it in the hole!"), ("plan", 8.4, "star", "In one try? HOLE IN ONE!"),
    ("meet", 0.8, "kid", "Look! A red dot!"), ("meet", 3.8, "dottie", "Dot, dot, ZOOM!"), ("meet", 6.6, "dottie", "I'll be your caddy!"),
    ("meet", 9.6, "kid", "Dottie is back!"),
    ("count", 0.6, "papa", "Count the holes!"), ("count", 9.0, "kid", "FIVE holes!"),
    ("try1", 2.4, "papa", "One BIG swing!"), ("try1", 8.6, "kid", "Papa, look out!"), ("try1", 11.8, "dottie", "BONK! Ha ha!"),
    ("try1", 15.0, "papa", "Who threw that?"), ("try1", 18.0, "kid", "Your own ball, Papa!"),
    ("try2", 2.2, "papa", "Swing harder!"), ("try2", 5.6, "kid", "Your club is flying!"), ("try2", 8.6, "papa", "It's in the tree!"),
    ("try2", 10.4, "papa", "Shake, shake!"), ("try2", 14.6, "kid", "APPLE PAPA!"), ("try2", 17.6, "dottie", "Want an apple?"),
    ("callresp", 0.6, "dottie", "TAP, TAP like me!"), ("callresp", 4.6, "dottie", "Now shout FORE!"), ("callresp", 8.6, "kid", "Wiggle like a windmill!"),
    ("froggy", 1.4, "papa", "Easy one. Tap!"), ("froggy", 4.6, "papa", "What? It popped out!"), ("froggy", 8.4, "kid", "Again? It popped out!"),
    ("froggy", 12.0, "frog", "Ribbit! Peek-a-boo!"), ("froggy", 14.6, "kid", "Froggy, you're the hole!"),
    ("try3", 2.4, "papa", "Over the pond!"), ("try3", 6.6, "papa", "I'll get it..."), ("try3", 10.0, "kid", "Papa, the lily pad!"),
    ("try3", 14.0, "kid", "LILY PAD PAPA!"), ("try3", 17.2, "dottie", "Ribbit, ribbit, Papa!"),
    ("try4", 2.4, "papa", "The windmill hole!"), ("try4", 4.4, "papa", "Swing... uh oh!"), ("try4", 9.4, "papa", "Round and rouuund!"),
    ("try4", 13.0, "kid", "WINDMILL PAPA!"), ("try4", 16.4, "dottie", "Hold on, Papa!"), ("try4", 19.2, "papa", "So... dizzy..."),
    ("sad", 1.0, "papa", "I can't do a hole in one..."), ("sad", 5.0, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "dottie", "No big swing!"), ("lesson", 3.4, "dottie", "LOOK at the hole..."), ("lesson", 6.2, "dottie", "AIM... a little TAP!"),
    ("lesson", 9.4, "dottie", "And WAIT for the windmill!"), ("lesson", 13.4, "kid", "Little taps!"), ("lesson", 17.4, "papa", "Let's count them!"),
    ("twist", 0.6, "kid", "That was fun!"), ("twist", 3.6, "frog", "Ribbit! A ride!"), ("twist", 6.6, "kid", "Froggy is on the ball!"),
    ("twist", 10.0, "papa", "It's rolling down the hill!"), ("twist", 13.4, "dottie", "After him! ZOOM!"),
    ("chase", 3.4, "papa", "Stop, ball!"), ("chase", 8.8, "kid", "The castle bridge!"), ("chase", 12.6, "papa", "Duck!"),
    ("chase", 19.2, "kid", "The loop-the-loop!"), ("chase", 24.4, "papa", "Wheee... whoa!"), ("chase", 30.2, "kid", "Lily pads! Hop!"),
    ("chase", 36.6, "papa", "Sand! It's so slow!"), ("chase", 40.6, "dottie", "Too fast for me!"), ("chase", 44.2, "kid", "Hole number five!"),
    ("land", 0.8, "kid", "Go, Dottie, go!"), ("land", 2.4, "dottie", "I'll pull the flag!"), ("land", 6.8, "frog", "Ribbit! Hole in one!"),
    ("land", 10.8, "kid", "Froggy is safe!"), ("land", 14.0, "papa", "Hooray for Dottie!"), ("land", 17.6, "kid", "Thank you, Dottie!"),
    ("final", 0.6, "papa", "One more try."), ("final", 3.0, "dottie", "Look... aim..."), ("final", 6.4, "dottie", "...little TAP!"),
    ("final", 12.6, "kid", "HOLE IN ONE, Papa!"), ("final", 15.0, "papa", "I did it!"),
    ("medals", 0.6, "dottie", "Gold stars for everyone!"), ("medals", 5.2, "kid", "Shiny!"), ("medals", 8.6, "papa", "Best golf day ever!"),
]
DLGT = ST.dialogue_times(TL, DLG)

# ---------------- props ----------------
def Tf(x, y, s, rot):
    ca, sa = math.cos(rot), math.sin(rot)
    return lambda px, py: (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)

def heart(d, x, y, r, col=RED):
    d.ellipse([x - r, y - r * 0.8, x, y + r * 0.2], fill=col); d.ellipse([x, y - r * 0.8, x + r, y + r * 0.2], fill=col)
    d.polygon([(x - r * 0.95, y - r * 0.2), (x + r * 0.95, y - r * 0.2), (x, y + r)], fill=col)

def ball(d, x, y, r=24):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255), outline=OUTL, width=3)
    for (dx, dy) in ((-5, -4), (4, -6), (-2, 5), (6, 3)): d.ellipse([x + dx * r / 16 - 2, y + dy * r / 16 - 2, x + dx * r / 16 + 2, y + dy * r / 16 + 2], fill=(200, 205, 215))

def club(d, x, y, rot=0.0, s=1.0, col=BLUE):
    """a putter: grip at (x, y), shaft points down at angle rot (0 = straight down)."""
    T = Tf(x, y, s, rot)
    d.line([T(0, -10), T(0, 240)], fill=(190, 195, 205), width=int(10 * s)); d.line([T(0, -10), T(0, 60)], fill=col, width=int(16 * s))
    pts = [T(-6, 236), T(70, 236), T(74, 264), T(-6, 264)]
    d.polygon(pts, fill=(160, 165, 180), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=3)

def cup(d, x, y, flag=True, t=0.0, fl_k=1.0, flag_dy=0.0):
    d.ellipse([x - 40, y - 12, x + 40, y + 14], fill=(40, 50, 40), outline=OUTL, width=3)
    if flag:
        top = y - 330 * fl_k + flag_dy
        d.line([(x, y + flag_dy), (x, top)], fill=(255, 255, 255), width=8); d.line([(x, y + flag_dy), (x, top)], fill=OUTL, width=2)
        w = 10 * math.sin(t * 5)
        d.polygon([(x, top), (x + 110, top + 30 + w), (x, top + 66)], fill=RED, outline=OUTL)
        B.big_text(d, (x + 40, top + 32), "5" if False else "", 30, (255, 255, 255), 1.0)

def sign(d, x, y, n, col, s=1.0):
    d.rectangle([x - 8 * s, y, x + 8 * s, y + 140 * s], fill=WOOD2, outline=OUTL, width=3)
    d.ellipse([x - 52 * s, y - 52 * s, x + 52 * s, y + 52 * s], fill=col, outline=OUTL, width=5)
    B.big_text(d, (x, y), str(n), int(62 * s), (255, 255, 255), 1.0)

def castle(d, x, base, s=1.0, gate=1.0):
    """a little castle; the gate arch at the bottom (gate 1 = open)."""
    w = 260 * s; h = 300 * s; c = (200, 200, 215); c2 = (170, 170, 190)
    d.rectangle([x - w, base - h, x + w, base], fill=c, outline=OUTL, width=5)
    for k in range(-2, 3):
        for j in range(3): d.rectangle([x + k * 100 * s - 40 * s, base - h + 40 * s + 80 * j * s, x + k * 100 * s + 20 * s, base - h + 70 * s + 80 * j * s], fill=c2)
    for k in range(6): d.rectangle([x - w + k * (2 * w / 5.5), base - h - 40 * s, x - w + k * (2 * w / 5.5) + 50 * s, base - h], fill=c, outline=OUTL, width=4)
    for sx in (-1, 1):
        tx = x + sx * w
        d.rectangle([tx - 70 * s, base - h - 140 * s, tx + 70 * s, base], fill=c, outline=OUTL, width=5)
        d.polygon([(tx - 90 * s, base - h - 140 * s), (tx + 90 * s, base - h - 140 * s), (tx, base - h - 300 * s)], fill=(90, 120, 220), outline=OUTL)
        d.line([(tx, base - h - 300 * s), (tx, base - h - 360 * s)], fill=OUTL, width=4); d.polygon([(tx, base - h - 360 * s), (tx + 50 * s, base - h - 345 * s), (tx, base - h - 330 * s)], fill=YEL, outline=OUTL)
    gw = 90 * s
    d.chord([x - gw, base - 200 * s, x + gw, base + 40 * s], 180, 360, fill=(60, 50, 60)); d.rectangle([x - gw, base - 80 * s, x + gw, base], fill=(60, 50, 60))
    if gate < 1.0:
        gh = 200 * s * (1 - gate)
        d.rectangle([x - gw, base - 200 * s + 0, x + gw, base - 200 * s + gh + 80 * s * (1 - gate)], fill=(150, 100, 60), outline=OUTL, width=4)

def tree(d, x, base, apples=True, shake=0.0, s=1.0):
    d.rectangle([x - 34 * s, base - 380 * s, x + 34 * s, base], fill=(140, 90, 50), outline=OUTL, width=5)
    for (dx, dy, r) in ((-130, -430, 150), (120, -440, 150), (0, -560, 170), (-40, -380, 130), (80, -360, 120)):
        ox = shake * math.sin(dx * 0.1)
        d.ellipse([x + (dx - r + ox) * s, base + (dy - r) * s, x + (dx + r + ox) * s, base + (dy + r) * s], fill=(70, 170, 80), outline=OUTL, width=4)
    for (dx, dy, r) in ((-130, -430, 150), (120, -440, 150), (0, -560, 170), (-40, -380, 130), (80, -360, 120)):
        ox = shake * math.sin(dx * 0.1); d.ellipse([x + (dx - r * 0.8 + ox) * s, base + (dy - r * 0.8) * s, x + (dx + r * 0.8 + ox) * s, base + (dy + r * 0.8) * s], fill=(85, 190, 95))
    if apples:
        for (dx, dy) in ((-150, -420), (-60, -520), (60, -600), (140, -450), (20, -400), (-200, -480), (180, -360)):
            apple(d, x + (dx + shake * math.sin(dx)) * s, base + dy * s, 22 * s)

def apple(d, x, y, r=22):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(230, 50, 50), outline=OUTL, width=3)
    d.line([(x, y - r), (x + 3, y - r - 12)], fill=(110, 70, 40), width=4); d.ellipse([x + 2, y - r - 14, x + 18, y - r - 4], fill=(80, 180, 80), outline=OUTL, width=2)
    d.ellipse([x - r * 0.5, y - r * 0.6, x - r * 0.1, y - r * 0.2], fill=(255, 140, 140))

PONDX = 1250
def pond(d, x, base, w=360, t=0.0, pads=True):
    d.ellipse([x - w, base - 50, x + w, base + 60], fill=WATER, outline=OUTL, width=5)
    d.ellipse([x - w + 40, base - 34, x + w - 60, base + 30], fill=(130, 200, 245))
    for k in range(3):
        xx = x - w * 0.6 + k * w * 0.5; d.arc([xx - 40, base - 10 + 6 * math.sin(t * 2 + k), xx + 40, base + 10 + 6 * math.sin(t * 2 + k)], 200, 340, fill=(240, 250, 255), width=3)
    if pads:
        for k, dx in enumerate((-220, 0, 220)): lily(d, x + dx, base + 4 + 4 * math.sin(t * 2 + k), 1.0)

def lily(d, x, y, s=1.0, rot=0.0):
    d.pieslice([x - 70 * s, y - 24 * s, x + 70 * s, y + 24 * s], 20 + rot, 340 + rot, fill=(70, 170, 80), outline=OUTL, width=3)
    d.line([(x, y), (x - 50 * s, y - 6 * s)], fill=(50, 140, 60), width=3)

def windmill(d, x, base, ang, s=1.0):
    """a red windmill; returns the hub. Four blades of length 300*s, angle ang (radians)."""
    d.polygon([(x - 140 * s, base), (x + 140 * s, base), (x + 95 * s, base - 480 * s), (x - 95 * s, base - 480 * s)], fill=(220, 70, 60), outline=OUTL)
    d.line([(x - 140 * s, base), (x - 95 * s, base - 480 * s)], fill=OUTL, width=5); d.line([(x + 140 * s, base), (x + 95 * s, base - 480 * s)], fill=OUTL, width=5)
    for k in range(4): d.line([(x - 130 * s + 10 * k * s, base - 120 * s * k), (x + 130 * s - 10 * k * s, base - 120 * s * k)], fill=(190, 50, 45), width=3)
    d.polygon([(x - 120 * s, base - 470 * s), (x + 120 * s, base - 470 * s), (x, base - 640 * s)], fill=(120, 80, 60), outline=OUTL)
    d.rectangle([x - 40 * s, base - 360 * s, x + 40 * s, base - 290 * s], fill=(255, 245, 200), outline=OUTL, width=4)
    d.chord([x - 70 * s, base - 150 * s, x + 70 * s, base + 50 * s], 180, 360, fill=(60, 40, 40)); d.rectangle([x - 70 * s, base - 50 * s, x + 70 * s, base], fill=(60, 40, 40))
    hx, hy = x, base - 470 * s
    for k in range(4):
        a = ang + k * math.pi / 2; ca, sa = math.cos(a), math.sin(a)
        p = lambda r, w: (hx + ca * r * s - sa * w * s, hy + sa * r * s + ca * w * s)
        pts = [p(30, -10), p(300, -10), p(300, 46), p(70, 46)]
        d.polygon(pts, fill=(255, 250, 235), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=4)
        for j in range(3): d.line([p(100 + 70 * j, -10), p(100 + 70 * j, 46)], fill=(200, 180, 150), width=3)
        d.line([p(20, 0), p(300, 0)], fill=WOOD2, width=int(10 * s))
    d.ellipse([hx - 26 * s, hy - 26 * s, hx + 26 * s, hy + 26 * s], fill=YEL, outline=OUTL, width=4)
    return hx, hy

def loop(d, x, base, s=1.0):
    r = 200 * s
    d.ellipse([x - r, base - 2 * r - 20 * s, x + r, base], outline=(255, 120, 60), width=int(30 * s))
    d.ellipse([x - r, base - 2 * r - 20 * s, x + r, base], outline=OUTL, width=4)
    d.ellipse([x - r + 30 * s, base - 2 * r + 10 * s, x + r - 30 * s, base - 30 * s], outline=OUTL, width=4)
    d.rectangle([x - r - 120 * s, base - 30 * s, x + r + 120 * s, base], fill=(255, 120, 60), outline=OUTL, width=4)

def sandtrap(d, x, base, w=320):
    d.ellipse([x - w, base - 40, x + w, base + 50], fill=(245, 220, 150), outline=OUTL, width=4)
    for k in range(10): d.ellipse([x - w + 40 + 60 * k, base - 4 + 10 * (k % 3), x - w + 46 + 60 * k, base + 2 + 10 * (k % 3)], fill=(220, 190, 120))

def medal(d, x, y, s=1.0, col=GOLD):
    d.polygon([(x - 30 * s, y - 90 * s), (x - 6 * s, y - 90 * s), (x + 10 * s, y - 20 * s), (x - 14 * s, y - 20 * s)], fill=BLUE, outline=OUTL)
    d.polygon([(x + 30 * s, y - 90 * s), (x + 6 * s, y - 90 * s), (x - 10 * s, y - 20 * s), (x + 14 * s, y - 20 * s)], fill=RED, outline=OUTL)
    d.ellipse([x - 40 * s, y - 40 * s, x + 40 * s, y + 40 * s], fill=col, outline=OUTL, width=4)
    B.star(d, x, y, 24 * s, (255, 240, 160))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0: ball(d, cx, cy, 30)
        elif k == 1: club(d, cx - 30, cy - 50, -0.5, 0.36)
        elif k == 2:
            ball(d, cx + 20, cy + 10, 16); d.line([(cx - 40, cy + 10), (cx - 10, cy + 10)], fill=OUTL, width=5); B.big_text(d, (cx, cy - 26), "tap", 30, ORANGE, 1.0)
        elif k == 3: cup(d, cx, cy + 30, True, 0.0, 0.25)
        else: B.star(d, cx, cy, 44, GOLD)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        lab = ["BALL", "CLUB", "TAP", "HOLE", "1 TRY!"][k]
        B.big_text(d, (cx, cy + 100), lab, 46, BLUE if k < 4 else ORANGE, 1.0)

# ---------------- backgrounds ----------------
def sky(d, c0=(150, 210, 255), c1=(215, 240, 255)):
    for y in range(0, 700, 10):
        q = y / 700; c = tuple(int(c0[i] + (c1[i] - c0[i]) * q) for i in range(3)); d.rectangle([0, y, W, y + 10], fill=c)
def lane(d, x0, x1, y0=900, y1=1010):
    d.rounded_rectangle([x0, y0, x1, y1], radius=40, fill=LANE, outline=OUTL, width=4)
    d.rounded_rectangle([x0 + 14, y0 + 12, x1 - 14, y1 - 12], radius=30, outline=RAIL, width=10)
    for k in range(int((x1 - x0) / 120)): d.line([(x0 + 60 + 120 * k, y0 + 30), (x0 + 100 + 120 * k, y1 - 30)], fill=LANE2, width=3)
def park_base(img, seed=1, far=True):
    d = ImageDraw.Draw(img); sky(d)
    d.ellipse([1580, 60, 1760, 240], fill=(255, 230, 90)); d.ellipse([1600, 80, 1740, 220], fill=(255, 240, 140))
    rnd = random.Random(seed)
    for k in range(3): K.cloud(d, 200 + 600 * k + rnd.randint(-80, 80), 130 + rnd.randint(-30, 40), 0.6 + 0.2 * rnd.random())
    for k in range(5): d.ellipse([-300 + 520 * k, 520, 300 + 520 * k, 900], fill=(140, 210, 120) if k % 2 else (120, 195, 110))
    if far:
        for k in range(9):
            x = 80 + 230 * k + rnd.randint(-40, 40); d.rectangle([x - 8, 520, x + 8, 640], fill=(120, 80, 50)); d.ellipse([x - 70, 420, x + 70, 560], fill=(80, 170, 90), outline=OUTL, width=3)
    d.rectangle([0, 700, W, H], fill=(110, 200, 100)); d.line([(0, 700), (W, 700)], fill=OUTL, width=4)
    for k in range(40): x = rnd.randint(0, W); y = rnd.randint(720, 1060); d.line([(x, y), (x - 5, y - 14)], fill=(80, 165, 80), width=3); d.line([(x, y), (x + 5, y - 14)], fill=(80, 165, 80), width=3)
    for k in range(26): x = 20 + 76 * k; d.rectangle([x, 640, x + 18, 720], fill=(255, 255, 255), outline=OUTL, width=2)
    d.rectangle([0, 660, W, 674], fill=(255, 255, 255), outline=OUTL, width=2)
    return d
def make_park():
    img = Image.new("RGB", (W, H)); d = park_base(img, 1)
    d.rounded_rectangle([60, 330, 420, 470], radius=20, fill=(255, 250, 235), outline=OUTL, width=6)
    B.big_text(d, (240, 380), "SUNNY HILLS", 46, ORANGE, 1.0); B.big_text(d, (240, 432), "MINI GOLF", 46, GREEN, 1.0)
    for x in (110, 370): d.rectangle([x - 10, 470, x + 10, 700], fill=WOOD2, outline=OUTL, width=3)
    lane(d, 660, 1900)
    return img
PARK = make_park()
TILE_KIND = ["castle", "loop", "pond", "sand", "hole5", "castle"]
def make_tile(kind, i):
    img = Image.new("RGB", (W, H)); d = park_base(img, 10 + i)
    lane(d, -60, W + 60)
    sign(d, 320, 560, i % 5 + 1, RC[i % 6], 0.8)
    rnd = random.Random(30 + i)
    for k in range(6):
        x = rnd.randint(100, W - 100); y = rnd.randint(1030, 1070)
        for j in range(5): d.ellipse([x + 14 * math.cos(j * 1.26) - 9, y + 14 * math.sin(j * 1.26) - 9, x + 14 * math.cos(j * 1.26) + 9, y + 14 * math.sin(j * 1.26) + 9], fill=RC[(k + j) % 6])
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=YEL)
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
GREEN5 = Image.new("RGB", (W, H)); _d = park_base(GREEN5, 7); lane(_d, -60, W + 60); del _d

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def buzz(mix, st, dur=0.6, amp=0.1): mix.add(st, S.dottie_buzz(dur, amp))
def tap(mix, st, amp=0.25): mix.tone(st, 1500, 0.04, amp, "wood"); mix.tone(st + 0.01, 900, 0.05, amp * 0.6, "wood")
def plink(mix, st, amp=0.3): mix.tone(st, 1800, 0.06, amp, "glock"); mix.tone(st + 0.08, 1200, 0.12, amp * 0.7, "glock"); mix.chime(st + 0.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
def bonk(mix, st, amp=0.7): S.hit(mix, st, amp); mix.thud(st, amp * 0.7); mix.boing(st + 0.05, amp * 0.5)
def roll(mix, a, b, amp=0.04):
    k = 0
    while a + k * 0.12 < b: mix.tone(a + k * 0.12, 90 + 10 * (k % 3), 0.1, amp, "bass"); k += 1
def sploosh(mix, st, amp=0.5): mix.add(st, S.whoosh(0.6, amp, False, seed=7)); mix.thud(st, amp * 0.5); mix.add(st + 0.1, S.whistle_slide(900, 300, 0.4, amp * 0.2))
def creak(mix, a, b, amp=0.06):
    k = 0
    while a + k * 0.7 < b: mix.add(a + k * 0.7, S.whistle_slide(300, 420, 0.3, amp)); k += 1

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
    ST.bed(mix, T, T + 12, "happy", 0.36, 120); mix.chime(T + 5.4, (523.25, 659.25, 783.99, 1046.5), 0.1)
    for k in range(3): mix.add(T + 0.6 + k * 0.6, S.whistle_slide(2300, 3100, 0.07, 0.05))
    mix.add(T + 9.0, B.word_yay(), 1.0, mouth="kid"); tap(mix, T + 7.0); roll(mix, T + 7.0, T + 8.0); plink(mix, T + 8.0, 0.2)
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 104)
    for k, st in enumerate((1.6, 3.0, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6", "E6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    plink(mix, T + 9.0, 0.2)
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 3.6, "sneaky", 0.34); buzz(mix, T + 1.0, 1.2, 0.08)
    S.dottie_zoom_sfx(mix, T + 3.2, 0.35); mix.pop(T + 4.4, 0.4); chimes(mix, T + 4.6, 0.12)
    ST.bed(mix, T + 4.4, T + 13, "happy", 0.34, 120); mix.add(T + 10.0, B.word_yay(), 0.9, mouth="kid")
def chimes(mix, st, amp=0.12): mix.chime(st, (1046.5, 1318.5, 1568.0, 2093.0), amp)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["dottie"] * 2 + ["all"] * 4, chords=("C", "Dm", "G", "C"))
    for L in L1:
        if L["li"] == 2: S.dottie_zoom_sfx(mix, L["t0"] + 1.0, 0.18)
        if L["li"] in (0, 1): tap(mix, L["t0"] + 2.0, 0.12)
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 13, "happy", 0.32, 116)
    for k, st in enumerate(HOLE_C): mix.pop(T + st, 0.35); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + 2.4, "happy", 0.34, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    ST.bed(mix, T + 2.4, T + SW1_U, "sneaky", 0.34, 110)
    for k in range(3): mix.add(T + 3.6 + k * 0.7, S.whoosh(0.3, 0.1, seed=k))
    mix.add(T + SW1_U - 0.3, S.whoosh(0.4, 0.4)); tap(mix, T + SW1_U, 0.5)
    for k, st in enumerate(B1_T): mix.boing(T + st, 0.4 - 0.05 * k); mix.tone(T + st, 600 + 120 * k, 0.08, 0.1, "wood")
    bonk(mix, T + BONK1_U, 0.8); ST.bed(mix, T + BONK1_U + 0.5, T + 21, "happy", 0.3, 120)
    mix.add(T + 9.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); buzz(mix, T + 11.6, 0.5, 0.1)
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + 2.4, "happy", 0.34, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.add(T + SW2_U - 0.4, S.whoosh(0.5, 0.45))
    for k in range(10): mix.add(T + SW2_U + 0.1 + k * 0.14, S.whoosh(0.14, 0.12, seed=30 + k))
    mix.add(T + SW2_U + 0.3, whoa(5), 0.7, mouth="papa"); mix.thud(T + TREE_U, 0.4); mix.add(T + TREE_U, S.whoosh(0.5, 0.2, False, seed=3))
    ST.bed(mix, T + TREE_U, T + SHAKE_U, "sneaky", 0.34, 104)
    for k in range(8): mix.add(T + SHAKE_U + k * 0.25, S.whoosh(0.2, 0.15, False, seed=40 + k))
    for k in range(7): mix.boing(T + APPLE_U + k * 0.18, 0.25); mix.thud(T + APPLE_U + k * 0.18, 0.15)
    mix.tone(T + APPLE_U + 1.4, 1500, 0.04, 0.2, "wood"); mix.thud(T + APPLE_U + 1.6, 0.4)
    ST.bed(mix, T + APPLE_U + 1.0, T + 21, "party", 0.3, 120); mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.36, 120); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(6): tap(mix, T + 1.6 + k * 0.5, 0.2)
    mix.add(T + 5.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 5.4, (523.25, 659.25, 783.99), 0.1)
    for k in range(6): mix.add(T + 9.6 + k * 0.5, S.whoosh(0.4, 0.1, seed=60 + k))
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 18, "sneaky", 0.34, 104); mix.boing(T + 0.6, 0.4); plink(mix, T + 0.9, 0.15)
    for st in POP_T: tap(mix, T + st - 1.0, 0.3); roll(mix, T + st - 1.0, T + st - 0.1); mix.add(T + st, S.whistle_slide(400, 1300, 0.3, 0.14)); mix.pop(T + st, 0.4)
    mix.pop(T + 11.6, 0.6); chimes(mix, T + 11.8, 0.12); mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + 2.4, "happy", 0.34, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.add(T + SW3_U - 0.3, S.whoosh(0.4, 0.35)); tap(mix, T + SW3_U, 0.4)
    for k in range(3): mix.add(T + SW3_U + 0.5 + 0.35 * k, S.whistle_slide(700, 1100, 0.1, 0.08))
    sploosh(mix, T + SPL3_U, 0.5)
    ST.bed(mix, T + SPL3_U + 0.4, T + SLIP_U, "sneaky", 0.34, 100)
    for k in range(4): mix.tone(T + 6.8 + k * 0.5, 300, 0.1, 0.08, "pluck")
    mix.add(T + SLIP_U, S.whistle_slide(1200, 300, 0.5, 0.14)); sploosh(mix, T + SLIP_U + 0.6, 0.8); mix.add(T + SLIP_U + 0.1, whoa(9), 0.8, mouth="papa")
    ST.bed(mix, T + SLIP_U + 1.4, T + 21, "happy", 0.3, 120); mix.add(T + 12.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.add(T + 15.4, S.whistle_slide(400, 900, 0.3, 0.08)); buzz(mix, T + 17.0, 0.5, 0.1)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 2.4, "happy", 0.32, 116); S.banner_sfx(mix, T + 0.2, 0.5); creak(mix, T, T + 22)
    ST.bed(mix, T + 2.4, T + SNAG_U, "sneaky", 0.34, 104); mix.add(T + SNAG_U - 0.6, S.whoosh(0.4, 0.3))
    mix.tone(T + SNAG_U, 500, 0.08, 0.2, "wood"); mix.add(T + SNAG_U + 0.2, S.whistle_slide(300, 1300, 1.0, 0.14))
    ST.bed(mix, T + SNAG_U + 0.6, T + DROP_U, "party", 0.36, 126)
    for k in range(int((DROP_U - SNAG_U) / 1.4)): mix.add(T + SNAG_U + 0.6 + k * 1.4, S.whoosh(1.0, 0.18, seed=70 + k))
    mix.add(T + SNAG_U + 1.0, whoa(11), 0.8, mouth="papa"); mix.add(T + 12.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    buzz(mix, T + 16.0, 0.8, 0.1); mix.add(T + DROP_U, S.whistle_slide(1200, 300, 0.5, 0.12)); mix.thud(T + DROP_U + 0.5, 0.6); mix.boing(T + DROP_U + 0.55, 0.4)
    ST.bed(mix, T + DROP_U + 0.6, T + 22, "happy", 0.3, 112)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 23, "calm", 0.34, 100)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    tap(mix, T + 7.2, 0.3); roll(mix, T + 7.2, T + 8.6); plink(mix, T + 8.6, 0.2)
    for k in range(4): tap(mix, T + 13.6 + k * 0.4, 0.15)
    S.dottie_zoom_sfx(mix, T + 19.0, 0.25)
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["dottie"] * 2 + ["all"] * 6, chords=("G", "C", "G", "C"))
    for k, ht in enumerate(TAP_T): tap(mix, ht, 0.2); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    plink(mix, TAP_T[-1] + 0.6, 0.3)
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + 3.0, "happy", 0.3, 116); mix.boing(T + 3.4, 0.5); mix.pop(T + 3.8, 0.3)
    ST.bed(mix, T + 4.2, T + TW_GO, "sneaky", 0.36, 112); mix.tone(T + 5.0, 300, 0.4, 0.1, "pluck")
    mix.add(T + TW_GO, S.whistle_slide(900, 300, 0.6, 0.1)); roll(mix, T + TW_GO, T + 17, 0.06); ST.bed(mix, T + TW_GO, T + 17, "chase", 0.4)
    S.dottie_zoom_sfx(mix, T + 13.8, 0.3)
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 48, "chase", 0.42); roll(mix, T, T + 48, 0.05)
    for k in range(int(48 / 0.3)): mix.thud(T + k * 0.3, 0.04)
    du = DUCK_U + PAPA_LAG; mix.add(T + du - 0.3, S.whoosh(0.5, 0.3)); mix.thud(T + du + 0.4, 0.3)
    lu = LOOP_U + PAPA_LAG; mix.add(T + lu, S.whistle_slide(400, 1400, 0.8, 0.12)); mix.add(T + lu + 0.9, S.whistle_slide(1400, 400, 0.8, 0.12))
    pu = POND_U + PAPA_LAG
    for k in range(3): mix.boing(T + pu + k * 0.6, 0.3); mix.add(T + pu + k * 0.6, S.whoosh(0.2, 0.08, seed=80 + k))
    su = SAND_U + PAPA_LAG
    for k in range(10): mix.add(T + su + k * 0.4, S.whoosh(0.3, 0.06, False, seed=90 + k))
    S.dottie_zoom_sfx(mix, T + 40.0, 0.3); mix.riser(T + 44.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
@a
def A_land(mix, T):
    ST.bed(mix, T, T + PULL_U, "chase", 0.4); roll(mix, T, T + DROP5_U, 0.06)
    buzz(mix, T + 1.2, 0.9, 0.12); S.dottie_zoom_sfx(mix, T + 3.0, 0.4); mix.add(T + PULL_U, S.whistle_slide(500, 1500, 0.3, 0.12))
    plink(mix, T + DROP5_U, 0.4); mix.boing(T + DROP5_U + 0.8, 0.5); mix.add(T + DROP5_U + 0.8, S.whistle_slide(400, 1300, 0.4, 0.12))
    ST.bed(mix, T + DROP5_U + 0.6, T + 21, "happy", 0.32, 116)
    mix.add(T + 8.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(T + 14.4, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 17.8, (1318.5, 1568.0, 2093.0), 0.1)
@a
def A_final(mix, T):
    ST.bed(mix, T, T + 8, "calm", 0.34, 100); creak(mix, T, T + 12, 0.04)
    tap(mix, T + FTAP_U, 0.35); roll(mix, T + FTAP_U, T + FIN_U)
    mix.add(T + FIN_U - 1.0, S.whoosh(0.4, 0.08)); plink(mix, T + FIN_U, 0.4); mix.riser(T + FIN_U - 1.0, 1.0, 0.1)
    ST.bed(mix, T + FIN_U, T + 17, "party", 0.4, 126); mix.add(T + FIN_U + 0.4, B.word_yay(), 1.0, mouth="kid"); mix.gong(T + FIN_U + 0.2, 0.15)
@a
def A_medals(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.34, 120)
    for k in range(4): mix.pop(T + MEDAL_T[k], 0.3); chimes(mix, T + MEDAL_T[k] + 0.1, 0.1)
    mix.add(T + 5.4, B.word_wow(), 0.9, mouth="kid"); mix.add(T + 11.0, B.word_yay(), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "Dm", "G", "C"))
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
        if u < 2.6: B.big_text(d, (W / 2, 100), label, 100, col, pop(u - 0.3, 0.3) * (1 - clamp((u - 2.2) / 0.4)))
    sc.ui.append(f)
def dot_at(sc, x, feet, s=DS, **kw):
    k = dict(z=4, fly=1.0, arm=30, arm_l=-30, look=(-12, 4)); k.update(kw)
    return sc.actor("dottie", "dottie", x, feet, s, **k)
def swing_pose(P, u, st, big=True):
    """Papa holds the putter; returns the club rot. Backswing before st, hit at st, follow-through after."""
    q = u - st
    if q < -1.0: return 0.0
    if q < 0: return (1.2 if big else 0.4) * ease(clamp((q + 1.0) / 0.8))
    if q < 0.25: return (1.2 if big else 0.4) * (1 - q / 0.25) - (1.6 if big else 0.3) * (q / 0.25)
    return -(1.6 if big else 0.3)
def papa_club(sc, P, rot, col=BLUE):
    hx, hy = hand(P)
    sc.over.append(lambda img, d: club(d, hx + 20, hy - 10, rot, 1.0, col))

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, dot=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    Kd.update(x=420 + 200 * ease(clamp((u - 0.4) / 1.4)), feet=hop(u, 6, 30) if u < 2.0 or u > 8.8 else FL, laugh=u > 8.8, arm=170 if u > 2.6 else 40, arm_l=-170 if u > 8.8 else -30, look=(30, -10))
    P.update(x=900, arm=150 if u > 5.4 else 30, look=(20, -10), laugh=u > 8.8)
    if u > 5.4: papa_club(sc, P, swing_pose(P, u, 7.0, False))
    bx = TEE + 60 if u < 7.0 else TEE + 60 + (HX - TEE - 60) * ease(clamp((u - 7.0) / 1.0))
    by = 955 if u < 8.0 else 955 + 20 * clamp((u - 8.0) / 0.2)
    sc.under.append(lambda img, d: (cup(d, HX, 960, True, t), ball(d, bx, by) if u < 8.2 else None))
    if 8.0 < u < 9.4: sc.word("PLINK!", HX, 560, 110, GREEN, u - 8.0)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 300, "Mini Golf Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc):
    cast(sc, dot=False); t = sc.t
    sc.under.append(lambda img, d: cup(d, HX, 960, True, t))
    sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, dot=False)
    step = -1 if u < 1.6 else (0 if u < 3.0 else (1 if u < 4.4 else (2 if u < 6.0 else (3 if u < 8.4 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1240, 330, 1040, 340, step, u))
    sc.under.append(lambda img, d: cup(d, HX, 960, True, t))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40)
    if u > 8.4:
        sc.ui.append(lambda img, d: B.big_text(d, (1240, 610), "= HOLE IN ONE!", 100, RED, pop(u - 8.4, 0.3)))
        sc.A["kid"].update(arm=170, arm_l=-170, feet=hop(u), laugh=True)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, dot=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    P.update(x=860, look=(30, -30)); Kd.update(x=500, look=(30, -40))
    ftop = FL + 10 - 330
    if u < 3.2:
        x = 200 + 1300 * (u / 3.2); y = 200 + 60 * math.sin(u * 5)
        sc.over.append(lambda img, d: (d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=DRED, outline=OUTL, width=3), d.ellipse([x - 5, y - 8, x + 2, y - 1], fill=OUTL)))
        if u > 1.0: Kd.update(arm=160, arm_l=-30, look=(40, -50))
    elif u < 4.2:
        q = (u - 3.2) / 1.0; x, f = arc((1500, 200), (HX, ftop + 20), q, -100)
        dot_at(sc, x, f, 0.12 + (DS - 0.12) * ease(q), z=6, arm=160, arm_l=-160, ant=1.0)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 170, f - 100, 1, 3, 110))
        sc.word("ZOOM!", 1300, 250, 110, DRED, u - 3.2)
    else:
        q = u - 4.2
        dot_at(sc, HX - 10, ftop + 22 - (abs(math.sin(q * 6)) * 20 if q < 0.6 else 0), fly=0.0 if q > 0.6 else 1.0, laugh=u > 9.0 or q < 1.4, arm=160 if u > 6.4 else 30, arm_l=-160 if u > 6.4 else -30, look=(-20, 10), z=6)
    if u > 4.2: Kd.update(laugh=u > 9.6, arm=170 if u > 9.6 else 40, arm_l=-170 if u > 9.6 else -30, feet=hop(u, 6, 30) if u > 9.8 else FL, look=(40, -20))
    sc.under.append(lambda img, d: cup(d, HX, 960, True, t))
    if 4.6 < u < 7.6: sc.ui.append(lambda img, d: ST.name_card(d, 1100, 190, "DOTTIE", "is back!", u - 4.6, DRED))
    if 6.6 < u < 9.4:
        sc.ui.append(lambda img, d: B.big_text(d, (HX - 220, 520), "CADDY!", 80, GREEN, pop(u - 6.6, 0.3)))

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, base in (("kid", 0), ("papa", 1)):
        A_ = sc.A[nm]; A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi + base)) * 26, tilt=6 * sw * (1 if nm == "kid" else -1))
    Dt = sc.A["dottie"]; Dt.update(x=1450 + 140 * math.sin(ph * math.pi / 4), feet=FL - 260 - 50 * abs(math.sin(ph * math.pi / 2)), arm=140 + 20 * sw, arm_l=-140 - 20 * sw, laugh=True)
    sc.under.append(lambda img, d: cup(d, HX, 960, True, t))
    if li in (0, 1):
        q = (t - L["t0"]) % (8 * b); bx = TEE + (HX - TEE) * clamp(q / (4 * b))
        if bx < HX - 5: sc.under.append(lambda img, d: ball(d, bx, 955))
    if li == 2:
        q = t - L["t0"]; Dt.update(x=HX - 10, feet=FL + 10 - 330 + 22, fly=0.0, arm=170, arm_l=-170, ant=1.0)
    if li == 3:
        q = t - L["t0"]; Dt.update(x=W / 2 + 560 * math.sin(q * 2.4), feet=640 + 120 * math.sin(q * 4.8), ant=1.0, tilt=20 * math.sin(q * 4.8))
        sc.over.append(lambda img, d: ST.whoosh_lines(d, Dt["x"], Dt["feet"] - 150, 1 if math.cos(q * 2.4) > 0 else -1, 3, 100))
    if li == 4: sc.back.append(lambda img, d: castle(d, 1180, 905, 0.6))
    if li == 5: sc.back.append(lambda img, d: windmill(d, 1180, 905, t * 1.5, 0.7))
    if li == 7: sc.over.append(lambda img, d: [heart(d, 500 + 230 * k, 240 - 30 * math.sin(t * 3 + k), 28) for k in range(5)])
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    sc.A["star"].update(rot=ph * 0.8)
    if L is not None: sc.karaoke = L
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG!", sc.u + 0.5, RED, y=300))

HOLE_C = (2.0, 3.2, 4.4, 5.6, 6.8)
HOLE_POS = [(900, 520), (1060, 470), (1220, 520), (1380, 470), (1540, 520)]
@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]
    P.update(x=640, look=(30, -20), arm=150 if u < 8 else 30)
    sc.A["dottie"].update(x=1760, feet=FL - 160 + 10 * math.sin(t * 3), look=(-20, -30))
    def signs(img, d):
        for k, st in enumerate(HOLE_C):
            if u < st: continue
            x, y = HOLE_POS[k]; kk = pop(u - st, 0.3); sign(d, x, y - 40 * (1 - kk), k + 1, RC[k], kk)
    sc.back.append(signs)
    for k, st in enumerate(HOLE_C):
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    def ui(img, d):
        n = sum(1 for st in HOLE_C if u >= st)
        for k in range(5):
            c = RC[k] if k < n else (220, 220, 220); d.ellipse([W / 2 - 250 + k * 110, 80, W / 2 - 170 + k * 110, 160], fill=c, outline=OUTL, width=5)
            if k < n: B.big_text(d, (W / 2 - 210 + k * 110, 120), str(k + 1), 50, (255, 255, 255), 1.0)
        if u > 8.6: B.big_text(d, (W / 2, 250), "5 holes!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        sc.A["dottie"].update(laugh=True, arm=160, arm_l=-160)

# ---------------- TRY 1: the castle -> the ball bounces back: BONK ----------------
SW1_U = 6.0
B1_T = [6.5, 7.0, 7.4]
BONK1_U = 7.9
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Dt = sc.A["dottie"]; Kd = sc.A["kid"]
    if not sc.hook: badge_ui(sc, 1, "THE CASTLE!")
    sc.back.append(lambda img, d: castle(d, OBX + 140, 905, 0.75, 0.0))
    sc.under.append(lambda img, d: cup(d, HX + 120, 960, True, t))
    P.update(x=TEE - 160, look=(30, 10)); Dt.update(x=1780, feet=FL - 360)
    rot = swing_pose(P, u, SW1_U, True)
    if u < BONK1_U + 0.2: P.update(arm=150, arm_l=-60); papa_club(sc, P, rot)
    wall = OBX + 140 - 70
    if u < SW1_U: bx, by = TEE, 955
    elif u < B1_T[0]: q = (u - SW1_U) / (B1_T[0] - SW1_U); bx, by = TEE + (wall - TEE) * q, 955 - 40 * math.sin(math.pi * q)
    elif u < B1_T[1]: q = (u - B1_T[0]) / (B1_T[1] - B1_T[0]); bx, by = arc((wall, 955), (1100, 700), q, 120)
    elif u < B1_T[2]: q = (u - B1_T[1]) / (B1_T[2] - B1_T[1]); bx, by = arc((1100, 700), (wall - 20, 560), q, 80)
    elif u < BONK1_U:
        hx, hy = papa_top(P); q = (u - B1_T[2]) / (BONK1_U - B1_T[2]); bx, by = arc((wall - 20, 560), (hx, hy + 40), q, 120)
    else:
        q = u - BONK1_U; bx, by = arc((TEE - 160, 300), (TEE + 80, 955), q / 0.8, 80) if q < 0.8 else (TEE + 80, 955)
    sc.over.append(lambda img, d: ball(d, bx, by, 26))
    for k, st in enumerate(B1_T):
        if st < u < st + 0.7: sc.word("BOING!", [OBX - 30, 1180, OBX - 140][k], [800, 560, 430][k], 70, ORANGE, u - st)
    if 4.0 < u < SW1_U + 0.4 and u < 5.8: sc.word("BIG SWING!", 1000, 300, 90, PURP, u - 4.0)
    if u > BONK1_U:
        q = u - BONK1_U
        if q < 1.2 and not sc.hook: sc.word("BONK!", TEE - 160, 250, 140, RED, q)
        if q < 0.4: sc.shake = 10
        P.update(brows=1, tilt=-8 * math.sin(q * 6) * max(0, 1 - q / 2), arm=60, arm_l=-60)
        hx, hy = papa_top(P)
        if 0.3 < q < 6.0: sc.over.append(lambda img, d: ST.dizzy(d, hx, hy + 20, t, 110, 4))
        if q > 0.3: sc.bump = True
        sc.over.append(lambda img, d: club(d, TEE + 60, FL - 20, 1.4, 1.0)) if q < 6.0 else None
    if u > 9.4: Kd.update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 12.4 else FL)
    if 11.8 < u < 15.0: Dt.update(laugh=True, arm=150, arm_l=-150)
    if u > 15.0: P.update(look=(-30, -30) if (u * 0.8) % 2 < 1 else (30, -30), arm=150, arm_l=-60)
    if u > 18.0: Kd.update(arm=150, arm_l=-40, look=(40, -10))

# ---------------- TRY 2: the club flies into the apple tree -> APPLE PAPA ----------------
SW2_U = 4.6
TREE_U = 6.4
SHAKE_U = 10.6
APPLE_U = 12.6
TRX = 1450
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Dt = sc.A["dottie"]; Kd = sc.A["kid"]
    if not sc.hook: badge_ui(sc, 2, "SWING HARDER!")
    shake = 30 * math.sin(u * 30) if SHAKE_U < u < APPLE_U + 0.6 else 0.0
    sc.back.append(lambda img, d: tree(d, TRX, 905, u < APPLE_U, shake))
    sc.under.append(lambda img, d: ball(d, TEE + 40 + 30 * clamp((u - SW2_U) / 0.5), 955))
    Dt.update(x=1820, feet=FL - 300)
    Kd.update(x=280)
    if u < SW2_U + 0.2:
        P.update(x=TEE - 150, arm=150, arm_l=-60, look=(30, 10)); papa_club(sc, P, swing_pose(P, u, SW2_U, True) * 1.2)
        if 3.4 < u < SW2_U: P.update(tilt=-6, brows=1)
    elif u < TREE_U:
        q = (u - SW2_U - 0.2) / (TREE_U - SW2_U - 0.2); hx, hy = hand(dict(P, x=TEE - 150, arm=150, arm_l=-60))
        P.update(x=TEE - 150, arm=170, arm_l=-170, mouth=0.9, look=(40, -40))
        cx, cy = arc((hx, hy), (TRX + 40, 420), q, 300)
        sc.over.append(lambda img, d: club(d, cx, cy, q * 14, 1.0))
        sc.word("WHOOSH!", 1100, 250, 100, BLUE, u - SW2_U)
    else:
        P.update(arm=170, arm_l=-170 if u > SHAKE_U else -40, look=(40, -50), mouth=None)
        if u < SHAKE_U: P.update(x=TEE - 150 + (TRX - 160 - TEE + 150) * ease(clamp((u - TREE_U - 1.0) / 2.0)), feet=hop(u, 8, 20) if TREE_U + 1.0 < u < TREE_U + 3.0 else FL)
        else: P.update(x=TRX - 160 + (8 * math.sin(u * 30) if u < APPLE_U + 0.6 else 0), arm=150, arm_l=-150)
        if u < APPLE_U + 1.4: sc.over.append(lambda img, d: club(d, TRX + 40 + shake * 0.5, 420, 0.8, 1.0))
        elif u < APPLE_U + 1.7:
            hx, hy = papa_top(P); q = (u - APPLE_U - 1.4) / 0.3; sc.over.append(lambda img, d: club(d, TRX + 40 + (hx - TRX - 40) * q, 420 + (hy - 340 - 420) * q, 0.8 + 2.4 * q, 1.0))
        else:
            hx, hy = papa_top(P); sc.over.append(lambda img, d: club(d, hx + 20, hy - 120 + 8 * math.sin(t * 3), 1.57 + 0.6, 1.0)) if u < APPLE_U + 2.6 else None
            if APPLE_U + 2.6 <= u: sc.under.append(lambda img, d: club(d, TRX - 360, FL - 10, 1.5, 1.0))
        if SHAKE_U < u < APPLE_U: sc.word("SHAKE! SHAKE!", 760, 260, 100, GREEN, u - SHAKE_U)
        if u > APPLE_U:
            q = u - APPLE_U
            hx, hy = papa_top(P)
            def apples(img, d):
                for k, (dx, dy) in enumerate(((-150, -420), (-60, -520), (60, -600), (140, -450), (20, -400), (-200, -480), (180, -360))):
                    kq = clamp((q - k * 0.18) / 0.6)
                    x0, y0 = TRX + dx, 905 + dy
                    tx, ty = [(hx - 60, hy + 20), (hx + 60, hy + 30), (hx, hy - 10), (hx - 220, FL - 10), (hx + 200, FL - 14), (hx - 90, FL - 8), (hx + 120, FL - 12)][k]
                    if kq < 1.0: x, y = x0 + (tx - x0) * kq, y0 + (ty - y0) * kq * kq
                    else: x, y = tx, ty
                    apple(d, x, y, 24)
            sc.over.append(apples)
            if q < 1.6: sc.word("BONK! BONK! BONK!", TRX - 100, 240, 90, RED, q)
            if q > 0.6: P.update(brows=1, arm=60, arm_l=-60)
            if q > 1.0: sc.applehat = True
        if 14.4 < u < 17.6: Kd.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 6, 30))
        if u > 17.6:
            Dt.update(x=1820 - 220 * ease(clamp((u - 17.6) / 0.8)), feet=FL - 260, arm=150, arm_l=-30, laugh=True)
            if u > 18.4:
                hx2, hy2 = hand(Dt) if False else (Dt["x"] - 40, Dt["feet"] - 150); sc.over.append(lambda img, d: apple(d, hx2, hy2, 22))
    if P.get("mouth") is None: P.pop("mouth", None)

# ---------------- call & response ----------------
@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 150), "TAP! TAP!", 130, GREEN, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.rainbow_text(d, W / 2, 150, "FORE!", 160, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.big_text(d, (W / 2, 150), "WIGGLE!", 140, RED, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "DO IT WITH US!", u + 0.6, PURP, y=300))
    if 1.4 < u < 4.4:
        ph = (u - 1.4) * 4
        for k, nm in enumerate(("kid", "papa")):
            up = (ph + k) % 2 < 1; sc.A[nm].update(arm=120 if up else 80, arm_l=-60, look=(20, 20))
        papa_club(sc, sc.A["papa"], 0.3 * math.sin(ph * math.pi))
        sc.A["dottie"].update(arm=170, arm_l=-170, feet=dot_hover(t) - 40 * abs(math.sin(ph * 2)))
    if 5.4 < u < 8.4:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=170, arm_l=-170, laugh=True, mouth=0.9)
        sc.A["dottie"].update(arm=160, arm_l=-160, laugh=True)
    if 9.4 < u < 13.4:
        q = (u - 9.4) * 3
        for k, nm in enumerate(("kid", "papa")): sc.A[nm].update(arm=90 + 80 * math.sin(q + k), arm_l=-90 - 80 * math.sin(q + k + 1.5), tilt=10 * math.sin(q), laugh=True)
        sc.A["dottie"].update(arm=90 + 80 * math.sin(q), arm_l=-90 + 80 * math.sin(q), tilt=20 * math.sin(q))
        sc.A["frog"].update(rot=30 * math.sin(q))
        sc.back.append(lambda img, d: windmill(d, 1180, 905, u * 2, 0.7))
    for nm in ("kid", "papa"):
        if sc.A[nm].get("mouth") is None: sc.A[nm].pop("mouth", None)

# ---------------- Froggy hides in the cup: the ball keeps popping out ----------------
POP_T = (4.0, 7.8)
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; Dt = sc.A["dottie"]; P = sc.A["papa"]
    P.update(x=TEE - 150, arm=150, arm_l=-60, look=(30, 10)); Dt.update(x=1820, feet=FL - 420)
    if u < 0.6: F.update(x=FX + 900 * (u / 0.6), feet=hop(u, 10, 60))
    elif u < 1.0: fx, fy = arc((FX + 900, FL), (HX, 960), (u - 0.6) / 0.4, 200); F.update(x=fx, feet=fy, z=5)
    else: F.update(nodraw=True)
    if 0.9 < u < 1.6: sc.word("PLOP!", HX, 700, 80, GREEN, u - 0.9)
    sc.under.append(lambda img, d: cup(d, HX, 960, True, t, flag_dy=-30 * abs(math.sin(u * 8)) if 1.0 < u < 11.6 else 0.0))
    # two tries: tap -> roll -> pop out
    bx, by = TEE, 955
    for st in POP_T:
        if st - 1.4 < u < st + 1.6:
            rot = swing_pose(P, u, st - 1.0, False); papa_club(sc, P, rot)
            if u < st - 1.0: bx, by = TEE, 955
            elif u < st: q = (u - st + 1.0); bx, by = TEE + (HX - TEE) * ease(q), 955
            else: bx, by = arc((HX, 950), (HX - 380, 955), (u - st) / 1.0, 300)
            if st < u < st + 1.0: sc.word("POP!", HX, 600, 110, ORANGE, u - st)
    if u > POP_T[1] + 1.0: bx, by = HX - 380, 955
    if u < 11.6: sc.over.append(lambda img, d: ball(d, bx, by, 26))
    if 4.6 < u < 6.0 or 8.4 < u < 10.0: P.update(brows=1, look=(40, 20)); sc.A["kid"].update(brows=1, look=(40, 10))
    if 8.0 < u < 8.8: x, f = arc((1820, FL - 420), (HX + 20, 870), (u - 8.0) / 0.8, 150); Dt.update(x=x, feet=f, z=6)
    elif u >= 8.8: Dt.update(x=HX + 140, feet=950, fly=0.0, z=6, look=(-30, 10), brows=1 if u < 11.6 else 0, laugh=u > 12.4, arm=150 if u > 12.4 else 100, arm_l=-150 if u > 12.4 else -100)
    if u > 11.6:
        q = u - 11.6; F.update(nodraw=False, x=HX, feet=960 + 60 * (1 - ease(clamp(q / 0.3))), z=5, noshadow=True)
        sc.over.append(lambda img, d: ball(d, HX, 960 - 150 - 40 * ease(clamp(q / 0.3)), 18) if q < 3.0 else None)
        if q < 1.2: sc.word("PEEK-A-BOO!", HX - 320, 560, 90, GREEN, q)
        if u > 14.0: sc.A["kid"].update(laugh=True, feet=hop(u, 6, 30), arm=170, arm_l=-170); P.update(laugh=True)

# ---------------- TRY 3: the pond -> LILY PAD PAPA ----------------
SW3_U = 4.6
SPL3_U = 6.0
SLIP_U = 9.0
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Dt = sc.A["dottie"]
    if not sc.hook: badge_ui(sc, 3, "THE POND!")
    sc.back.append(lambda img, d: pond(d, PONDX, 960, 360, t))
    sc.under.append(lambda img, d: cup(d, HX + 100, 960, True, t))
    Dt.update(x=1800, feet=FL - 440)
    if u < SW3_U + 0.4: P.update(x=TEE - 220, arm=150, arm_l=-60, look=(30, 10)); papa_club(sc, P, swing_pose(P, u, SW3_U, True))
    if u < SW3_U: bx, by = TEE - 60, 955
    elif u < SPL3_U:
        q = (u - SW3_U) / (SPL3_U - SW3_U)
        pts = [(TEE - 60, 955), (PONDX - 220, 955), (PONDX, 955), (PONDX + 160, 960)]
        seg = min(2, int(q * 3)); qq = q * 3 - seg; bx, by = arc(pts[seg], pts[seg + 1], qq, 90 - 25 * seg)
    else: bx, by = PONDX + 160, 960
    if u < SPL3_U: sc.over.append(lambda img, d: ball(d, bx, by, 26))
    if SW3_U + 0.3 < u < SPL3_U: sc.word("SKIP!", bx, 760, 70, BLUE, (u * 2) % 1)
    if SPL3_U < u < SPL3_U + 1.2:
        q = u - SPL3_U; sc.word("SPLOOSH!", PONDX + 160, 600, 110, BLUE, q)
        sc.over.append(lambda img, d: [d.ellipse([PONDX + 160 + 90 * math.cos(k) * q * 2 - 10, 940 - 200 * q + 300 * q * q * (1 + k % 2) - 12, PONDX + 160 + 90 * math.cos(k) * q * 2 + 10, 940 - 200 * q + 300 * q * q * (1 + k % 2) + 12], fill=(150, 210, 250), outline=(40, 110, 200), width=2) for k in range(8)])
    if SW3_U + 0.4 <= u < SLIP_U:
        q = u - SW3_U - 0.4; P.update(x=TEE - 220 + (PONDX - 220 - TEE + 220) * ease(clamp((q - 1.6) / 2.4)), feet=hop(u, 8, 20) if 1.6 < q < 4.0 else FL, look=(40, 10), arm=100, arm_l=-60)
        if u > 8.0: P.update(x=PONDX - 220, feet=960 - 40 * math.sin(math.pi * clamp((u - 8.0) / 0.6)), arm=170, arm_l=-170)
        if u > 8.6: P.update(x=PONDX - 220 + 12 * math.sin(u * 30), feet=960, arm=170, arm_l=-170, brows=1, mouth=0.8)
        sc.under.append(lambda img, d: club(d, TEE - 300, FL - 10, 1.5, 1.0))
    elif u >= SLIP_U:
        q = u - SLIP_U
        sc.under.append(lambda img, d: club(d, TEE - 300, FL - 10, 1.5, 1.0))
        if q < 0.6: P.update(x=PONDX - 220 + 300 * q, feet=960 - 200 * math.sin(math.pi * q / 0.6), rot=-40 * q / 0.6, arm=170, arm_l=-170, mouth=0.9, noshadow=True)
        elif q < 1.4: P.update(x=PONDX - 40, feet=1000 + 80 * (q - 0.6), arm=170, arm_l=-170, mouth=0.9, noshadow=True, tilt=8 * math.sin(q * 20))
        else:
            k = clamp((q - 1.4) / 0.8); P.update(x=PONDX - 40 - 200 * ease(k), feet=1060 - 110 * ease(k), brows=1, arm=60, arm_l=-60, noshadow=k < 1.0)
            sc.lilyhat = True; sc.wet = True
        if 0.6 < q < 2.0: sc.word("SPLASH!", PONDX, 560, 140, BLUE, q - 0.6); sc.shake = 8 * max(0, 1 - (q - 0.6) / 0.4)
        if 0.6 < q < 2.4:
            sc.over.append(lambda img, d: [d.ellipse([PONDX - 40 + 160 * math.cos(k * 0.8) * (q - 0.6) - 12, 900 - 300 * (q - 0.6) + 260 * (q - 0.6) ** 2 * (1 + k % 3) - 15, PONDX - 40 + 160 * math.cos(k * 0.8) * (q - 0.6) + 12, 900 - 300 * (q - 0.6) + 260 * (q - 0.6) ** 2 * (1 + k % 3) + 15], fill=(150, 210, 250), outline=(40, 110, 200), width=2) for k in range(10)])
        if q > 6.0: sc.fishout = True
    if P.get("mouth") is None: P.pop("mouth", None)
    if u > 12.4: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 15.4 else FL)
    if u > 17.0: Dt.update(x=1800 - 200 * ease(clamp((u - 17.0) / 0.8)), feet=FL - 260 - 40 * abs(math.sin(u * 5)), laugh=True, arm=150, arm_l=-150)
    sc.A["frog"].update(x=FX + 60)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]; sc.lilyhat = True
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 200))

# ---------------- TRY 4: the windmill -> WINDMILL PAPA ----------------
WMX = 1240
DROP_U = 17.6
def wm_ang(u):
    if u < SNAG_U: return u * 1.2
    if u < DROP_U: return SNAG_U * 1.2 + (u - SNAG_U) * 1.6
    return SNAG_U * 1.2 + (DROP_U - SNAG_U) * 1.6 + (u - DROP_U) * 1.2
def wm_tip(u, r=300, s=1.0):
    """the tip of the blade that snags Papa (blade 0 offset so it points down-left at SNAG_U)."""
    base = 905; hx, hy = WMX, base - 470 * s
    a = wm_ang(u) - wm_ang(SNAG_U) + math.pi * 0.75
    return hx + math.cos(a) * r * s, hy + math.sin(a) * r * s, a
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Dt = sc.A["dottie"]; Kd = sc.A["kid"]
    if not sc.hook: badge_ui(sc, 4, "THE WINDMILL!")
    ang = wm_ang(u) - wm_ang(SNAG_U) + math.pi * 0.75
    sc.back.append(lambda img, d: windmill(d, WMX, 905, ang, 1.0))
    sc.under.append(lambda img, d: cup(d, HX + 120, 960, True, t))
    Dt.update(x=1800, feet=FL - 440); Kd.update(x=300)
    if u < SNAG_U:
        P.update(x=1000, arm=150, arm_l=-60, look=(30, 10), mouth=0.8 if 4.4 < u < 5.4 else None)
        rot = swing_pose(P, u, SNAG_U - 0.2, True); papa_club(sc, P, rot)
        sc.under.append(lambda img, d: ball(d, 1110, 955))
        if 3.0 < u < 4.4: sc.word("WAIT FOR IT...", 1000, 300, 80, PURP, u - 3.0)
    elif u < DROP_U:
        tx, ty, a_ = wm_tip(u); q = u - SNAG_U
        k = clamp(q / 0.5)
        x0, y0 = 1000, FL - 330 * PS / 0.74 * 0.74
        cx, cy = x0 + (tx - x0) * k, y0 + (ty - y0) * k
        tgt = (math.degrees(math.pi / 2 - a_) + 180) % 360 - 180
        rr = tgt * k
        if abs(rr) < 0.6: rr = 0.6
        P.update(x=cx, cy=cy, feet=cy + 260, s=PS + (0.55 - PS) * k, rot=rr, arm=175, arm_l=-175, mouth=0.9 if q < 1.5 or 3.4 < q < 5.0 else None, laugh=7 < q < 9, noshadow=True, z=6)
        sc.over.append(lambda img, d: club(d, tx, ty, a_ - math.pi / 2, 1.0))
        if q < 1.4: sc.word("SNAG!", 1500, 640, 120, RED, q)
        if 7.0 < q < 8.6 and not sc.hook: sc.word("WINDMILL PAPA!", W / 2 + 150, 160, 100, PURP, q - 7.0)
        if q > 10.0:
            Dt.update(x=WMX + 420, feet=FL - 330 + 20 * math.sin(t * 4), z=7, arm=170, arm_l=-170, look=(-30, 10), brows=1)
    else:
        q = u - DROP_U
        tx, ty, a_ = wm_tip(DROP_U)
        if q < 0.6: x, f = arc((tx, ty + 260), (1000, FL), q / 0.6, 60); P.update(x=x, feet=f, s=0.55 + (PS - 0.55) * q / 0.6, arm=170, arm_l=-170, mouth=0.9, noshadow=True)
        else: P.update(x=1000, brows=1, arm=60, arm_l=-60, tilt=8 * math.sin(q * 3))
        if 0.5 < q < 1.6: sc.word("FLUMP!", 1000, 300, 110, GREEN, q - 0.5); sc.shake = 6 * max(0, 1 - (q - 0.5) / 0.3)
        if q > 0.6:
            hx, hy = papa_top(P); sc.over.append(lambda img, d: ST.dizzy(d, hx, hy + 20, t, 120, 4))
            sc.under.append(lambda img, d: club(d, 1180, FL - 10, 1.5, 1.0))
        Dt.update(x=1400, feet=FL - 380, arm=150, arm_l=-150, laugh=q > 1.0)
    if P.get("mouth") is None: P.pop("mouth", None)
    if 11.8 < u < 16.0: Kd.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 6, 30))

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.back.append(lambda img, d: windmill(d, WMX, 905, t * 1.0, 1.0))
    sc.under.append(lambda img, d: (club(d, 900, FL - 10, 1.5, 1.0), ball(d, 980, 955)))
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=640)
    sc.A["dottie"].update(look=(-10, 20), brows=2, x=1660)
    sc.A["kid"].update(brows=2, look=(20, 10), x=400, arm=120, arm_l=-30)

# ---------------- lesson ----------------
STEPS = [("LOOK at the hole", 1.0, 3.0), ("AIM the club", 3.6, 5.4), ("Little TAP", 6.2, 8.6), ("WAIT for the windmill", 9.4, 11.0)]
@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); Dt = sc.A["dottie"]; P = sc.A["papa"]
    Dt.update(x=1100, feet=FL - 120 + 10 * math.sin(t * 3), arm=150, arm_l=-40, look=(20, 0), fly=0.5)
    P.update(x=560, look=(30, 10))
    sc.back.append(lambda img, d: windmill(d, 1520, 905, t * 1.2 if u > 9.0 else 0.4, 0.7))
    sc.under.append(lambda img, d: cup(d, 1800, 960, True, t))
    def steps(img, d):
        if u > 12.2: return
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 90 + k * 78; kk = pop(u - st, 0.3) * (1 - clamp((u - 11.8) / 0.4))
            if kk < 0.05: continue
            d.rounded_rectangle([30, y - 34, 30 + 680 * kk, y + 34], radius=28, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (80, y), str(k + 1), 52, ORANGE, kk); B.big_text(d, (380, y), lab, 44, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(648, y), (665, y + 18 * c), (693, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    if 1.0 < u < 3.4:
        sc.over.append(lambda img, d: [d.ellipse([1160 + 80 * k - 8, 840 - 8, 1160 + 80 * k + 8, 840 + 8], fill=(255, 255, 255), outline=OUTL, width=2) for k in range(8) if (u * 6 - k) % 8 > 0])
    if 3.6 < u < 6.0: Dt.update(arm=100, arm_l=-100, tilt=-10)
    bx = 1180 if u < 7.2 else 1180 + (1800 - 1180) * ease(clamp((u - 7.2) / 1.4))
    if u < 8.6: sc.under.append(lambda img, d: ball(d, bx, 955))
    if 6.2 < u < 8.6:
        hx, hy = hand(Dt); rot = 0.3 * math.sin(min(u - 6.2, 1.0) * math.pi)
        sc.over.append(lambda img, d: club(d, 1110, 700, rot, 0.9, PINK))
        if 7.2 < u < 8.0: sc.word("tap!", 1180, 780, 70, ORANGE, u - 7.2)
    if 8.6 < u < 9.8: sc.word("PLINK!", 1800, 600, 100, GREEN, u - 8.6)
    if 13.4 < u < 17.0:
        sc.A["kid"].update(arm=160, arm_l=-30, laugh=True)
        papa_club(sc, sc.A["kid"], 0.25 * math.sin((u - 13.4) * 8), PINK)
    if 17.4 < u < 19.0: P.update(arm=150, arm_l=-40, look=(20, 10))
    if u > 19.0:
        q = u - 19.0; Dt.update(x=1100 + 360 * math.sin(q * 3), feet=FL - 380 - 160 * abs(math.sin(q * 3)), laugh=True, arm=170, arm_l=-170, ant=1.0, fly=1.0)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, Dt["x"] - 160, Dt["feet"] - 150, 1, 3, 100))

TAP_T = []
for li, offs in ((0, (0.0, 2.0)), (2, (0.0, 1.0)), (3, (0.0, 1.0)), (4, (0.0, 1.0)), (5, (0.0,)), (6, (0.0,))):
    for o in offs: TAP_T.append(L2[li]["t0"] + o * 60 / BPM2)
TAP_T.sort()
CRS = [(560, 955), (700, 955), (840, 940), (980, 955), (1120, 965), (1260, 955), (1400, 945), (1520, 955), (1620, 958), (1700, 958), (1780, 962)]
@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L2, t)
    n = sum(1 for x in TAP_T if t >= x)
    P = sc.A["papa"]; Kd = sc.A["kid"]
    pos = CRS[min(n, 10)]
    if n < 10:
        if n > 0:
            ht = TAP_T[n - 1]; q = clamp((t - ht) / 0.5); p0 = CRS[n - 1]; pos = (p0[0] + (pos[0] - p0[0]) * ease(q), p0[1] + (pos[1] - p0[1]) * ease(q))
    else:
        ht = TAP_T[9]; q = clamp((t - ht) / 0.6); p0 = CRS[9]; pos = (p0[0] + (CRS[10][0] - p0[0]) * ease(q), p0[1] + (CRS[10][1] - p0[1]) * ease(q))
    who = P if n % 2 == 0 else Kd
    P.update(x=max(420, min(1400, pos[0] - 230)), arm=150, arm_l=-60, feet=FL - abs(math.sin(ph * math.pi + 1)) * 16)
    Kd.update(x=max(160, P["x"] - 290), arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 22)
    nxt = TAP_T[n] if n < 10 else 1e9
    papa_club(sc, P, 0.35 * clamp(1 - abs(t - nxt) / 0.4) if t < nxt else 0.0)
    sc.A["frog"].update(x=120, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80); sc.A["star"].update(x=W / 2)
    sc.A["dottie"].update(x=1800, feet=FL - 340 + 20 * math.sin(t * 4), arm=150, arm_l=-150, laugh=n >= 10, look=(-20, 20))
    done = n >= 10 and t > TAP_T[9] + 0.6
    sc.under.append(lambda img, d: (cup(d, 1780, 960, True, t), ball(d, pos[0], pos[1]) if not done else None))
    def ui(img, d):
        for k in range(10):
            c = RC[k % 6] if k < n else (225, 225, 225); x = W / 2 - 450 + k * 100
            d.ellipse([x - 38, 90, x + 38, 166], fill=c, outline=OUTL, width=5)
            if k < n: B.big_text(d, (x, 128), str(k + 1), 44, (255, 255, 255), 1.0)
    sc.ui.append(ui)
    for i, ht in enumerate(TAP_T):
        if ht < t < ht + 1.0: sc.word(str(i + 1), CRS[i][0] + 40, 700, 90, RC[i % 6], t - ht)
    if done:
        sc.word("PLINK!", 1560, 560, 110, GREEN, t - TAP_T[9] - 0.6)
        Kd.update(laugh=True, arm=165, arm_l=-165); P.update(laugh=True)
    if L is not None: sc.karaoke = L
    if u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "COUNT THE TAPS!", u + 0.5, PURP, y=380))

# ---------------- twist: Froggy rides the ball down the hill ----------------
TW_GO = 8.4
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; Dt = sc.A["dottie"]
    Dt.update(x=1100, feet=FL - 420)
    sc.under.append(lambda img, d: cup(d, 1780, 960, True, t))
    BR = 70
    if u < 3.4: bx = 1300; F.update(x=FX + 60)
    elif u < TW_GO:
        bx = 1300
        if u < 4.0: fx, fy = arc((FX + 60, FL), (bx, FL - 2 * BR + 10), (u - 3.4) / 0.6, 260); F.update(x=fx, feet=fy, z=5, noshadow=True)
        else: F.update(x=bx + 6 * math.sin(u * 6), feet=FL - 2 * BR + 10, z=5, noshadow=True, rot=8 * math.sin(u * 6))
    else:
        q = u - TW_GO; bx = 1300 + 300 * q + 140 * q * q
        F.update(x=bx, feet=FL - 2 * BR + 10, z=5, noshadow=True, rot=10 * math.sin(u * 8))
    spin = 0 if u < TW_GO else (u - TW_GO) * 8
    sc.under.append(lambda img, d: (ball(d, bx, FL - BR, BR), d.arc([bx - BR + 12, FL - 2 * BR + 12, bx + BR - 12, FL - 12], math.degrees(spin), math.degrees(spin) + 70, fill=(190, 195, 205), width=6)))
    if 4.0 < u < 5.4: sc.word("BOING!", 1300, 560, 90, GREEN, u - 4.0)
    if TW_GO < u < TW_GO + 1.4: sc.word("ROLL!", min(bx, 1700), 600, 120, TEAL, u - TW_GO)
    if 9.6 < u < 11.6: sc.ui.append(lambda img, d: S.banner(d, W, "Down the hill!", u - 9.6 + 0.3, TEAL, y=170))
    if u > 6.0: P.update(arm=170, arm_l=-60, look=(40, 0), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, 0))
    if u < 3.0: P.update(laugh=True, arm=150, arm_l=-150); Kd.update(laugh=True, arm=170, arm_l=-170)
    if 13.0 < u:
        q = u - 13.8
        if q < 0: Dt.update(ant=1.0, arm=160, arm_l=-160)
        else: Dt.update(x=1100 + 1200 * ease(clamp(q / 1.2)), ant=1.0); sc.over.append(lambda img, d: ST.whoosh_lines(d, Dt["x"] - 170, Dt["feet"] - 150, 1, 3, 120))
        if 13.8 < u < 15.0: sc.word("ZOOM!", 1300, 420, 110, DRED, u - 13.8)
    if u > 14.4:
        P.update(x=PX + 1500 * ease(clamp((u - 14.4) / 2.0)), feet=hop(u, 9, 20), arm=170, arm_l=-170)
        Kd.update(x=BX + 1600 * ease(clamp((u - 14.6) / 2.0)), feet=hop(u, 9, 24), arm=170, arm_l=-170)
        sc.A["star"].update(x=620 + 1700 * ease(clamp((u - 14.8) / 2.0)))

# ---------------- chase through the park ----------------
WX = 1440
PXC, KXC = 720, 400
DUCK_U, LOOP_U, POND_U, SAND_U = 9.4, 21.0, 29.6, 36.0
PAPA_LAG = (WX - PXC) / SPEED
BR = 70
def chase_ball(u):
    x = WX + 30 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.5))
    return x
def ball_ride(sc, bx, t, u, z=3):
    spin = u * 9
    sc.back.append(lambda img, d: (ball(d, bx, FL - BR, BR), d.arc([bx - BR + 12, FL - 2 * BR + 12, bx + BR - 12, FL - 12], math.degrees(spin), math.degrees(spin) + 70, fill=(190, 195, 205), width=6)))
    sc.actor("frog", "frog", bx, FL - 2 * BR + 10 - abs(math.sin(u * 5)) * 20, FS, z=z, noshadow=True, rot=12 * math.sin(u * 6))
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=150 + 25 * math.sin(u * 9), arm_l=-150 + 25 * math.sin(u * 9), brows=1, look=(30, -6), tilt=5 * math.sin(u * 9)); p.update(kw)
    return sc.actor("papa", "papa", PXC, hop(u, 9, 22), PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=150 + 25 * math.sin(u * 9 + 1), arm_l=-150 + 25 * math.sin(u * 9 + 1), look=(30, -10)); k.update(kw)
    return sc.actor("kid", "kid", KXC, hop(u + 0.2, 9, 26), KS, **k)
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
OBJ = [("castle", gx(DUCK_U)), ("loop", gx(LOOP_U) ), ("pond", gx(POND_U) + 380), ("sand", gx(SAND_U) + 300), ("tree", gx(42.0) + 300)]
def obstacles(sc, t):
    for kind, g in OBJ:
        x = g - sc.scroll
        if not (-900 < x < W + 900): continue
        if kind == "castle":
            sc.back.append(lambda img, d, x=x: castle(d, x, 905, 1.0, 1.0))
            sc.over.append(lambda img, d, x=x: (d.rectangle([x - 260, FL - 640, x + 260, FL - 560], fill=(200, 200, 215), outline=OUTL, width=5), [d.rectangle([x - 250 + 104 * k, FL - 680, x - 200 + 104 * k, FL - 640], fill=(200, 200, 215), outline=OUTL, width=4) for k in range(5)]))
        elif kind == "loop": sc.back.append(lambda img, d, x=x: loop(d, x, 1041, 2.1))
        elif kind == "pond": sc.back.append(lambda img, d, x=x: pond(d, x, 975, 560, t, pads=False))
        elif kind == "sand": sc.back.append(lambda img, d, x=x: sandtrap(d, x, 975, 480))
        else: sc.back.append(lambda img, d, x=x: tree(d, x, 880, True))
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    obstacles(sc, t)
    bx = chase_ball(u); ball_ride(sc, bx, t, u)
    P = papa_runner(sc, u, mouth=0.9 if u < 4 else None)
    if P.get("mouth") is None: P.pop("mouth", None)
    kid_runner(sc, u)
    # castle drawbridge: Papa ducks
    du = DUCK_U + PAPA_LAG
    if du - 0.4 < u < du + 1.0:
        q = (u - du + 0.4) / 1.4; P.update(feet=FL, tilt=0, arm=170, arm_l=-170, look=(30, 30), brows=1, mouth=0.8)
        P["feet"] = FL + 160 * math.sin(math.pi * q); P["noshadow"] = True
        if u > du: sc.word("DUCK!", PXC + 60, 300, 120, ORANGE, u - du)
    # loop-the-loop: Papa runs around the loop
    lu = LOOP_U + PAPA_LAG
    if lu < u < lu + 1.6:
        q = (u - lu) / 1.6; a_ = math.pi / 2 + q * 2 * math.pi; cx, cy = PXC - SPEED * (u - lu), 600
        P.update(cy=cy + 150 * math.sin(a_), rot=-math.degrees(q * 2 * math.pi) if 0.02 < q < 0.98 else 0.0, noshadow=True)
        P["x"] = cx - 150 * math.cos(a_); P["feet"] = P["cy"] + 330
        if abs(P["rot"]) < 0.6: P["feet"] = FL; P.pop("cy", None); P["rot"] = 0.0
        if u - lu < 1.4: sc.word("LOOP-THE-LOOP!", PXC, 160, 100, ORANGE, u - lu)
    if lu + 1.6 < u < lu + 3.6: P["x"] = PXC - SPEED * 1.6 * (1 - ease((u - lu - 1.6) / 2.0))
    if lu + 1.6 < u < lu + 4.0:
        hx, hy = papa_top(P); sc.over.append(lambda img, d: ST.dizzy(d, hx, hy + 20, t, 110, 3))
    # pond lily pads: hop hop hop
    pu = POND_U + PAPA_LAG
    if pu < u < pu + 1.8:
        q = (u - pu) % 0.6 / 0.6; P.update(feet=FL - 160 * math.sin(math.pi * q), arm=170, arm_l=-170, noshadow=True)
        sc.word("HOP!", PXC, 280, 110, GREEN, (u - pu) % 0.6)
        xx = PXC
        sc.mid.append(lambda img, d: lily(d, xx, FL + 6, 1.3))
    ku = POND_U + (WX - KXC) / SPEED
    if ku < u < ku + 1.8: sc.A["kid"].update(feet=FL - 130 * math.sin(math.pi * ((u - ku) % 0.6 / 0.6)), noshadow=True)
    # sand trap: s-l-o-w
    su = SAND_U + PAPA_LAG
    if su < u < su + 3.0:
        P.update(tilt=18, feet=FL + 30, arm=120, arm_l=-170, brows=2, mouth=0.6)
        sc.over.append(lambda img, d: [d.ellipse([PXC - 140 + 90 * k + 10 * math.sin(u * 7 + k) - 14, FL - 20 - 40 * abs(math.sin(u * 6 + k)) - 10, PXC - 140 + 90 * k + 10 * math.sin(u * 7 + k) + 14, FL - 20 - 40 * abs(math.sin(u * 6 + k)) + 10], fill=(240, 210, 140)) for k in range(4)])
        if u - su < 1.4: sc.word("S-L-O-W...", PXC + 400, 560, 100, (200, 150, 60), u - su)
    if P.get("mouth") is None: P.pop("mouth", None)
    # Dottie: too slow
    dx, df = bx - 150 + 30 * math.sin(u * 2), FL - 440 + 30 * math.sin(u * 3)
    dkw = dict(arm=150, arm_l=-150, look=(20, 20), ant=1.0)
    if 39.6 < u < 43.6:
        q = u - 39.6
        if q < 1.0: dx, df = arc((bx - 150, FL - 440), (bx + 60, FL - 200), q, 60)
        elif q < 2.4: dx, df = bx + 60 - 400 * (q - 1.0) / 1.4, FL - 200 - 200 * (q - 1.0) / 1.4; dkw.update(brows=1, tilt=-20, mouth=0.6)
        else: dx, df = bx - 340 + 190 * (q - 2.4) / 1.2, FL - 400 - 40 * (q - 2.4) / 1.2
        if 1.0 < q < 2.2: sc.word("TOO FAST!", bx, 560, 100, RED, q - 1.0)
    dot_at(sc, dx, df, z=4, **dkw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 160, 620, 1, 3, 120))
    if u < 3.0: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT BALL!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    obstacles(sc, t)
    ball_ride(sc, min(chase_ball(u + 2.0), WX + 300), t, u)
    papa_runner(sc, u); kid_runner(sc, u)
    dot_at(sc, 1100, 500 + 20 * math.sin(t * 3), arm=150, arm_l=-150)
    sc.veil = 0.55; sc.bubbles = False
    sc_img = []
    def icon(d, i, cx, cy, s):
        if i == 0: B.put(sc_img[0], "papa", 0.3 * s, cx, cy + 120 * s, arm=165, arm_l=-165)
        elif i == 1: S.dottie(sc_img[0], cx, cy + 120 * s, 0.26 * s, t, fly=1.0, arm=160, arm_l=-160, laugh=True)
        else: B.star(ImageDraw.Draw(sc_img[0]), cx, cy, 90 * s, YEL)
    def q(img, d):
        sc_img.clear(); sc_img.append(img)
        B.big_text(d, (W / 2, 120), "Who can stop the ball?", 100, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Papa"), ("B", "Dottie: pull the flag"), ("C", "Little Star")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "Let's see!", 120, GREEN, pop((u - 8.0) % 1, 0.25)))

# ---------------- land: Dottie pulls the flag, the ball drops in, Froggy pops out ----------------
PULL_U, DROP5_U = 4.4, 5.4
H5X = 1300
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "green5"
    bx = -200 + (H5X + 200) * clamp(u / DROP5_U) ** 0.9 if u < DROP5_U else H5X
    fl_up = clamp((u - PULL_U) / 0.6)
    sc.back.append(lambda img, d: (tree(d, 300, 760, True, 0.0, 0.6), sign(d, 1700, 560, 5, RC[4], 0.8)))
    sc.under.append(lambda img, d: cup(d, H5X, 965, u < PULL_U + 0.6, t, flag_dy=-300 * fl_up))
    if u < DROP5_U:
        spin = u * 9; sc.under.append(lambda img, d: (ball(d, bx, FL - BR, BR), d.arc([bx - BR + 12, FL - 2 * BR + 12, bx + BR - 12, FL - 12], math.degrees(spin), math.degrees(spin) + 70, fill=(190, 195, 205), width=6)))
        sc.actor("frog", "frog", bx, FL - 2 * BR + 10, FS, z=3, noshadow=True, rot=12 * math.sin(u * 6))
    else:
        q = u - DROP5_U
        if q < 0.8: sc.actor("frog", "frog", H5X, FL - 140 * (1 - q / 0.8) + 30, FS, z=1, noshadow=True); sc.word("PLINK!", H5X, 560, 120, GREEN, q)
        elif q < 1.6: fx, fy = arc((H5X, 990), (H5X - 300, FL), (q - 0.8) / 0.8, 380); sc.actor("frog", "frog", fx, fy, FS, z=4, noshadow=True, rot=360 * (q - 0.8) / 0.8)
        else: sc.actor("frog", "frog", H5X - 300, FL + 5 - (abs(math.sin((q - 1.6) * 5)) * 60 if q < 6 else 0), FS, z=4)
        if 0.8 < q < 2.2: sc.word("HOLE IN ONE!", W / 2, 230, 130, ORANGE, q - 0.8)
    # Dottie
    if u < 3.0: Dt = dot_at(sc, 1500, FL - 500 + 20 * math.sin(t * 3), ant=1.0, arm=150, arm_l=-150 if u > 1.0 else -30, look=(-30, 20), brows=1)
    elif u < PULL_U:
        q = (u - 3.0) / (PULL_U - 3.0); x, f = arc((1500, FL - 500), (H5X + 40, 965 - 300), q, 80); Dt = dot_at(sc, x, f, arm=170, arm_l=-170, ant=1.0, z=6)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x + 170, f - 150, -1, 3, 120))
        if q < 0.8: sc.word("ZOOM!", 1100, 300, 120, DRED, u - 3.0)
    else:
        q = clamp((u - PULL_U) / 0.6); Dt = dot_at(sc, H5X + 40, 965 - 300 - 300 * q, z=6, arm=175, arm_l=-175, laugh=u > DROP5_U + 1.0, look=(-10, 30))
        if PULL_U < u < PULL_U + 1.0: sc.word("PULL!", H5X + 300, 300, 100, PURP, u - PULL_U)
        if u > PULL_U + 0.6:
            fx_, fy_ = H5X + 40, 965 - 600
            sc.over.append(lambda img, d: (d.line([(fx_, fy_ + 330), (fx_, fy_ + 30)], fill=(255, 255, 255), width=8), d.polygon([(fx_, fy_ + 30), (fx_ + 110, fy_ + 60 + 10 * math.sin(t * 5)), (fx_, fy_ + 96)], fill=RED, outline=OUTL)))
    pin = clamp((u - 0.6) / 2.6)
    sc.actor("papa", "papa", -200 + 700 * ease(pin), hop(u, 9, 22) if u < 3.2 else (hop(u, 6, 30) if 13.4 < u < 16 else FL), PS, z=2, mirror=True, arm=170, arm_l=-170 if u > DROP5_U else -40,
             brows=1 if u < DROP5_U else 0, laugh=u > 8.4, look=(30, -10))
    sc.actor("kid", "kid", -400 + 600 * ease(clamp((u - 0.8) / 2.6)), hop(u, 9, 26) if u < 3.4 else (hop(u, 7, 40) if 8.4 < u < 15.0 else FL), KS, z=3, mirror=True, arm=170, arm_l=-170 if u > DROP5_U else -40, laugh=u > 8.4, look=(30, -10))
    sc.actor("star", "star", 760 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 16.0: sc.over.append(lambda img, d: [heart(d, 1000 + 90 * k, 200 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 2.0: sc.ui.append(lambda img, d: S.banner(d, W, "GO, DOTTIE, GO!", u + 0.4, DRED, y=300))

# ---------------- final: Papa's windmill hole, the lesson way ----------------
FTAP_U, FIN_U = 7.2, 10.2
@v
def V_final(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Dt = sc.A["dottie"]; Kd = sc.A["kid"]
    ang = 1.2 * u
    sc.back.append(lambda img, d: windmill(d, WMX, 905, ang, 1.0))
    sc.under.append(lambda img, d: cup(d, HX + 120, 960, True, t))
    P.update(x=860, arm=150, arm_l=-60, look=(30, 10)); Kd.update(x=330)
    Dt.update(x=1680, feet=FL - 300 + 12 * math.sin(t * 3), look=(-20, 20))
    papa_club(sc, P, swing_pose(P, u, FTAP_U, False))
    if u < FTAP_U: bx = 960
    elif u < FIN_U: bx = 960 + (HX + 120 - 960) * ease(clamp((u - FTAP_U) / (FIN_U - FTAP_U)))
    else: bx = None
    if bx is not None: sc.under.append(lambda img, d: ball(d, bx, 955))
    if 3.0 < u < 5.4:
        sc.over.append(lambda img, d: [d.ellipse([1000 + 90 * k - 8, 840 - 8, 1000 + 90 * k + 8, 840 + 8], fill=(255, 255, 255), outline=OUTL, width=2) for k in range(9) if (u * 6 - k) % 9 > 0])
        sc.word("LOOK... AIM...", 1660, 520, 80, BLUE, u - 3.0)
    if 5.6 < u < FTAP_U: sc.word("WAIT...", 1660, 520, 90, PURP, u - 5.6)
    if FTAP_U < u < FTAP_U + 0.8: sc.word("tap!", 1000, 760, 80, ORANGE, u - FTAP_U)
    if FIN_U - 1.4 < u < FIN_U: sc.word("through the windmill!", WMX, 200, 70, TEAL, u - FIN_U + 1.4)
    if u > FIN_U:
        q = u - FIN_U
        sc.word("PLINK!", HX + 120, 560, 120, GREEN, q) if q < 1.4 else None
        sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 180, "HOLE IN ONE!", 150, pop(q - 0.3, 0.3)))
        sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, q % 2.5, 50, seed=3))
        P.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 40)); Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u + 0.3, 6, 40))
        Dt.update(laugh=True, arm=170, arm_l=-170)
        sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 5)) * 80)

MEDAL_T = (1.6, 2.6, 3.6, 4.6)
@v
def V_medals(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.under.append(lambda img, d: cup(d, HX + 120, 960, True, t))
    P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; Dt = sc.A["dottie"]
    P.update(x=860); Kd.update(x=420); F.update(x=1120); Dt.update(x=1420, feet=FL - 300)
    spots = [lambda: hand(Kd), lambda: (P["x"], B.head_y(PS, P["feet"]) + 210), lambda: (F["x"], F["feet"] - 70), lambda: (Dt["x"], Dt["feet"] - 120)]
    for k, st in enumerate(MEDAL_T):
        if u > st:
            if k == 0: x, y = Kd["x"], B.head_y(KS, Kd["feet"]) + 230
            else: x, y = spots[k]()
            kk = pop(u - st, 0.3)
            sc.over.append(lambda img, d, x=x, y=y, kk=kk: medal(d, x, y, kk * 0.9))
    if u > 5.0:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        Dt.update(laugh=True, arm=160, arm_l=-160)
    if u > 1.4 and u < 4.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 160), "GOLD STARS!", 120, GOLD, pop(u - 1.4, 0.3)))

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc)
    sc.back.append(lambda img, d: windmill(d, 1560, 905, t * 1.6, 0.8))
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 260), ("papa", 620)):
        a_ = sc.A[nm]; a_.update(x=x, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 40, laugh=True, tilt=8 * sw)
    sc.A["dottie"].update(x=1050 + 250 * math.sin(ph * math.pi / 8), feet=FL - 380 - 60 * abs(math.sin(ph * math.pi / 2)), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True, ant=1.0)
    sc.A["frog"].update(x=880, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=200)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 50, seed=int(t / 5)))
    sc.over.append(lambda img, d: [medal(d, *(lambda a_: (a_["x"], B.head_y(a_["s"], a_["feet"]) + (210 if a_["kind"] == "papa" else 230)))(sc.A[nm]), 0.8) for nm in ("kid", "papa")])
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "GOLF PARTY!", u + 0.4, PURP, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.back.append(lambda img, d: windmill(d, 1300, 905, t * 1.2, 0.8))
    sc.A["papa"].update(x=620); sc.A["kid"].update(x=260); sc.A["frog"].update(x=840)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["dottie"].update(x=1700, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Dottie will be back! Dot, dot, ZOOM!", 76, DRED, pop(u - 9.0, 0.3)))
    if 9.0 < u < 12.0: sc.A["dottie"].update(x=1700 + 150 * math.sin((u - 9.0) * 4), feet=dot_hover(t) - 150 * abs(math.sin((u - 9.0) * 2)), ant=1.0)

# ---------------- render ----------------
def bump(d, a, t):
    hx, hy = papa_top(a); d.ellipse([hx + 20, hy + 40, hx + 80, hy + 100], fill=(255, 160, 170), outline=OUTL, width=3)
def apple_hat(d, a, t):
    hx, hy = papa_top(a); apple(d, hx, hy + 30 + 4 * math.sin(t * 3), 34)
def lily_hat(d, a, t):
    hx, hy = papa_top(a); lily(d, hx, hy + 60, 1.4, 10 * math.sin(t * 2))
def drips(d, a, t):
    hx, hy = papa_top(a)
    for k in range(5):
        q = (t * 1.2 + k * 0.2) % 1.0; x = hx - 160 + 80 * k; y = hy + 150 + 400 * q
        d.ellipse([x - 7, y - 10, x + 7, y + 10], fill=(150, 210, 250), outline=(40, 110, 200), width=2)

def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = TL[beat] + u
    sc.bg = "park"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.bump = False; sc.applehat = False; sc.lilyhat = False; sc.wet = False; sc.fishout = False
    V[beat](sc)
    if sc.bg == "park": img = PARK.copy()
    elif sc.bg == "green5": img = GREEN5.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and not a.get("nodraw") and not a.get("noshadow"):
            ST.shadow(d, a, FL + 4, (70, 140, 70))
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.bump: bump(d, a, t)
            if sc.applehat: apple_hat(d, a, t)
            if sc.lilyhat: lily_hat(d, a, t)
            if sc.wet: drips(d, a, t)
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
                if a_ is None or a_.get("hide") or a_.get("nodraw"): continue
                if abs(a_.get("rot", 0.0)) > 0.5: hx, hy = a_["x"], a_.get("cy", a_["feet"] - 300) - 330
                else: hx, hy = ST.head_top(a_)
                hx, hy = cmap(hx, hy)
                if who == "papa" and (sc.applehat or sc.lilyhat): hy -= 70
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 1150, 480
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "WINDMILL PAPA!", RED)
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- covers ----------------
def _stick(img, L, x, feet, outline=14, rot=0.0, cy=None):
    if abs(rot) > 0.1: L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox()
    if bb: L = L.crop((0, bb[1], L.width, L.height))
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)) if cy is None else (int(x - L.width / 2), int(cy - L.height / 2))
    img.paste(W2, pos, W2); img.paste(L, pos, L)
def _glow_bg(c0, c1, cx, cy, ray=(255, 245, 210)):
    img = B.gradient(W, H, c0, c1).convert("RGB")
    rays = B.rays(W, H, (255, 255, 255), ray, 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 1100, cy - 900, cx + 1100, cy + 900], fill=140)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(160))); return img
def _grass(d, y):
    d.rectangle([0, y, W, H], fill=(110, 200, 100)); d.line([(0, y), (W, y)], fill=OUTL, width=5)

def thumb_a(path):
    """WINDMILL PAPA?! - Papa hanging on the spinning windmill blade, Dottie + Barsy laughing, golf balls flying."""
    img = _glow_bg((150, 210, 255), (235, 248, 255), 1050, 380); d = ImageDraw.Draw(img)
    _grass(d, 900)
    hx, hy = windmill(d, 940, 1120, -0.9, 1.25)
    a = -0.9; tx, ty = hx + math.cos(a) * 300 * 1.25, hy + math.sin(a) * 300 * 1.25
    L = B.char_layer("papa", 0.74, mirror=True, mouth=1.0, brows=1, arm=178, arm_l=-178)
    _stick(img, L, tx + 40, 0, 14, rot=-16, cy=ty + 320); d = ImageDraw.Draw(img)
    for k in range(3): d.arc([tx - 140 - 40 * k, ty + 120 - 40 * k, tx + 260 + 40 * k, ty + 640 + 40 * k], -60, 20, fill=(255, 255, 255), width=12)
    for k in range(4):
        q = k / 3; x, y = 520 + 380 * q, 230 + 80 * math.sin(k * 2); ball(d, x, y, 34)
        d.line([(x - 70, y + 10), (x - 40, y + 4)], fill=(255, 255, 255), width=6)
    for k in range(3): d.arc([1080 - 560 - 30 * k, hy - 560 - 30 * k, 1080 + 560 + 30 * k, hy + 560 + 30 * k], 200 + 40 * k, 250 + 40 * k, fill=(255, 255, 255), width=10)
    S.dottie_sticker(img, 0.5, 1800, 960, 14, fly=1.0, laugh=True, arm=165, arm_l=-165, ant=1.0, tilt=-10); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["WINDMILL", "PAPA?!"], 430, 30, [130, 175], [(255, 255, 255), RED])
    B.bubble(d, 1690, 90, "WHEEE!", ORANGE, 1.2)
    return S.thumb_save(img, path)

def thumb_b(path):
    """APPLE PAPA! - apples raining on Papa under the tree, his club stuck in the branches."""
    img = _glow_bg((255, 225, 170), (255, 248, 225), 960, 420, (255, 235, 180)); d = ImageDraw.Draw(img)
    _grass(d, 920)
    tree(d, 1000, 1000, False, 0.0, 1.6)
    club(d, 1150, 180, 0.9, 1.4)
    P = dict(x=960, feet=1180, s=0.95, mirror=True)
    _stick(img, B.char_layer("papa", 0.95, mirror=True, mouth=1.0, brows=1, arm=172, arm_l=-172), 960, 1180, 14); d = ImageDraw.Draw(img)
    hx, hy = papa_top(P)
    apple(d, hx, hy + 30, 50)
    for k, (x, y) in enumerate(((620, 300), (760, 200), (1220, 260), (1360, 380), (700, 520), (1260, 520), (900, 120))): apple(d, x, y, 42)
    S.dottie_sticker(img, 0.56, 1650, 1000, 14, fly=1.0, laugh=True, arm=165, arm_l=-165); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["APPLE", "PAPA?!"], 400, 30, [150, 175], [(255, 255, 255), RED])
    B.bubble(d, 1690, 90, "BONK!", RED, 1.3)
    return S.thumb_save(img, path)

def thumb_c(path):
    """HOLE IN ONE?! - Froggy riding the giant golf ball, Dottie pulling the flag, everyone chasing."""
    img = _glow_bg((150, 220, 160), (235, 255, 235), 1100, 500, (255, 255, 210)); d = ImageDraw.Draw(img)
    _grass(d, 880); lane(d, -60, W + 60, 900, 1060)
    cup(d, 1450, 990, True, 0.3, 1.6, -260)
    ball(d, 1050, 860, 130)
    K.frog(img, 1050, 760, 0.9, 10); d = ImageDraw.Draw(img)
    S.dottie_sticker(img, 0.5, 1560, 560, 12, fly=1.0, laugh=True, arm=175, arm_l=-175, ant=1.0); d = ImageDraw.Draw(img)
    for k in range(3): d.line([(820 - 60 * k, 780 + 50 * k), (700 - 60 * k, 780 + 50 * k)], fill=(255, 255, 255), width=10)
    _stick(img, B.char_layer("papa", 0.7, mirror=True, mouth=1.0, brows=1, arm=175, arm_l=-175), 520, 1130, 12, rot=8); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.5, mirror=True, laugh=True, arm=170, arm_l=-170), 200, 1110, 12); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["FROGGY", "RIDE?!"], 400, 30, [140, 175], [(255, 255, 255), GREEN])
    B.bubble(d, 1690, 90, "PLINK!", GREEN, 1.2)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_a(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_mini_golf_mix_up", (W, H))
