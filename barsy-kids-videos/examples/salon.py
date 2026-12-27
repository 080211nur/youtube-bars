"""Papa's Haircut Mix-Up! - 16:9 story cartoon, ~8 min (2026-12-25, third long video of the day: Poppy the Llama comes
for a wool trim, Rory the Raccoon visits for a tail brush).
Setting: TOWN the hair salon on Main Street (a big mirror with round lights, a pump-up salon chair, a shampoo sink,
shelves with bottles, a towel cart, a door with a bell), a scrolling MAIN STREET for the chase.
Story: Papa helps at the salon today! PLAN wash / cut / dry / style = NEW HAIRDO! -> ding-a-ling: Poppy and Rory come in
-> SONG 1 "Snip, Snip, Hooray!" -> count 5 combs -> TRY 1 way too much shampoo = BUBBLE PAPA (Froggy pops the bubbles)
-> TRY 2 pump, pump, the salon chair shoots up = BONK, the chair spins down = SPINNY PAPA -> call & response SNIP!
COMB! STYLE! -> which towel pile is Froggy in? -> TRY 3 the hair dryer on SUPER HIGH = POOF PAPA, a giant fluff ball
(hook), the wind pushes him across the room, Poppy's FLUFF POWER cushion catches him: "Two llamas?!" -> sub BONK ->
TRY 4 a powder puff... ACHOO = PINK PAPA -> sad -> Poppy: SIT still / a LITTLE shampoo / LOW and slow / TOGETHER ->
SONG 2 "Ten Little Curls" -> TWIST Froggy rides the towel cart out the door -> CHASE down Main Street (hydrant HOP, low
banner DUCK, soapy sidewalk SLIDE, balloon cart = BALLOON PAPA) -> QUIZ "What do we use to comb our hair?" -> Poppy's
fluff cushion stops the cart -> new hairdos, TA-DA! Rory comes back with a fluffy tail -> snip-snap dance -> reprise
party -> outro.
Hook (first 5 s): POOF PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
BX, KS = 480, 0.62
FX, FS = 640, 0.5
YX, YS = 1420, 0.36            # Poppy
RX, RS = 1700, 0.4             # Rory
DX0, DX1, DTOP = 80, 330, FL - 560          # salon door
MIRX = 830                     # mirror centre
SCX = 830                      # salon chair
SINKX = 1560                   # shampoo sink
SHADOW = (190, 120, 150)
PINKP = (255, 150, 200)

mel = S.mel
SONG1 = [
    mel("Snip, snip, snip, the scis ~sors sing,", "C5 C5 C5 E5 G5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Comb it, brush it, ev ~'ry thing!", "F5 F5 E5 D5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Wash it, rinse it, bub ~bles pop,", "G5 G5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Dry it, style it, curl the top!", "E5 F5 G5 A5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Pop ~py hums a sa ~lon song,", "C6 A5 G5 E5 F5 G5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Pom ~poms bounc ~ing all day long!", "A5 G5 F5 E5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Snip, snip, snip, hoo ~ray, hoo ~ray,", "G5 G5 G5 A5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("New hair ~dos for all to ~day!", "D5 E5 F5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, lit ~tle curls so bright,", "D5 D5 B4 G4 A4 B4 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, twist ~ing left and right,", "E5 E5 C5 A4 B4 C5 A4", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, bounc ~y, round and round,", "F#5 F#5 D5 B4 C5 D5 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Pop ~py's pom ~poms touch the ground!", "G5 F#5 E5 D5 C5 B4 A4", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, they spring and sway,", "B4 B4 D5 G5 F#5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, hoo ~ray, hoo ~ray!", "C5 D5 E5 F#5 G5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Ten bright curls, now count with me,", "G5 D5 B4 D5 C5 A4 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Cur ~ly friends for you and me!", "A4 B4 C5 D5 E5 F#5 G5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Sa ~lon fun with Pop ~py, yay!", "E5 F5 G5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 4")]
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
DRY3, HIGH3, POOF3, PUSH3, CUSH3, CATCH3, TWO3 = 1.4, 3.0, 4.0, 7.0, 8.4, 9.4, 12.2     # try3 (hair dryer)
HOOK_BEAT, HOOK_U = "try3", 6.2
HOOK_WORD, HOOK_COL, HOOK_CX, HOOK_CY, HOOK_RW = "POOF PAPA!", ORANGE, 820, 500, "Earlier that morning..."
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Papa, we're at the salon!"), ("open", 3.6, "papa", "I'm the helper today!"), ("open", 6.4, "kid", "Snip, snip!"),
    ("open", 9.0, "papa", "Easy! Watch me!"),
    ("plan", 0.6, "papa", "Wash, cut, dry..."), ("plan", 4.4, "kid", "...and a cool style!"), ("plan", 8.4, "star", "New hairdos!"),
    ("meet", 0.4, "kid", "Ding-a-ling! Who's that?"), ("meet", 3.0, "papa", "Our first customers!"), ("meet", 5.8, "poppy", "Hum-hum... FLUFF POWER!"),
    ("meet", 8.6, "kid", "Poppy! Rory!"), ("meet", 10.6, "poppy", "A little wool trim, please!"), ("meet", 13.0, "rory", "And a tail brush!"),
    ("meet", 15.2, "rory", "I'll be back later!"),
    ("count", 0.6, "poppy", "Let's count the combs!"), ("count", 9.0, "kid", "FIVE combs!"),
    ("try1", 0.6, "papa", "First, a shampoo!"), ("try1", 2.6, "papa", "A big squeeze!"), ("try1", 6.6, "kid", "Too many bubbles!"),
    ("try1", 9.6, "poppy", "A BUBBLE PAPA!"), ("try1", 12.0, "frog", "Ribbit! Pop, pop!"), ("try1", 17.6, "kid", "Silly bubbles!"),
    ("try2", 0.4, "papa", "Now, the salon chair!"), ("try2", 3.0, "papa", "Pump, pump, pump!"), ("try2", 8.2, "papa", "Up here! Help!"),
    ("try2", 10.4, "poppy", "A ROCKET CHAIR PAPA!"), ("try2", 12.0, "frog", "Ribbit! Going down!"), ("try2", 16.6, "papa", "So dizzy!"),
    ("callresp", 0.6, "poppy", "Say it with us!"), ("callresp", 4.6, "poppy", "Now COMB!"), ("callresp", 8.6, "kid", "And... STYLE!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "poppy", "In the towels!"), ("froggy", 7.0, "poppy", "Which towels is Froggy?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Surprise!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.2, "papa", "Now, the hair dryer!"), ("try3", 2.2, "papa", "Super high!"), ("try3", 6.8, "kid", "Papa! Look out!"),
    ("try3", 8.4, "poppy", "Hum-hum... FLUFF POWER!"), ("try3", 12.6, "kid", "Two llamas?!"), ("try3", 15.0, "poppy", "Hello, twin!"),
    ("try3", 18.0, "papa", "I'm so fluffy!"),
    ("try4", 0.4, "papa", "Last, a little powder!"), ("try4", 3.6, "papa", "Ah... ah..."), ("try4", 8.6, "kid", "Papa is PINK!"),
    ("try4", 10.6, "poppy", "A PINK PAPA!"), ("try4", 15.4, "papa", "Pretty in pink!"),
    ("sad", 1.0, "papa", "Salons are too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "poppy", "I know salon tricks!"), ("lesson", 3.6, "poppy", "Sit still..."), ("lesson", 7.2, "poppy", "...low and slow!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "poppy", "Let's count curls!"),
    ("twist", 0.6, "kid", "Look! Froggy!"), ("twist", 2.6, "frog", "Ribbit! Wheee!"), ("twist", 5.6, "kid", "The towel cart!"),
    ("twist", 8.6, "papa", "Come back, Froggy!"), ("twist", 11.6, "poppy", "Follow that cart!"), ("twist", 13.8, "poppy", "Hum-hum... GO!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "poppy", "A hydrant! HOP!"), ("chase", 12.4, "kid", "A low sign!"),
    ("chase", 16.6, "poppy", "DUCK!"), ("chase", 22.0, "kid", "Soapy sidewalk!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "poppy", "Balloons! Look out!"), ("chase", 36.6, "papa", "Balloon hair!"), ("chase", 40.4, "kid", "It's turning back!"),
    ("land", 0.8, "kid", "It's coming!"), ("land", 3.0, "poppy", "FLUFF POWER!"), ("land", 7.4, "kid", "It stopped!"),
    ("land", 10.8, "papa", "Hooray for Poppy!"), ("land", 14.2, "kid", "The fluffiest!"),
    ("final", 0.6, "poppy", "Now, all together!"), ("final", 3.6, "kid", "My cool new hair!"), ("final", 7.0, "papa", "My shiny swoop!"),
    ("final", 11.0, "rory", "Look at my fluffy tail!"), ("final", 13.6, "kid", "Rory is back!"), ("final", 16.0, "poppy", "Party time!"),
    ("dance", 1.8, "poppy", "Snip-snap dance!"), ("dance", 5.0, "kid", "Snip, snip!"), ("dance", 9.2, "papa", "Comb, comb!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def door(d, open_=0.0):
    d.rectangle([DX0 - 24, DTOP - 24, DX1 + 24, FL], fill=(230, 120, 160), outline=OUTL, width=6)
    if open_ > 0.3:
        d.rectangle([DX0, DTOP, DX1, FL], fill=(200, 235, 255)); d.rectangle([DX0, FL - 140, DX1, FL], fill=(190, 190, 200)); return
    d.rectangle([DX0, DTOP, DX1, FL], fill=(255, 255, 255), outline=OUTL, width=6)
    d.rectangle([DX0 + 30, DTOP + 30, DX1 - 30, DTOP + 300], fill=(190, 230, 255), outline=OUTL, width=5)
    d.ellipse([DX1 - 52, DTOP + 330, DX1 - 24, DTOP + 358], fill=YEL, outline=OUTL, width=3)
    d.ellipse([DX0 + 100, DTOP - 70, DX0 + 150, DTOP - 20], fill=YEL, outline=OUTL, width=4)
def mirror(d, t=0.0):
    d.rounded_rectangle([MIRX - 300, 120, MIRX + 300, 540], radius=60, fill=(220, 240, 250), outline=OUTL, width=10)
    d.line([(MIRX - 200, 180), (MIRX - 80, 300)], fill=(255, 255, 255), width=18); d.line([(MIRX - 160, 160), (MIRX - 120, 200)], fill=(255, 255, 255), width=12)
    for k in range(7):
        a = math.pi + math.pi * k / 6; x, y = MIRX + 320 * math.cos(a), 330 + 230 * math.sin(a)
        d.ellipse([x - 20, y - 20, x + 20, y + 20], fill=(255, 245, 180), outline=OUTL, width=4)
def chair(d, x, lift=0.0, rot=0.0, s=1.0):
    base = FL + 10
    d.ellipse([x - 130, base - 26, x + 130, base + 10], fill=(150, 150, 165), outline=OUTL, width=5)
    col_top = base - 110 - lift
    d.rectangle([x - 20, col_top, x + 20, base - 14], fill=(190, 190, 205), outline=OUTL, width=5)
    d.rectangle([x + 60, base - 40, x + 130, base - 22], fill=(120, 120, 135), outline=OUTL, width=4)
    w = 150 * (0.35 + 0.65 * abs(math.cos(rot)))
    d.rounded_rectangle([x - w, col_top - 60, x + w, col_top], radius=20, fill=(225, 50, 90), outline=OUTL, width=6)
    d.rounded_rectangle([x - w * 0.9, col_top - 330, x + w * 0.9, col_top - 50], radius=40, fill=(235, 70, 110), outline=OUTL, width=6)
def bottle(d, x, base, col, s=1.0):
    d.rounded_rectangle([x - 26 * s, base - 110 * s, x + 26 * s, base], radius=int(14 * s), fill=col, outline=OUTL, width=max(2, int(4 * s)))
    d.rectangle([x - 10 * s, base - 136 * s, x + 10 * s, base - 108 * s], fill=(255, 255, 255), outline=OUTL, width=max(2, int(3 * s)))
    d.ellipse([x - 14 * s, base - 76 * s, x + 14 * s, base - 48 * s], fill=(255, 255, 255))
def comb(d, x, y, s=1.0, col=PINK, rot=0.0):
    ca, sa = math.cos(rot), math.sin(rot)
    def R(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    d.polygon([R(-70, -18), R(70, -18), R(70, 4), R(-70, 4)], fill=col, outline=OUTL)
    for k in range(10): d.line([R(-62 + 14 * k, 4), R(-62 + 14 * k, 30)], fill=col, width=max(2, int(6 * s)))
def towels(d, x, base, s=1.0):
    for j, col in enumerate((PINK, TEAL, YEL, PURP, (255, 255, 255))):
        d.rounded_rectangle([x - 130 * s, base - 46 * s * (j + 1), x + 130 * s, base - 46 * s * j], radius=int(18 * s), fill=col, outline=OUTL, width=max(2, int(4 * s)))
def cart(d, x, base, s=1.0, t=0.0, moving=False):
    for wx in (-110, 110):
        a = t * 14 if moving else 0.0
        d.ellipse([x + wx * s - 26 * s, base - 52 * s, x + wx * s + 26 * s, base], fill=(70, 70, 85), outline=OUTL, width=max(2, int(4 * s)))
        d.line([(x + wx * s, base - 26 * s), (x + wx * s + 18 * s * math.cos(a), base - 26 * s + 18 * s * math.sin(a))], fill=(200, 200, 210), width=3)
    d.rectangle([x - 150 * s, base - 300 * s, x - 136 * s, base - 40 * s], fill=(190, 190, 205), outline=OUTL, width=3)
    d.rectangle([x + 136 * s, base - 300 * s, x + 150 * s, base - 40 * s], fill=(190, 190, 205), outline=OUTL, width=3)
    for yy in (base - 60 * s, base - 180 * s, base - 300 * s): d.rectangle([x - 150 * s, yy - 10 * s, x + 150 * s, yy + 6 * s], fill=(190, 190, 205), outline=OUTL, width=3)
    for j, col in enumerate((PINK, TEAL, YEL)): d.rounded_rectangle([x - 120 * s, base - 120 * s - 40 * j * s, x + 120 * s, base - 76 * s - 40 * j * s], radius=int(14 * s), fill=col, outline=OUTL, width=3)
def dryer(d, x, y, s=1.0, on=False, t=0.0, left=True):
    sx = -1 if left else 1
    d.rounded_rectangle([x - 70 * s, y - 50 * s, x + 70 * s, y + 50 * s], radius=int(40 * s), fill=(150, 80, 200), outline=OUTL, width=max(3, int(6 * s)))
    d.rectangle([x + sx * 60 * s, y - 30 * s, x + sx * 140 * s, y + 30 * s] if sx > 0 else [x - 140 * s, y - 30 * s, x - 60 * s, y + 30 * s], fill=(170, 100, 220), outline=OUTL, width=max(3, int(5 * s)))
    d.rounded_rectangle([x - 22 * s, y + 30 * s, x + 22 * s, y + 140 * s], radius=int(12 * s), fill=(150, 80, 200), outline=OUTL, width=max(3, int(5 * s)))
    if on:
        for k in range(4): xx = x + sx * (160 + 40 * k) * s; yy = y + (k - 1.5) * 20 * s; d.line([(xx, yy), (xx + sx * 60 * s, yy + 8 * math.sin(t * 20 + k))], fill=(255, 255, 255), width=6)
def puff_tool(d, x, y, s=1.0):
    d.ellipse([x - 70 * s, y - 50 * s, x + 70 * s, y + 50 * s], fill=PINKP, outline=OUTL, width=max(3, int(5 * s)))
    d.rounded_rectangle([x - 20 * s, y - 70 * s, x + 20 * s, y - 40 * s], radius=10, fill=(255, 255, 255), outline=OUTL, width=3)
def foam(d, cx, cy, r, t, seed=1):
    rnd = random.Random(seed)
    blobs = [(cx + rnd.uniform(-1, 1) * r * 0.8, cy + rnd.uniform(-1, 0.6) * r * 0.7, r * rnd.uniform(0.32, 0.5)) for _ in range(14)]
    for (bx, by, br) in blobs: d.ellipse([bx - br - 6, by - br - 6, bx + br + 6, by + br + 6], fill=OUTL)
    for (bx, by, br) in blobs: d.ellipse([bx - br, by - br, bx + br, by + br], fill=(250, 252, 255))
    for k, (bx, by, br) in enumerate(blobs[:8]): d.arc([bx - br * 0.6, by - br * 0.6, bx + br * 0.4, by + br * 0.4], 190, 260, fill=(190, 215, 240), width=5)
def bubble(d, x, y, r):
    d.ellipse([x - r, y - r, x + r, y + r], outline=(120, 180, 230), width=max(2, int(r / 8)))
    d.arc([x - r * 0.6, y - r * 0.6, x + r * 0.2, y + r * 0.2], 190, 260, fill=(255, 255, 255), width=max(2, int(r / 6)))
def foam_on(d, a, t, k):
    if k <= 0: return
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    foam(d, x, hy - 200 * s - 280 * k * s, (200 + 160 * k) * s, t, seed=3)
def poof_on(d, a, t, k):
    if k <= 0: return
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]) - 30
    R = (230 + 170 * k) * s
    pts = []
    for j in range(24):
        an = j * math.pi / 12; rr = R * (1 + 0.08 * math.sin(an * 5 + t * 6))
        pts.append((x + rr * math.cos(an), hy + rr * 0.95 * math.sin(an)))
    for (px_, py_) in pts: d.ellipse([px_ - 60 * s - 7, py_ - 60 * s - 7, px_ + 60 * s + 7, py_ + 60 * s + 7], fill=OUTL)
    d.ellipse([x - R - 7, hy - R * 0.95 - 7, x + R + 7, hy + R * 0.95 + 7], fill=OUTL)
    for (px_, py_) in pts: d.ellipse([px_ - 60 * s, py_ - 60 * s, px_ + 60 * s, py_ + 60 * s], fill=S.PL_C)
    d.ellipse([x - R, hy - R * 0.95, x + R, hy + R * 0.95], fill=S.PL_C)
    for j in range(10):
        an = j * 0.63 + 0.3; rr = R * 0.6
        d.arc([x + rr * math.cos(an) - 40 * s, hy + rr * math.sin(an) - 26 * s, x + rr * math.cos(an) + 40 * s, hy + rr * math.sin(an) + 26 * s], 20, 160, fill=S.PL_CS, width=max(3, int(7 * s)))
    # Papa's round ears poke out of the top, the face peeks out of the middle of the fluff
    for sx in (-1, 1):
        ex, ey = x + sx * R * 0.62, hy - R * 0.78
        d.ellipse([ex - 62 * s, ey - 62 * s, ex + 62 * s, ey + 62 * s], fill=(245, 245, 250), outline=OUTL, width=5)
        d.ellipse([ex - 34 * s, ey - 34 * s, ex + 34 * s, ey + 34 * s], fill=(255, 185, 200))
    fy = hy + 40 * s
    for sx in (-1, 1):
        ex, ey = x + sx * 80 * s, fy - 20 * s
        d.ellipse([ex - 40 * s, ey - 48 * s, ex + 40 * s, ey + 48 * s], fill=(255, 255, 255), outline=OUTL, width=5)
        d.ellipse([ex - 18 * s, ey - 16 * s, ex + 18 * s, ey + 24 * s], fill=(70, 140, 80), outline=OUTL, width=3)
        d.ellipse([ex - 6 * s, ey - 8 * s, ex + 4 * s, ey + 2 * s], fill=(255, 255, 255))
    d.polygon([(x - 20 * s, fy + 50 * s), (x + 20 * s, fy + 50 * s), (x, fy + 72 * s)], fill=(255, 140, 160), outline=OUTL)
    d.chord([x - 50 * s, fy + 80 * s, x + 50 * s, fy + 160 * s], 0, 180, fill=(170, 40, 60), outline=OUTL, width=4)
    for sx in (-1, 1): d.chord([x + (sx * 56 - 40) * s if sx > 0 else x - 96 * s, fy + 60 * s, x + (sx * 56 + 40) * s if sx > 0 else x - 16 * s, fy + 96 * s], 180, 360, fill=(110, 80, 70), outline=OUTL, width=3)
def pink_on(d, a, t, k=1.0):
    if k <= 0: return
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); rnd = random.Random(9)
    for j in range(int(70 * k)):
        px_ = x + rnd.uniform(-1, 1) * 260 * s; py_ = rnd.uniform(hy - 260 * s, a["feet"] - 30)
        r = rnd.uniform(8, 18); d.ellipse([px_ - r, py_ - r, px_ + r, py_ + r], fill=PINKP)
    for sx in (-1, 1): d.ellipse([x + sx * 150 * s - 50, hy + 40 * s - 30, x + sx * 150 * s + 50, hy + 40 * s + 30], fill=(255, 110, 170))
def balloons_on(d, a, t):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 220 * s
    for j, (dx, dy, col) in enumerate(((-120, -230, RED), (0, -300, BLUE), (120, -230, YEL), (-60, -360, GREEN), (70, -380, PINK))):
        bx, by = x + dx + 10 * math.sin(t * 2 + j), top + dy + 8 * math.sin(t * 3 + j)
        d.line([(x, top), (bx, by + 50)], fill=OUTL, width=3)
        d.ellipse([bx - 44, by - 56, bx + 44, by + 50], fill=col, outline=OUTL, width=4); d.ellipse([bx - 22, by - 36, bx - 6, by - 14], fill=(255, 255, 255))
def rory_tail_bow(d, x, feet, t):
    for k in range(5): B.star(d, x - 160 + 40 * math.sin(t * 3 + k), feet - 260 - 60 * k * 0.3 + 30 * math.cos(t * 2 + k), 16, YEL)

# ---------------- backgrounds ----------------
def make_salon():
    img = Image.new("RGB", (W, H), (255, 225, 235)); d = ImageDraw.Draw(img)
    for x in range(0, W, 120): d.rectangle([x, 0, x + 60, FL - 120], fill=(255, 235, 242))
    d.rectangle([0, FL - 300, W, FL - 120], fill=(180, 230, 220)); d.line([(0, FL - 300), (W, FL - 300)], fill=OUTL, width=4)
    d.rectangle([0, FL - 140, W, FL - 120], fill=(230, 120, 160), outline=OUTL, width=4)
    for i in range(0, W, 80):
        for j, y in enumerate(range(FL - 120, H, 80)): d.rectangle([i, y, i + 80, y + 80], fill=(255, 255, 255) if (i // 80 + j) % 2 == 0 else (60, 60, 80))
    d.line([(0, FL - 120), (W, FL - 120)], fill=OUTL, width=4)
    mirror(d)
    d.line([(SCX, 0), (SCX, 30)], fill=OUTL, width=6); d.chord([SCX - 90, 10, SCX + 90, 110], 180, 360, fill=(255, 230, 120), outline=OUTL, width=5)
    # sign
    d.rounded_rectangle([1200, 40, 1720, 150], radius=40, fill=(255, 255, 255), outline=OUTL, width=8)
    B.big_text(d, (1460, 95), "HAIR SALON", 70, MAG, 1.0)
    # shelf with bottles
    d.rectangle([1250, 300, 1700, 322], fill=(230, 120, 160), outline=OUTL, width=5)
    for k, col in enumerate((TEAL, PINK, YEL, PURP, BLUE, ORANGE)): bottle(d, 1290 + 76 * k, 300, col, 0.8)
    # shampoo sink
    d.rectangle([SINKX - 170, FL - 330, SINKX + 170, FL - 120], fill=(255, 255, 255), outline=OUTL, width=6)
    d.chord([SINKX - 190, FL - 420, SINKX + 190, FL - 250], 0, 180, fill=(170, 220, 240), outline=OUTL, width=6)
    d.rectangle([SINKX + 110, FL - 460, SINKX + 130, FL - 340], fill=(190, 190, 205), outline=OUTL, width=4)
    d.rounded_rectangle([SINKX + 40, FL - 476, SINKX + 130, FL - 450], radius=10, fill=(190, 190, 205), outline=OUTL, width=4)
    # plant
    d.polygon([(1830, FL - 120), (1900, FL - 120), (1890, FL - 10), (1840, FL - 10)], fill=(240, 150, 80), outline=OUTL)
    for k in range(5): a = math.pi * (0.15 + 0.175 * k); d.ellipse([1865 + 70 * math.cos(a) - 26, FL - 150 - 80 * math.sin(a) - 16, 1865 + 70 * math.cos(a) + 26, FL - 150 - 80 * math.sin(a) + 16], fill=(70, 170, 80), outline=OUTL, width=3)
    return img
SALON = make_salon()
SHOPS = [("BAKERY", (255, 200, 150)), ("TOYS", (190, 220, 255)), ("FLOWERS", (255, 200, 230)), ("BOOKS", (200, 240, 200))]
def make_street_tile(i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    LK.sky(d, W, 420)
    rnd = random.Random(60 + i)
    for k in range(2):
        name, col = SHOPS[(2 * i + k) % 4]; x0 = 60 + 960 * k; x1 = x0 + 860
        d.rectangle([x0, 140, x1, FL - 120], fill=col, outline=OUTL, width=6)
        d.rectangle([x0 + 60, 180, x1 - 60, 270], fill=(255, 255, 255), outline=OUTL, width=5); B.big_text(d, ((x0 + x1) / 2, 225), name, 64, RC[(i + k) % 6], 1.0)
        for j in range(6): d.polygon([(x0 + 20 + 137 * j, 300), (x0 + 157 + 137 * j, 300), (x0 + 157 + 137 * j, 360), (x0 + 88 + 137 * j, 390), (x0 + 20 + 137 * j, 360)], fill=[(255, 255, 255), RC[(i + k) % 6]][j % 2], outline=OUTL)
        d.rectangle([x0 + 80, 420, x0 + 500, FL - 200], fill=(200, 235, 255), outline=OUTL, width=6)
        d.rectangle([x0 + 600, 420, x1 - 80, FL - 120], fill=(170, 110, 70), outline=OUTL, width=6)
    d.rectangle([0, FL - 120, W, H], fill=(215, 215, 220))
    for x in range(0, W, 160): d.line([(x, FL - 120), (x - 60, H)], fill=(190, 190, 200), width=4)
    d.line([(0, FL - 120), (W, FL - 120)], fill=OUTL, width=4)
    d.rectangle([0, H - 40, W, H], fill=(120, 120, 130))
    return img
_TILES = {}
def strip_bg(scroll):
    i0 = int(scroll // W); off = scroll - i0 * W
    for i in (i0 % 4, (i0 + 1) % 4):
        if i not in _TILES: _TILES[i] = make_street_tile(i)
    img = Image.new("RGB", (W, H)); img.paste(_TILES[i0 % 4], (int(-off), 0)); img.paste(_TILES[(i0 + 1) % 4], (int(W - off), 0))
    return img

# ---------------- audio ----------------
def snip(mix, st, amp=0.12): mix.tone(st, 2600, 0.03, amp, "glock"); mix.tone(st + 0.06, 3100, 0.03, amp * 0.8, "glock")
def blow(mix, st, dur=2.0, amp=0.1):
    n = int(dur * K.SR); rnd = np.random.RandomState(int(st) % 50 + 3)
    x = np.convolve(rnd.randn(n), np.ones(5) / 5, mode="same") * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / (0.15 * K.SR))
    mix.add(st, x * amp * 3)
def build_audio(path): return LK.build_audio(sys.modules[__name__], path)

A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112); chimes(mix, T + 0.3)
    for k in range(4): snip(mix, T + 6.6 + 0.3 * k)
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
    for k in range(5): mix.tone(T + 0.2 + 0.08 * k, 2093.0, 0.1, 0.06, "glock")
    fluffs(mix, T + 5.4, 0.3); mix.pop(T + 6.6, 0.4); chimes(mix, T + 6.8, 0.12)
    ST.bed(mix, T + 6.6, T + 17, "happy", 0.34, 112)
    mix.add(T + 9.4, B.word_yay(), 0.9, mouth="kid")
    for k in range(4): mix.tone(T + 15.6 + 0.3 * k, 160, 0.1, 0.08, "bass")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["poppy"] * 2 + ["all"] * 2, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] in (0, 6): [snip(mix, L["t0"] + 0.27 * k, 0.08) for k in range(3)]
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
COMB5 = [(560, 300, RED), (780, 230, BLUE), (1000, 300, YEL), (1220, 230, GREEN), (1440, 300, PURP)]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 104)
    for k, st in enumerate(COUNT_C): LK.ding(mix, T + st, k, ("C5", "D5", "E5", "G5", "C6")); mix.pop(T + st, 0.2)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
SQZ1, FOAM1, BIG1, POPS1, RINSE1 = 2.0, 3.6, 6.0, 12.0, 15.0
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + FOAM1, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(3): mix.tone(T + SQZ1 + 0.4 * k, 300 - 40 * k, 0.15, 0.1, "bass")
    for k in range(int((BIG1 - FOAM1) / 0.12)): mix.pop(T + FOAM1 + 0.12 * k, 0.08)
    mix.riser(T + FOAM1, BIG1 - FOAM1, 0.1); mix.add(T + BIG1, whoa(3), 0.8, mouth="papa")
    ST.bed(mix, T + BIG1, T + RINSE1, "sneaky", 0.3, 104); mix.add(T + 7.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(6): mix.pop(T + POPS1 + 0.35 * k, 0.4)
    mix.add(T + RINSE1, S.whoosh(0.8, 0.35, False, seed=8)); ST.bed(mix, T + RINSE1 + 0.6, T + 21, "happy", 0.3, 112)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
PUMP2, ZOOM2, BONK2, DOWN2, SPIN2, STOP2 = 1.6, 6.4, 7.2, 12.4, 12.6, 14.8
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + ZOOM2, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(8): mix.tone(T + PUMP2 + 0.55 * k, 200 + 25 * k, 0.12, 0.1, "wood"); mix.add(T + PUMP2 + 0.55 * k + 0.1, S.whistle_slide(400 + 40 * k, 500 + 40 * k, 0.15, 0.04))
    mix.add(T + ZOOM2, S.whistle_slide(400, 1600, 0.8, 0.12)); bonk(mix, T + BONK2, 0.5); mix.thud(T + BONK2, 0.4)
    ST.bed(mix, T + BONK2 + 0.4, T + DOWN2, "sneaky", 0.3, 104); mix.add(T + 9.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.tone(T + DOWN2 - 0.2, 600, 0.1, 0.1, "wood")
    for k in range(10): swish(mix, T + SPIN2 + 0.2 * k, 0.14)
    mix.add(T + SPIN2, S.whistle_slide(1400, 400, 2.0, 0.1)); mix.boing(T + STOP2, 0.4)
    ST.bed(mix, T + STOP2, T + 21, "happy", 0.3, 112)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(6): snip(mix, T + 1.6 + 0.45 * k, 0.12)
    for k in range(4): swish(mix, T + 5.6 + 0.6 * k, 0.1)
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
    ST.bed(mix, T, T + DRY3, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    mix.tone(T + DRY3, 800, 0.05, 0.1, "wood"); blow(mix, T + DRY3, HIGH3 - DRY3, 0.06)
    mix.tone(T + HIGH3, 900, 0.05, 0.12, "wood"); blow(mix, T + HIGH3, CUSH3 - HIGH3 + 0.6, 0.14)
    mix.add(T + POOF3, S.whistle_slide(300, 1200, 0.8, 0.1)); fluffs(mix, T + POOF3 + 0.4, 0.3); mix.pop(T + POOF3 + 1.0, 0.5)
    mix.add(T + POOF3 + 1.2, whoa(6), 0.8, mouth="papa"); ST.bed(mix, T + POOF3 + 1.0, T + CATCH3, "chase", 0.32)
    for k in range(5): swish(mix, T + PUSH3 + 0.3 * k, 0.14)
    fluffs(mix, T + CUSH3 + 0.4, 0.3); mix.boing(T + CATCH3, 0.7)
    for k in range(3): mix.boing(T + CATCH3 + 0.6 + 0.5 * k, 0.3 - 0.07 * k)
    ST.bed(mix, T + CATCH3 + 0.4, T + 22, "happy", 0.3, 116); mix.add(T + TWO3 + 0.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.clap(T + 19.4 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
PAT4, TICKLE4, ACHOO4, CLEAR4 = 1.6, 3.6, 6.0, 7.8
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + ACHOO4, "sneaky", 0.3, 108); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(4): mix.pop(T + PAT4 + 0.45 * k, 0.15)
    for k in range(3): mix.add(T + TICKLE4 + 0.7 * k, S.whistle_slide(500 + 150 * k, 700 + 200 * k, 0.4, 0.05))
    mix.add(T + ACHOO4, S.whoosh(1.0, 0.5, False, seed=13)); mix.thud(T + ACHOO4, 0.4); mix.pop(T + ACHOO4 + 0.1, 0.6)
    ST.bed(mix, T + CLEAR4, T + 19, "happy", 0.3, 112); mix.add(T + 9.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(3): mix.chime(T + 12.6 + 0.4 * k, (1568.0,), 0.06)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("SIT still", 1.0, 3.0), ("A LITTLE soap", 3.6, 5.0), ("LOW and slow", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    LK.steps_audio(mix, T, STEPS)
    for k in range(3): snip(mix, T + 5.6 + 0.4 * k, 0.06)
    fluffs(mix, T + 18.6, 0.1)
CL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): CL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
CURL10 = [(520 + 110 * k, 110) for k in range(10)]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["poppy"] * 2 + ["all"] * 6, chords=("G", "D", "C", "G"))
    for k, ht in enumerate(CL_T): mix.boing(ht, 0.12); mix.tone(ht, NOTE[["G5", "A5", "B5", "C6", "D6", "E6", "F#6", "G6", "A6", "B6"][k]], 0.15, 0.07, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPIN_U, ROLL_U, AWAY_U = 2.0, 3.6, 7.0
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + ROLL_U, "happy", 0.32, 112); mix.boing(T + HOPIN_U, 0.5); mix.thud(T + HOPIN_U + 0.8, 0.2)
    for k in range(int((AWAY_U - ROLL_U) / 0.12)): mix.tone(T + ROLL_U + 0.12 * k, 150 + 5 * k, 0.1, 0.05, "wood")
    for k in range(5): mix.tone(T + AWAY_U - 0.6 + 0.08 * k, 2093.0, 0.1, 0.05, "glock")
    ST.bed(mix, T + AWAY_U, T + 17, "chase", 0.34); fluffs(mix, T + 14.0, 0.2)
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
    for k in range(6): mix.pop(T + tu + 0.15 * k, 0.12)
    su = EV[3][1] + PAPA_LAG; mix.thud(T + su, 0.3); mix.add(T + su, S.whistle_slide(300, 900, 0.6, 0.1)); mix.pop(T + su + 0.3, 0.3)
    hums(mix, T + 39.6, 0.06); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T): LK.quiz_audio(mix, T)
POOF_U, BUMP_U, HOPF_U = 3.0, 5.0, 8.6
@a
def A_land(mix, T):
    ST.bed(mix, T, T + POOF_U, "chase", 0.3)
    for k in range(int(BUMP_U / 0.12)): mix.tone(T + 0.12 * k, 160, 0.1, 0.04, "wood")
    fluffs(mix, T + POOF_U, 0.34); mix.boing(T + BUMP_U, 0.7)
    for k in range(3): mix.boing(T + BUMP_U + 0.6 + 0.5 * k, 0.3 - 0.07 * k)
    ST.bed(mix, T + BUMP_U, T + 18, "happy", 0.3, 116)
    mix.boing(T + HOPF_U, 0.5); mix.pop(T + HOPF_U + 0.7, 0.5); chimes(mix, T + HOPF_U + 0.8, 0.14)
    mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
TADA = [(1.4, "kid"), (4.6, "papa"), (7.8, "poppy")]
ROR_U = 10.4
@a
def A_final(mix, T):
    ST.bed(mix, T, T + 19, "happy", 0.34, 108)
    for k, (st, _) in enumerate(TADA): mix.riser(T + st - 0.6, 0.6, 0.08); mix.pop(T + st, 0.4); chimes(mix, T + st + 0.1, 0.1)
    for k in range(5): mix.tone(T + ROR_U + 0.08 * k, 2093.0, 0.1, 0.06, "glock")
    mix.add(T + 14.4, B.word_yay(), 1.0, mouth="kid"); mix.add(T + 17.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(14): snip(mix, T + k + 0.5, 0.07)
    mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T): LK.party_audio(mix, T, L3, BPM3, TL.dur["party"])
@a
def A_outro(mix, T): LK.outro_audio(mix, T)

MOUTH = {}

# ---------------- scene helpers ----------------
def pp_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=False); k.update(kw); s = k.pop("s", YS)
    return sc.actor("poppy", "poppy", x, feet, s, **k)
def room(sc, chair_lift=0.0, chair_rot=0.0, chair_x=SCX, door_open=0.0, cart_on=True):
    t = sc.t
    sc.back.append(lambda img, d: door(d, door_open))
    sc.back.append(lambda img, d: chair(d, chair_x, chair_lift, chair_rot))
    if cart_on: sc.back.append(lambda img, d: cart(d, 1230, FL + 10, 0.8, t))
def cast(sc, papa=True, kid=True, frog=True, star=True, poppy=True, rory=False):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX + 280, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 1100 + 30 * math.sin(t * 0.9), 200 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if poppy: pp_at(sc, YX + 160, FL, z=3, arm=30 + 8 * br, mirror=False)
    if rory: sc.actor("rory", "rory", RX, FL, RS, z=2, arm=30 + 8 * br, arm_l=-30, look=(-12, 4), mirror=True)
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def setup(sc):
    sc.foam = 0.0; sc.poof = 0.0; sc.pink = 0.0; sc.balloons = False
def background(sc):
    if sc.bg == "strip": return strip_bg(sc.scroll)
    return SALON.copy()
def post_actor(img, d, a, t, sc):
    if a["kind"] != "papa" or abs(a.get("rot", 0.0)) > 0.5: return img
    if sc.pink: pink_on(d, a, t, sc.pink)
    if sc.foam: foam_on(d, a, t, sc.foam)
    if sc.poof: poof_on(d, a, t, sc.poof)
    if sc.balloons: balloons_on(d, a, t)
    return img
def bubble_adjust(who, a, hx, hy, sc):
    if who == "papa" and (sc.foam > 0.3 or sc.poof > 0.3 or sc.balloons): hy -= 200
    return hx, max(150, hy)

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc, poppy=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    if u < 3.4: Kd.update(arm=170, arm_l=-170, laugh=u > 0.8, feet=hop(u, 6, 30))
    if 3.6 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True)
    if 6.4 < u < 9.0:
        Kd.update(arm=170, arm_l=-60, mouth=0.8); q = (u * 3) % 1
        sc.over.append(lambda img, d: comb(d, BX + 150, 560 + (10 if q < 0.5 else 0), 1.0, PINK, -0.4))
        sc.word("SNIP! SNIP!", 760, 300, 100, PINK, u - 6.4)
    if u > 9.2: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 620, "Salon Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc): room(sc); cast(sc, poppy=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_icon(d, k, cx, cy):
    if k == 0: bottle(d, cx, cy + 40, TEAL, 0.55)
    elif k == 1:
        for sx in (-1, 1): d.ellipse([cx + sx * 16 - 14, cy + 14, cx + sx * 16 + 14, cy + 42], outline=OUTL, width=5)
        d.line([(cx - 10, cy + 18), (cx + 16, cy - 40)], fill=(150, 150, 170), width=8); d.line([(cx + 10, cy + 18), (cx - 16, cy - 40)], fill=(150, 150, 170), width=8)
    elif k == 2: dryer(d, cx + 10, cy - 10, 0.35)
    elif k == 3: comb(d, cx, cy, 0.5, PINK)
    else: d.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], fill=S.PL_C, outline=OUTL, width=4); B.star(d, cx + 30, cy - 30, 18, YEL)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc, poppy=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: LK.plan_card(d, 1240, 330, 1000, 330, step, u, ["WASH", "CUT", "DRY", "STYLE", "NEW HAIRDO!"], plan_icon))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=260); sc.A["frog"].update(x=420)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1240, 600), "= NEW HAIRDO!", 80, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

@v
def V_meet(sc):
    u, t = sc.u, sc.t
    room(sc, door_open=1.0 if 3.6 < u < 16.4 else 0.0); cast(sc, poppy=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    Kd.update(x=760, look=(-40, -10), mirror=False); P.update(x=1080, look=(-40, -10), mirror=False); sc.A["frog"].update(x=920)
    if u < 1.6: sc.word("DING-A-LING!", 600, 300, 110, PURP, u - 0.1)
    if u < 4.0: Kd.update(arm=150, arm_l=-40, mouth=0.6 if u > 0.4 else 0.0)
    if u > 4.0:
        q = u - 4.0
        if 1.4 < q < 2.6: sc.word("FLUFF POWER!", 1450, 300, 120, MAG, q - 1.4)
        px = 200 + 340 * ease(clamp(q / 1.4))
        pp_at(sc, px, FL, fluff=1.0 if 1.4 < q < 2.8 else 0.0, arm=170 if q < 4.0 else 95, arm_l=-170 if q < 4.0 else -60, laugh=q > 1.6, z=7, mirror=True, hum=1.2 < q < 1.8, run=1.0 if q < 1.4 else 0.0)
        if u < 15.6:
            rx = -100 + 330 * ease(clamp((q - 1.0) / 1.4))
            sc.actor("rory", "rory", rx, FL, RS, z=6, mirror=False, laugh=q > 3.0, arm=150 if 8.4 < u < 14 else 30, arm_l=-30, run=1.0 if q < 2.4 else 0.0, tailup=1.0 if u > 12.8 else 0.0)
        else:
            r = u - 15.6; sc.actor("rory", "rory", 230 - 500 * ease(clamp(r / 1.2)), FL, RS, z=6, mirror=True, arm=150, arm_l=-150, laugh=True, run=1.0)
        if 8.4 < u < 10.6: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 26)); P.update(arm=150, arm_l=-150, laugh=True)
        if 8.4 < u < 10.2: sc.word("POPPY & RORY!", 1000, 230, 100, MAG, u - 8.4)
        if 10.6 < u < 13.0: sc.word("TRIM, PLEASE!", 1400, 420, 80, PINK, u - 10.6)
        if u > 12.6: Kd.update(laugh=True)

@v
def V_song1(sc):
    t = sc.t; room(sc); cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 400), ("papa", 1100)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    C = sc.A["poppy"]; C.update(x=1560 + 40 * math.sin(ph * math.pi / 4), laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    sc.A["frog"].update(x=640, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li in (4, 5): C.update(hum=True, laugh=False)
    if li in (2, 3): sc.over.append(lambda img, d: [bubble(d, 300 + 260 * k + 30 * math.sin(t + k), 600 - ((t * 120 + k * 90) % 500), 30 + 6 * (k % 3)) for k in range(6)])

@v
def V_count(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); C = sc.A["poppy"]
    sc.A["kid"].update(look=(30, -40), x=300); sc.A["papa"].update(look=(30, -40), x=1100); sc.A["frog"].update(x=480)
    n = sum(1 for st in COUNT_C if u >= st + 0.3)
    def combs(img, d):
        for k, st in enumerate(COUNT_C):
            if u > st:
                x, y, col = COMB5[k]; q = pop(u - st, 0.3)
                comb(d, x, y - 40 * (1 - q) + 6 * math.sin(t * 2 + k), 1.3 * max(0.1, q), col, 0.15 * math.sin(t * 2 + k))
    sc.over.append(combs)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), COMB5[k][0], COMB5[k][1] + 120, 100, RED, u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=170, arm_l=-40, feet=hop(u - st, 6, 30))
    sc.ui.append(LK.dots_ui(n, 5, draw=lambda d, x, cy: comb(d, x, cy, 0.3, PINK)))
    if u > 8.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 620), "5 combs!", 100, ORANGE, pop(u - 8.6, 0.3)))
    if 1.4 < u < 8.0: C.update(arm=150, arm_l=-40, look=(-30, -40))
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        C.update(laugh=True, arm=170, arm_l=-170)

# ---------------- TRY 1: way too much shampoo -> BUBBLE PAPA ----------------
@v
def V_try1(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["poppy"]; F = sc.A["frog"]
    Kd.update(x=360); F.update(x=540); C.update(x=1780, mirror=False)
    badge_ui(sc, 1, "THE SHAMPOO!", TEAL, None if u < 19.0 else False)
    px = SINKX - 330
    if u < SQZ1: P.update(x=PX + 280 + (px - PX - 280) * ease(clamp(u / 1.6)), run=0.6, laugh=True, arm=150, arm_l=-40)
    else:
        P.update(x=px)
        if u < FOAM1:
            q = u - SQZ1; P.update(arm=150, arm_l=-150, mouth=0.6, look=(0, -40))
            sc.over.append(lambda img, d: bottle(d, px + 40, B.head_y(PS, FL) - 150 + 10 * math.sin(q * 12), TEAL, 1.6))
            sc.word("SQUEEEEZE!", 1250, 260, 100, TEAL, q)
        elif u < RINSE1:
            sc.foam = clamp((u - FOAM1) / (BIG1 - FOAM1)); q = u - FOAM1
            P.update(arm=95, arm_l=-95, mouth=0.9 if q < 3.0 else None, laugh=q > 4.0, brows=1 if q < 3 else 0)
            if P.get("mouth") is None: P.pop("mouth", None)
            if q < 2.0: sc.word("BUBBLE... BUBBLE...", 1250, 680, 90, BLUE, q)
            if 3.0 < q < 6.0: sc.word("BUBBLE PAPA!", 1300, 640, 110, BLUE, q - 3.0)
            sc.over.append(lambda img, d: [bubble(d, px - 500 + 160 * k + 40 * math.sin(t + k), 700 - ((t * 140 + k * 77) % 650), 22 + 8 * (k % 4)) for k in range(9)])
            if q > 2.4: cheer(sc, "kid", u) if q < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
            if q > 3.0: C.update(laugh=True)
            if u > POPS1 - 0.6:
                r = u - POPS1; k = int(r / 0.35) if r > 0 else -1
                fx, fy = (px - 360 + 120 * max(0, k), FL + 5 - 200 * abs(math.sin(max(0, r) * 9))) if r > 0 else (540 + (px - 900) * clamp((r + 0.6) / 0.6), FL + 5)
                F.update(x=fx, feet=fy, z=8, noshadow=True)
                if r > 0: sc.word("POP! POP!", fx, 420, 100, GREEN, r % 0.7)
        else:
            r = u - RINSE1; sc.foam = max(0.0, 1 - r / 0.8)
            P.update(arm=170 if r < 1.4 else 95, arm_l=-170 if r < 1.4 else -60, laugh=r > 1.0, tilt=8 * math.sin(r * 12) * max(0, 1 - r / 1.4))
            if r < 1.2: sc.word("SPLOOSH!", px, 300, 130, BLUE, r)
            F.update(x=px - 300, feet=hop(r, 5, 40) + 5); Kd.update(laugh=True, arm=170, arm_l=-170); C.update(laugh=r > 0.6)

# ---------------- TRY 2: pump, pump -> the chair shoots up -> SPINNY PAPA ----------------
def ch_lift(u):
    if u < PUMP2: return 0.0
    if u < ZOOM2: return 12 * int((u - PUMP2) / 0.55 + 1)
    if u < DOWN2: return 12 * 8 + 104 * ease(clamp((u - ZOOM2) / 0.6))
    return max(0.0, 200 * (1 - ease(clamp((u - SPIN2) / (STOP2 - SPIN2)))))
@v
def V_try2(sc):
    u, t = sc.u, sc.t; lift = ch_lift(u); rot = (u - SPIN2) * 9 if SPIN2 < u < STOP2 else 0.0
    room(sc, chair_lift=lift, chair_rot=rot); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["poppy"]; F = sc.A["frog"]
    Kd.update(x=330); F.update(x=1120); C.update(x=1620, mirror=False)
    badge_ui(sc, 2, "THE SALON CHAIR!", PINK, None if u < 19.0 else False)
    seat = FL + 10 - 110 - lift - 50
    if u < PUMP2 - 0.4: P.update(x=PX + 280 + (SCX - PX - 280) * ease(clamp(u / 1.0)), run=0.6, laugh=True, arm=150, arm_l=-40)
    elif u < PUMP2: P.update(x=SCX, feet=FL - 150 * clamp((u - PUMP2 + 0.4) / 0.4), noshadow=True, laugh=True)
    else:
        spin = SPIN2 < u < STOP2
        P.update(x=SCX, feet=seat, noshadow=True, z=5, mirror=(int((u - SPIN2) * 9 / math.pi) % 2 == 0) if spin else True,
                 arm=170 if u > ZOOM2 else 95 + 30 * math.sin(u * 10), arm_l=-170 if u > ZOOM2 else -40, laugh=u < ZOOM2 or u > STOP2 + 1.6,
                 mouth=0.9 if ZOOM2 < u < STOP2 + 1.6 else None, brows=1 if ZOOM2 < u < STOP2 else 0)
        if P.get("mouth") is None: P.pop("mouth", None)
        if PUMP2 < u < ZOOM2:
            sc.word("PUMP! PUMP!", 1300, 450, 100, PINK, (u - PUMP2) % 1.1)
            sc.over.append(lambda img, d: d.line([(SCX + 95, FL - 30), (SCX + 160, FL - 30 - 30 * abs(math.sin(u * 5.7)))], fill=OUTL, width=10))
        if ZOOM2 < u < BONK2 + 0.2: sc.word("WHOOSH!", 1300, 450, 120, BLUE, u - ZOOM2)
        if BONK2 < u < BONK2 + 1.2: sc.word("BONK!", SCX + 300, 140, 130, RED, u - BONK2); sc.shake = 6 * (1 - (u - BONK2) / 1.2); sc.over.append(lambda img, d: ST.dizzy(d, SCX, 70, t, 120))
        if 9.0 < u < 12.0: sc.word("ROCKET CHAIR PAPA!", 1250, 620, 90, PINK, u - 9.0)
        if u > BONK2 + 0.6: cheer(sc, "kid", u) if u < 11 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if u > 9.6: C.update(laugh=True)
        if DOWN2 - 1.2 < u < DOWN2 + 0.3:
            F.update(x=SCX + 150, feet=FL + 5 - 60 * abs(math.sin(u * 6)))
            if u > DOWN2 - 0.3: sc.word("PRESS!", SCX + 220, 760, 90, GREEN, u - DOWN2 + 0.3)
        if spin: sc.word("SPIN, SPIN, SPIN!", 1300, 450, 100, PURP, u - SPIN2); sc.over.append(lambda img, d: ST.whoosh_lines(d, SCX - 300, 600, -1, 3, 140))
        if u > STOP2: sc.over.append(lambda img, d: ST.dizzy(d, SCX, seat - 560, t)) if u < STOP2 + 3 else None; F.update(x=SCX + 260, feet=hop(u, 5, 30) + 5)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); C = sc.A["poppy"]
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "SNIP!", 170, PINK, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "COMB!", 170, BLUE, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "STYLE!", 180, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, MAG, y=300))
    for nm in ("kid", "papa", "poppy"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: op = (u * 2.2) % 1 < 0.5; a_.update(arm=150 if op else 95, arm_l=-150 if op else -95, mouth=0.8 if op else 0.0)
        if 5.4 < u < 8.4: a_.update(arm=170, arm_l=-60, laugh=True, tilt=10 * math.sin(u * 4))
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, feet=hop(u, 6, 40), laugh=True)

@v
def V_froggy(sc):
    u, t = sc.u, sc.t; room(sc, cart_on=False); cast(sc); F = sc.A["frog"]; C = sc.A["poppy"]
    sc.A["papa"].update(x=560, look=(40, -20)); C.update(x=760, look=(30, 10)); sc.A["kid"].update(x=230, look=(40, -20))
    wig = 10.4 < u < 11.0; lift = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0; sh = 4.0 < u < 7.0
    def piles(img, d):
        for i, x in enumerate(FRX):
            xx = x + (90 * math.sin(u * 5 + i * 2.1) if sh else 0); yy = FL + 10 - (12 * abs(math.sin(t * 20)) if (wig and i == 0) else 0) - (260 * lift if i == 1 else 0)
            towels(d, xx, yy, 1.0)
    sc.over.append(piles)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (FRX[1], FL + 5), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=FRX[1], feet=FL + 5 - 60 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=0, noshadow=True)
        sc.word("SURPRISE!", FRX[1], 380, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, FRX[1], 600, u - 11.6, 26, seed=4))
    if sh: sc.word("SHUFFLE, SHUFFLE!", 1250, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Which towels is Froggy?", 96, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, FRX[i], 620, 90, [RED, BLUE, ORANGE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", FRX[0], 560, 90, PINK, u - 10.4)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the hair dryer on SUPER HIGH -> POOF PAPA (hook) -> Poppy's cushion -> two llamas ----------------
CUX = 1420
@v
def V_try3(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["poppy"]; F = sc.A["frog"]
    Kd.update(x=300); F.update(x=480)
    badge_ui(sc, 3, "THE HAIR DRYER!", PURP, None if u < 20.0 else False)
    px = 820
    if u < PUSH3:
        P.update(x=px, arm=150, arm_l=-40, look=(30, -30), laugh=u < HIGH3, mouth=0.8 if u > HIGH3 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        on = u > DRY3
        dxo = 230 + 300 * clamp((u - POOF3) / 1.0) if u > POOF3 else 230
        sc.over.append(lambda img, d: dryer(d, px + dxo, B.head_y(PS, FL) - 140, 1.0, on, t, left=True))
        if DRY3 < u < HIGH3 and not sc.hook: sc.word("WHIRRR...", 1300, 300, 90, PURP, u - DRY3)
        if HIGH3 < u < POOF3 + 0.4 and not sc.hook: sc.word("SUPER HIGH!", 1300, 300, 110, RED, u - HIGH3)
        sc.poof = clamp((u - POOF3) / 1.0) if u > POOF3 else 0.0
        if u > POOF3: P.update(brows=1)
        if POOF3 + 0.6 < u and not sc.hook: sc.word("POOF PAPA!", 1300, 620, 120, ORANGE, u - POOF3 - 0.6)
        if u > POOF3 + 1.0: Kd.update(laugh=True, arm=170, arm_l=-170)
        C.update(x=1800, mirror=False, laugh=u > POOF3 + 1.4)
    else:
        sc.poof = 1.0
        if u < CATCH3:
            k = clamp((u - PUSH3) / (CATCH3 - PUSH3)); x = px + (CUX - px) * ease(k)
            P.update(x=x, feet=FL - 120 * math.sin(math.pi * k), noshadow=True, arm=170, arm_l=-170, mouth=1.0, tilt=-14)
            sc.over.append(lambda img, d: dryer(d, px + 530 - 300 * k, B.head_y(PS, FL) - 140 + 500 * k ** 2, 1.0, False, t))
            sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 450, FL - 450, 1, 4, 180))
            sc.word("WHOOOSH!", 960, 220, 130, BLUE, u - PUSH3) if not sc.hook else None
            Kd.update(arm=170, arm_l=-60, mouth=0.9, brows=1)
        else:
            r = u - CATCH3; bounce = abs(math.sin(r * 4.5)) * 150 * max(0.0, 1 - r / 3.0)
            P.update(x=CUX, feet=FL - 230 - bounce if r < 3.4 else FL, noshadow=r < 3.4, z=5, arm=170, arm_l=-170 if r < 3.4 else -60, laugh=r > 0.6, mouth=0.9 if r < 0.6 else None)
            if P.get("mouth") is None: P.pop("mouth", None)
            if r < 1.2: sc.word("BOING!", CUX, 200, 140, PINK, r)
            if TWO3 < u < TWO3 + 2.6: sc.word("TWO LLAMAS?!", 960, 220, 120, MAG, u - TWO3)
            if r > 1.0: cheer(sc, "kid", u) if r < 5 else Kd.update(laugh=True, arm=170, arm_l=-170)
            if u > TWO3 + 2.6: C.update(wink=u < TWO3 + 3.4)
        if u > CUSH3 - 0.4:
            C.update(x=1800, mirror=False, fluff=1.0 if u < CATCH3 + 2.6 else max(0.0, 1 - (u - CATCH3 - 2.6)), arm=170, arm_l=-170, laugh=u > CATCH3 + 0.8, mouth=0.8 if u < CATCH3 else None)
            if C.get("mouth") is None: C.pop("mouth", None)
            kk = pop(u - CUSH3, 0.3) if u < CATCH3 + 3.4 else max(0.0, 1 - (u - CATCH3 - 3.4) / 0.4)
            sc.under.append(lambda img, d: LK.fluff_cushion(d, CUX, FL + 10, kk * (1 - 0.12 * abs(math.sin((u - CATCH3) * 6)) * (u > CATCH3) * max(0, 1 - (u - CATCH3) / 2)), t))
            if CUSH3 < u < CUSH3 + 1.4: sc.word("FLUFF POWER!", 960, 660, 110, MAG, u - CUSH3)
        else: C.update(x=1800, mirror=False, shock=True)

@v
def V_bonk(sc):
    room(sc); cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 180))

# ---------------- TRY 4: the powder puff -> ACHOO -> PINK PAPA ----------------
@v
def V_try4(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["poppy"]; F = sc.A["frog"]
    Kd.update(x=330); F.update(x=500); C.update(x=1640, mirror=False)
    badge_ui(sc, 4, "THE POWDER PUFF!", PINK, None if u < 17.0 else False)
    px = 980
    P.update(x=px)
    if u < ACHOO4:
        q = (u - PAT4) * 2.2 % 1 if u > PAT4 else 0.5
        P.update(arm=170 if q < 0.5 else 130, arm_l=-40, laugh=u < TICKLE4, look=(0, -20))
        hx_, hy_ = (px + 180, B.head_y(PS, FL) - 60 + (20 if q < 0.5 else 0)) if u < TICKLE4 else (px + 60, B.head_y(PS, FL) + 40)
        sc.over.append(lambda img, d: puff_tool(d, hx_, hy_, 1.2))
        if PAT4 < u < TICKLE4: sc.word("PAT, PAT!", 1350, 300, 100, PINK, (u - PAT4) % 1.0)
        if u > TICKLE4:
            q2 = u - TICKLE4; P.update(mouth=0.3 + 0.2 * q2, brows=2, blink=q2 > 1.4, tilt=-4 * q2)
            sc.word(["AH...", "AH...", "AH..."][min(2, int(q2 / 0.8))], 1300, 300 - 40 * min(2, int(q2 / 0.8)), 100 + 20 * min(2, int(q2 / 0.8)), ORANGE, q2 % 0.8)
    elif u < CLEAR4:
        q = u - ACHOO4; P.update(mouth=1.0, tilt=12, arm=95, arm_l=-95)
        sc.word("ACHOO!", 960, 260, 170, RED, q); sc.shake = 8 * (1 - q / (CLEAR4 - ACHOO4))
        k = clamp(q / 0.4) * (1 - clamp((q - 1.0) / 0.8))
        sc.over.append(lambda img, d: [d.ellipse([px + 500 * math.cos(j * 0.52) * (0.3 + q) - 120, B.head_y(PS, FL) + 300 * math.sin(j * 0.52) * (0.3 + q) - 90, px + 500 * math.cos(j * 0.52) * (0.3 + q) + 120, B.head_y(PS, FL) + 300 * math.sin(j * 0.52) * (0.3 + q) + 90], fill=(255, 190, 220)) for j in range(12)] if k > 0.1 else None)
        sc.pink = clamp(q / 1.0)
    else:
        r = u - CLEAR4; sc.pink = 1.0
        P.update(laugh=r > 2.0, arm=95 if r < 2 else 170, arm_l=-95 if r < 2 else -170, blink=r < 0.6, mouth=0.6 if r < 2 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        if 1.0 < r < 4.0: sc.word("PINK PAPA!", 1350, 620, 120, PINK, r - 1.0)
        if r > 0.6: cheer(sc, "kid", u) if r < 5 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 2.6: C.update(laugh=True)
        if r > 6.0: P.update(tilt=8 * math.sin(r * 3), arm=150, arm_l=-60); sc.over.append(lambda img, d: [heart(d, px - 200 + 200 * k, B.head_y(PS, FL) - 300 - 30 * ((r + k) % 1.5), 26) for k in range(3)])
        F.update(x=500, feet=hop(r, 5, 30) + 5)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=1100, feet=FL)
    sc.A["poppy"].update(look=(-10, 20), brows=2)
    sc.A["kid"].update(brows=2, look=(20, 10), x=760, arm=120, arm_l=-30); sc.A["frog"].update(x=560)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); C = sc.A["poppy"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    C.update(arm=150, arm_l=-40, look=(-10, 10)); P.update(look=(30, 10))
    sc.ui.append(LK.steps_ui(u, STEPS))
    if 1.0 < u < 3.6: sc.word("SIT STILL!", 830, 240, 90, BLUE, u - 1.0); C.update(arm=170, arm_l=-30)
    elif 3.6 <= u < 5.4: sc.word("A LITTLE!", 830, 240, 90, TEAL, u - 3.6); sc.over.append(lambda img, d: (bottle(d, 830, 470, TEAL, 1.3), bubble(d, 870, 300, 24)))
    elif 5.4 <= u < 7.4: sc.word("LOW AND SLOW!", 830, 240, 90, PURP, u - 5.4); sc.over.append(lambda img, d: dryer(d, 830, 400, 0.9, True, t))
    elif 7.4 <= u < 10.6: C.update(laugh=True, arm=170, arm_l=-170, fluff=0.6)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: C.update(laugh=True, feet=FL - 40 * abs(math.sin(u * 5)), hum=True)

def curler(d, x, y, col, q=1.0):
    d.rounded_rectangle([x - 30 * q, y - 18 * q, x + 30 * q, y + 18 * q], radius=int(16 * q) + 1, fill=col, outline=OUTL, width=4)
    for k in range(3): d.line([(x - 18 * q + 18 * k * q, y - 16 * q), (x - 18 * q + 18 * k * q, y + 16 * q)], fill=(255, 255, 255), width=3)
@v
def V_song2(sc):
    t = sc.t; u = sc.u; room(sc); cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in CL_T if t >= x)
    def row(img, d):
        d.rounded_rectangle([440, 60, 1560, 170], radius=40, fill=(255, 255, 255), outline=OUTL, width=6)
        for k in range(10):
            x, y = CURL10[k]
            if k < n: curler(d, x, y - 10 * abs(math.sin((t - CL_T[k]) * 8)) * max(0, 1 - (t - CL_T[k]) * 2), RC[k % 6], pop(t - CL_T[k], 0.3))
            else: d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(230, 210, 220))
    sc.over.append(row)
    for nm, x in (("kid", 400), ("papa", 1100)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["poppy"].update(laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20, fluff=0.3 + 0.3 * abs(math.sin(ph * math.pi / 2)))
    sc.A["frog"].update(x=640, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(CL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), CURL10[k][0], 250, 90, [RED, BLUE, ORANGE, GREEN, PURP][k % 5], t - ht)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy rides the towel cart out the door ----------------
CX0 = 1230
def cart_x(u):
    if u < ROLL_U: return CX0
    return CX0 + 120 * (u - ROLL_U) + 160 * (u - ROLL_U) ** 2
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cx = cart_x(u)
    room(sc, cart_on=False); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; C = sc.A["poppy"]
    P.update(x=820); Kd.update(x=470); C.update(x=200, mirror=True)
    if cx < W + 300: sc.mid.append(lambda img, d: cart(d, cx, FL + 10, 0.8, t, u > ROLL_U))
    if u < HOPIN_U: cheer(sc, "kid", u)
    elif u < HOPIN_U + 0.8: fx, fy = arc((FX, FL + 5), (CX0, FL - 230), (u - HOPIN_U) / 0.8, 320); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif cx < W + 200: F.update(x=cx, feet=FL - 230 + 4 * math.sin(t * 9), z=7, noshadow=True, arm=150, arm_l=-150, laugh=True)
    else: F.update(nodraw=True)
    if ROLL_U < u < AWAY_U: sc.word("ROLL, ROLL!", 1100, 300, 110, TEAL, u - ROLL_U); sc.over.append(lambda img, d: ST.whoosh_lines(d, cx - 220, FL - 150, 1, 3, 120))
    if AWAY_U - 1.0 < u < AWAY_U + 1.0: sc.word("WHEEE!", 1600, 400, 110, GREEN, u - AWAY_U + 1.0)
    if u > ROLL_U: P.update(arm=170, arm_l=-60, look=(40, 0), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, 0), laugh=False)
    if 11.6 < u < 14.0: C.update(laugh=True)
    if 13.8 < u < 14.8: C.update(fluff=0.7, mouth=0.8)
    if u > 14.0:
        P.update(x=820 + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=430 + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=1100 + 1000 * ease(clamp((u - 15.4) / 2.0)))
        C.update(x=200 + 1900 * ease(clamp((u - 14.6) / 2.0)), run=1.0, mirror=True)

# ---------------- chase down Main Street ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def cart_ahead(sc, x, u, t):
    sc.mid.append(lambda img, d: cart(d, x, FL + 10, 0.8, t, True))
    sc.actor("frog", "frog", x, FL - 230 + 4 * math.sin(t * 9), 0.45, z=0, noshadow=True, arm=150, arm_l=-150, laugh=True)
def hydrant(d, x):
    d.rounded_rectangle([x - 50, FL - 200, x + 50, FL + 8], radius=20, fill=RED, outline=OUTL, width=6)
    d.ellipse([x - 60, FL - 240, x + 60, FL - 170], fill=RED, outline=OUTL, width=6)
    for sx in (-1, 1): d.rectangle([x + sx * 50, FL - 130, x + sx * 80, FL - 90] if sx > 0 else [x - 80, FL - 130, x - 50, FL - 90], fill=(200, 40, 40), outline=OUTL, width=4)
def banner(d, x):
    for lx in (-380, 380): d.rectangle([x + lx - 14, FL - 560, x + lx + 14, FL + 10], fill=(190, 190, 205), outline=OUTL, width=5)
    d.rectangle([x - 380, FL - 560, x + 380, FL - 430], fill=YEL, outline=OUTL, width=6)
    B.big_text(d, (x, FL - 495), "BIG SALE!", 70, RED, 1.0)
def soapy(d, x):
    d.ellipse([x - 330, FL - 18, x + 330, FL + 30], fill=(200, 235, 255), outline=OUTL, width=4)
    for k in range(7): bubble(d, x - 260 + 85 * k, FL - 30 - 30 * (k % 2), 22)
def balloon_cart(d, x):
    for j in range(7):
        bx, by = x - 150 + 50 * j, FL - 520 - 60 * (j % 2)
        d.line([(x + 20, FL - 220), (bx, by + 50)], fill=OUTL, width=3)
        d.ellipse([bx - 44, by - 56, bx + 44, by + 50], fill=RC[j % 6], outline=OUTL, width=4)
    d.rounded_rectangle([x - 100, FL - 220, x + 140, FL - 60], radius=16, fill=(255, 255, 255), outline=OUTL, width=6)
    for wx in (-60, 100): d.ellipse([wx + x - 30, FL - 60, wx + x + 30, FL + 6], fill=(70, 70, 85), outline=OUTL, width=4)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    cart_ahead(sc, chase_hx(u), u, t)
    P = LK.runner(sc, "papa", PXC, FL, PS, u); Kd = LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    def at(ev): return gx(ev) - sc.scroll
    evs = [("hop", EV[0][1], hydrant, "back", "HOP!", PURP), ("duck", EV[1][1], banner, "back", "DUCK!", RED),
           ("slide", EV[2][1], soapy, "under", "SLIDE!", BLUE), ("bump", EV[3][1], balloon_cart, "mid", "FLUMP!", GOLD)]
    if LK.chase_events(sc, P, Kd, u, PAPA_LAG, PXC, FL, evs, at): sc.balloons = True
    tu = EV[2][1] + PAPA_LAG
    if tu - 0.2 < u < tu + 1.2: sc.over.append(lambda img, d: [bubble(d, PXC - 200 + 80 * k, FL - 80 - 160 * clamp((u - tu + 0.2) * 1.0) - 30 * (k % 2), 22 + 6 * (k % 3)) for k in range(6)])
    su = EV[3][1] + PAPA_LAG
    if su < u < su + 1.6: sc.word("BALLOON PAPA!", 1300, 300, 110, RED, u - su - 0.3)
    pp_at(sc, PXC + 330 + 20 * math.sin(u * 2), FL - abs(math.sin(u * 5 + 2)) * 18, z=3, mirror=True, run=1.0, arm=95, arm_l=-95, tilt=8)
    if 39.4 < u < 41.0: sc.A["poppy"].update(hum=True)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT CART!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    cart_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    LK.runner(sc, "papa", PXC, FL, PS, u); LK.runner(sc, "kid", KXC, FL, KS, u, 1.0); sc.balloons = True
    pp_at(sc, PXC + 330, FL, z=3, mirror=True, run=1.0)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0: comb(d, cx, cy, 0.9 * s, PINK)
        elif i == 1:
            d.rectangle([cx - 6 * s, cy - 10 * s, cx + 6 * s, cy + 60 * s], fill=(190, 195, 210), outline=OUTL, width=3)
            for k in range(4): d.rectangle([cx - 30 * s + 18 * k * s, cy - 60 * s, cx - 22 * s + 18 * k * s, cy - 6 * s], fill=(190, 195, 210), outline=OUTL, width=2)
            d.rectangle([cx - 30 * s, cy - 16 * s, cx + 32 * s, cy - 4 * s], fill=(190, 195, 210), outline=OUTL, width=2)
        else:
            d.polygon([(cx - 26 * s, cy - 30 * s), (cx + 26 * s, cy - 30 * s), (cx, cy + 60 * s)], fill=ORANGE, outline=OUTL)
            for k in range(3): d.line([(cx, cy - 30 * s), (cx - 20 * s + 20 * k * s, cy - 64 * s)], fill=GREEN, width=8)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What do we use to comb our hair?", 80, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Comb"), ("B", "Fork"), ("C", "Carrot")], u - 1.0, 0 if u > 11.0 else None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "A COMB! Comb, comb, comb!", 100, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + TL.dur["quiz"]) * SPEED + 600
    CXL = 1300
    if u < BUMP_U: vx = -200 + (CXL - 330 + 200) * ease(clamp(u / BUMP_U))
    else: vx = CXL - 330 - 80 * abs(math.sin((u - BUMP_U) * 4)) * max(0.0, 1 - (u - BUMP_U) / 2.0)
    if u > POOF_U: sc.under.append(lambda img, d: LK.fluff_cushion(d, CXL, FL + 10, pop(u - POOF_U, 0.3) * (1 - 0.12 * abs(math.sin((u - BUMP_U) * 6)) * (u > BUMP_U) * max(0, 1 - (u - BUMP_U) / 2)), t))
    sc.mid.append(lambda img, d: cart(d, vx, FL + 10, 0.8, t, u < BUMP_U))
    if BUMP_U < u < BUMP_U + 2.0:
        q = u - BUMP_U; sc.over.append(lambda img, d: [d.rounded_rectangle([vx - 60 + 200 * math.cos(1 + j) * q - 60, FL - 300 - 300 * q + 300 * q * q - 24 + 40 * j, vx - 60 + 200 * math.cos(1 + j) * q + 60, FL - 300 - 300 * q + 300 * q * q + 24 + 40 * j], radius=12, fill=[PINK, TEAL, YEL][j], outline=OUTL, width=3) for j in range(3)])
    if u < HOPF_U: sc.actor("frog", "frog", vx, FL - 230 + 4 * math.sin(t * 9), 0.45, z=0, noshadow=True, arm=150, arm_l=-150)
    else:
        q = u - HOPF_U; fx, fy = arc((vx, FL - 230), (500, B.head_y(PS, FL) - 150), clamp(q / 0.7), 320)
        sc.actor("frog", "frog", fx, fy if q < 0.7 else B.head_y(PS, FL) - 150 - 20 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45, z=8, noshadow=True)
        if 0.6 < q < 1.4: sc.over.append(lambda img, d: K.confetti(d, 500, 300, q - 0.6, 30, seed=5))
        if 0.7 < q < 2.2: sc.word("GOT YOU!", 500, 220, 120, GREEN, q - 0.7)
    pp_at(sc, 1720, FL, fluff=1.0 if POOF_U < u < BUMP_U + 2 else 0.0, arm=170 if u > POOF_U - 0.3 and u < 10 else 95, arm_l=-170 if u > POOF_U - 0.3 and u < 10 else -60,
          mouth=0.9 if POOF_U < u < POOF_U + 1.2 else None, laugh=u > BUMP_U + 0.4, z=9, mirror=False)
    if sc.A["poppy"].get("mouth") is None: sc.A["poppy"].pop("mouth", None)
    if POOF_U < u < POOF_U + 1.6: sc.word("FLUFF POWER!", 1300, 250, 120, MAG, u - POOF_U)
    if u < POOF_U: sc.word("HERE IT COMES!", 960, 260, 100, RED, u - 0.4)
    if BUMP_U < u < BUMP_U + 1.2: sc.word("BOING!", CXL, 420, 130, PINK, u - BUMP_U)
    sc.actor("papa", "papa", 500, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170 if u > HOPF_U else 30, arm_l=-170 if u > HOPF_U else -30, laugh=u > 10.4, look=(30, -20), brows=1 if u < BUMP_U else 0)
    sc.actor("kid", "kid", 180, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=5, mirror=True, arm=150 if u > HOPF_U + 0.5 else 40, arm_l=-150 if u > HOPF_U + 0.5 else -30, laugh=u > 10.4, look=(30, -20))
    sc.balloons = u < 11.0
    sc.actor("star", "star", 900 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 800 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])

# ---------------- FINAL: new hairdos, TA-DA! (Rory comes back) ----------------
def kid_hair(d, a, q):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 250 * s
    for k in range(5):
        an = math.pi * (0.2 + 0.15 * k); bx, by = x + 120 * s * math.cos(an) - 20, top + 40 * s
        d.polygon([(bx - 26 * q, by + 10), (bx + 26 * q, by + 10), (bx + 40 * math.cos(an) * q, by - 90 * q)], fill=(255, 255, 255), outline=OUTL)
def papa_swoop(d, a, q):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 255 * s
    d.chord([x - 150 * s, top - 70 * q, x + 170 * s, top + 70], 180, 360, fill=(255, 255, 255), outline=OUTL, width=6)
    d.arc([x - 60 * s, top - 60 * q, x + 160 * s, top + 40], 200, 320, fill=(200, 205, 220), width=8)
def pom_bow(d, x, feet, q, t):
    y = feet - (1380 - 60) * YS
    d.polygon([(x - 50 * q, y - 30 * q), (x, y), (x - 50 * q, y + 30 * q)], fill=PINK, outline=OUTL); d.polygon([(x + 50 * q, y - 30 * q), (x, y), (x + 50 * q, y + 30 * q)], fill=PINK, outline=OUTL)
    d.ellipse([x - 14 * q, y - 14 * q, x + 14 * q, y + 14 * q], fill=YEL, outline=OUTL, width=3)
@v
def V_final(sc):
    u, t = sc.u, sc.t; room(sc, door_open=1.0 if u > ROR_U - 0.6 else 0.0)
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["poppy"]
    Kd.update(x=560); P.update(x=960); C.update(x=1360); sc.A["frog"].update(x=740)
    for k, (st, nm) in enumerate(TADA):
        a_ = sc.A[nm]
        if u > st:
            q = pop(u - st, 0.3)
            if nm == "kid": sc.over.append(lambda img, d, q=q: kid_hair(d, Kd, q))
            elif nm == "papa": sc.over.append(lambda img, d, q=q: papa_swoop(d, P, q))
            else: sc.over.append(lambda img, d, q=q: pom_bow(d, C["x"], C["feet"], q, t))
            if u < st + 1.6:
                sc.word("TA-DA!", a_["x"], 220, 120, [BLUE, ORANGE, MAG][k], u - st); a_.update(arm=170, arm_l=-170, laugh=True)
                sc.over.append(lambda img, d, x=a_["x"], q=u - st: [B.star(d, x + 220 * math.cos(j * 1.05 + q * 3), 560 + 200 * math.sin(j * 1.05 + q * 3), 22, RC[j % 6]) for j in range(6)])
    if u > ROR_U:
        q = u - ROR_U; rx = -80 + 330 * ease(clamp(q / 1.4))
        sc.actor("rory", "rory", rx, FL, RS, z=6, mirror=False, laugh=q > 1.2, arm=170 if q > 0.8 else 30, arm_l=-170 if q > 0.8 else -30, run=1.0 if q < 1.4 else 0.0, tailup=1.0)
        sc.over.append(lambda img, d: rory_tail_bow(d, rx, FL, t))
        if 0.6 < q < 2.6: sc.word("FLUFFY TAIL!", 560, 240, 100, (230, 110, 20), q - 0.6)
        if q > 3.0: Kd.update(laugh=True, arm=170, arm_l=-170); P.update(laugh=True, arm=150, arm_l=-150)
    if u > 16.0: sc.word("PARTY TIME!", 960, 220, 130, MAG, u - 16.0); C.update(laugh=True, arm=170, arm_l=-170)

def styled(sc):
    Kd, P, C = sc.A["kid"], sc.A["papa"], sc.A["poppy"]
    sc.over.append(lambda img, d: (kid_hair(d, Kd, 1.0), papa_swoop(d, P, 1.0), pom_bow(d, C["x"], C["feet"], 1.0, sc.t)))
@v
def V_dance(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc)
    for i, (nm, x) in enumerate((("kid", 380), ("papa", 760), ("poppy", 1120))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st])
        sc.A[nm].update(feet=FL - (24 if st % 2 else 0))
    sc.A["poppy"].update(fluff=[0.0, 0.5, 1.0, 0.5][int(u * 2) % 4])
    sc.actor("rory", "rory", 1480, FL - (20 if int(u * 2) % 2 else 0), RS, z=0, mirror=True, arm=150 + 25 * math.sin(u * 6), arm_l=-150, laugh=True, tailup=1.0)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=600)
    styled(sc)
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "SNIP-SNAP DANCE!", u + 0.4, MAG, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word(["SNIP!", "SNAP!", "STYLE!"][j], 960, 230, 120, [PINK, BLUE, GREEN][j], u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; room(sc); cast(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 380), ("papa", 760)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["poppy"].update(x=1120 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 30, arm=150 + 25 * sw, arm_l=-150, laugh=True, fluff=0.3 + 0.4 * abs(sw))
    sc.actor("rory", "rory", 1480, FL - abs(math.sin(ph * math.pi / 2)) * 20, RS, z=0, mirror=True, arm=150 + 25 * sw, arm_l=-150, laugh=True, tailup=1.0)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=600)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    styled(sc)
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "SALON PARTY!", u + 0.4, PURP, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc)
    sc.A["papa"].update(x=760); sc.A["kid"].update(x=380); sc.A["frog"].update(x=560)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["poppy"].update(x=1120, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.actor("rory", "rory", 1480, FL, RS, z=0, mirror=True, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True, tailup=1.0)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.A["star"].update(x=960, feet=600)
    styled(sc)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Poppy will be back! FLUFF POWER!", 66, MAG, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["poppy"].update(fluff=1.0, laugh=False, mouth=0.8)

def frame(t): return LK.frame(sys.modules[__name__], t)

# ---------------- covers ----------------
_stick = TY._stick
def _salon_bg(cx, cy, blur=3):
    img = SALON.copy().filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 245, 250), (255, 200, 225), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=140)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """POOF PAPA?! - Papa's face inside a giant fluff ball next to Poppy: two llamas?!"""
    img = _salon_bg(950, 560); d = ImageDraw.Draw(img)
    a_ = dict(x=950, feet=1190, s=0.85)
    _stick(img, B.char_layer("papa", 0.85, mirror=True, arm=170, arm_l=-170), 950, 1190, 4); d = ImageDraw.Draw(img)
    poof_on(d, a_, 0.3, 1.0)
    dryer(d, 1420, 520, 1.5, True, 0.3, left=True)
    S.poppy_sticker(img, 0.44, 1720, 1080, 12, t=0.3, laugh=True, arm=170, arm_l=-60, mirror=False); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 250, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    img.paste(B.frog_img(0.5), (420, 930), B.frog_img(0.5))
    S.thumb_words(d, ["POOF", "PAPA?!"], 300, 30, [180, 180], [ORANGE, PURP])
    B.bubble(d, 1680, 90, "2 LLAMAS?!", MAG, 0.9)
    return S.thumb_save(img, path)
