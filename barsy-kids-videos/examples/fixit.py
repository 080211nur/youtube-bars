"""Papa's Fix-It Mix-Up! - 16:9 story cartoon, ~8 min (2026-12-25, second long video of the day: Poppy the Llama is
back, Ellie the Elephant visits).
Setting: HOME a cozy family room + kitchen (a squeaky door on the left, a crooked picture on the wall, a shelf with a
vase / clock / plant, a wobbly chair, a kitchen sink with a leaky faucet on the right, a robot vacuum), a scrolling
HALLWAY for the chase.
Story: so many broken things! PLAN door / chair / picture / faucet = ALL FIXED! -> ding-dong: Poppy and Ellie bring a
toolbox -> SONG 1 "Fix It Up!" -> count 5 tools -> TRY 1 the squeaky door... WHAM = PANCAKE PAPA (Froggy pumps him back
up, POP!) -> TRY 2 books under the wobbly chair... CRASH = BOOK TOWER PAPA -> call & response TAP! TWIST! FIX! -> which
box is Froggy in? -> TRY 3 the crooked picture: the hammer bounces, the frame lands around his face = PICTURE PAPA
(hook), the shelf tips, Poppy's FLUFF POWER cushion catches the vase, clock and plant -> sub BONK -> TRY 4 the leaky
faucet: the wrench, WHOOSH = FOUNTAIN PAPA -> sad -> Poppy: the right TOOL / read the STEPS / GENTLE taps / TOGETHER ->
SONG 2 "Ten Little Screws" -> TWIST Froggy rides the robot vacuum out of the room -> CHASE down the hallway (blocks
HOP, table DUCK, wet mat SLIDE, laundry pile = SOCK PAPA) -> QUIZ "Which tool turns a screw?" -> Poppy's fluff cushion
stops the vacuum -> everything fixed, check, check, check! Ellie comes back -> fix-it dance -> reprise party -> outro.
Hook (first 5 s): PICTURE PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
BX, KS = 520, 0.62
FX, FS = 680, 0.5
YX, YS = 1420, 0.36            # Poppy
EX, ES = 1500, 0.5             # Ellie
DX0, DX1, DTOP = 80, 330, FL - 560          # door
PICX, PICY = 780, 300          # the crooked picture
SHX, SHY = 1180, 330           # shelf with knick-knacks
CHX = 1180                     # the wobbly chair
FAUX, CTOP = 1700, FL - 330    # faucet + counter top
SHADOW = (150, 110, 70)

mel = S.mel
SONG1 = [
    mel("Tap, tap, tap, the ham ~mer goes,", "G4 G4 G4 B4 D5 D5 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Fix the door from top to toes!", "C5 C5 B4 A4 B4 A4 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Twist the screw and turn it right,", "D5 D5 E5 D5 C5 B4 A4", ".5 .5 .5 .5 1 1 4"),
    mel("Make it strong and hold it tight!", "B4 C5 D5 E5 D5 B4 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Pop ~py hums a help ~ing song,", "G5 E5 D5 B4 C5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("We will fix it all day long!", "E5 D5 C5 B4 A4 B4 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Fix it up, fix it up, yay,", "D5 E5 D5 D5 E5 D5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("We can fix it all to ~day!", "G5 F#5 E5 D5 A4 B4 G4", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, lit ~tle screws go round,", "C5 C5 G5 E5 F5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, twist ~ing, hear the sound!", "D5 D5 A5 F5 G5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, tight ~en, nice and snug,", "E5 E5 B5 G5 A5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Pop ~py gives the chair a hug!", "F5 A5 C6 A5 G5 E5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, they spin and spin,", "C6 C6 A5 F5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, now they're all in!", "D5 E5 F5 G5 A5 B5 C6", ".5 .5 .5 .5 1 1 4"),
    mel("Ten small screws, now count with me,", "C6 A5 F5 A5 G5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Fix ~ing friends, the best to be!", "E5 F5 G5 C6 B5 D6 C6", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Fix ~ing fun with Pop ~py, yay!", "B4 C5 D5 B4 A4 B4 G4", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 112, 110, 120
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
TAP3, BOUNCE3, FALL3, FRAME3, TIP3, POOF3, CATCH3 = 1.2, 3.0, 4.2, 4.9, 8.0, 8.8, 9.6     # try3 (picture)
HOOK_BEAT, HOOK_U = "try3", 6.4
HOOK_WORD, HOOK_COL, HOOK_CX, HOOK_CY, HOOK_RW = "PICTURE PAPA!", ORANGE, 780, 520, "Earlier that morning..."
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Papa, the door squeaks!"), ("open", 3.4, "kid", "And the chair wobbles!"), ("open", 6.0, "papa", "No problem!"),
    ("open", 8.8, "papa", "Papa can fix it ALL!"),
    ("plan", 0.6, "papa", "Door, chair, picture..."), ("plan", 4.4, "kid", "...and the drippy faucet!"), ("plan", 8.4, "star", "Fix them all!"),
    ("meet", 0.4, "kid", "Someone's at the door!"), ("meet", 2.8, "papa", "Who's there?"), ("meet", 5.8, "poppy", "Hum-hum... FLUFF POWER!"),
    ("meet", 8.6, "kid", "Poppy! Ellie!"), ("meet", 10.6, "ellie", "We brought a toolbox!"), ("meet", 13.0, "poppy", "Let's fix things!"),
    ("meet", 15.2, "ellie", "See you later!"),
    ("count", 0.6, "poppy", "Let's count the tools!"), ("count", 9.0, "kid", "FIVE tools!"),
    ("try1", 0.6, "papa", "First, the squeaky door!"), ("try1", 2.4, "kid", "Squeak, squeak!"), ("try1", 7.4, "papa", "I'm flat as a pancake!"),
    ("try1", 10.0, "poppy", "A PANCAKE PAPA!"), ("try1", 12.0, "frog", "Ribbit! Pump, pump!"), ("try1", 15.4, "papa", "Thank you, Froggy!"),
    ("try1", 17.8, "kid", "Silly door!"),
    ("try2", 0.6, "papa", "Now, the wobbly chair!"), ("try2", 3.2, "papa", "Books will fix it!"), ("try2", 5.6, "kid", "Papa, it's wobbly!"),
    ("try2", 10.2, "poppy", "A BOOK TOWER PAPA!"), ("try2", 13.2, "frog", "Ribbit! I'm on top!"), ("try2", 16.4, "kid", "Careful, Papa!"),
    ("callresp", 0.6, "poppy", "Say it with us!"), ("callresp", 4.6, "poppy", "Now TWIST!"), ("callresp", 8.6, "kid", "And... FIX!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "poppy", "In a box!"), ("froggy", 7.0, "poppy", "Which box is Froggy?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Surprise!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.2, "papa", "Now, the crooked picture!"), ("try3", 6.8, "papa", "Say cheese!"), ("try3", 8.6, "kid", "The shelf!"),
    ("try3", 10.0, "poppy", "Hum-hum... FLUFF POWER!"), ("try3", 13.4, "kid", "Poppy saved the vase!"), ("try3", 16.8, "papa", "I'm a work of art!"),
    ("try4", 0.4, "papa", "Last, the leaky faucet!"), ("try4", 2.6, "papa", "Crank, crank!"), ("try4", 8.4, "kid", "Papa! Hold on!"),
    ("try4", 10.6, "poppy", "A FOUNTAIN PAPA!"), ("try4", 15.6, "papa", "I'm all wet!"),
    ("sad", 1.0, "papa", "Fixing is too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "poppy", "I know fix-it tricks!"), ("lesson", 3.6, "poppy", "The right tool..."), ("lesson", 7.2, "poppy", "...and gentle taps!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "poppy", "Let's count screws!"),
    ("twist", 0.6, "kid", "Look! Froggy!"), ("twist", 2.6, "frog", "Ribbit! Beep beep!"), ("twist", 5.6, "kid", "The vacuum is going!"),
    ("twist", 8.6, "papa", "Come back, Froggy!"), ("twist", 11.6, "poppy", "Follow that vacuum!"), ("twist", 13.8, "poppy", "Hum-hum... GO!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "poppy", "Blocks! HOP!"), ("chase", 12.4, "kid", "A table!"),
    ("chase", 16.6, "poppy", "DUCK!"), ("chase", 22.0, "kid", "A wet mat!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "poppy", "Laundry! Look out!"), ("chase", 36.6, "papa", "Sock hat!"), ("chase", 40.4, "kid", "It's turning back!"),
    ("land", 0.8, "kid", "It's coming!"), ("land", 3.0, "poppy", "FLUFF POWER!"), ("land", 7.4, "kid", "It stopped!"),
    ("land", 10.8, "papa", "Hooray for Poppy!"), ("land", 14.2, "kid", "The fluffiest!"),
    ("final", 0.6, "poppy", "Now, fix it together!"), ("final", 3.6, "kid", "No more squeak!"), ("final", 7.0, "papa", "Straight picture!"),
    ("final", 11.0, "ellie", "Wow! Everything is fixed!"), ("final", 13.6, "kid", "Ellie is back!"), ("final", 16.0, "poppy", "Party time!"),
    ("dance", 1.8, "poppy", "Fix-it dance!"), ("dance", 5.0, "kid", "Tap, tap!"), ("dance", 9.2, "papa", "Twist, twist!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def door(d, k=0.0, t=0.0):
    """k 0 = closed; k 1 = swung wide open toward the camera (a huge panel on the left)."""
    d.rectangle([DX0 - 24, DTOP - 24, DX1 + 24, FL], fill=(170, 110, 70), outline=OUTL, width=6)
    d.rectangle([DX0, DTOP, DX1, FL], fill=(110, 80, 60))
    if k < 0.02:
        d.rectangle([DX0, DTOP, DX1, FL], fill=(205, 140, 85), outline=OUTL, width=6)
        for (a0, b0) in ((DTOP + 40, DTOP + 240), (DTOP + 300, FL - 40)): d.rounded_rectangle([DX0 + 30, a0, DX1 - 30, b0], radius=14, outline=(160, 100, 60), width=6)
        d.ellipse([DX1 - 52, DTOP + 280, DX1 - 24, DTOP + 308], fill=YEL, outline=OUTL, width=3)
        return
    fx = DX1 + (560 * math.sin(math.pi / 2 * k)); grow = 160 * k
    pts = [(DX0, DTOP), (fx, DTOP - grow), (fx, FL + grow * 0.6), (DX0, FL)]
    d.polygon(pts, fill=(205, 140, 85)); d.line(pts + pts[:1], fill=OUTL, width=7)
    d.ellipse([fx - 50, (DTOP + FL) / 2 - 30, fx - 20, (DTOP + FL) / 2], fill=YEL, outline=OUTL, width=3)
def picture(d, x, y, rot=0.0, s=1.0):
    w, h = 170 * s, 130 * s; ca, sa = math.cos(rot), math.sin(rot)
    def R(px, py): return (x + px * ca - py * sa, y + px * sa + py * ca)
    d.polygon([R(-w, -h), R(w, -h), R(w, h), R(-w, h)], fill=(230, 170, 60), outline=OUTL)
    d.polygon([R(-w + 26 * s, -h + 26 * s), R(w - 26 * s, -h + 26 * s), R(w - 26 * s, h - 26 * s), R(-w + 26 * s, h - 26 * s)], fill=(170, 220, 255))
    d.polygon([R(-w + 26 * s, h - 26 * s), R(-w * 0.4, -h * 0.1), R(0, h * 0.3), R(w * 0.4, -h * 0.3), R(w - 26 * s, h - 26 * s)], fill=(110, 190, 110))
    c = R(w * 0.45, -h * 0.45); d.ellipse([c[0] - 22 * s, c[1] - 22 * s, c[0] + 22 * s, c[1] + 22 * s], fill=YEL)
    d.polygon([R(-w, -h), R(w, -h), R(w, h), R(-w, h)], outline=OUTL, width=max(3, int(6 * s)))
def nail(d, x, y): d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(150, 150, 165), outline=OUTL, width=3)
def shelf(d, tilt=0.0, items=True):
    ca, sa = math.cos(tilt), math.sin(tilt)
    def R(px, py): return (SHX + px * ca - py * sa, SHY + px * sa + py * ca)
    d.polygon([R(-240, 0), R(240, 0), R(240, 22), R(-240, 22)], fill=(170, 110, 70), outline=OUTL)
    for sx in (-180, 180): d.polygon([R(sx - 10, 22), R(sx + 10, 22), R(sx, 70)], fill=(140, 90, 55), outline=OUTL)
    if items:
        for k, px in enumerate((-150, 0, 150)): knick(d, k, *R(px, 0), 1.0)
def knick(d, k, x, y, s=1.0, rot=0.0):
    if k == 0:                                     # vase
        d.polygon([(x - 34 * s, y), (x - 46 * s, y - 60 * s), (x - 20 * s, y - 110 * s), (x + 20 * s, y - 110 * s), (x + 46 * s, y - 60 * s), (x + 34 * s, y)], fill=(90, 170, 240), outline=OUTL)
        for j in range(3): d.ellipse([x - 40 * s + 28 * j * s - 8 * s, y - 130 * s - 8 * s, x - 40 * s + 28 * j * s + 8 * s, y - 130 * s + 8 * s], fill=[RED, YEL, PINK][j], outline=OUTL)
        d.line([(x, y - 110 * s), (x - 30 * s, y - 128 * s)], fill=GREEN, width=3); d.line([(x, y - 110 * s), (x + 30 * s, y - 128 * s)], fill=GREEN, width=3)
    elif k == 1:                                   # clock
        d.ellipse([x - 52 * s, y - 108 * s, x + 52 * s, y - 4 * s], fill=YEL, outline=OUTL, width=max(2, int(5 * s)))
        d.ellipse([x - 38 * s, y - 94 * s, x + 38 * s, y - 18 * s], fill=(255, 255, 255))
        d.line([(x, y - 56 * s), (x, y - 84 * s)], fill=OUTL, width=4); d.line([(x, y - 56 * s), (x + 20 * s, y - 50 * s)], fill=OUTL, width=4)
    else:                                          # potted plant
        d.polygon([(x - 34 * s, y - 60 * s), (x + 34 * s, y - 60 * s), (x + 24 * s, y), (x - 24 * s, y)], fill=(215, 110, 60), outline=OUTL)
        for j in range(5): a = math.pi * (0.15 + 0.175 * j); d.ellipse([x + 60 * s * math.cos(a) - 20 * s, y - 70 * s - 60 * s * math.sin(a) - 12 * s, x + 60 * s * math.cos(a) + 20 * s, y - 70 * s - 60 * s * math.sin(a) + 12 * s], fill=(70, 170, 80), outline=OUTL, width=3)
def chair(d, x, base, tilt=0.0, short=True, s=1.0):
    ca, sa = math.cos(tilt), math.sin(tilt)
    def R(px, py): return (x + (px * ca - py * sa) * s, base + (px * sa + py * ca) * s)
    col = (225, 75, 75)
    for lx in (-110, 110):
        yy = -10 if (short and lx > 0) else 0
        d.polygon([R(lx - 14, -260), R(lx + 14, -260), R(lx + 14, yy), R(lx - 14, yy)], fill=(160, 100, 60), outline=OUTL)
    d.polygon([R(-140, -290), R(140, -290), R(140, -250), R(-140, -250)], fill=col, outline=OUTL)
    d.polygon([R(-130, -290), R(-104, -290), R(-104, -560), R(-130, -560)], fill=(160, 100, 60), outline=OUTL)
    d.polygon([R(104, -290), R(130, -290), R(130, -560), R(104, -560)], fill=(160, 100, 60), outline=OUTL)
    d.polygon([R(-130, -560), R(130, -560), R(130, -470), R(-130, -470)], fill=col, outline=OUTL)
def book(d, x, y, col, s=1.0, rot=0.0):
    w, h = 90 * s, 22 * s; ca, sa = math.cos(rot), math.sin(rot)
    pts = [(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in ((-w, -h), (w, -h), (w, h), (-w, h))]
    d.polygon(pts, fill=col, outline=OUTL); d.line([pts[1], pts[2]], fill=(255, 255, 255), width=max(2, int(5 * s)))
BOOKC = [RED, BLUE, YEL, GREEN, PURP, ORANGE, TEAL, PINK]
def toolbox(d, x, base, s=1.0, open_=0.0):
    d.rounded_rectangle([x - 150 * s, base - 120 * s, x + 150 * s, base], radius=int(16 * s), fill=RED, outline=OUTL, width=max(3, int(6 * s)))
    d.arc([x - 70 * s, base - 190 * s, x + 70 * s, base - 70 * s], 180, 360, fill=OUTL, width=max(4, int(14 * s)))
    d.rectangle([x - 150 * s, base - 120 * s, x + 150 * s, base - 96 * s], fill=(200, 40, 40), outline=OUTL, width=max(2, int(4 * s)))
def tool(d, k, x, y, s=1.0):
    if k == 0:   # hammer
        d.rectangle([x - 8 * s, y - 40 * s, x + 8 * s, y + 60 * s], fill=(190, 130, 70), outline=OUTL, width=3)
        d.rounded_rectangle([x - 46 * s, y - 64 * s, x + 46 * s, y - 32 * s], radius=int(8 * s), fill=(150, 150, 170), outline=OUTL, width=3)
    elif k == 1:  # wrench
        d.rectangle([x - 9 * s, y - 30 * s, x + 9 * s, y + 60 * s], fill=(150, 150, 170), outline=OUTL, width=3)
        d.ellipse([x - 32 * s, y - 76 * s, x + 32 * s, y - 16 * s], fill=(150, 150, 170), outline=OUTL, width=3)
        d.rectangle([x - 12 * s, y - 80 * s, x + 12 * s, y - 46 * s], fill=(255, 250, 240))
    elif k == 2:  # screwdriver
        d.rounded_rectangle([x - 18 * s, y + 6 * s, x + 18 * s, y + 66 * s], radius=int(10 * s), fill=YEL, outline=OUTL, width=3)
        d.rectangle([x - 6 * s, y - 64 * s, x + 6 * s, y + 6 * s], fill=(150, 150, 170), outline=OUTL, width=3)
    elif k == 3:  # tape measure
        d.rounded_rectangle([x - 44 * s, y - 40 * s, x + 44 * s, y + 40 * s], radius=int(16 * s), fill=YEL, outline=OUTL, width=3)
        d.ellipse([x - 20 * s, y - 20 * s, x + 20 * s, y + 20 * s], fill=(80, 80, 90))
    else:         # paint brush
        d.rectangle([x - 7 * s, y - 10 * s, x + 7 * s, y + 66 * s], fill=(190, 130, 70), outline=OUTL, width=3)
        d.rectangle([x - 24 * s, y - 40 * s, x + 24 * s, y - 10 * s], fill=(150, 150, 170), outline=OUTL, width=3)
        d.polygon([(x - 24 * s, y - 40 * s), (x + 24 * s, y - 40 * s), (x + 18 * s, y - 70 * s), (x - 18 * s, y - 70 * s)], fill=BLUE, outline=OUTL)
def vacuum(d, x, base, s=1.0, t=0.0, on=False):
    d.ellipse([x - 120 * s, base - 70 * s, x + 120 * s, base + 6 * s], fill=(70, 75, 95), outline=OUTL, width=max(3, int(6 * s)))
    d.ellipse([x - 120 * s, base - 82 * s, x + 120 * s, base - 22 * s], fill=(140, 150, 175), outline=OUTL, width=max(3, int(6 * s)))
    d.ellipse([x - 26 * s, base - 64 * s, x + 26 * s, base - 40 * s], fill=GREEN if on else RED, outline=OUTL, width=3)
    if on:
        for k in range(3): d.line([(x - 130 * s - 30 * k * s, base - 40 * s + 12 * k), (x - 160 * s - 30 * k * s, base - 40 * s + 12 * k)], fill=(255, 255, 255), width=5)
def water_col(d, x, y0, y1, t):
    w = 70 + 8 * math.sin(t * 20)
    d.polygon([(x - w * 0.6, y0), (x - w, y1 + 20), (x + w, y1 + 20), (x + w * 0.6, y0)], fill=(110, 190, 250), outline=OUTL)
    for k in range(4): xx = x - 40 + 26 * k; d.line([(xx, y0 - 10), (xx + 6 * math.sin(t * 9 + k), y1 + 30)], fill=(220, 245, 255), width=6)
    for k in range(9):
        a = math.pi * (k / 8); d.ellipse([x + 120 * math.cos(a) - 14, y1 + 10 - 50 * math.sin(a) + 10 * math.sin(t * 12 + k) - 14, x + 120 * math.cos(a) + 14, y1 + 10 - 50 * math.sin(a) + 10 * math.sin(t * 12 + k) + 14], fill=(150, 210, 255), outline=OUTL, width=3)
def puddle(d, x, w=300):
    d.ellipse([x - w, FL - 18, x + w, FL + 30], fill=(140, 200, 250), outline=OUTL, width=4)
    d.ellipse([x - w * 0.5, FL - 8, x - w * 0.2, FL + 6], fill=(220, 245, 255))
def flat_papa(img, x, feet, wk, **kw):
    L = B.char_layer("papa", PS, mirror=True, **kw); L = L.resize((max(6, int(L.width * wk)), L.height), Image.BICUBIC)
    TY._stick(img, L, x, feet, 1)
def frame_on(d, a, t):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]) + 10
    w, h = 330 * s, 290 * s
    d.rectangle([x - w, hy - h, x + w, hy + h], outline=OUTL, width=int(70 * s) + 10)
    d.rectangle([x - w, hy - h, x + w, hy + h], outline=(230, 170, 60), width=int(70 * s))
    d.rectangle([x - w + 30 * s, hy - h + 30 * s, x + w - 30 * s, hy + h - 30 * s], outline=OUTL, width=4)
def books_on(d, a, t, n, sway=0.0):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 250 * s
    for j in range(n):
        off = sway * (j ** 1.3) * 9 * math.sin(t * 3); book(d, x + off, top - 40 * j, BOOKC[j % 8], 1.0, sway * 0.03 * j * math.sin(t * 3))
def socks_on(d, a, t):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 240 * s
    for j, (dx, col) in enumerate(((-80, RED), (0, BLUE), (80, YEL), (-30, GREEN), (40, PINK))):
        yy = top - (20 if j > 2 else 0); d.rounded_rectangle([x + dx - 26, yy - 20, x + dx + 26, yy + 70 + 6 * math.sin(t * 4 + j)], radius=20, fill=col, outline=OUTL, width=4)
        d.rectangle([x + dx - 26, yy - 20, x + dx + 26, yy], fill=(255, 255, 255), outline=OUTL, width=3)
def drips(d, a, t):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    for k in range(7):
        ph = (t * 1.3 + k * 0.37) % 1.0; dx = -220 + 70 * k; yy = hy - 120 + ph * 520
        d.ellipse([x + dx - 9, yy - 14, x + dx + 9, yy + 10], fill=(120, 200, 255), outline=OUTL, width=2)

# ---------------- backgrounds ----------------
def make_room():
    img = Image.new("RGB", (W, H), (255, 236, 205)); d = ImageDraw.Draw(img)
    for x in range(0, 1420, 80): d.rectangle([x, 0, x + 40, FL - 120], fill=(255, 226, 190))
    d.rectangle([1420, 0, W, FL - 120], fill=(205, 235, 225))
    for y in range(40, CTOP - 40, 60):
        for x in range(1440 + (30 if (y // 60) % 2 else 0), W, 60): d.rectangle([x, y, x + 56, y + 56], outline=(185, 220, 210), width=3)
    d.rectangle([1400, 0, 1440, FL - 120], fill=(200, 140, 90), outline=OUTL, width=5)
    d.rectangle([0, FL - 140, W, FL - 120], fill=(200, 140, 90), outline=OUTL, width=4)
    d.rectangle([0, FL - 120, W, H], fill=(220, 165, 110))
    for y in range(FL - 120, H, 46): d.line([(0, y), (W, y)], fill=(195, 140, 90), width=4)
    d.ellipse([420, FL - 10, 1100, FL + 90], fill=(120, 190, 230), outline=OUTL, width=5)
    # window over the sink
    d.rectangle([1530, 120, 1870, 380], fill=(150, 205, 255), outline=OUTL, width=10); d.line([(1700, 120), (1700, 380)], fill=OUTL, width=8)
    K.cloud(d, 1620, 200, 0.3); d.rectangle([1530, 330, 1870, 380], fill=(110, 190, 100)); d.rectangle([1530, 120, 1870, 380], outline=OUTL, width=10)
    # counter + sink cupboard
    d.rectangle([1460, CTOP, W, FL - 120], fill=(240, 200, 150), outline=OUTL, width=6)
    for x in range(1470, W, 150): d.rectangle([x + 10, CTOP + 40, x + 140, FL - 140], outline=OUTL, width=4); d.ellipse([x + 66, CTOP + 70, x + 84, CTOP + 88], fill=OUTL)
    d.rectangle([1450, CTOP - 26, W, CTOP + 4], fill=(250, 250, 252), outline=OUTL, width=6)
    d.rounded_rectangle([FAUX - 130, CTOP - 26, FAUX + 130, CTOP + 10], radius=10, fill=(200, 210, 225), outline=OUTL, width=5)
    # lamp + small rug on the left
    d.rectangle([380, 140, 392, 330], fill=(120, 90, 60)); d.polygon([(330, 140), (442, 140), (420, 60), (352, 60)], fill=(255, 220, 120), outline=OUTL)
    return img
ROOM = make_room()
def faucet(d, k=0.0, gone=False):
    if gone:
        d.rectangle([FAUX - 16, CTOP - 70, FAUX + 16, CTOP - 26], fill=(170, 175, 190), outline=OUTL, width=4); return
    d.rectangle([FAUX - 16, CTOP - 120, FAUX + 16, CTOP - 26], fill=(170, 175, 190), outline=OUTL, width=4)
    d.rounded_rectangle([FAUX - 16, CTOP - 140, FAUX + 90, CTOP - 108], radius=14, fill=(170, 175, 190), outline=OUTL, width=4)
    d.rectangle([FAUX - 40, CTOP - 150, FAUX + 8, CTOP - 134], fill=RED, outline=OUTL, width=3)
def make_hall_tile(i):
    img = Image.new("RGB", (W, H), (250, 225, 200)); d = ImageDraw.Draw(img)
    rnd = random.Random(40 + i); wall = [(250, 225, 200), (220, 235, 250), (235, 225, 250), (225, 245, 220)][i % 4]
    d.rectangle([0, 0, W, FL - 120], fill=wall)
    for x in range(0, W, 90): d.rectangle([x, 0, x + 30, FL - 120], fill=tuple(max(0, c - 12) for c in wall))
    d.rectangle([0, FL - 300, W, FL - 120], fill=(255, 255, 255)); d.line([(0, FL - 300), (W, FL - 300)], fill=OUTL, width=4)
    for x in range(0, W, 120): d.rectangle([x + 10, FL - 280, x + 110, FL - 140], outline=(220, 215, 210), width=4)
    for k in range(3):
        px = 300 + 650 * k + rnd.uniform(-60, 60); py = 260
        d.rectangle([px - 100, py - 80, px + 100, py + 80], fill=RC[(k + i) % 6], outline=OUTL, width=8)
        d.ellipse([px - 40, py - 40, px + 40, py + 40], fill=(255, 255, 255))
    dx = 1000 + rnd.uniform(-200, 200)
    d.rectangle([dx - 120, 160, dx + 120, FL - 120], fill=(205, 140, 85), outline=OUTL, width=6); d.ellipse([dx + 70, 520, dx + 96, 546], fill=YEL, outline=OUTL, width=3)
    d.rectangle([0, FL - 120, W, H], fill=(220, 165, 110))
    for y in range(FL - 120, H, 46): d.line([(0, y), (W, y)], fill=(195, 140, 90), width=4)
    d.rectangle([0, FL - 40, W, FL + 60], fill=(190, 80, 80)); d.line([(0, FL - 40), (W, FL - 40)], fill=OUTL, width=3); d.line([(0, FL + 60), (W, FL + 60)], fill=OUTL, width=3)
    for x in range(0, W, 60): d.line([(x, FL - 30), (x + 30, FL + 50)], fill=(210, 110, 100), width=6)
    return img
_TILES = {}
def strip_bg(scroll):
    i0 = int(scroll // W); off = scroll - i0 * W
    for i in (i0 % 4, (i0 + 1) % 4):
        if i not in _TILES: _TILES[i] = make_hall_tile(i)
    img = Image.new("RGB", (W, H)); img.paste(_TILES[i0 % 4], (int(-off), 0)); img.paste(_TILES[(i0 + 1) % 4], (int(W - off), 0))
    return img

# ---------------- audio ----------------
def squeak(mix, st, amp=0.08): mix.add(st, S.whistle_slide(900, 1500, 0.25, amp)); mix.add(st + 0.25, S.whistle_slide(1500, 1100, 0.2, amp))
def tap(mix, st, amp=0.18): mix.tone(st, 1200, 0.06, amp, "wood"); mix.tone(st + 0.01, 2400, 0.04, amp * 0.5, "glock")
def splash(mix, st, dur=1.2, amp=0.2):
    n = int(dur * K.SR); rnd = np.random.RandomState(int(st * 10) % 97)
    x = np.convolve(rnd.randn(n), np.ones(6) / 6, mode="same") * np.exp(-np.arange(n) / (0.35 * K.SR))
    mix.add(st, x * amp * 3)
def gush(mix, st, dur=3.0, amp=0.12):
    n = int(dur * K.SR); rnd = np.random.RandomState(7)
    x = np.convolve(rnd.randn(n), np.ones(20) / 20, mode="same") * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / (0.2 * K.SR))
    mix.add(st, x * amp * 4)
def build_audio(path): return LK.build_audio(sys.modules[__name__], path)

A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112); chimes(mix, T + 0.3)
    for st in (1.2, 1.7, 2.2): squeak(mix, T + st, 0.06)
    for k in range(4): mix.tone(T + 3.8 + 0.25 * k, 300 - 40 * (k % 2), 0.08, 0.1, "wood")
    mix.add(T + 10.0, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 104)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 2.0, "calm", 0.3, 104)
    mix.chime(T + 0.2, (1318.5, 1046.5), 0.14); mix.chime(T + 0.7, (1046.5, 880.0), 0.14)
    squeak(mix, T + 4.2, 0.05); fluffs(mix, T + 5.4, 0.3); mix.pop(T + 6.6, 0.4); chimes(mix, T + 6.8, 0.12)
    ST.bed(mix, T + 6.6, T + 17, "happy", 0.34, 112)
    mix.add(T + 9.4, B.word_yay(), 0.9, mouth="kid"); mix.thud(T + 11.4, 0.2)
    for k in range(4): mix.tone(T + 15.6 + 0.3 * k, 160, 0.1, 0.08, "bass")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["poppy"] * 2 + ["all"] * 2, chords=("G", "C", "D", "G"))
    for L in L1:
        if L["li"] in (0, 6): [tap(mix, L["t0"] + 0.27 * k, 0.1) for k in range(3)]
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
TOOL5 = [(560, 380), (780, 300), (1000, 380), (1220, 300), (1440, 380)]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 104); mix.thud(T + 1.0, 0.2)
    for k, st in enumerate(COUNT_C): LK.ding(mix, T + st, k, ("G4", "A4", "B4", "D5", "G5")); mix.pop(T + st, 0.2)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
OIL1, WHAM1, OPEN1, FLAT1, PUMP1, POPB1 = 4.0, 5.4, 6.2, 6.4, 12.0, 13.6
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + WHAM1, "sneaky", 0.3, 104); S.banner_sfx(mix, T + 0.2, 0.5)
    for st in (1.8, 2.5, 3.2): squeak(mix, T + st, 0.09)
    for k in range(3): mix.tone(T + OIL1 + 0.3 * k, 700 - 60 * k, 0.08, 0.08, "pluck")
    mix.add(T + WHAM1 - 0.3, S.whoosh(0.4, 0.4, True, seed=3)); mix.thud(T + WHAM1, 0.6); bonk(mix, T + WHAM1 + 0.05, 0.4)
    mix.add(T + OPEN1 + 0.2, S.whistle_slide(1200, 300, 0.6, 0.1)); ST.bed(mix, T + FLAT1, T + PUMP1, "sneaky", 0.3, 100)
    mix.add(T + 8.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.add(T + PUMP1 + 0.4 * k, S.whistle_slide(300 + 80 * k, 500 + 80 * k, 0.3, 0.07))
    mix.pop(T + POPB1, 0.6); mix.boing(T + POPB1 + 0.1, 0.4); ST.bed(mix, T + POPB1, T + 21, "happy", 0.3, 112)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
BOOKS2, STAND2, CRASH2, TOWER2, FROGUP2, TOPPLE2 = 1.6, 4.8, 7.4, 8.2, 12.6, 16.4
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + CRASH2, "calm", 0.3, 100); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(4): mix.thud(T + BOOKS2 + 0.5 * k, 0.15)
    for k in range(8): mix.tone(T + STAND2 + 0.3 * k, 220 + 40 * (k % 2), 0.08, 0.07, "wood")
    mix.add(T + CRASH2, S.whoosh(0.4, 0.4, False, seed=6)); mix.thud(T + CRASH2 + 0.3, 0.6)
    for k in range(6): mix.tone(T + TOWER2 + 0.2 * k, 300 + 60 * k, 0.08, 0.12, "wood")
    mix.add(T + CRASH2 + 0.4, whoa(4), 0.8, mouth="papa"); ST.bed(mix, T + TOWER2 + 1.2, T + 21, "happy", 0.3, 112)
    mix.add(T + 11.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.boing(T + FROGUP2, 0.4)
    for k in range(6): mix.thud(T + TOPPLE2 + 0.2 * k, 0.15)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(6): tap(mix, T + 1.6 + 0.45 * k, 0.12)
    mix.add(T + 5.6, S.whistle_slide(400, 900, 0.6, 0.08)); mix.add(T + 9.6, S.whistle_slide(400, 1200, 0.8, 0.08))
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
    ST.bed(mix, T, T + BOUNCE3, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(5): tap(mix, T + TAP3 + 0.35 * k, 0.16)
    mix.boing(T + BOUNCE3, 0.6); mix.add(T + BOUNCE3 + 0.2, S.whistle_slide(800, 1600, 0.5, 0.08))
    mix.add(T + FALL3, S.whistle_slide(1400, 500, 0.6, 0.1)); mix.thud(T + FRAME3, 0.5); mix.pop(T + FRAME3 + 0.05, 0.3)
    mix.add(T + FRAME3 + 0.2, whoa(6), 0.8, mouth="papa"); mix.chime(T + 6.6, (1568.0, 2093.0), 0.08)
    ST.bed(mix, T + FRAME3 + 0.6, T + TIP3, "sneaky", 0.3, 104)
    mix.tone(T + TIP3, 300, 0.3, 0.15, "wood"); mix.add(T + TIP3 + 0.2, S.whistle_slide(1500, 400, 1.2, 0.1))
    fluffs(mix, T + POOF3, 0.3)
    for k in range(3): mix.boing(T + CATCH3 + 0.35 * k, 0.4 - 0.08 * k)
    ST.bed(mix, T + CATCH3 + 0.4, T + 22, "happy", 0.3, 116); mix.add(T + 14.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.clap(T + 19.4 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
DRIP4, CRANK4, BURST4, OFF4, DROP4 = 0.0, 2.4, 5.6, 12.6, 13.4
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + BURST4, "sneaky", 0.3, 108); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(5): mix.tone(T + 0.6 + 0.5 * k, 1600, 0.05, 0.06, "glock")
    for k in range(6): mix.tone(T + CRANK4 + 0.5 * k, 180 + 30 * (k % 2), 0.15, 0.1, "wood")
    mix.pop(T + BURST4, 0.6); gush(mix, T + BURST4, OFF4 - BURST4, 0.12); mix.add(T + BURST4 + 0.1, S.whistle_slide(300, 1000, 1.0, 0.1))
    mix.add(T + BURST4 + 0.5, whoa(2), 0.8, mouth="papa"); ST.bed(mix, T + BURST4, T + OFF4, "chase", 0.32)
    mix.add(T + 9.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.tone(T + OFF4 - 0.4, 300, 0.2, 0.1, "wood"); mix.add(T + DROP4, S.whistle_slide(900, 300, 0.5, 0.1)); splash(mix, T + DROP4 + 0.5, 1.2, 0.25)
    ST.bed(mix, T + DROP4 + 1.0, T + 19, "happy", 0.3, 112)
    for k in range(6): mix.tone(T + 15.0 + 0.18 * k, 1800 - 100 * k, 0.05, 0.05, "glock")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("Right TOOL", 1.0, 3.0), ("Read the STEPS", 3.6, 5.0), ("GENTLE taps", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    LK.steps_audio(mix, T, STEPS)
    for k in range(3): tap(mix, T + 5.6 + 0.4 * k, 0.06)
    fluffs(mix, T + 18.6, 0.1)
CL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): CL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
SCR10 = [(520 + 110 * k, 120) for k in range(10)]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["poppy"] * 2 + ["all"] * 6, chords=("C", "F", "G", "C"))
    for k, ht in enumerate(CL_T): tap(mix, ht, 0.1); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.07, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPIN_U, BEEP_U, ZOOM_U, AWAY_U = 2.0, 3.4, 4.4, 7.2
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + ZOOM_U, "happy", 0.32, 112); mix.boing(T + HOPIN_U, 0.5)
    mix.tone(T + BEEP_U, 1760, 0.12, 0.12, "glock"); mix.tone(T + BEEP_U + 0.2, 1760, 0.12, 0.12, "glock")
    for k in range(int((AWAY_U - ZOOM_U) / 0.1)): mix.tone(T + ZOOM_U + 0.1 * k, 120 + 5 * k, 0.1, 0.05, "bass")
    mix.add(T + AWAY_U - 0.4, S.whoosh(0.8, 0.4, True, seed=12))
    ST.bed(mix, T + AWAY_U, T + 17, "chase", 0.34); fluffs(mix, T + 14.0, 0.2)
EV = [("hop", 8.0), ("duck", 17.0), ("slide", 26.0), ("bump", 32.0)]
HX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    for k in range(int(47 / 0.5)): mix.tone(T + k * 0.5, 120, 0.4, 0.015, "bass")
    bu = EV[0][1] + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = EV[1][1] + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = EV[2][1] + PAPA_LAG; mix.add(T + tu, S.whistle_slide(500, 1400, 1.0, 0.12)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa"); splash(mix, T + tu, 0.8, 0.12)
    su = EV[3][1] + PAPA_LAG; mix.thud(T + su, 0.3); mix.add(T + su, S.whoosh(0.6, 0.2, False, seed=3)); mix.pop(T + su + 0.3, 0.3)
    hums(mix, T + 39.6, 0.06); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T): LK.quiz_audio(mix, T)
POOF_U, BUMP_U, HOPF_U = 3.0, 5.0, 8.6
@a
def A_land(mix, T):
    ST.bed(mix, T, T + POOF_U, "chase", 0.3)
    for k in range(int(BUMP_U / 0.1)): mix.tone(T + 0.1 * k, 140, 0.1, 0.04, "bass")
    fluffs(mix, T + POOF_U, 0.34); mix.boing(T + BUMP_U, 0.7)
    for k in range(3): mix.boing(T + BUMP_U + 0.6 + 0.5 * k, 0.3 - 0.07 * k)
    mix.tone(T + BUMP_U + 1.4, 600, 0.3, 0.08, "toy"); ST.bed(mix, T + BUMP_U, T + 18, "happy", 0.3, 116)
    mix.boing(T + HOPF_U, 0.5); mix.pop(T + HOPF_U + 0.7, 0.5); chimes(mix, T + HOPF_U + 0.8, 0.14)
    mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
CHECKS = [(1.6, "DOOR"), (4.6, "PICTURE"), (7.6, "CHAIR"), (9.6, "FAUCET")]
ELL_U = 10.4
@a
def A_final(mix, T):
    ST.bed(mix, T, T + 19, "happy", 0.34, 108)
    for k, (st, _) in enumerate(CHECKS): mix.pop(T + st, 0.3); mix.tone(T + st + 0.1, NOTE[["C6", "D6", "E6", "G6"][k]], 0.2, 0.1, "glock")
    mix.add(T + 3.0, B.word_yay(), 0.8, mouth="kid"); mix.chime(T + ELL_U, (1318.5, 1046.5), 0.14); mix.chime(T + ELL_U + 0.5, (1046.5, 880.0), 0.14)
    mix.add(T + 14.4, B.word_yay(), 1.0, mouth="kid"); mix.add(T + 17.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(14): tap(mix, T + k + 0.5, 0.08)
    mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T): LK.party_audio(mix, T, L3, BPM3, TL.dur["party"], ("G", "C", "D", "G"))
@a
def A_outro(mix, T): LK.outro_audio(mix, T)

MOUTH = {}

# ---------------- scene helpers ----------------
def pp_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=False); k.update(kw); s = k.pop("s", YS)
    return sc.actor("poppy", "poppy", x, feet, s, **k)
def room(sc, pic=0.22, door_k=0.0, chair_t=0.0, chair_on=True, shelf_t=0.0, items=True, faucet_on=True, drip=True, fixed=False):
    t = sc.t
    def b(img, d):
        door(d, 0.0 if door_k > 0.3 else door_k, t)
        if pic is not None: picture(d, PICX, PICY, pic)
        nail(d, PICX, PICY - 150)
        shelf(d, shelf_t, items)
        faucet(d, 0.0, not faucet_on)
        if drip and faucet_on:
            ph = (t * 1.2) % 1.0; d.ellipse([FAUX + 72, CTOP - 100 + 90 * ph, FAUX + 88, CTOP - 80 + 90 * ph], fill=(120, 200, 255), outline=OUTL, width=2)
        if fixed:
            for x, y in ((PICX + 180, PICY - 140), (DX1 + 40, DTOP + 40)): B.star(d, x, y, 20 + 4 * math.sin(t * 5), YEL)
    sc.back.append(b)
    if chair_on: sc.back.append(lambda img, d: chair(d, CHX, FL + 10, chair_t, not fixed, 0.9))
    if door_k > 0.3: sc.over.append(lambda img, d: door(d, door_k, t))
def cast(sc, papa=True, kid=True, frog=True, star=True, poppy=True, ellie=False):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 640 + 30 * math.sin(t * 0.9), 160 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if poppy: pp_at(sc, YX, FL, z=3, arm=30 + 8 * br, mirror=False)
    if ellie: sc.actor("ellie", "ellie", EX, FL, ES, z=2, mirror=False, arm=30 + 8 * br, arm_l=-30, look=(-12, 4))
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def setup(sc):
    sc.frame = False; sc.books = 0; sc.sway = 0.0; sc.socks = False; sc.wet = False
def background(sc):
    if sc.bg == "strip": return strip_bg(sc.scroll)
    return ROOM.copy()
def post_actor(img, d, a, t, sc):
    if a["kind"] != "papa" or abs(a.get("rot", 0.0)) > 0.5: return img
    if sc.frame: frame_on(d, a, t)
    if sc.books: books_on(d, a, t, sc.books, sc.sway)
    if sc.socks: socks_on(d, a, t)
    if sc.wet: drips(d, a, t)
    return img
def bubble_adjust(who, a, hx, hy, sc):
    if who == "papa" and (sc.books or sc.socks): hy -= 40 * max(2, sc.books) if sc.books else 100
    return hx, max(150, hy)

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; room(sc, door_k=0.04 * math.sin(t * 9) if 1.2 < u < 2.6 else 0.0, chair_t=0.06 * math.sin(t * 12) if 3.4 < u < 5.4 else 0.0)
    cast(sc, poppy=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    if u < 5.6: Kd.update(arm=150, arm_l=-40, look=(-40, -10) if u < 3.4 else (40, 0), mirror=u >= 3.4 and True or False)
    if 1.2 < u < 2.6: sc.word("SQUEAK!", DX1 + 60, DTOP - 40, 100, RED, u - 1.2)
    if 3.4 < u < 5.4: sc.word("WOBBLE!", CHX, 300, 100, ORANGE, u - 3.4)
    if 6.0 < u < 8.6: P.update(arm=150, arm_l=-40, laugh=True)
    if u > 8.8: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 560, "Fix-It Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)
    if 9.0 < u < 11.0: sc.word("DRIP... DRIP...", FAUX, 420, 80, BLUE, u - 9.0)

@v
def V_sub(sc): room(sc); cast(sc, poppy=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_icon(d, k, cx, cy):
    if k == 0: d.rectangle([cx - 24, cy - 40, cx + 24, cy + 40], fill=(205, 140, 85), outline=OUTL, width=4); d.ellipse([cx + 8, cy - 4, cx + 18, cy + 6], fill=YEL)
    elif k == 1: chair(d, cx, cy + 40, 0.0, False, 0.15)
    elif k == 2: picture(d, cx, cy, 0.0, 0.26)
    elif k == 3: d.rectangle([cx - 8, cy - 10, cx + 8, cy + 30], fill=(170, 175, 190), outline=OUTL, width=3); d.rounded_rectangle([cx - 8, cy - 24, cx + 34, cy - 8], radius=6, fill=(170, 175, 190), outline=OUTL, width=3)
    else: tool(d, 0, cx - 16, cy, 0.5); tool(d, 2, cx + 18, cy, 0.5)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc, poppy=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: LK.plan_card(d, 1240, 300, 1000, 330, step, u, ["DOOR", "CHAIR", "PICTURE", "FAUCET", "ALL FIXED!"], plan_icon))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=260); sc.A["frog"].update(x=420)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1240, 560), "= ALL FIXED!", 80, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; dk = 0.0
    room(sc); cast(sc, poppy=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    Kd.update(x=760, look=(-40, -10), mirror=False); P.update(x=1040, look=(-40, -10), mirror=False); sc.A["frog"].update(x=900)
    sc.A["star"].update(x=1300)
    if u < 1.6: sc.word("DING-DONG!", 600, 300, 120, PURP, u - 0.1)
    if u < 4.0: Kd.update(arm=150, arm_l=-40, mouth=0.6 if u > 0.4 else 0.0)
    if 4.0 < u:
        q = u - 4.0
        if u < 15.6: sc.back.append(lambda img, d: d.rectangle([DX0, DTOP, DX1, FL], fill=(255, 240, 200)))
        if u < 6.6: sc.word("FLUFF POWER!", 1450, 300, 120, MAG, q - 1.4) if q > 1.4 else None
        px = 200 + 340 * ease(clamp(q / 1.4)); ex = DX0 + 40 - 400 + 400 * ease(clamp((q - 1.6) / 1.4))
        pp_at(sc, px, FL, fluff=1.0 if 1.4 < q < 2.8 else 0.0, arm=170 if q < 4.0 else 95, arm_l=-170 if q < 4.0 else -60, laugh=q > 1.6, z=7, mirror=True, hum=1.2 < q < 1.8, run=1.0 if q < 1.4 else 0.0)
        if u < 15.6: sc.actor("ellie", "ellie", 250 + 1.0 * min(0, ex - DX0), FL, ES, z=6, mirror=True, laugh=q > 3.0, arm=150 if 6.4 < u < 12 else 30, arm_l=-30, look=(20, 0))
        else:
            r = u - 15.6; sc.actor("ellie", "ellie", 300 - 500 * ease(clamp(r / 1.2)), FL, ES, z=6, mirror=False, arm=150, arm_l=-150, laugh=True, run=1.0)
        if 6.0 < u: sc.mid.append(lambda img, d: toolbox(d, 560, FL + 10, 0.6))
        if 8.4 < u < 10.6: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 26)); P.update(arm=150, arm_l=-150, laugh=True)
        if 8.4 < u < 10.2: sc.word("POPPY & ELLIE!", 960, 230, 100, MAG, u - 8.4)
        if u > 12.6: Kd.update(laugh=True)
    if u > 15.6: sc.back.append(lambda img, d: None)

@v
def V_song1(sc):
    t = sc.t; room(sc); cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    sc.mid.append(lambda img, d: toolbox(d, 980, FL + 10, 0.6))
    for nm, x in (("kid", 360), ("papa", 700)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    C = sc.A["poppy"]; C.update(x=1250 + 40 * math.sin(ph * math.pi / 4), laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    sc.A["frog"].update(x=520, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li in (4, 5): C.update(hum=True, laugh=False)
    if li in (0, 1, 6):
        q = (ph * 2) % 1; sc.A["papa"].update(arm=170 if q < 0.5 else 110)
        sc.over.append(lambda img, d: tool(d, 0, sc.A["papa"]["x"] + 150, B.head_y(PS, FL) - 140 + (30 if q < 0.5 else 0), 0.9))

@v
def V_count(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); C = sc.A["poppy"]
    sc.A["kid"].update(look=(30, -40), x=300); sc.A["papa"].update(look=(30, -40), x=700); sc.A["frog"].update(x=480)
    C.update(x=1640)
    sc.mid.append(lambda img, d: toolbox(d, 1000, FL + 10, 0.8))
    n = sum(1 for st in COUNT_C if u >= st + 0.3)
    def tools(img, d):
        for k, st in enumerate(COUNT_C):
            if u > st:
                x, y = TOOL5[k]; q = pop(u - st, 0.3); x0, y0 = 1000, FL - 80
                kk = clamp((u - st) / 0.5); xx, yy = x0 + (x - x0) * ease(kk), y0 + (y - y0) * ease(kk) - 160 * math.sin(math.pi * kk)
                tool(d, k, xx, yy + 6 * math.sin(t * 2 + k), 1.4)
    sc.over.append(tools)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), TOOL5[k][0], TOOL5[k][1] - 160, 100, RED, u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=170, arm_l=-40, feet=hop(u - st, 6, 30))
    sc.ui.append(LK.dots_ui(n, 5, draw=lambda d, x, cy: tool(d, 0, x, cy + 6, 0.4)))
    if u > 8.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 560), "5 tools!", 100, ORANGE, pop(u - 8.6, 0.3)))
    if 1.4 < u < 8.0: C.update(arm=150, arm_l=-40, look=(-30, -40))
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        C.update(laugh=True, arm=170, arm_l=-170)

# ---------------- TRY 1: the squeaky door -> WHAM -> PANCAKE PAPA ----------------
@v
def V_try1(sc):
    u, t = sc.u, sc.t
    if u < WHAM1 - 0.3: dk = 0.05 * abs(math.sin(t * 6)) if 1.8 < u < 3.8 else 0.0
    elif u < OPEN1: dk = clamp((u - WHAM1 + 0.3) / 0.3)
    elif u < OPEN1 + 0.4: dk = 1 - clamp((u - OPEN1) / 0.4)
    else: dk = 0.0
    room(sc, door_k=dk); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["poppy"]; F = sc.A["frog"]
    Kd.update(x=920, mirror=False, look=(-30, 0)); F.update(x=1080); C.update(x=1300, mirror=True, look=(-30, 0))
    badge_ui(sc, 1, "THE SQUEAKY DOOR!", RED, None if u < 19.0 else False)
    px = 470
    if u < 1.6: P.update(x=PX + (px - PX) * ease(clamp(u / 1.4)), run=0.8, mirror=False, arm=150, arm_l=-40, laugh=True)
    elif u < WHAM1:
        P.update(x=px, mirror=False, arm=150, arm_l=-150 if u > OIL1 else -40, look=(-40, 0), laugh=u < 3.6, brows=1 if 3.6 < u < OIL1 else 0)
        if 1.8 < u < 3.8: sc.word("SQUEAK!", 520, 300, 100, RED, (u - 1.8) % 0.7)
        if OIL1 - 0.4 < u: sc.over.append(lambda img, d: (d.ellipse([px - 150, B.head_y(PS, FL) + 40, px - 80, B.head_y(PS, FL) + 110], fill=(230, 190, 60), outline=OUTL, width=4), d.line([(px - 140, B.head_y(PS, FL) + 60), (px - 200, B.head_y(PS, FL) + 20)], fill=OUTL, width=6)))
        if OIL1 < u < WHAM1: sc.word("PULL!", 520, 300, 110, ORANGE, u - OIL1 - 0.8) if u > OIL1 + 0.8 else None
    elif u < FLAT1:
        P.update(nodraw=True)
        sc.word("WHAM!", 760, 260, 160, RED, u - WHAM1); sc.shake = 9 * (1 - clamp((u - WHAM1) / 0.8))
    elif u < POPB1:
        P.update(nodraw=True); q = u - FLAT1
        wk = 0.22 if u < PUMP1 else 0.22 + 0.9 * clamp((u - PUMP1) / (POPB1 - PUMP1))
        sway = 6 * math.sin(q * 4)
        sc.mid.append(lambda img, d: flat_papa(img, px + sway, FL, wk, mouth=0.9 if q < 1.6 else 0.3, brows=1, arm=170, arm_l=-170, laugh=q > 3.0 and u < PUMP1))
        if 1.0 < q < 3.6: sc.word("PANCAKE PAPA!", 1000, 250, 120, ORANGE, q - 1.0)
        if q > 1.2: cheer(sc, "kid", u) if q < 4.6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 2.0: C.update(laugh=True)
        if u > PUMP1 - 1.0:
            F.update(x=px + 140, feet=FL + 5); r = u - PUMP1
            sc.over.append(lambda img, d: (d.rectangle([px + 200, FL - 150, px + 230, FL - 20 + (30 * abs(math.sin(r * 8)) if r > 0 else 0)], fill=BLUE, outline=OUTL, width=4), d.line([(px + 215, FL - 150), (px + 40, B.head_y(PS, FL) + 140)], fill=OUTL, width=6)))
            if r > 0: sc.word("PUMP! PUMP!", 760, 330, 100, GREEN, r)
    else:
        r = u - POPB1; P.update(x=px, mirror=False, laugh=r > 0.8, arm=170 if r < 1.0 else 95, arm_l=-170 if r < 1.0 else -60, feet=hop(r, 5, 30) if r < 1.2 else FL)
        if r < 1.2: sc.word("POP!", px, 260, 150, PINK, r); sc.over.append(lambda img, d: K.confetti(d, px, B.head_y(PS, FL), r, 24, seed=2))
        F.update(x=px + 160, feet=hop(r, 5, 40) + 5)
        if r > 2.0: sc.over.append(lambda img, d: ST.dizzy(d, px, B.head_y(PS, FL) - 200, t)) if r < 4.5 else None
        Kd.update(laugh=True, arm=170, arm_l=-170); C.update(laugh=r > 0.6)

# ---------------- TRY 2: books under the wobbly chair -> CRASH -> BOOK TOWER PAPA ----------------
@v
def V_try2(sc):
    u, t = sc.u, sc.t
    ct = 0.0
    if STAND2 < u < CRASH2: ct = 0.08 * math.sin((u - STAND2) * 9) * (1 + (u - STAND2) * 0.4)
    elif CRASH2 <= u < CRASH2 + 0.4: ct = 0.08 + 1.2 * clamp((u - CRASH2) / 0.4)
    room(sc, chair_on=u < CRASH2, chair_t=ct); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["poppy"]; F = sc.A["frog"]
    Kd.update(x=360); F.update(x=540); C.update(x=1620 if u < CRASH2 else 1380, mirror=True, look=(-30, 0))
    badge_ui(sc, 2, "THE WOBBLY CHAIR!", ORANGE, None if u < 19.0 else False)
    if u < BOOKS2: P.update(x=PX + (CHX - 240 - PX) * ease(clamp(u / 1.4)), run=0.6, laugh=True, arm=150, arm_l=-40)
    elif u < STAND2:
        q = u - BOOKS2; P.update(x=CHX - 240, arm=95, arm_l=-95, laugh=True, look=(30, 20))
        n = 1 + int(q / 0.5)
        sc.back.append(lambda img, d: [book(d, CHX + 100, FL + 4 - 34 * j, BOOKC[j], 0.55) for j in range(min(4, n))])
        if q > 0.6: sc.word("ONE, TWO, THREE...", 1450, 640, 80, BLUE, q - 0.6)
    elif u < CRASH2:
        q = u - STAND2; P.update(x=CHX, feet=FL + 10 - 260 * 0.9 + 10, noshadow=True, arm=170, arm_l=-170, mouth=0.8, brows=1, tilt=math.degrees(ct) * 0.8, z=5)
        sc.back.append(lambda img, d: [book(d, CHX + 100, FL + 4 - 34 * j, BOOKC[j], 0.55, ct * 2) for j in range(4)])
        sc.word("WOBBLE, WOBBLE!", 960, 250, 100, ORANGE, q)
        Kd.update(arm=170, arm_l=-60, mouth=0.8, brows=1)
    else:
        q = u - CRASH2
        if q < 0.4:
            sc.back.append(lambda img, d: chair(d, CHX + 60 * q / 0.4, FL + 10, ct, True, 0.9))
            P.update(x=CHX - 120 * q / 0.4, feet=FL - 230 + 230 * (q / 0.4) ** 2, noshadow=True, arm=170, arm_l=-170, mouth=1.0, rot=0.0)
        else:
            sc.back.append(lambda img, d: chair(d, CHX + 380, FL + 10, 1.45, True, 0.9))
            nb = min(6, int(max(0, q - 0.8) / 0.2)) if u < TOPPLE2 else max(0, 6 - int((u - TOPPLE2) / 0.2))
            sc.books = nb; sc.sway = 1.0 if u > FROGUP2 else 0.3
            P.update(x=CHX - 120, arm=95, arm_l=-95, laugh=q > 3.0, mouth=0.9 if q < 1.6 else None, brows=1 if q < 2.0 else 0)
            if P.get("mouth") is None: P.pop("mouth", None)
            if q < 1.2: sc.word("CRASH!", CHX, 250, 140, RED, q - 0.4); sc.shake = 6 * (1 - q / 1.2)
            if 1.6 < q < 4.8: sc.word("BOOK TOWER PAPA!", 1200, 640, 100, PURP, q - 1.6)
            if q > 1.6: cheer(sc, "kid", u) if q < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
            if q > 2.4: C.update(laugh=True)
            top = B.head_y(PS, FL) - 250 * PS - 40 * max(0, nb - 1) - 20
            if FROGUP2 - 0.6 < u < TOPPLE2 + 0.2:
                k = clamp((u - FROGUP2 + 0.6) / 0.6); fx, fy = arc((540, FL + 5), (CHX - 120, top - 20), k, 260)
                F.update(x=fx, feet=fy, z=8, noshadow=True)
                if u > FROGUP2: sc.word("TA-DA!", CHX + 300, 260, 100, GREEN, u - FROGUP2)
            elif u > TOPPLE2 + 0.2: F.update(x=CHX + 60, feet=hop(u, 5, 40) + 5)
            if u > TOPPLE2:
                r = u - TOPPLE2
                sc.over.append(lambda img, d: [book(d, CHX + 40 + 90 * j, min(FL - 10, B.head_y(PS, FL) - 300 + 600 * max(0.0, r - 0.2 * j) ** 1.5), BOOKC[(7 - j) % 8], 1.0, 0.5 * j) for j in range(min(6, int(r / 0.2) + 1))])
                if r < 1.4: sc.word("TOPPLE!", 960, 250, 120, RED, r)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); C = sc.A["poppy"]
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "TAP!", 170, RED, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "TWIST!", 170, BLUE, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "FIX!", 180, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, MAG, y=300))
    for nm in ("kid", "papa", "poppy"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: op = (u * 2.2) % 1 < 0.5; a_.update(arm=170 if op else 95, arm_l=-60, mouth=0.8 if op else 0.0)
        if 5.4 < u < 8.4: a_.update(arm=95 + 30 * math.sin(u * 8), arm_l=-95 - 30 * math.sin(u * 8), laugh=True, tilt=12 * math.sin(u * 4))
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, feet=hop(u, 6, 40), laugh=True)

def box(d, x, base, s=1.0, col=(210, 160, 100)):
    d.rectangle([x - 150 * s, base - 220 * s, x + 150 * s, base], fill=col, outline=OUTL, width=max(3, int(6 * s)))
    d.polygon([(x - 150 * s, base - 220 * s), (x - 190 * s, base - 270 * s), (x - 30 * s, base - 270 * s), (x, base - 220 * s)], fill=tuple(c - 20 for c in col), outline=OUTL)
    d.polygon([(x + 150 * s, base - 220 * s), (x + 190 * s, base - 270 * s), (x + 30 * s, base - 270 * s), (x, base - 220 * s)], fill=tuple(c - 20 for c in col), outline=OUTL)
    d.line([(x - 60 * s, base - 120 * s), (x + 60 * s, base - 120 * s)], fill=(150, 100, 60), width=max(2, int(8 * s)))
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; room(sc, chair_on=False); cast(sc); F = sc.A["frog"]; C = sc.A["poppy"]
    sc.A["papa"].update(x=560, look=(40, -20)); C.update(x=760, look=(30, 10)); sc.A["kid"].update(x=230, look=(40, -20))
    wig = 10.4 < u < 11.0; lift = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0; sh = 4.0 < u < 7.0
    def boxes(img, d):
        for i, x in enumerate(FRX):
            xx = x + (90 * math.sin(u * 5 + i * 2.1) if sh else 0); yy = FL + 10 - (12 * abs(math.sin(t * 20)) if (wig and i == 0) else 0) - (260 * lift if i == 1 else 0)
            box(d, xx, yy, 0.9)
    sc.over.append(boxes)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (FRX[1], FL + 5), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=FRX[1], feet=FL + 5 - 60 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=0, noshadow=True)
        sc.word("SURPRISE!", FRX[1], 380, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, FRX[1], 600, u - 11.6, 26, seed=4))
    if sh: sc.word("SHUFFLE, SHUFFLE!", 1250, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Which box is Froggy?", 100, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, FRX[i], 600, 90, [RED, BLUE, ORANGE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", FRX[0], 560, 90, PINK, u - 10.4)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the crooked picture -> PICTURE PAPA (hook) -> the shelf tips, FLUFF POWER ----------------
def fall_pos(k, u):
    """knick-knack k: from the shelf down into Poppy's cushion."""
    x0, y0 = SHX - 150 + 150 * k, SHY
    st = TIP3 + 0.15 * k; q = clamp((u - st) / 1.4)
    x1, y1 = 1000 + 150 * k, FL - 230
    if u < CATCH3 + 0.3 * k: return x0 + (x1 - x0) * q, y0 + (y1 - y0) * q ** 2, 3.0 * q
    r = u - CATCH3 - 0.3 * k; return x1, y1 - abs(math.sin(r * 5)) * 120 * max(0, 1 - r / 1.6), 0.0
@v
def V_try3(sc):
    u, t = sc.u, sc.t
    pic = 0.22 if u < BOUNCE3 else None
    stt = 0.0 if u < TIP3 else min(0.5, (u - TIP3) * 1.2)
    room(sc, pic=pic, shelf_t=stt, items=u < TIP3, chair_on=False)
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["poppy"]; F = sc.A["frog"]
    Kd.update(x=300); F.update(x=480); C.update(x=1640, mirror=True, look=(-30, -20))
    badge_ui(sc, 3, "THE CROOKED PICTURE!", PURP, None if u < 20.0 else False)
    if u < TAP3: P.update(x=PICX + (PICX - PX) * 0 + 0, arm=150, arm_l=-40, laugh=True, look=(0, -40))
    P.update(x=PICX)
    if u < BOUNCE3:
        q = (u - TAP3) * 2.9 % 1.0 if u > TAP3 else 0.5
        P.update(arm=170 if q < 0.5 else 120, arm_l=-40, look=(0, -40), mouth=0.4)
        hx_, hy_ = PICX + 140, PICY - 70 + (40 if q < 0.5 else 0)
        sc.over.append(lambda img, d: tool(d, 0, hx_, hy_, 1.2))
        if TAP3 < u and not sc.hook: sc.word("TAP, TAP!", 1300, 480, 100, BLUE, (u - TAP3) % 0.9)
    elif u < FRAME3:
        q = u - BOUNCE3; P.update(arm=95, arm_l=-60, mouth=0.9, brows=1, look=(0, -60))
        hx_, hy_ = arc((PICX + 140, PICY - 70), (PICX + 420, FL - 40), clamp(q / 1.0), 300)
        sc.over.append(lambda img, d: tool(d, 0, hx_, hy_, 1.2))
        k = clamp((u - FALL3) / (FRAME3 - FALL3)); py = PICY + (B.head_y(PS, FL) - PICY) * k ** 2
        sc.over.append(lambda img, d: picture(d, PICX, py, 0.22 * (1 - k), 1.0))
        if not sc.hook: sc.word("BOING!", PICX + 300, 250, 110, PINK, q)
        if u > FALL3 and not sc.hook: sc.word("UH-OH!", 1200, 220, 120, RED, u - FALL3)
    else:
        q = u - FRAME3; sc.frame = True
        P.update(arm=95, arm_l=-95, laugh=q > 0.8, mouth=0.9 if q < 0.8 else None, look=(0, 0))
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.back.append(lambda img, d: tool(d, 0, PICX + 420, FL - 40, 1.2))
        if q < 0.8: sc.shake = 5 * (1 - q / 0.8)
        if 0.4 < q < 3.0 and not sc.hook: sc.word("PICTURE PAPA!", 1250, 640, 110, ORANGE, q - 0.4)
        if 1.6 < q < 3.6: sc.word("SAY CHEESE!", 400, 260, 90, PINK, q - 1.6); Kd.update(laugh=True, arm=170, arm_l=-170)
        if TIP3 - 0.4 < u < TIP3 + 1.6 and not sc.hook: sc.word("WOBBLE... TIP!", 1250, 180, 90, RED, u - TIP3 + 0.4); Kd.update(arm=170, arm_l=-60, mouth=0.9, brows=1, laugh=False)
        if u > TIP3:
            for k in range(3):
                fx, fy, rr = fall_pos(k, u); sc.over.append(lambda img, d, k=k, fx=fx, fy=fy: knick(d, k, fx, fy, 1.0))
        if u > POOF3 - 0.6:
            C.update(x=1640 - 200 * ease(clamp((u - POOF3 + 0.6) / 0.5)), fluff=1.0 if u < POOF3 + 3 else max(0.0, 1 - (u - POOF3 - 3)), arm=170, arm_l=-170, mouth=0.8 if u < POOF3 + 1 else None, laugh=u > CATCH3 + 1.0)
            if C.get("mouth") is None: C.pop("mouth", None)
            sc.under.append(lambda img, d: LK.fluff_cushion(d, 1150, FL + 10, pop(u - POOF3, 0.3) * (1 - 0.1 * abs(math.sin((u - CATCH3) * 6)) * (u > CATCH3) * max(0, 1 - (u - CATCH3) / 2)), t))
            if POOF3 < u < POOF3 + 1.6: sc.word("FLUFF POWER!", 1250, 280, 120, MAG, u - POOF3)
        if CATCH3 < u < CATCH3 + 1.2: sc.word("BOING! BOING!", 1150, 560, 100, PINK, u - CATCH3)
        if u > CATCH3 + 1.4: cheer(sc, "kid", u) if u < CATCH3 + 6 else Kd.update(laugh=True, arm=170, arm_l=-170)