def thumb_b(path):
    """BUBBLE PAPA?! - a giant foam tower on Papa's head, bubbles everywhere."""
    img = _salon_bg(1000, 520); d = ImageDraw.Draw(img)
    a_ = dict(x=1000, feet=1240, s=0.88)
    _stick(img, B.char_layer("papa", 0.88, mirror=True, mouth=0.9, brows=1, arm=95, arm_l=-95), 1000, 1240, 12); d = ImageDraw.Draw(img)
    foam_on(d, a_, 0.3, 1.0)
    for k in range(9): bubble(d, 200 + 190 * k, 300 + 200 * math.sin(k * 1.7), 30 + 10 * (k % 3))
    S.poppy_sticker(img, 0.42, 1720, 1080, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    img.paste(B.frog_img(0.5), (1350, 930), B.frog_img(0.5))
    S.thumb_words(d, ["BUBBLE", "PAPA?!"], 330, 30, [170, 180], [BLUE, ORANGE])
    B.bubble(d, 1680, 90, "POP!", GREEN, 1.1)
    return S.thumb_save(img, path)
def thumb_c(path):
    """PINK PAPA?! - Papa covered in pink powder after the big ACHOO."""
    img = _salon_bg(980, 520); d = ImageDraw.Draw(img)
    a_ = dict(x=980, feet=1200, s=0.9)
    _stick(img, B.char_layer("papa", 0.9, mirror=True, mouth=1.0, arm=95, arm_l=-95), 980, 1200, 12); d = ImageDraw.Draw(img)
    pink_on(d, a_, 0.3, 1.0)
    for j in range(8): d.ellipse([980 + 520 * math.cos(j * 0.8) - 90, 520 + 300 * math.sin(j * 0.8) - 60, 980 + 520 * math.cos(j * 0.8) + 90, 520 + 300 * math.sin(j * 0.8) + 60], fill=(255, 200, 225))
    puff_tool(d, 1400, 560, 1.6)
    S.poppy_sticker(img, 0.42, 1720, 1080, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["PINK", "PAPA?!"], 300, 30, [180, 180], [PINK, PURP])
    B.bubble(d, 1680, 90, "ACHOO!", RED, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_haircut_mix_up", (W, H))