@v
def V_bonk(sc):
    room(sc); cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 180))

# ---------------- TRY 4: the leaky faucet -> FOUNTAIN PAPA ----------------
@v
def V_try4(sc):
    u, t = sc.u, sc.t; spout = BURST4 <= u < OFF4
    room(sc, faucet_on=True, drip=u < CRANK4, chair_on=False); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["poppy"]; F = sc.A["frog"]
    Kd.update(x=520); F.update(x=360); C.update(x=920)
    badge_ui(sc, 4, "THE LEAKY FAUCET!", TEAL, None if u < 17.0 else False)
    px = FAUX - 210
    if u < CRANK4:
        P.update(x=PX + (px - PX) * ease(clamp(u / 1.8)), run=0.8, arm=150, arm_l=-40, laugh=True)
        if 0.6 < u < 2.2: sc.word("DRIP... DRIP...", FAUX, 300, 80, BLUE, u - 0.6)
    elif u < BURST4:
        q = u - CRANK4; ang = math.sin(q * 6)
        P.update(x=px, arm=150 + 20 * ang, arm_l=-60, mouth=0.6, brows=1, tilt=5 * ang)
        sc.over.append(lambda img, d: tool(d, 1, FAUX - 40, CTOP - 120 + 10 * ang, 1.6))
        sc.word("CRANK, CRANK!", 1000, 170, 100, TEAL, q)
        if q > 2.0: sc.over.append(lambda img, d: ST.sweat(d, px + 160, B.head_y(PS, FL) - 120, u))
    elif u < OFF4:
        q = u - BURST4; k = ease(clamp(q / 0.6)); ytop = FL - 300 * k + 16 * math.sin(q * 6)
        sc.back.append(lambda img, d: water_col(d, px, FL + 20, ytop, t))
        sc.back.append(lambda img, d: [d.ellipse([px - 30 + 40 * j - 8, FL - 20 - 8, px - 30 + 40 * j + 8, FL - 20 + 8], fill=(150, 150, 165), outline=OUTL, width=2) for j in range(2)])
        P.update(x=px + 10 * math.sin(q * 5), feet=ytop + 20, noshadow=True, arm=170, arm_l=-170, mouth=0.9 if q < 2 else None, laugh=q > 3.0, z=6, tilt=6 * math.sin(q * 5))
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.wet = True
        if q < 1.2: sc.word("WHOOSH!", 1300, 250, 140, BLUE, q); sc.shake = 5 * (1 - q / 1.2)
        if 4.6 < q < 7.0: sc.word("FOUNTAIN PAPA!", 960, 560, 110, BLUE, q - 4.6)
        if q > 1.0: Kd.update(arm=170, arm_l=-60, laugh=q > 3.0, mouth=0.8 if q < 3.0 else None)
        if Kd.get("mouth") is None: Kd.pop("mouth", None)
        if q > 3.2: C.update(laugh=True)
        if u > OFF4 - 1.6:
            Kd.update(x=1770, feet=FL, run=0.0, arm=95, arm_l=-95, laugh=False, mirror=False)
            if u > OFF4 - 0.8: sc.word("TURN IT OFF!", 1000, 300, 100, RED, u - OFF4 + 0.8)
    else:
        q = u - OFF4; Kd.update(x=1770, laugh=q > 2.0, arm=170, arm_l=-170, mirror=False)
        if u < DROP4 + 0.5:
            k = clamp((u - DROP4) / 0.5) if u > DROP4 else 0.0; P.update(x=px, feet=FL - 300 + 300 * k ** 2, noshadow=True, arm=170, arm_l=-170, mouth=1.0)
            if u < DROP4: sc.word("UH-OH...", px - 400, 260, 100, ORANGE, q)
        else:
            r = u - DROP4 - 0.5; P.update(x=px, mouth=0.8 if r < 1.0 else None, laugh=r > 2.4, arm=95 if r < 2.0 else 170, arm_l=-95 if r < 2.0 else -170, tilt=10 * math.sin(r * 14) * clamp((r - 1.8) / 0.2) * (r < 3.0))
            if P.get("mouth") is None: P.pop("mouth", None)
            sc.under.append(lambda img, d: puddle(d, px, 320))
            sc.wet = r < 2.0
            if r < 1.2: sc.word("SPLASH!", px - 400, 300, 140, BLUE, r); sc.shake = 6 * (1 - r / 1.2)
            if 1.8 < r < 3.0: sc.word("SHAKE, SHAKE!", 620, 250, 100, TEAL, r - 1.8); sc.over.append(lambda img, d: [d.ellipse([px + 300 * math.cos(j) * (r - 1.8) - 9, 600 + 200 * math.sin(j) * (r - 1.8) - 9, px + 300 * math.cos(j) * (r - 1.8) + 9, 600 + 200 * math.sin(j) * (r - 1.8) + 9], fill=(120, 200, 255), outline=OUTL, width=2) for j in range(12)])
            F.update(x=px - 300, feet=hop(r, 5, 40) + 5); C.update(laugh=True)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=820, feet=FL)
    sc.A["poppy"].update(look=(-10, 20), brows=2)
    sc.A["kid"].update(brows=2, look=(20, 10), x=480, arm=120, arm_l=-30); sc.A["frog"].update(x=260)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); C = sc.A["poppy"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    C.update(arm=150, arm_l=-40, look=(-10, 10)); P.update(look=(30, 10))
    sc.ui.append(LK.steps_ui(u, STEPS))
    if 1.0 < u < 3.6:
        sc.over.append(lambda img, d: (tool(d, 2, 1080, 330, 1.6), tool(d, 0, 1240, 330, 1.6)))
        sc.word("THIS ONE!", 1160, 180, 90, BLUE, u - 1.0); C.update(arm=170, arm_l=-30)
    elif 3.6 <= u < 5.4:
        sc.over.append(lambda img, d: (d.rounded_rectangle([1020, 160, 1300, 420], radius=20, fill=(255, 255, 255), outline=OUTL, width=6), [B.big_text(d, (1160, 210 + 70 * j), f"{j + 1}.", 50, RC[j], 1.0) for j in range(3)]))
    elif 5.4 <= u < 7.4: sc.word("TAP... TAP...", 1160, 180, 90, TEAL, u - 5.4); sc.over.append(lambda img, d: tool(d, 0, 1160, 330 + 20 * abs(math.sin(u * 5)), 1.4))
    elif 7.4 <= u < 10.6: C.update(laugh=True, arm=170, arm_l=-170, fluff=0.6)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: C.update(laugh=True, feet=FL - 40 * abs(math.sin(u * 5)), hum=True)

@v
def V_song2(sc):
    t = sc.t; u = sc.u; room(sc, chair_on=False); cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in CL_T if t >= x)
    def board(img, d):
        d.rounded_rectangle([440, 60, 1560, 180], radius=16, fill=(215, 160, 95), outline=OUTL, width=6)
        for k in range(10):
            x, y = SCR10[k]
            if k < n:
                q = pop(t - CL_T[k], 0.3); a_ = (t - CL_T[k]) * 6 if t - CL_T[k] < 0.6 else 3.6
                d.ellipse([x - 24 * q, y - 24 * q, x + 24 * q, y + 24 * q], fill=(200, 205, 220), outline=OUTL, width=4)
                d.line([(x - 16 * q * math.cos(a_), y - 16 * q * math.sin(a_)), (x + 16 * q * math.cos(a_), y + 16 * q * math.sin(a_))], fill=OUTL, width=5)
            else: d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(160, 110, 60))
    sc.over.append(board)
    for nm, x in (("kid", 300), ("papa", 760)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["poppy"].update(x=1660, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20, fluff=0.3 + 0.3 * abs(math.sin(ph * math.pi / 2)))
    sc.A["frog"].update(x=1250, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(CL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), SCR10[k][0], 250, 90, [RED, BLUE, ORANGE, GREEN, PURP][k % 5], t - ht)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy rides the robot vacuum away ----------------
VX0 = 1300
def vac_x(u):
    if u < ZOOM_U: return VX0
    if u < AWAY_U - 0.6: return VX0 + 260 * math.sin((u - ZOOM_U) * 3.2)
    return VX0 + 260 * math.sin((AWAY_U - 0.6 - ZOOM_U) * 3.2) + 1200 * ((u - AWAY_U + 0.6) / 1.2) ** 2
@v
def V_twist(sc):
    u, t = sc.u, sc.t; vx = vac_x(u)
    room(sc, fixed=False); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; C = sc.A["poppy"]
    C.update(x=1640, mirror=True)
    if vx < W + 300: sc.mid.append(lambda img, d: vacuum(d, vx, FL + 10, 1.0, t, u > BEEP_U))
    if u < HOPIN_U: cheer(sc, "kid", u)
    elif u < HOPIN_U + 0.8: fx, fy = arc((FX, FL + 5), (VX0, FL - 60), (u - HOPIN_U) / 0.8, 320); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif vx < W + 200: F.update(x=vx, feet=FL - 60 + 4 * math.sin(t * 9), z=7, noshadow=True, arm=150, arm_l=-150, laugh=True)
    else: F.update(nodraw=True)
    if BEEP_U < u < BEEP_U + 1.0: sc.word("BEEP BEEP!", VX0, 640, 100, GREEN, u - BEEP_U)
    if ZOOM_U < u < AWAY_U: sc.word("ZOOM!", 1100, 300, 120, PURP, u - ZOOM_U); sc.over.append(lambda img, d: ST.whoosh_lines(d, vx - 200, FL - 50, 1, 3, 120))
    if u > ZOOM_U: P.update(arm=170, arm_l=-60, look=(40, 0), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, 0), laugh=False)
    if 11.6 < u < 14.0: C.update(laugh=True)
    if 13.8 < u < 14.8: C.update(fluff=0.7, mouth=0.8)
    if u > 14.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=640 + 1200 * ease(clamp((u - 15.4) / 2.0)))
        C.update(x=1640 + 600 * ease(clamp((u - 14.6) / 1.8)), run=1.0, mirror=True)

# ---------------- chase down the hallway ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def vac_ahead(sc, x, u, t):
    sc.mid.append(lambda img, d: vacuum(d, x, FL + 10, 1.0, t, True))
    sc.actor("frog", "frog", x, FL - 60 + 4 * math.sin(t * 9), 0.45, z=0, noshadow=True, arm=150, arm_l=-150, laugh=True)
def blocks(d, x):
    for j, (dx, dy, col) in enumerate(((-90, 0, RED), (0, 0, BLUE), (90, 0, YEL), (-45, -90, GREEN), (45, -90, PURP), (0, -180, ORANGE))):
        d.rounded_rectangle([x + dx - 44, FL - 80 + dy, x + dx + 44, FL + 8 + dy], radius=10, fill=col, outline=OUTL, width=5)
        B.big_text(d, (x + dx, FL - 36 + dy), "ABCDEF"[j], 44, (255, 255, 255), 1.0)
def table(d, x):
    d.rectangle([x - 360, FL - 390, x + 360, FL - 350], fill=(190, 130, 80), outline=OUTL, width=6)
    for lx in (-320, 320): d.rectangle([x + lx - 18, FL - 350, x + lx + 18, FL + 10], fill=(160, 100, 60), outline=OUTL, width=5)
    d.polygon([(x - 380, FL - 390), (x + 380, FL - 390), (x + 340, FL - 330), (x - 340, FL - 330)], fill=(250, 250, 250), outline=OUTL)
def wet_mat(d, x): puddle(d, x, 330); d.rounded_rectangle([x - 200, FL - 14, x + 200, FL + 20], radius=12, fill=(120, 200, 200), outline=OUTL, width=4)
def laundry(d, x):
    rnd = random.Random(int(x) % 7)
    for k in range(14):
        a = math.pi * k / 13; r = 160
        d.ellipse([x + 60 + r * 1.2 * math.cos(a) - 60, FL - 40 - r * 0.9 * math.sin(a) - 40, x + 60 + r * 1.2 * math.cos(a) + 60, FL - 40 - r * 0.9 * math.sin(a) + 40], fill=RC[k % 6], outline=OUTL, width=4)
    d.ellipse([x - 100, FL - 220, x + 220, FL + 10], fill=(240, 240, 250), outline=OUTL, width=5)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    vac_ahead(sc, chase_hx(u), u, t)
    P = LK.runner(sc, "papa", PXC, FL, PS, u); Kd = LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    def at(ev): return gx(ev) - sc.scroll
    evs = [("hop", EV[0][1], blocks, "back", "HOP!", PURP), ("duck", EV[1][1], table, "back", "DUCK!", RED),
           ("slide", EV[2][1], wet_mat, "under", "SLIDE!", BLUE), ("bump", EV[3][1], laundry, "mid", "FLUMP!", GOLD)]
    if LK.chase_events(sc, P, Kd, u, PAPA_LAG, PXC, FL, evs, at): sc.socks = True
    tu = EV[2][1] + PAPA_LAG
    if tu - 0.2 < u < tu + 1.0: sc.over.append(lambda img, d: [d.ellipse([PXC - 200 + 70 * k - 12, FL - 60 - 100 * math.sin(math.pi * clamp((u - tu + 0.2) * 1.2)) - 12, PXC - 200 + 70 * k + 12, FL - 60 - 100 * math.sin(math.pi * clamp((u - tu + 0.2) * 1.2)) + 12], fill=(120, 200, 255), outline=OUTL, width=3) for k in range(6)])
    su = EV[3][1] + PAPA_LAG
    if su < u < su + 1.6: sc.word("SOCK PAPA!", 1300, 260, 110, PINK, u - su - 0.3)
    pp_at(sc, PXC + 330 + 20 * math.sin(u * 2), FL - abs(math.sin(u * 5 + 2)) * 18, z=3, mirror=True, run=1.0, arm=95, arm_l=-95, tilt=8)
    if 39.4 < u < 41.0: sc.A["poppy"].update(hum=True)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT VACUUM!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    vac_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    LK.runner(sc, "papa", PXC, FL, PS, u); LK.runner(sc, "kid", KXC, FL, KS, u, 1.0); sc.socks = True
    pp_at(sc, PXC + 330, FL, z=3, mirror=True, run=1.0)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0: tool(d, 2, cx, cy, 1.1 * s)
        elif i == 1:
            d.arc([cx - 60 * s, cy - 50 * s, cx + 60 * s, cy + 50 * s], 20, 160, fill=OUTL, width=int(34 * s) + 6); d.arc([cx - 60 * s, cy - 50 * s, cx + 60 * s, cy + 50 * s], 20, 160, fill=YEL, width=int(34 * s))
        else:
            d.ellipse([cx - 26 * s, cy - 56 * s, cx + 26 * s, cy - 4 * s], fill=(190, 195, 210), outline=OUTL, width=4); d.rectangle([cx - 7 * s, cy - 6 * s, cx + 7 * s, cy + 56 * s], fill=(190, 195, 210), outline=OUTL, width=3)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "Which tool turns a screw?", 88, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Screwdriver"), ("B", "Banana"), ("C", "Spoon")], u - 1.0, 0 if u > 11.0 else None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "SCREWDRIVER! Twist, twist!", 100, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + TL.dur["quiz"]) * SPEED + 600
    CX = 1300
    if u < BUMP_U: vx = -200 + (CX - 330 + 200) * ease(clamp(u / BUMP_U))
    else: vx = CX - 330 - 80 * abs(math.sin((u - BUMP_U) * 4)) * max(0.0, 1 - (u - BUMP_U) / 2.0)
    if u > POOF_U: sc.under.append(lambda img, d: LK.fluff_cushion(d, CX, FL + 10, pop(u - POOF_U, 0.3) * (1 - 0.12 * abs(math.sin((u - BUMP_U) * 6)) * (u > BUMP_U) * max(0, 1 - (u - BUMP_U) / 2)), t))
    sc.mid.append(lambda img, d: vacuum(d, vx, FL + 10, 1.0, t, u < BUMP_U + 1.4))
    if u < HOPF_U: sc.actor("frog", "frog", vx, FL - 60 + 4 * math.sin(t * 9), 0.45, z=0, noshadow=True, arm=150, arm_l=-150)
    else:
        q = u - HOPF_U; fx, fy = arc((vx, FL - 60), (500, B.head_y(PS, FL) - 150), clamp(q / 0.7), 320)
        sc.actor("frog", "frog", fx, fy if q < 0.7 else B.head_y(PS, FL) - 150 - 20 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45, z=8, noshadow=True)
        if 0.6 < q < 1.4: sc.over.append(lambda img, d: K.confetti(d, 500, 300, q - 0.6, 30, seed=5))
        if 0.7 < q < 2.2: sc.word("GOT YOU!", 500, 220, 120, GREEN, q - 0.7)
    pp_at(sc, 1720, FL, fluff=1.0 if POOF_U < u < BUMP_U + 2 else 0.0, arm=170 if u > POOF_U - 0.3 and u < 10 else 95, arm_l=-170 if u > POOF_U - 0.3 and u < 10 else -60,
          mouth=0.9 if POOF_U < u < POOF_U + 1.2 else None, laugh=u > BUMP_U + 0.4, z=9, mirror=False)
    if sc.A["poppy"].get("mouth") is None: sc.A["poppy"].pop("mouth", None)
    if POOF_U < u < POOF_U + 1.6: sc.word("FLUFF POWER!", 1300, 250, 120, MAG, u - POOF_U)
    if u < POOF_U: sc.word("HERE IT COMES!", 960, 260, 100, RED, u - 0.4)
    if BUMP_U < u < BUMP_U + 1.2: sc.word("BOING!", CX, 420, 130, PINK, u - BUMP_U)
    if BUMP_U + 1.2 < u < BUMP_U + 2.6: sc.word("BEEP... OFF!", CX - 330, 640, 80, GREEN, u - BUMP_U - 1.2)
    sc.actor("papa", "papa", 500, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170 if u > HOPF_U else 30, arm_l=-170 if u > HOPF_U else -30, laugh=u > 10.4, look=(30, -20), brows=1 if u < BUMP_U else 0)
    sc.actor("kid", "kid", 180, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=5, mirror=True, arm=150 if u > HOPF_U + 0.5 else 40, arm_l=-150 if u > HOPF_U + 0.5 else -30, laugh=u > 10.4, look=(30, -20))
    sc.socks = u < 11.0
    sc.actor("star", "star", 900 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 800 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])

# ---------------- FINAL: everything fixed (Ellie comes back) ----------------
def check(d, x, y, q):
    if q <= 0: return
    r = 50 * q; d.ellipse([x - r, y - r, x + r, y + r], fill=GREEN, outline=OUTL, width=5)
    d.line([(x - 24 * q, y), (x - 6 * q, y + 20 * q), (x + 26 * q, y - 22 * q)], fill=(255, 255, 255), width=int(12 * q) + 1)
@v
def V_final(sc):
    u, t = sc.u, sc.t
    pic = 0.22 * (1 - ease(clamp((u - CHECKS[1][0] + 0.6) / 0.6)))
    room(sc, pic=pic, door_k=0.0, fixed=u > CHECKS[3][0] + 0.4, drip=u < CHECKS[3][0])
    cast(sc, ellie=False); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["poppy"]
    Kd.update(x=520); P.update(x=900); C.update(x=1240); sc.A["frog"].update(x=700)
    def checks(img, d):
        for k, (st, lab) in enumerate(CHECKS):
            x, y = [(DX1 + 60, DTOP + 60), (PICX + 200, PICY - 120), (CHX + 150, FL - 560), (FAUX + 120, CTOP - 200)][k]
            check(d, x, y, pop(u - st, 0.3))
    sc.over.append(checks)
    for k, (st, lab) in enumerate(CHECKS):
        if st < u < st + 1.4: sc.word(lab + "!", 960, 220, 110, [RED, PURP, ORANGE, BLUE][k], u - st); Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u - st, 6, 30))
    if u < 1.4: P.update(arm=150, arm_l=-40)
    if 3.4 < u < 5.0: Kd.update(laugh=True)
    if u > ELL_U:
        q = u - ELL_U; ex = -300 + (300 + 340) * ease(clamp(q / 1.6))
        sc.back.append(lambda img, d: d.rectangle([DX0, DTOP, DX1, FL], fill=(255, 240, 200)))
        sc.actor("ellie", "ellie", 200 + (ex - 340) * 0.5 if q < 1.6 else 200, FL, ES, z=6, mirror=True, laugh=q > 1.4, arm=170 if q > 0.8 else 30, arm_l=-170 if q > 0.8 else -30, run=1.0 if q < 1.6 else 0.0)
        if 0.4 < q < 2.4: sc.word("ELLIE!", 400, 260, 110, (60, 140, 215), q - 0.4)
        if q > 3.0: Kd.update(laugh=True, arm=170, arm_l=-170); P.update(laugh=True, arm=150, arm_l=-150)
    if u > 16.0: sc.word("PARTY TIME!", 960, 220, 130, MAG, u - 16.0); C.update(laugh=True, arm=170, arm_l=-170)

@v
def V_dance(sc):
    u, t = sc.u, sc.t; room(sc, pic=0.0, fixed=True, drip=False); cast(sc)
    for i, (nm, x) in enumerate((("kid", 380), ("papa", 720), ("poppy", 1060))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st])
        sc.A[nm].update(feet=FL - (24 if st % 2 else 0))
    sc.A["poppy"].update(fluff=[0.0, 0.5, 1.0, 0.5][int(u * 2) % 4])
    sc.actor("ellie", "ellie", 1440, FL - (20 if int(u * 2) % 2 else 0), ES, z=0, mirror=False, arm=150 + 25 * math.sin(u * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=200)
    q = (u * 2) % 1
    sc.over.append(lambda img, d: tool(d, 0, 720 + 150, B.head_y(PS, FL) - 140 + (30 if q < 0.5 else 0), 0.9))
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "FIX-IT DANCE!", u + 0.4, MAG, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word(["TAP!", "TWIST!", "FIX!"][j], 960, 230, 120, [RED, BLUE, GREEN][j], u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; room(sc, pic=0.0, fixed=True, drip=False); cast(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 380), ("papa", 720)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["poppy"].update(x=1060 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 30, arm=150 + 25 * sw, arm_l=-150, laugh=True, fluff=0.3 + 0.4 * abs(sw))
    sc.actor("ellie", "ellie", 1440, FL - abs(math.sin(ph * math.pi / 2)) * 20, ES, z=0, mirror=False, arm=150 + 25 * sw, arm_l=-150, laugh=True)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=200)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "FIX-IT PARTY!", u + 0.4, PURP, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; room(sc, pic=0.0, fixed=True, drip=False); cast(sc)
    sc.A["papa"].update(x=720); sc.A["kid"].update(x=380); sc.A["frog"].update(x=560)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["poppy"].update(x=1060, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.actor("ellie", "ellie", 1440, FL, ES, z=0, mirror=False, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.A["star"].update(x=960, feet=200)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Poppy will be back! FLUFF POWER!", 66, MAG, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["poppy"].update(fluff=1.0, laugh=False, mouth=0.8)

def frame(t): return LK.frame(sys.modules[__name__], t)

# ---------------- covers ----------------
_stick = TY._stick
def _room_bg(cx, cy, blur=3):
    img = ROOM.copy(); d = ImageDraw.Draw(img); shelf(d, 0.0, False); faucet(d)
    img = img.filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 225, 150), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=140)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """PICTURE PAPA?! - Papa's face inside the golden frame, vase/clock flying, Poppy's fluff cushion."""
    img = _room_bg(980, 520); d = ImageDraw.Draw(img)
    a_ = dict(x=980, feet=1260, s=0.95)
    _stick(img, B.char_layer("papa", 0.95, mirror=True, laugh=True, arm=95, arm_l=-95), 980, 1260, 4); d = ImageDraw.Draw(img)
    frame_on(d, a_, 0.3)
    tool(d, 0, 1330, 420, 1.8)
    LK.fluff_cushion(d, 1600, 1100, 0.7, 0.3); knick(d, 0, 1540, 860, 1.3); knick(d, 1, 1700, 900, 1.2)
    S.poppy_sticker(img, 0.42, 1780, 1080, 12, t=0.3, fluff=1.0, laugh=True, arm=170, arm_l=-170, mirror=True); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    img.paste(B.frog_img(0.5), (470, 930), B.frog_img(0.5))
    S.thumb_words(d, ["PICTURE", "PAPA?!"], 330, 30, [150, 180], [ORANGE, PURP])
    B.bubble(d, 1680, 90, "CHEESE!", PINK, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """FOUNTAIN PAPA?! - Papa riding the water spout from the sink."""
    img = _room_bg(1300, 500); d = ImageDraw.Draw(img)
    water_col(d, 1300, 1090, 640, 0.3)
    _stick(img, B.char_layer("papa", 0.8, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170), 1300, 660, 12, rot=-6); d = ImageDraw.Draw(img)
    drips(d, dict(x=1300, feet=660, s=0.8), 0.3)
    tool(d, 1, 1650, 760, 2.0)
    S.poppy_sticker(img, 0.42, 1720, 1080, 12, t=0.3, laugh=True, arm=170, arm_l=-170, mirror=True); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    img.paste(B.frog_img(0.5), (520, 930), B.frog_img(0.5))
    S.thumb_words(d, ["FOUNTAIN", "PAPA?!"], 330, 30, [140, 180], [BLUE, ORANGE])
    B.bubble(d, 1680, 90, "WHOOSH!", BLUE, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """PANCAKE PAPA?! - flat Papa, Froggy pumping him back up."""
    img = _room_bg(900, 520); d = ImageDraw.Draw(img)
    L = B.char_layer("papa", 0.95, mirror=True, mouth=0.9, brows=1, arm=170, arm_l=-170); L = L.resize((int(L.width * 0.24), L.height), Image.BICUBIC)
    _stick(img, L, 860, 1200, 12); d = ImageDraw.Draw(img)
    d.rectangle([1060, 960, 1100, 1120], fill=BLUE, outline=OUTL, width=5); d.line([(1080, 960), (880, 760)], fill=OUTL, width=8)
    img.paste(B.frog_img(0.6), (1100, 900), B.frog_img(0.6)); d = ImageDraw.Draw(img)
    door(d, 0.0)
    S.poppy_sticker(img, 0.44, 1680, 1080, 12, t=0.3, laugh=True, arm=170, arm_l=-170, mirror=True); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=False, laugh=True, arm=170, arm_l=-170), 1380, 1110, 12, rot=-6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["PANCAKE", "PAPA?!"], 360, 30, [150, 180], [ORANGE, PURP])
    B.bubble(d, 1680, 90, "WHAM!", RED, 1.1)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_fix_it_mix_up", (W, H))
