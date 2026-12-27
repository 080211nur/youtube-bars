"""Papa's Bowling Mix-Up! - 16:9 story cartoon, ~8 min (2026-12-20, third long video of the day).
ZIGGY THE ZEBRA comes back (zig-zag... ZOOM!).
Setting: SPECIAL PLACE - a bright family bowling alley (approach, shiny lane with arrows, 10 pins, ball return, scoreboard
screens) and a scrolling chase through the alley (lanes, snack bar, arcade).
Story: bowling day -> PLAN shoes / ball / aim / roll = STRIKE! -> Ziggy zooms in with zig-zag shoes -> SONG 1 "Roll, Roll,
Bowling Ball" -> Ziggy sets up 5 pins (count) -> TRY 1 slippy shoes: Papa slides down the lane = SLIPPY PAPA, ONE pin ->
TRY 2 gutter ball, Papa peeks in the ball return, balls pop out, he juggles = BALL HAT -> call & response (LOOK! SWING!
ROLL!) -> which pin is wiggling? (Froggy hides) -> TRY 3 super power roll, fingers stuck, Papa is pulled down the lane ->
CRASH = STRIKE + PIN PAPA (hook) -> sub BONK -> TRY 4 tornado spin, the ball flies into the popcorn cart = POPCORN PAPA ->
sad -> Ziggy: LOOK at the arrows / SWING slow / ROLL gently / TOGETHER -> SONG 2 "Ten Little Pins" -> TWIST Froggy rides
a ball out of the lane -> CHASE (shoe pile HOP, banner DUCK, soda SLIDE, door BONK + shoe hat) -> QUIZ "What do we knock
down in bowling?" -> Ziggy stops the ball, Froggy lands on a bean bag -> the family roll TOGETHER = STRIKE -> strike dance
-> reprise party -> outro.
Hook (first 5 s): PIN PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import toys as TY
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE
heart, arc, hop, zz_trail, badge_ui, zig_at, cheer, zoom_to = TY.heart, TY.arc, TY.hop, TY.zz_trail, TY.badge_ui, TY.zig_at, TY.cheer, TY.zoom_to
whoa, zoom, chimes, bonk, plop, clack, squeak = TY.whoa, TY.zoom, TY.chimes, TY.bonk, TY.plop, TY.clack, TY.squeak

W, H = 1920, 1080
FL = 950
PX, PS = 700, 0.74
BX, KS = 300, 0.62
FX, FS = 480, 0.5
ZX, ZS = 1500, 0.4
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); TEAL = (20, 150, 145); PINK = (240, 100, 160); BROWN = (150, 95, 55); GOLD = (255, 200, 40)
ZIG = (95, 165, 20); WOOD = (230, 190, 130); WOOD2 = (205, 160, 100)
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]

mel = S.mel
SONG1 = [
    mel("Shoes are on and here we go,", "E5 G5 A5 G5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Hold the ball and roll it slow,", "D5 E5 F5 E5 D5 C5 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Down the lane it rolls and rolls,", "E5 G5 A5 C6 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Zig ~gy zooms and Pa ~pa bowls!", "F5 F5 E5 D5 E5 F5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Wob ~ble, wob ~ble, pins all stand,", "A5 G5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Roll it straight right from your hand!", "G5 F5 E5 F5 G5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Ten white pins go tum ~ble down,", "C6 C6 A5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Best ~est bowl ~ing in the town!", "D5 E5 F5 D5 G4 B4 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, pins stand in a row,", "C5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, roll it nice and slow,", "D5 F5 A5 A5 B5 A5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, wob ~ble, wob ~ble, bump!", "E5 G5 C6 B5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Zig ~gy does a zig ~zag jump!", "F5 A5 G5 F5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, they tip and sway,", "A5 A5 C6 A5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, hip hip hoo ~ray!", "D5 D5 E5 F5 G5 A5 B5", ".5 .5 .5 .5 1 1 4"),
    mel("All ten lit ~tle pins fall down,", "C6 B5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("STRIKE! We did it, look at that!", "C6 G5 E5 G5 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Bowl ~ing time with Zig ~gy, yay!", "D5 E5 F5 D5 G4 B4 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 110, 112, 120
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 15.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 21.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 17.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 17.0), ("chase", 47.0),
         ("quiz", 15.0), ("land", 18.0), ("final", 18.0), ("dance", 14.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
WIND_U, STUCK_U, BURST_U, ZIG3_U, OFF_U = 1.4, 3.4, 7.6, 13.0, 14.6          # try3
HOOK_BEAT, HOOK_U = "try3", BURST_U + 1.3
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Yay! Bowling day!"), ("open", 3.6, "papa", "I'm a bowling champ!"), ("open", 6.4, "kid", "Look at all the pins!"),
    ("open", 9.2, "papa", "Easy! Watch me!"),
    ("plan", 0.6, "papa", "Shoes, then a ball..."), ("plan", 4.4, "kid", "...aim and roll!"), ("plan", 8.4, "star", "A STRIKE!"),
    ("meet", 0.8, "kid", "Who's that?"), ("meet", 4.6, "ziggy", "Zig-zag... ZOOM!"),
    ("meet", 7.4, "ziggy", "Zig-zag bowling shoes!"), ("meet", 10.6, "kid", "Ziggy! Bowl with us!"),
    ("count", 0.6, "ziggy", "I'll set up the pins!"), ("count", 9.0, "kid", "FIVE pins!"),
    ("try1", 0.6, "papa", "New bowling shoes!"), ("try1", 3.0, "kid", "Papa, it's slippy!"), ("try1", 9.6, "papa", "Oops! One pin!"),
    ("try1", 11.6, "ziggy", "A SLIPPY PAPA!"), ("try1", 16.2, "kid", "Silly Papa!"), ("try1", 18.4, "papa", "I meant to do that!"),
    ("try2", 0.6, "papa", "Now I roll the ball!"), ("try2", 3.6, "kid", "Oh no! The gutter!"), ("try2", 5.4, "papa", "Where's my ball?"),
    ("try2", 11.4, "kid", "Papa is juggling!"), ("try2", 13.8, "ziggy", "A BALL HAT!"), ("try2", 16.6, "papa", "Ouch! My head!"),
    ("callresp", 0.6, "ziggy", "Bowl with us!"), ("callresp", 4.6, "ziggy", "Now SWING!"), ("callresp", 8.6, "kid", "And ROLL!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "ziggy", "He's hiding by the pins!"), ("froggy", 7.0, "ziggy", "Which pin is wiggling?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Peek-a-boo!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.4, "papa", "SUPER power roll!"), ("try3", 4.0, "papa", "My fingers are stuck!"), ("try3", 5.6, "kid", "Papa, let go!"),
    ("try3", 10.0, "kid", "Papa is a PIN PAPA!"), ("try3", 12.4, "ziggy", "Zig-zag... pins up!"), ("try3", 15.6, "papa", "Was that a strike?"), ("try3", 18.6, "kid", "A pin crown!"),
    ("try4", 0.6, "papa", "My tornado spin!"), ("try4", 2.6, "kid", "Papa, not so fast!"), ("try4", 10.4, "kid", "Popcorn!"),
    ("try4", 12.4, "ziggy", "A POPCORN PAPA!"), ("try4", 15.4, "papa", "Yum... oops!"),
    ("sad", 1.0, "papa", "Bowling is too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "ziggy", "I know bowling tricks!"), ("lesson", 3.6, "ziggy", "Look, swing slow..."), ("lesson", 7.2, "ziggy", "...roll it gently!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "ziggy", "Let's count pins!"),
    ("twist", 0.6, "kid", "Our turn now!"), ("twist", 2.6, "frog", "Ribbit! Ball ride!"), ("twist", 5.6, "kid", "Froggy! The ball!"),
    ("twist", 8.6, "papa", "It's rolling away!"), ("twist", 11.6, "ziggy", "I'm the fastest!"), ("twist", 13.8, "ziggy", "Follow me!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "ziggy", "Shoes! HOP!"), ("chase", 12.4, "kid", "A big banner!"),
    ("chase", 16.6, "ziggy", "DUCK!"), ("chase", 22.0, "kid", "Spilled juice! Uh-oh!"), ("chase", 27.4, "papa", "Slippy!"),
    ("chase", 31.4, "ziggy", "The door! Look out!"), ("chase", 36.6, "papa", "A shoe hat!"), ("chase", 39.4, "ziggy", "Zig-zag... ZOOM!"),
    ("chase", 44.0, "kid", "There he is!"),
    ("land", 0.8, "kid", "Go, Ziggy, go!"), ("land", 2.4, "ziggy", "Got the ball!"), ("land", 5.8, "frog", "Ribbit! Soft jump!"),
    ("land", 10.8, "papa", "Hooray for Ziggy!"), ("land", 14.2, "kid", "Thank you, Ziggy!"),
    ("final", 0.6, "ziggy", "Now, all together!"), ("final", 4.0, "kid", "Rolling, rolling..."), ("final", 9.6, "papa", "A STRIKE!"),
    ("final", 13.4, "kid", "We did it together!"),
    ("dance", 1.8, "papa", "Strike dance!"), ("dance", 5.0, "kid", "Wiggle like a pin!"), ("dance", 9.2, "ziggy", "Zig-zag dance!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
PIN_PROF = [(0, 17), (12, 24), (40, 34), (70, 30), (95, 17), (110, 13), (124, 16), (140, 17), (154, 11), (160, 0)]
def pin(d, x, base, s=1.0, rot=0.0, col=(255, 255, 255)):
    """bowling pin; base point (x, base); rot radians, tips around the base."""
    ca, sa = math.cos(rot), math.sin(rot)
    def R(px, py): return (x + (px * ca - py * sa) * s, base + (px * sa + py * ca) * s)
    pts = [R(w, -h) for h, w in PIN_PROF] + [R(-w, -h) for h, w in reversed(PIN_PROF)]
    d.polygon(pts, fill=col, outline=OUTL); d.line(pts + [pts[0]], fill=OUTL, width=max(2, int(4 * s)))
    for hy in (100, 112): d.line([R(-15, -hy), R(15, -hy)], fill=RED, width=max(3, int(6 * s)))
PIN_POS = []
for _r in range(4):
    for _i in range(_r + 1): PIN_POS.append((1560 + 80 * _r + (_i - _r / 2) * 70, 935 - 22 * _r, 1.3 - 0.08 * _r))
PIN_POS.sort(key=lambda p: p[1])
_prnd = random.Random(7)
PIN_FLY = [(_prnd.uniform(-200, 380), _prnd.uniform(600, 1100), _prnd.choice((-1, 1)) * _prnd.uniform(5, 10)) for _ in range(10)]
def pins(d, u, knock=None, n=10, wob=0.0):
    """knock: list of knock times (or None) per pin."""
    for i, (x, b, s) in enumerate(PIN_POS[:n] if n < 10 else PIN_POS):
        tk = None if knock is None else knock[i]
        if tk is None or u < tk:
            pin(d, x, b, s, wob * math.sin(u * 12 + i) * 0.12); continue
        q = u - tk; vx, vy, sp = PIN_FLY[i]
        y = b - (vy * q - 1500 * q * q); px = x + vx * q
        if y >= b and q > 0.2: y = b + 20; rot = math.pi / 2 * (1 if vx > 0 else -1); px = x + vx * (vy / 1500)
        else: rot = sp * q
        pin(d, px, y, s, rot)
def bball(d, x, y, r=46, col=BLUE, rot=0.0):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=OUTL, width=max(3, int(r / 8)))
    d.ellipse([x - r * 0.6, y - r * 0.7, x - r * 0.15, y - r * 0.35], fill=tuple(min(255, c + 90) for c in col))
    for k, (dx, dy) in enumerate(((0.2, -0.3), (0.45, -0.05), (0.15, 0.2))):
        ca, sa = math.cos(rot), math.sin(rot); hx = x + (dx * ca - dy * sa) * r; hy = y + (dx * sa + dy * ca) * r
        rr = r * (0.13 if k else 0.15); d.ellipse([hx - rr, hy - rr, hx + rr, hy + rr], fill=OUTL)
def ball_return(d, x, base, s=1.0):
    d.rounded_rectangle([x - 150 * s, base - 120 * s, x + 150 * s, base], radius=int(20 * s), fill=(90, 100, 130), outline=OUTL, width=5)
    d.chord([x - 130 * s, base - 260 * s, x + 130 * s, base - 40 * s], 180, 360, fill=(120, 140, 190), outline=OUTL, width=5)
    d.rectangle([x - 140 * s, base - 132 * s, x + 140 * s, base - 118 * s], fill=(180, 190, 210), outline=OUTL, width=3)
    for k in range(4): bball(d, x - 105 * s + 70 * k * s, base - 160 * s, 32 * s, RC[k], k)
def popcorn_cart(d, x, base, s=1.0, k=0.0):
    d.rectangle([x - 110 * s, base - 170 * s, x + 110 * s, base], fill=RED, outline=OUTL, width=5)
    for j in range(4): d.rectangle([x - 110 * s + 55 * j * s, base - 170 * s, x - 83 * s + 55 * j * s, base], fill=(255, 255, 255))
    d.rectangle([x - 110 * s, base - 170 * s, x + 110 * s, base], outline=OUTL, width=5)
    d.rectangle([x - 100 * s, base - 380 * s, x + 100 * s, base - 170 * s], fill=(230, 245, 255), outline=OUTL, width=5)
    for j in range(14):
        px = x - 80 * s + (j % 7) * 26 * s; py = base - 190 * s - (j // 7) * 24 * s; popcorn(d, px, py, 13 * s)
    d.polygon([(x - 130 * s, base - 380 * s), (x + 130 * s, base - 380 * s), (x, base - 460 * s)], fill=RED, outline=OUTL)
    B.big_text(d, (x, base - 85 * s), "POP", int(54 * s), YEL, 1.0)
def popcorn(d, x, y, r=14):
    for dx, dy in ((-0.5, 0), (0.5, 0), (0, -0.5), (0, 0.4)):
        d.ellipse([x + dx * r - r * 0.7, y + dy * r - r * 0.7, x + dx * r + r * 0.7, y + dy * r + r * 0.7], fill=(255, 250, 225), outline=(200, 160, 90), width=2)
def popcorn_box(d, x, base, s=1.0, rot=0.0):
    d.polygon([(x - 50 * s, base - 120 * s), (x + 50 * s, base - 120 * s), (x + 38 * s, base), (x - 38 * s, base)], fill=(255, 255, 255), outline=OUTL)
    for j in range(3): d.line([(x - 40 * s + 40 * j * s, base - 118 * s), (x - 30 * s + 30 * j * s, base - 2)], fill=RED, width=max(4, int(12 * s)))
    d.line([(x - 50 * s, base - 120 * s), (x + 50 * s, base - 120 * s), (x + 38 * s, base), (x - 38 * s, base), (x - 50 * s, base - 120 * s)], fill=OUTL, width=4)
    for j in range(6): popcorn(d, x - 40 * s + 16 * j * s, base - 128 * s - 10 * (j % 2) * s, 13 * s)
def shoe(d, x, y, s=1.0, rot=0.0, c1=RED, c2=BLUE):
    ca, sa = math.cos(rot), math.sin(rot)
    def R(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    pts = [R(-50, -40), R(0, -40), R(10, -15), R(60, -8), R(64, 14), R(-50, 14)]
    d.polygon(pts, fill=c1, outline=OUTL); d.line(pts + [pts[0]], fill=OUTL, width=max(3, int(4 * s)))
    d.polygon([R(-30, -40), R(0, -40), R(10, -15), R(-20, -15)], fill=c2, outline=OUTL)
    d.line([R(-50, 14), R(64, 14)], fill=(250, 250, 250), width=max(3, int(6 * s)))
def bean_bag(d, x, base, s=1.0, squash=0.0):
    h = 150 * s * (1 - 0.3 * squash)
    d.ellipse([x - 170 * s, base - h, x + 170 * s, base + 10], fill=(255, 140, 200), outline=OUTL, width=6)
    d.arc([x - 120 * s, base - h + 20, x + 120 * s, base - 10], 200, 340, fill=(255, 190, 225), width=8)
def scoreboard(d, x, y, marks, w=300, h=120):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=14, fill=(30, 40, 80), outline=OUTL, width=5)
    for k, m in enumerate(marks):
        cx = x - w / 2 + w * (k + 0.5) / len(marks)
        d.rectangle([cx - w / len(marks) / 2 + 6, y - h / 2 + 10, cx + w / len(marks) / 2 - 6, y + h / 2 - 10], outline=(90, 110, 170), width=3)
        if m: B.big_text(d, (cx, y), m, 56, YEL if m == "X" else (255, 255, 255), 1.0)

# ---------------- the alley ----------------
def alley_wall(d):
    for k in range(0, W, 120): d.rectangle([k, 0, k + 60, 840], fill=(120, 95, 200)); d.rectangle([k + 60, 0, k + 120, 840], fill=(130, 105, 210))
    rnd = random.Random(2)
    for k in range(24): B.star(d, rnd.uniform(20, W - 20), rnd.uniform(220, 520), rnd.uniform(10, 20), (255, 235, 150))
def make_alley():
    img = Image.new("RGB", (W, H), (120, 95, 200)); d = ImageDraw.Draw(img); alley_wall(d)
    d.rectangle([0, 0, W, 190], fill=(60, 50, 120)); d.line([(0, 190), (W, 190)], fill=OUTL, width=5)
    for k, x in enumerate((360, 960, 1560)): scoreboard(d, x, 100, ["", "", ""])
    d.rounded_rectangle([700, 240, 1220, 360], radius=30, fill=(255, 245, 220), outline=OUTL, width=6)
    B.big_text(d, (960, 300), "BOWLING", 86, PINK, 1.0); bball(d, 640, 300, 50, BLUE); pin(d, 1290, 350, 0.75)
    # pin deck: dark pit with a painted hood
    d.rectangle([1480, 520, W, 870], fill=(40, 35, 70)); d.rectangle([1480, 420, W, 540], fill=(255, 205, 60), outline=OUTL, width=6)
    for k in range(5): B.star(d, 1540 + 90 * k, 480, 24, (255, 255, 255))
    ball_return(d, 160, 840, 0.9)
    # floor: approach (left) + lane with arrows + gutters
    d.rectangle([0, 830, W, H], fill=WOOD); d.line([(0, 832), (W, 832)], fill=OUTL, width=5)
    for k in range(9): d.line([(0, 870 + 26 * k), (W, 870 + 26 * k)], fill=WOOD2, width=2)
    d.rectangle([0, 1040, W, H], fill=(90, 90, 110)); d.line([(0, 1040), (W, 1040)], fill=OUTL, width=4)
    d.rectangle([560, 834, 570, 1040], fill=RED)
    for k in range(5):
        x0 = 900 + 120 * k; d.polygon([(x0, 990), (x0 + 50, 975), (x0, 960)], fill=(200, 140, 80), outline=OUTL)
    return img
ALLEY = make_alley()

TILE_KIND = ["lanes", "snack", "arcade", "lanes", "snack", "arcade"]
def make_tile(kind):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img); alley_wall(d)
    d.rectangle([0, 0, W, 190], fill=(60, 50, 120)); d.line([(0, 190), (W, 190)], fill=OUTL, width=5)
    if kind == "lanes":
        for k, x in enumerate((300, 960, 1620)): scoreboard(d, x, 100, ["X", str(7 + k), "/"])
        for k in range(3):
            x = 120 + 640 * k; d.rectangle([x, 540, x + 400, 840], fill=(40, 35, 70)); d.rectangle([x, 460, x + 400, 545], fill=RC[k], outline=OUTL, width=5)
            for j in range(4): pin(d, x + 120 + 50 * j, 820 - 8 * (j % 2), 0.6)
    elif kind == "snack":
        d.rectangle([150, 380, 1770, 830], fill=(255, 230, 200), outline=OUTL, width=6); d.rectangle([150, 380, 1770, 450], fill=RED, outline=OUTL, width=6)
        B.big_text(d, (960, 415), "SNACK BAR", 60, (255, 255, 255), 1.0)
        for k in range(5): popcorn_box(d, 330 + 310 * k, 640, 0.9)
        for k in range(6): d.rectangle([200 + 270 * k, 690, 380 + 270 * k, 830], fill=(250, 200, 120), outline=OUTL, width=4)
    else:
        for k in range(4):
            x = 260 + 460 * k; d.rounded_rectangle([x - 130, 300, x + 130, 830], radius=30, fill=RC[k + 1], outline=OUTL, width=6)
            d.rectangle([x - 90, 360, x + 90, 520], fill=(30, 40, 80), outline=OUTL, width=4); B.star(d, x, 440, 40, YEL)
            d.ellipse([x - 26, 580, x + 26, 632], fill=RED, outline=OUTL, width=4)
    d.rectangle([0, 830, W, H], fill=(200, 210, 230)); d.line([(0, 832), (W, 832)], fill=OUTL, width=5)
    for k in range(14): d.line([(k * 150, 832), (k * 150 - 80, H)], fill=(180, 190, 215), width=3)
    d.rectangle([0, 960, W, 1040], fill=(255, 120, 160)); d.line([(0, 960), (W, 960)], fill=OUTL, width=3)
    return img
_TILES = {}
def tile(i):
    key = i % len(TILE_KIND)
    if key not in _TILES: _TILES[key] = make_tile(TILE_KIND[key])
    return _TILES[key]
def strip_bg(scroll):
    i0 = int(scroll // W); off = scroll - i0 * W
    img = Image.new("RGB", (W, H)); img.paste(tile(i0), (int(-off), 0)); img.paste(tile(i0 + 1), (int(W - off), 0))
    return img
HALL = make_tile("arcade")

# ---------------- audio ----------------
def roll(mix, a, b, amp=0.05):
    t = a
    while t < b: mix.tone(t, 90, 0.2, amp, "bass"); t += 0.18
def crash(mix, st, amp=0.6):
    S.hit(mix, st, amp); mix.thud(st, amp * 0.6)
    for k in range(10): mix.tone(st + 0.03 * k + 0.02 * (k % 3), 600 + 70 * k, 0.07, amp * 0.25, "wood")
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
    ST.bed(mix, T, T + 12, "happy", 0.32, 112); mix.add(T + 1.6, B.word_yay(), 0.7, mouth="kid")
    roll(mix, T + 6.6, T + 8.0, 0.05); crash(mix, T + 8.0, 0.25); mix.add(T + 10.2, B.word_yay(), 0.6, mouth="kid")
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
    zoom(mix, T + 3.8, 0.22, 0.8); mix.add(T + 4.9, S.whistle_slide(1600, 500, 0.4, 0.1)); mix.thud(T + 5.0, 0.3)
    for k in range(4): squeak(mix, T + 6.0 + 0.3 * k, 0.08)
    ST.bed(mix, T + 5.0, T + 15, "happy", 0.34, 116); mix.add(T + 11.6, B.word_yay(), 0.9, mouth="kid"); chimes(mix, T + 12.2, 0.12)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["ziggy"] * 2 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 3: zoom(mix, L["t0"] + 3.0, 0.08, 0.5)
        if L["li"] == 6: crash(mix, L["t0"] + 2.4, 0.2)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k, st in enumerate(COUNT_C): zoom(mix, T + st - 0.6, 0.08, 0.4); clack(mix, T + st, 0.2); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
SLIDE_U, BUMP_U, BACK_U = 2.0, 6.4, 15.0
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + SLIDE_U, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(3): squeak(mix, T + 1.0 + 0.3 * k, 0.1)
    mix.add(T + SLIDE_U, S.whistle_slide(500, 1300, BUMP_U - SLIDE_U, 0.1)); mix.add(T + SLIDE_U + 0.2, whoa(), 0.8, mouth="papa")
    ST.bed(mix, T + SLIDE_U, T + BUMP_U, "chase", 0.3)
    mix.thud(T + BUMP_U, 0.4); mix.tone(T + BUMP_U + 1.4, 700, 0.1, 0.12, "wood"); mix.thud(T + BUMP_U + 1.6, 0.2)
    ST.bed(mix, T + BUMP_U + 2.0, T + 21, "happy", 0.3, 112); mix.add(T + 11.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.2 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
ROLL2, GUT2, PEEK2, SHOOT2, JUG2, HAT2 = 1.8, 3.0, 5.6, 7.4, 8.4, 12.6
RETX = 1060
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + 21, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    roll(mix, T + ROLL2, T + GUT2 + 1.0, 0.05); mix.add(T + GUT2, S.whistle_slide(900, 300, 0.8, 0.1))
    mix.riser(T + PEEK2 + 0.4, SHOOT2 - PEEK2 - 0.4, 0.1); mix.boing(T + SHOOT2, 0.6); bonk(mix, T + SHOOT2 + 0.8, 0.5)
    for k in range(8): mix.pop(T + JUG2 + 0.5 * k, 0.15)
    bonk(mix, T + HAT2, 0.6); mix.add(T + 10.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.0 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(3): plop(mix, T + 1.6 + k * 0.9, 0.18)
    for k in range(3): mix.add(T + 5.6 + k * 0.9, S.whoosh(0.3, 0.12, True, seed=k + 3))
    roll(mix, T + 9.4, T + 10.6, 0.05); crash(mix, T + 10.6, 0.3); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
FRX = [800, 1020, 1240]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    for k in range(5): mix.tone(T + 9.0 + 0.15 * k, 600, 0.05, 0.08, "wood")
    mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12); mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + WIND_U, "happy", 0.34, 116); S.banner_sfx(mix, T + 0.1, 0.5)
    mix.riser(T + WIND_U, STUCK_U - WIND_U, 0.12); mix.add(T + STUCK_U, S.whoosh(0.5, 0.3, True, seed=4))
    ST.bed(mix, T + STUCK_U + 0.3, T + BURST_U, "chase", 0.36); roll(mix, T + STUCK_U + 0.6, T + BURST_U, 0.07)
    mix.add(T + STUCK_U + 0.8, whoa(3), 0.8, mouth="papa")
    crash(mix, T + BURST_U, 0.9); mix.gong(T + BURST_U + 0.2, 0.15)
    for k in range(10): mix.tone(T + BURST_U + 0.6 + 0.12 * k, 500 + 40 * k, 0.06, 0.1, "wood")
    ST.bed(mix, T + BURST_U + 2.2, T + ZIG3_U, "happy", 0.3, 112); mix.add(T + 10.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    zoom(mix, T + ZIG3_U - 0.6, 0.2, 0.7)
    for k in range(10): clack(mix, T + ZIG3_U + 0.15 * k, 0.1)
    chimes(mix, T + OFF_U + 0.2, 0.12); ST.bed(mix, T + OFF_U + 0.4, T + 22, "happy", 0.3, 116)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 20.2 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
SPIN_U, FLY_U, POP_U = 3.0, 6.4, 7.6
CARTX = 1300
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + SPIN_U, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.add(T + SPIN_U, S.whistle_slide(400, 1600, FLY_U - SPIN_U, 0.1)); ST.bed(mix, T + SPIN_U, T + FLY_U, "chase", 0.36)
    for k in range(int((FLY_U - SPIN_U) / 0.25)): mix.add(T + SPIN_U + 0.25 * k, S.whoosh(0.2, 0.08, True, seed=k))
    mix.add(T + FLY_U, S.whistle_slide(600, 1400, 1.2, 0.1)); mix.boing(T + POP_U, 0.7); S.hit(mix, T + POP_U, 0.5)
    for k in range(14): mix.pop(T + POP_U + 0.1 + 0.1 * k, 0.15)
    mix.thud(T + POP_U + 1.4, 0.3)
    ST.bed(mix, T + POP_U + 1.8, T + 19, "happy", 0.3, 116); mix.add(T + 10.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("LOOK at the arrows", 1.0, 3.0), ("SWING slow", 3.6, 5.0), ("ROLL gently", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100); zoom(mix, T + 0.2, 0.1, 0.5)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    roll(mix, T + 5.4, T + 7.0, 0.04); crash(mix, T + 7.0, 0.2); zoom(mix, T + 18.8, 0.1, 0.5)
GL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): GL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["ziggy"] * 2 + ["all"] * 6, chords=("F", "C", "G", "C"))
    for k, ht in enumerate(GL_T): clack(mix, ht, 0.14); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPC_U, ROLLC_U = 3.0, 4.2
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + ROLLC_U, "happy", 0.32, 112)
    mix.boing(T + HOPC_U, 0.5); plop(mix, T + HOPC_U + 0.7, 0.3); roll(mix, T + ROLLC_U, T + ROLLC_U + 2.0, 0.06)
    mix.add(T + ROLLC_U, S.whistle_slide(300, 900, 0.8, 0.1))
    ST.bed(mix, T + ROLLC_U + 0.4, T + 17, "chase", 0.34); zoom(mix, T + 11.4, 0.18, 0.6); zoom(mix, T + 14.6, 0.16, 0.6)
SHOE_U, BAN_U, SODA_U, DOOR_U = 8.0, 17.0, 26.0, 32.0
WX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (WX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36); roll(mix, T, T + 45, 0.025)
    bu = SHOE_U + PAPA_LAG; mix.boing(T + bu, 0.5)
    gu = BAN_U + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25)); mix.tone(T + gu + 0.1, 700, 0.1, 0.1, "wood")
    tu = SODA_U + PAPA_LAG; mix.add(T + tu, S.whistle_slide(500, 1300, 1.0, 0.1)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = DOOR_U + PAPA_LAG; bonk(mix, T + su, 0.7)
    zoom(mix, T + 39.6, 0.22, 0.8); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
JUMP_U, GRAB_U, STOP_U = 1.0, 2.2, 5.0
BAGX = 1500
@a
def A_land(mix, T):
    ST.bed(mix, T, T + GRAB_U, "chase", 0.4)
    zoom(mix, T + JUMP_U - 0.4, 0.22, 0.8); mix.pop(T + GRAB_U, 0.5); chimes(mix, T + GRAB_U + 0.2, 0.12)
    mix.boing(T + STOP_U + 0.3, 0.5); mix.thud(T + STOP_U + 0.9, 0.3)
    ST.bed(mix, T + STOP_U + 1.4, T + 18, "happy", 0.3, 116); mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
FROLL, FHIT = 3.4, 8.6
@a
def A_final(mix, T):
    ST.bed(mix, T, T + FROLL, "calm", 0.32, 100); mix.riser(T + 1.4, 2.0, 0.08)
    ST.bed(mix, T + FROLL, T + FHIT, "sneaky", 0.3, 104); roll(mix, T + FROLL, T + FHIT, 0.06)
    crash(mix, T + FHIT, 0.8); mix.gong(T + FHIT + 0.2, 0.18); chimes(mix, T + FHIT + 0.4, 0.14)
    mix.add(T + FHIT + 0.6, B.word_yay(), 1.0, mouth="kid"); ST.bed(mix, T + FHIT + 1.0, T + 18, "happy", 0.34, 116)
    mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(28): mix.tone(T + 0.5 * k, [660, 990][k % 2], 0.06, 0.05, "toy")
    zoom(mix, T + 9.0, 0.16, 0.6); mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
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
    if star: sc.actor("star", "star", 1150 + 30 * math.sin(t * 0.9), 420 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if zig: sc.actor("ziggy", "ziggy", ZX - 200, FL, ZS, z=3, arm=30 + 8 * br, arm_l=-30, look=(-12, 4), mirror=True)
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def pins_under(sc, knock=None, n=10, wob=0.0): u = sc.u; sc.under.append(lambda img, d: pins(d, u, knock, n, wob))
def all_knock(t0, gap=0.04): return [t0 + gap * i for i in range(10)]

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, zig=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    pins_under(sc, all_knock(8.0) if u > 6.6 else None)
    if 6.6 < u < 8.6: x = 600 + 1100 * (u - 6.6) / 1.4; sc.under.append(lambda img, d: bball(d, x, FL - 36, 40, GREEN, u * 8))
    if 8.0 < u < 9.2: sc.word("STRIKE!", 1700, 380, 110, YEL, u - 8.0)
    if u < 3.4: Kd.update(arm=170, arm_l=-170, laugh=u > 0.8, feet=hop(u, 6, 30))
    if 3.6 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True)
    if 6.4 < u < 9.0: Kd.update(arm=170, arm_l=-60, look=(40, 0)); P.update(look=(40, 0))
    if u > 9.2: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 470, "Bowling Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc): cast(sc, zig=False); pins_under(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0: shoe(d, cx - 6, cy + 10, 0.75)
        elif k == 1: bball(d, cx, cy, 36, BLUE)
        elif k == 2:
            for j in range(3): d.polygon([(cx - 30 + 30 * j, cy + 14), (cx - 14 + 30 * j, cy - 10), (cx + 2 + 30 * j, cy + 14)], fill=(200, 140, 80), outline=OUTL)
        elif k == 3: d.line([(cx - 40, cy + 30), (cx + 40, cy + 30)], fill=OUTL, width=4); bball(d, cx - 10, cy + 6, 22, GREEN); TY.ST.whoosh_lines(d, cx - 36, cy + 6, -1, 2, 30, (120, 120, 120))
        else: pin(d, cx - 22, cy + 34, 0.4, -0.6); pin(d, cx + 22, cy + 34, 0.4, 0.5); pin(d, cx, cy + 40, 0.4)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        B.big_text(d, (cx, cy + 100), ["SHOES", "BALL", "AIM", "ROLL", "STRIKE!"][k], 36, BLUE if k < 4 else ORANGE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, zig=False); pins_under(sc)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1200, 420, 1000, 330, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=230)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1200, 690), "= FUN!", 100, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

MEETX = 1250
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, zig=False); P = sc.A["papa"]; pins_under(sc)
    for nm in ("kid", "papa"): sc.A[nm].update(look=(-40, 0) if u < 4.0 else (40, 0), brows=1 if 0.6 < u < 4.9 else 0)
    if 3.6 <= u < 4.9:
        q = (u - 3.6) / 1.3; xs = -100 + (MEETX + 100) * ease(q)
        zig_at(sc, xs, FL - 30 * abs(math.sin(q * 18)), run=1.0, zoom=1.0, mirror=False, arm=60, arm_l=-60, z=6)
        sc.under.append(lambda img, d: zz_trail(d, -100, xs, FL - 60, 1.0)); sc.word("ZOOM!", 960, 420, 140, ZIG, u - 3.6)
    elif u >= 4.9:
        q = u - 4.9
        zig_at(sc, MEETX, FL, laugh=4.9 < u < 5.6 or 7.4 < u < 9.4 or u > 10.6, arm=160 if 4.9 < u < 7.4 else 95, arm_l=-60,
               tilt=-14 * (1 - clamp(q / 0.4)), wink=5.6 < u < 6.4)
        if 5.0 < u < 8.6: sc.ui.append(lambda img, d: ST.name_card(d, 1250, 300, "ZIGGY", "the Zebra!", u - 5.0, ZIG))
        if 6.0 < u < 10.0: sc.over.append(lambda img, d: [shoe(d, MEETX - 70 + 140 * j, FL + 4, 0.8, 0, ZIG, (255, 255, 255)) for j in range(2)])
        if 7.6 < u < 9.4: sc.word("ZIG-ZAG SHOES!", 1250, 560, 80, ZIG, u - 7.6)
        if u > 10.6: cheer(sc, "kid", u); P.update(laugh=True, arm=150, arm_l=-150)

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 320), ("papa", 700)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    Z = sc.A["ziggy"]; Z.update(x=1250, laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    sc.A["frog"].update(x=1000, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li == 3: Z.update(x=1250 + 160 * math.sin(ph * math.pi), zoom=1.0, run=1.0, laugh=False)
    kn = all_knock(L["t0"] + 2.4 - L1[0]["t0"]) if li == 6 else None
    u0 = t - L1[0]["t0"]; sc.under.append(lambda img, d: pins(d, u0, kn, 10, 1.0 if li == 4 else 0.0))
    def deco(img, d):
        for k in range(5):
            x = 200 + 380 * k + 20 * math.sin(t * 2 + k); y = 560 + 40 * math.sin(t * 1.7 + k)
            if k % 2 == 0: pin(d, x, y + 60, 0.6, 0.3 * math.sin(t * 2 + k))
            else: bball(d, x, y, 34, RC[k], t * 2)
    sc.under.append(deco)

CNT_X = [1580, 1650, 1720, 1790, 1860]
@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); Z = sc.A["ziggy"]
    sc.A["papa"].update(x=560, look=(30, 10)); sc.A["kid"].update(x=240, look=(30, 10))
    ts = [0.0, 1.0]; xs = [ZX - 200, 1300]
    for k, st in enumerate(COUNT_C): ts += [st - 0.7, st - 0.4]; xs += [CNT_X[k] - 120, CNT_X[k] - 120]
    ts += [8.0, 9.0]; xs += [1300, 1300]
    zx = float(np.interp(u, ts, xs)); moving = 1.0 < u < 9.0
    Z.update(x=zx, run=1.0 if moving else 0.0, zoom=1.0 if moving else 0.0, feet=FL - (30 * abs(math.sin(u * 18)) if moving else 0), z=6)
    def five(img, d):
        for k, st in enumerate(COUNT_C):
            q = clamp((u - st + 0.4) / 0.4)
            if q <= 0: continue
            pin(d, CNT_X[k], 930 - 40 * (1 - q), 1.0, 0.0)
    sc.under.append(five)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), CNT_X[k], 620, 110, ZIG, u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    def ui(img, d):
        n = sum(1 for st in COUNT_C if u >= st)
        for k in range(5):
            x = 100 + k * 110
            d.ellipse([x - 40, 220, x + 40, 300], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: pin(d, x, 292, 0.42)
        if u > 8.6: B.big_text(d, (W / 2, 470), "5 pins!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        Z.update(laugh=True, arm=160, arm_l=-160)

# ---------------- TRY 1: slippy shoes -> SLIPPY PAPA, one pin ----------------
def papa1(u):
    if u < SLIDE_U: return PX
    if u < BUMP_U: return PX + (1470 - PX) * ease((u - SLIDE_U) / (BUMP_U - SLIDE_U))
    if u < BACK_U: return 1470
    return 1470 + (PX - 1470) * ease(clamp((u - BACK_U) / 2.2))
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Z = sc.A["ziggy"]
    badge_ui(sc, 1, "NEW SHOES!", PINK, None if u < 19.0 else False)
    Kd.update(x=230); sc.A["frog"].update(x=400); Z.update(x=1000, look=(30, 0))
    kn = [None] * 10; kn[0] = BUMP_U + 1.4; pins_under(sc, kn, 10, 1.0 if BUMP_U < u < BUMP_U + 1.4 else 0.0)
    px = papa1(u); P.update(x=px)
    if u < SLIDE_U:
        P.update(arm=150, arm_l=-40, laugh=True, feet=FL - abs(math.sin(u * 6)) * 14, look=(0, 40))
        if u > 0.8: sc.over.append(lambda img, d: [shoe(d, px - 40 + 80 * j, FL + 2, 0.7) for j in range(2)])
    elif u < BUMP_U:
        P.update(tilt=24 * math.sin((u - SLIDE_U) * 7), arm=170, arm_l=-170, mouth=0.9, brows=1, mirror=int((u - SLIDE_U) * 3) % 2 == 0)
        sc.over.append(lambda img, d: TY.ST.whoosh_lines(d, px - 200, FL - 200, -1, 3, 120))
        if u < SLIDE_U + 1.6: sc.word("WHOOSH!", 960, 420, 130, BLUE, u - SLIDE_U)
        Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9, look=(40, 0)); Z.update(look=(int(40 * math.cos(u)), 0))
    else:
        q = u - BUMP_U
        P.update(tilt=-12 if q < 0.6 else 0, brows=1 if q < 4 else 0, arm=60, arm_l=-60, mirror=False, look=(30, 20))
        if 1.4 < q < 3.4: sc.word("ONE PIN!", 1640, 430, 110, ORANGE, q - 1.4)
        if 4.8 < q < 8.0: sc.word("SLIPPY PAPA!", 1000, 380, 120, PINK, q - 4.8)
        if q > 3.6: cheer(sc, "kid", u) if q < 7.0 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 5.0: Z.update(laugh=True, arm=160, arm_l=-160)
        if u > BACK_U: P.update(run=1.0 if u < BACK_U + 2.2 else 0.0, mirror=u > BACK_U + 2.2, laugh=u > 18.4, arm=150 if u > 18.4 else 60)

# ---------------- TRY 2: gutter ball, the ball return, juggling -> BALL HAT ----------------
JX = 820
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Z = sc.A["ziggy"]
    badge_ui(sc, 2, "ROLL THE BALL!", BLUE, None if u < 19.0 else False); pins_under(sc)
    Kd.update(x=230); sc.A["frog"].update(x=400); Z.update(x=1420, look=(-30, 0))
    sc.under.append(lambda img, d: ball_return(d, RETX, FL + 10, 1.0))
    hy = B.head_y(PS, FL)
    if u < ROLL2: P.update(x=JX, arm=170 if u > ROLL2 - 0.7 else 95, arm_l=-60); sc.over.append(lambda img, d: bball(d, JX + 120, FL - 250 - 60 * clamp(u - 1.1), 44, BLUE) if u < ROLL2 else None)
    if ROLL2 <= u < GUT2 + 1.2:
        q = (u - ROLL2) / (GUT2 + 1.2 - ROLL2); bx = JX + 150 + 1000 * q; by = FL - 36 + (60 * clamp((u - GUT2) / 0.3) if u > GUT2 else 0)
        sc.under.append(lambda img, d: bball(d, bx, by + 70, 40, BLUE, u * 10))
        P.update(x=JX, arm=60, arm_l=-60, look=(40, 20))
        if u > GUT2: sc.word("GUTTER!", 1400, 430, 120, (110, 110, 130), u - GUT2); P.update(brows=1, mouth=0.7); Kd.update(arm=170, arm_l=-60, brows=1)
    if GUT2 + 1.2 <= u < SHOOT2:
        q = clamp((u - GUT2 - 1.2) / 1.2); P.update(x=JX + (RETX - 120 - JX) * ease(q), run=1.0 if q < 1 else 0.0, arm=95, arm_l=-60)
        if u > PEEK2: P.update(look=(40, 40), tilt=18, arm=60); sc.word("HMM...", RETX, 560, 90, PURP, u - PEEK2)
    if u >= SHOOT2:
        P.update(x=RETX - 120, tilt=0); px = RETX - 120; top = hy - 170
        q = u - SHOOT2
        if q < 0.8:
            bx, by = arc((RETX, FL - 200), (px, top), q / 0.8, 380); sc.over.append(lambda img, d: bball(d, bx, by, 44, BLUE, u * 8))
            if q < 0.6: sc.word("BOING!", RETX + 100, 400, 110, BLUE, q)
        elif u < JUG2:
            sc.over.append(lambda img, d: bball(d, px, top - 300 * math.sin(math.pi * clamp((q - 0.8) / 0.6)), 44, BLUE, u * 8))
            sc.word("BONK!", px, 330, 120, ORANGE, q - 0.8); sc.over.append(lambda img, d: ST.dizzy(d, px, hy - 220, t, 90, 4)); P.update(brows=1, mouth=0.7)
        elif u < HAT2:
            j = u - JUG2; P.update(arm=150 + 20 * math.sin(j * 10), arm_l=-150 - 20 * math.sin(j * 10), laugh=True, look=(0, -40))
            def jug(img, d, j=j):
                for k in range(3):
                    ph = (j * 1.3 + k / 3) % 1; bx = px - 140 + 280 * ph if ph < 0.5 else px + 140 - 280 * (ph - 0.5) * 2 + 140 * (ph - 0.5) * 2 * 0
                    by = top + 40 - 130 * math.sin(math.pi * ph)
                    bball(d, px + 160 * math.cos(2 * math.pi * ph), by, 40, [BLUE, RED, GREEN][k], u * 6)
            sc.over.append(jug)
            if j < 2.0: sc.word("JUGGLE PAPA!", 1250, 400, 110, PURP, j)
        else:
            j = u - HAT2; sc.ballhat = True
            for k, (dx, col) in enumerate(((-260, RED), (260, GREEN))):
                fx = px + dx * clamp(j / 0.6); fy = top + (FL - 40 - top) * clamp(j / 0.6) ** 2
                sc.over.append(lambda img, d, fx=fx, fy=fy, col=col: bball(d, fx, fy, 40, col))
            if j < 1.0: sc.word("BONK!", px, 330, 120, ORANGE, j); sc.shake = 6 * (1 - j)
            if 1.2 < j < 4.4: sc.word("BALL HAT!", 1250, 400, 120, BLUE, j - 1.2)
            P.update(brows=1 if j < 2 else 0, arm=150 if j > 2 else 60, arm_l=-150 if j > 2 else -60, laugh=j > 4.4)
            if j > 0.6: cheer(sc, "kid", u) if j < 3 else Kd.update(laugh=True, arm=170, arm_l=-170)
            if j > 1.4: Z.update(laugh=True, arm=160, arm_l=-160)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); Z = sc.A["ziggy"]; Z.update(x=1250)
    pins_under(sc, all_knock(10.6) if u > 9.4 else None)
    if 9.4 < u < 10.8: x = 600 + 1100 * (u - 9.4) / 1.2; sc.under.append(lambda img, d: bball(d, x, FL - 36, 40, PURP, u * 8))
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 470), "LOOK!", 160, BLUE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 470), "SWING!", 160, RED, pop(u - 5.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 10))))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 470, "ROLL!", 170, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "BOWL WITH US!", u + 0.6, ZIG, y=470))
    for nm in ("kid", "papa", "ziggy"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: a_.update(arm=150, arm_l=-60, look=(40, 0))
        if 5.4 < u < 8.4: a_.update(arm=95 + 70 * math.sin(u * 4), arm_l=-60, laugh=True)
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 5, 30))

# ---------------- which pin is wiggling? ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; Z = sc.A["ziggy"]
    sc.A["papa"].update(x=640, look=(40, 20)); Z.update(x=1700, look=(-30, 20)); sc.A["kid"].update(look=(40, 20))
    wig = 9.0 < u < 11.6
    def bigpins(img, d):
        for i, x in enumerate(FRX):
            rot = 0.15 * math.sin(u * 30) if (i == 1 and wig) else 0.0
            pin(d, x, FL + 10, 1.9, rot)
    sc.mid.append(bigpins)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (FRX[1] + 30, FL + 5), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=FRX[1] + 60, feet=FL + 5 - 90 * math.sin(math.pi * clamp((u - 11.6) / 0.5)), z=6)
        sc.word("PEEK-A-BOO!", FRX[1], 470, 110, GREEN, u - 11.6)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 260), "Which pin is wiggling?", 100, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, FRX[i], 520, 90, [RED, BLUE, ORANGE][i], u - 7.6 - 0.3 * i)
    if wig: sc.word("WIGGLE!", FRX[1] + 200, 640, 80, PINK, u - 9.0)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, 30))
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: super power roll, fingers stuck -> CRASH = PIN PAPA (hook) ----------------
def papa3(u):
    if u < STUCK_U + 0.6: return PX
    if u < BURST_U: return PX + (1560 - PX) * ((u - STUCK_U - 0.6) / (BURST_U - STUCK_U - 0.6)) ** 1.4
    if u < BURST_U + 1.0: return 1560 - 120 * ease(u - BURST_U)
    return 1440
def pin_crown(d, a, n=3):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 190 * s
    for k in range(n): pin(d, x - 70 + 70 * k, top + 20 - (12 if k == 1 else 0), 0.55, (k - 1) * 0.35)
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Z = sc.A["ziggy"]
    badge_ui(sc, 3, "SUPER POWER ROLL!", RED, None if u < 20.0 else False)
    Kd.update(x=220, look=(30, -10)); sc.A["frog"].update(x=400); Z.update(x=1100)
    px = papa3(u)
    kn = all_knock(BURST_U, 0.03) if u < ZIG3_U else None
    if u < ZIG3_U or u > OFF_U: pins_under(sc, kn)
    else:
        nn = int(clamp((u - ZIG3_U) / (OFF_U - ZIG3_U)) * 10); pins_under(sc, None, nn)
    if u < WIND_U: P.update(x=px, arm=95, arm_l=-60, laugh=True); sc.over.append(lambda img, d: bball(d, px + 120, FL - 260, 46, RED))
    elif u < STUCK_U:
        q = (u - WIND_U) / (STUCK_U - WIND_U); P.update(x=px, arm=170 - 60 * math.sin(q * math.pi * 2), arm_l=-60, brows=1, tilt=-10 * math.sin(q * math.pi * 2))
        ang = -math.pi / 2 - 2.2 * math.sin(q * math.pi * 2); sc.over.append(lambda img, d: bball(d, px + 60 + 170 * math.cos(ang), FL - 380 + 170 * math.sin(ang), 46, RED, u * 4))
        sc.word("WIND UP...", 960, 420, 100, ORANGE, u - WIND_U)
    elif u < BURST_U:
        drag = u > STUCK_U + 0.6
        P.update(x=px, arm=95, arm_l=-170, mouth=0.9, brows=1, tilt=32 if drag else 10, feet=FL - (abs(math.sin(u * 9)) * 26 if drag else 0), run=1.0 if drag else 0.0)
        sc.over.append(lambda img, d: bball(d, px + 170, FL - 40, 46, RED, u * 12))
        if u < STUCK_U + 1.4: sc.word("STUCK!", px + 80, 430, 120, RED, u - STUCK_U)
        if drag: sc.over.append(lambda img, d: TY.ST.whoosh_lines(d, px - 220, FL - 260, -1, 3, 140)); Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
        Z.update(look=(40, 0))
    elif u < OFF_U:
        q = u - BURST_U
        P.update(x=px, feet=FL, rot=70 * (1 - clamp(q / 1.0)) if q < 1.0 else 0.0, arm=170, arm_l=-170, mouth=0.9 if q < 2 else None, brows=1, z=6)
        if P.get("mouth") is None: P.pop("mouth", None)
        if q < 0.9: sc.word("CRASH!", 1500, 380, 160, RED, q); sc.shake = 12 * (1 - q / 0.9); sc.flash = 0.4 * (1 - q / 0.3) if q < 0.3 else 0.0
        if 0.9 < q < 2.4 and not sc.hook: sc.word("STRIKE!", 1250, 300, 130, YEL, q - 0.9)
        sc.pincrown = q > 0.9; sc.strike = True
        if q > 0.9: P.update(arm=150, arm_l=-150, laugh=q > 3.0)
        if 2.4 < q < 5.0 and not sc.hook: sc.word("PIN PAPA!", 960, 420, 130, RED, q - 2.4)
        if q > 2.0: cheer(sc, "kid", u) if u < 11.6 else Kd.update(arm=150, arm_l=-150, laugh=True)
        if u > ZIG3_U - 1.0:
            zoom_to(sc, u, ZIG3_U - 1.0, ZIG3_U, 1100, 1700, arm=150, arm_l=-60, z=7)
            if ZIG3_U < u: sc.word("PINS UP!", 1700, 430, 100, ZIG, u - ZIG3_U); sc.A["ziggy"].update(x=1700 + 120 * math.sin((u - ZIG3_U) * 14), zoom=1.0, run=1.0)
    else:
        q = u - OFF_U; sc.pincrown = True; sc.strike = True
        P.update(x=1440, arm=150, arm_l=-150, laugh=q > 1.6, mirror=True)
        zig_at(sc, 1150, FL, arm=170, arm_l=-60, laugh=True)
        if 3.4 < q < 6.4: sc.word("PIN CROWN!", 960, 420, 110, PURP, q - 3.4)
        if q > 3.8: cheer(sc, "kid", u)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]; pins_under(sc); sc.pincrown = True
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 300))

# ---------------- TRY 4: tornado spin -> POPCORN PAPA ----------------
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Z = sc.A["ziggy"]; pins_under(sc)
    badge_ui(sc, 4, "TORNADO SPIN!", ORANGE, None if u < 17.0 else False)
    Kd.update(x=200); sc.A["frog"].update(x=330); Z.update(x=1700, look=(-30, 0))
    k_pop = clamp((u - POP_U) / 0.6)
    sc.under.append(lambda img, d: popcorn_cart(d, CARTX, FL + 10, 1.0, k_pop))
    hy = B.head_y(PS, FL)
    if u < SPIN_U:
        P.update(arm=150, arm_l=-40, laugh=True); sc.over.append(lambda img, d: bball(d, PX + 140, hy - 40, 44, ORANGE))
        if u > 2.6: Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
    elif u < FLY_U:
        q = u - SPIN_U; P.update(mirror=int(q * 8) % 2 == 0, arm=170, arm_l=-170, laugh=True, tilt=8 * math.sin(q * 20))
        ang = q * 16; sc.over.append(lambda img, d: bball(d, PX + 180 * math.cos(ang), hy + 60 + 40 * math.sin(ang), 44, ORANGE, ang))
        sc.over.append(lambda img, d: [d.arc([PX - 230, hy - 100, PX + 230, hy + 220], (ang * 57 + 120 * j) % 360, (ang * 57 + 120 * j + 70) % 360, fill=(255, 255, 255), width=10) for j in range(3)])
        if q < 1.6: sc.word("TORNADO!", 960, 400, 130, ORANGE, q)
    else:
        q = u - FLY_U
        if u < POP_U: bx, by = arc((PX + 180, hy + 60), (CARTX, FL - 400), q / (POP_U - FLY_U), 420); sc.over.append(lambda img, d: bball(d, bx, by, 44, ORANGE, u * 8))
        P.update(look=(40, -30), arm=95, arm_l=-95, brows=1, mouth=0.6)
        if u > POP_U:
            p = u - POP_U
            if p < 1.0: sc.word("POP!", CARTX, 330, 170, YEL, p); sc.shake = 8 * (1 - p)
            def rain(img, d, p=p):
                rnd = random.Random(4)
                for k in range(60):
                    t0 = rnd.uniform(0, 1.4); x0 = rnd.uniform(200, 1700); qq = p - t0
                    if qq < 0: continue
                    y = 150 + 500 * qq; xx = x0 + 40 * math.sin(qq * 4 + k)
                    if y < FL + 40: popcorn(d, xx, y, 14)
                    else: popcorn(d, xx, FL + 40 + (k % 5) * 14, 14)
            sc.over.append(rain)
            sc.popbox = clamp((p - 0.8) / 0.6)
            P.update(arm=150 if p > 2.0 else 95, arm_l=-150 if p > 2.0 else -95, laugh=p > 3.0, mouth=0.9 if p < 1.5 else None)
            if P.get("mouth") is None: P.pop("mouth", None)
            if 2.2 < p < 5.4: sc.word("POPCORN PAPA!", 960, 420, 120, ORANGE, p - 2.2)
            if p > 2.0: cheer(sc, "kid", u) if p < 4.0 else Kd.update(laugh=True, arm=170, arm_l=-170)
            if p > 4.0: Z.update(laugh=True, arm=160, arm_l=-160)
            if p > 7.4: P.update(mouth=0.5, look=(-20, 30))

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); pins_under(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760, feet=FL)
    sc.A["ziggy"].update(look=(-10, 20), brows=2, x=1200)
    sc.A["kid"].update(brows=2, look=(20, 10), x=440, arm=120, arm_l=-30); sc.A["frog"].update(x=230)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); Z = sc.A["ziggy"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    Z.update(x=1150, arm=150, arm_l=-40, look=(-10, 10)); P.update(x=760, look=(30, 10)); Kd.update(x=340)
    kn = [7.0 + 0.05 * i if i in (0, 1, 2) else None for i in range(10)]; pins_under(sc, kn)
    def steps(img, d):
        if u > 10.6: return
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 270 + k * 82; kk = pop(u - st, 0.3)
            d.rounded_rectangle([30, y - 36, 30 + 640 * kk, y + 36], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (78, y), str(k + 1), 54, ORANGE, kk); B.big_text(d, (350, y), lab, 40, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(608, y), (625, y + 18 * c), (653, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    if 1.0 < u < 3.6: Z.update(look=(40, 30), arm=170, arm_l=-40); sc.word("ARROWS!", 1150, 560, 90, BROWN, u - 1.0)
    elif 3.6 <= u < 5.4: Z.update(arm=95 + 60 * math.sin(u * 3), arm_l=-60); sc.over.append(lambda img, d: bball(d, 1150 + 120 * math.cos(u * 3 - 1.5), FL - 200 + 100 * math.sin(u * 3 - 1.5), 38, GREEN))
    elif 5.4 <= u < 7.4:
        x = 1220 + 450 * (u - 5.4) / 1.6
        if u < 7.0: sc.under.append(lambda img, d: bball(d, x, FL - 34, 38, GREEN, u * 5))
        Z.update(arm=60, arm_l=-60, look=(40, 20))
        if u > 7.0: sc.word("3 PINS!", 1700, 430, 90, ZIG, u - 7.0)
    elif 7.4 <= u < 10.6: Z.update(arm=170, arm_l=-170, laugh=True)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: Z.update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30))

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in GL_T if t >= x)
    for nm, x in (("kid", 300), ("papa", 640)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["ziggy"].update(x=1150, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20)
    sc.A["frog"].update(x=470, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    order = [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
    kn = [None] * 10
    for k, ht in enumerate(GL_T): kn[order[k]] = ht - TL["song2"]
    pins_under(sc, kn)
    for k, ht in enumerate(GL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), 1700, 560, 110, [RED, BLUE, YEL, GREEN, PURP][k % 5], t - ht)
    def ui(img, d):
        for k in range(10):
            x = W / 2 - 405 + k * 90
            d.ellipse([x - 34, 220, x + 34, 288], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: pin(d, x, 280, 0.36)
    sc.ui.append(ui)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy rides a ball away ----------------
TRX = 1000
def ball_x(u): return TRX + (0 if u < ROLLC_U else 70 * (u - ROLLC_U) ** 2 + 90 * (u - ROLLC_U))
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; Z = sc.A["ziggy"]
    Z.update(x=1500); x = ball_x(u); pins_under(sc, all_knock(ROLLC_U + 2.6) if x > 1500 else None)
    if u < 2.0: cheer(sc, "kid", u)
    elif HOPC_U <= u < HOPC_U + 0.9:
        fx, fy = arc((FX, FL + 5), (x, FL - 120), (u - HOPC_U) / 0.9, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    if x < W + 300:
        rot = (x - TRX) / 60
        sc.mid.append(lambda img, d: bball(d, x, FL - 60, 64, GREEN, rot))
        if u > HOPC_U + 0.9: F.update(x=x, feet=FL - 120 + 4 * math.sin(t * 10), z=0, noshadow=True, s=0.45)
        if ROLLC_U < u: sc.over.append(lambda img, d: TY.ST.whoosh_lines(d, x - 160, FL - 80, 1, 2, 100))
    else: F.update(nodraw=True)
    if ROLLC_U < u < ROLLC_U + 1.4: sc.word("ROLLING!", 1300, 420, 130, RED, u - ROLLC_U)
    if ROLLC_U + 2.6 < u < ROLLC_U + 3.8: sc.word("STRIKE?!", 1650, 400, 110, YEL, u - ROLLC_U - 2.6)
    if u > 5.4: P.update(arm=170, arm_l=-60, look=(40, -10), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -10), laugh=False)
    if 11.6 < u < 14.0: Z.update(arm=170, arm_l=-60, laugh=True)
    if u > 14.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=1150 + 900 * ease(clamp((u - 15.4) / 2.0)))
        Z.update(x=1500 + 600 * ease(clamp((u - 14.4) / 1.0)), run=1.0, zoom=1.0, mirror=False)

# ---------------- chase through the alley ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_ball(u):
    x = WX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=95 + 10 * math.sin(u * 4), arm_l=-95 - 10 * math.sin(u * 4), brows=1, look=(30, -20), tilt=10 + 3 * math.sin(u * 4), run=1.0); p.update(kw)
    return sc.actor("papa", "papa", PXC + 30 * math.sin(u * 1.3), FL - abs(math.sin(u * 5)) * 14, PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=95 + 10 * math.sin(u * 4 + 1), arm_l=-95 - 10 * math.sin(u * 4 + 1), look=(30, -20), tilt=10, run=1.0); k.update(kw)
    return sc.actor("kid", "kid", KXC + 30 * math.sin(u * 1.3 + 1), FL - abs(math.sin(u * 5 + 1)) * 14, KS, **k)
def frog_ball(sc, x, t):
    sc.mid.append(lambda img, d: bball(d, x, FL - 60, 64, GREEN, t * 6))
    sc.over.append(lambda img, d: TY.ST.whoosh_lines(d, x - 160, FL - 80, 1, 2, 100))
    return sc.actor("frog", "frog", x, FL - 120 + 4 * math.sin(t * 10), 0.45, z=0, noshadow=True)
def shoe_pile(d, x):
    rnd = random.Random(3)
    for k in range(9): shoe(d, x - 160 + rnd.uniform(0, 320), FL - rnd.uniform(0, 90), 1.0, rnd.uniform(-0.6, 0.6), RC[k % 6], RC[(k + 3) % 6])
def low_banner(d, x, t):
    d.line([(x - 400, 520), (x + 400, 520)], fill=OUTL, width=4)
    d.rounded_rectangle([x - 300, 530, x + 300, 640], radius=16, fill=YEL, outline=OUTL, width=5)
    B.big_text(d, (x, 585), "STRIKE ZONE!", 60, RED, 1.0)
    for sx in (x - 420, x + 420): d.line([(sx, 500), (sx, FL + 10)], fill=(90, 90, 110), width=12)
def soda_spill(d, x, t):
    d.ellipse([x - 260, FL - 20, x + 260, FL + 40], fill=(255, 190, 120), outline=(220, 140, 60), width=4)
    d.polygon([(x + 230, FL - 10), (x + 330, FL - 50), (x + 350, FL - 10), (x + 250, FL + 30)], fill=(255, 255, 255), outline=OUTL)
    d.line([(x + 330, FL - 50), (x + 380, FL - 110)], fill=PINK, width=8)
def door_swing(d, x, k):
    w = 260 * (1 - 0.8 * k)
    d.polygon([(x, 330), (x + w, 330 + 40 * k), (x + w, 830 - 40 * k), (x, 830)], fill=(170, 115, 65), outline=OUTL)
    d.line([(x, 330), (x + w, 330 + 40 * k), (x + w, 830 - 40 * k), (x, 830), (x, 330)], fill=OUTL, width=6)
    d.ellipse([x + w * 0.8 - 12, 568, x + w * 0.8 + 12, 592], fill=YEL, outline=OUTL)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    sx = chase_ball(u); frog_ball(sc, sx, t)
    P = papa_runner(sc, u); Kd = kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(SHOE_U); bu = SHOE_U + PAPA_LAG
    if -600 < xb < W + 600: sc.back.append(lambda img, d: shoe_pile(d, xb))
    if bu - 0.3 < u < bu + 0.9:
        q = (u - bu + 0.3) / 1.2; P.update(feet=FL - 300 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True); sc.word("HOP!", PXC, 330, 120, TEAL, u - bu + 0.3)
    kq = u - bu - 0.95
    if 0 < kq < 1.2: Kd.update(feet=FL - 280 * math.sin(math.pi * kq / 1.2), noshadow=True)
    xg = at(BAN_U); gu = BAN_U + PAPA_LAG
    if -600 < xg < W + 600: sc.mid.append(lambda img, d: low_banner(d, xg, t))
    if gu - 0.5 < u < gu + 0.6:
        P.update(feet=FL + 50, tilt=32, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 330, 120, RED, u - gu + 0.5)
    kd = u - gu - 0.95
    if -0.5 < kd < 0.6: Kd.update(feet=FL + 30, tilt=30)
    xw = at(SODA_U); tu = SODA_U + PAPA_LAG
    if -600 < xw < W + 600: sc.back.append(lambda img, d: soda_spill(d, xw, t))
    if tu - 0.2 < u < tu + 1.6:
        P.update(tilt=-20 * math.sin((u - tu) * 6), arm=170, arm_l=-170, mouth=0.9, feet=FL - 10)
        if u < tu + 1.4: sc.word("SLIDE!", PXC + 200, 330, 120, BLUE, u - tu + 0.2)
    xs = at(DOOR_U); su = DOOR_U + PAPA_LAG
    if -500 < xs < W + 500:
        dk = clamp((u - su + 0.6) / 0.5); sc.mid.append(lambda img, d: door_swing(d, xs + 100, dk))
    if su < u < su + 1.2:
        P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("BONK!", PXC + 100, 330, 120, ORANGE, u - su)
        if u - su < 0.6: sc.over.append(lambda img, d: ST.dizzy(d, PXC, B.head_y(PS, FL) - 200, t, 90, 4))
    if u > su + 0.5: sc.shoehat = True
    zx = PXC + 330 + 20 * math.sin(u * 2); zkw = dict(run=1.0, zoom=1.0, mirror=False, z=3)
    if 39.4 < u:
        zx = PXC + 330 + (WX + 230 - PXC - 330) * ease(clamp((u - 39.6) / 1.2)) + 20 * math.sin(u * 2); zkw["z"] = 7
        if u < 41.0: sc.word("ZIG-ZAG... ZOOM!", 1300, 330, 90, ZIG, u - 39.4)
        if u < 42.0: sc.under.append(lambda img, d: zz_trail(d, PXC + 330, zx, FL - 60, 1.0))
    zig_at(sc, zx, FL - abs(math.sin(u * 9)) * 20, **zkw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 270 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: TY.ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT BALL!", u + 0.3, RED, y=330))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    sx = min(chase_ball(min(u + 2.0, 44.0)), WX + 300); frog_ball(sc, sx, t)
    papa_runner(sc, u); kid_runner(sc, u); sc.shoehat = True
    zig_at(sc, PXC + 330, FL, run=1.0, zoom=1.0, mirror=False, z=3)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0:
            for j in range(3): pin(d, cx - 40 + 40 * j, cy + 70 * s - 6 * (j % 2), 0.7 * s)
        elif i == 1:
            d.rectangle([cx - 10 * s, cy + 10 * s, cx + 10 * s, cy + 80 * s], fill=(150, 95, 55), outline=OUTL, width=3)
            d.ellipse([cx - 60 * s, cy - 80 * s, cx + 60 * s, cy + 30 * s], fill=GREEN, outline=OUTL, width=4)
        else:
            for j, col in enumerate((RED, YEL, BLUE)):
                bx = cx - 45 * s + 45 * j * s; d.line([(bx, cy + 10 * s), (cx, cy + 80 * s)], fill=OUTL, width=2)
                d.ellipse([bx - 30 * s, cy - 70 * s + 10 * (j % 2), bx + 30 * s, cy + 10 * s + 10 * (j % 2)], fill=col, outline=OUTL, width=3)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What do we knock down?", 90, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Pins"), ("B", "Trees"), ("C", "Balloons")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "The PINS!", 110, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "hall"
    if u < GRAB_U: bx = 600 + 500 * u / GRAB_U
    elif u < STOP_U: q = (u - GRAB_U) / (STOP_U - GRAB_U); bx = 1100 + (BAGX - 420 - 1100) * (1 - (1 - q) ** 2)
    else: bx = BAGX - 420
    sq = clamp((u - STOP_U - 0.9) / 0.2) * (1 - clamp((u - STOP_U - 1.2) / 0.4))
    sc.under.append(lambda img, d: bean_bag(d, BAGX, FL + 10, 1.0, sq))
    sc.mid.append(lambda img, d: bball(d, bx, FL - 60, 64, GREEN, bx / 60))
    top = (bx, FL - 120)
    if u < STOP_U + 0.3: sc.actor("frog", "frog", top[0], top[1], 0.45, z=0, noshadow=True)
    else:
        q = u - STOP_U - 0.3; fx, fy = arc(top, (BAGX, FL - 130), clamp(q / 0.6), 260)
        sc.actor("frog", "frog", fx, fy if q < 0.6 else FL - 130 - 30 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45 if q < 0.6 else FS, z=6, noshadow=True)
        if 0.6 < q < 1.8: sc.word("FLOP!", 1100, 380, 110, PINK, q - 0.6)
        if 1.8 < q < 3.8: sc.word("SOFT LANDING!", 960, 380, 100, GREEN, q - 1.8)
    if u < GRAB_U:
        zx = 200 + (bx - 200 - 200) * ease(u / GRAB_U); zig_at(sc, zx, FL - 30 * abs(math.sin(u * 16)), mirror=False, run=1.0, zoom=1.0, arm=60, arm_l=-60, z=7)
        sc.under.append(lambda img, d: zz_trail(d, 0, zx, FL - 60, 1.0))
    else: zig_at(sc, bx - 200, FL, mirror=False, arm=95 if u < STOP_U else 150, arm_l=-95 if u < STOP_U else -150, laugh=u > STOP_U + 1.0, tilt=15 if u < STOP_U else 0, z=7)
    if GRAB_U < u < GRAB_U + 1.2: sc.word("GOT IT!", 1100, 430, 100, ZIG, u - GRAB_U)
    px = -300 + 860 * clamp((u - 7.0) / 2.0); kx = -500 + 760 * clamp((u - 7.4) / 2.0)
    sc.actor("papa", "papa", px, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -10), run=1.0 if u < 9.0 else 0.0)
    sc.actor("kid", "kid", kx, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=3, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -20), run=1.0 if u < 9.4 else 0.0)
    sc.shoehat = u < 11.0
    sc.actor("star", "star", 1200 + 40 * math.sin(t), 300 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 1400 + 90 * k, 650 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "GO, ZIGGY, GO!", u + 0.6, ZIG, y=330))

@v
def V_final(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Z = sc.A["ziggy"]
    P.update(x=600); Kd.update(x=380); Z.update(x=820); sc.A["frog"].update(x=220)
    pins_under(sc, all_knock(FHIT, 0.05))
    if u < FROLL:
        for nm in ("kid", "papa", "ziggy"): sc.A[nm].update(arm=95 + 60 * math.sin(u * 2.4), arm_l=-60, look=(40, 20))
        for j, (lab, st) in enumerate((("LOOK!", 0.6), ("SWING SLOW!", 1.6), ("ROLL!", 2.8))):
            if st < u < st + 1.0: sc.word(lab, 1150, 430, 100, [BLUE, RED, ZIG][j], u - st)
        sc.over.append(lambda img, d: bball(d, 990 + 50 * math.sin(u * 2.4), FL - 120, 44, PURP))
    elif u < FHIT:
        q = (u - FROLL) / (FHIT - FROLL); x = 990 + (1630 - 990) * q
        sc.under.append(lambda img, d: bball(d, x, FL - 36, 40, PURP, u * 4))
        for nm in ("kid", "papa", "ziggy"): sc.A[nm].update(arm=150, arm_l=-60, look=(40, 10), brows=1)
        if q > 0.4: sc.word("Rolling... rolling...", 1150, 430, 80, PURP, u - FROLL - 0.4 * (FHIT - FROLL))
    else:
        q = u - FHIT
        if q < 1.0: sc.word("STRIKE!", 1400, 400, 170, YEL, q); sc.shake = 8 * (1 - q)
        sc.strike = True
        for nm in ("kid", "papa", "ziggy"): cheer(sc, nm, u)
        if q > 4.0: sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 470, "TA-DA!", 160, pop(q - 4.0, 0.3)))
        sc.over.append(lambda img, d: K.confetti(d, W / 2, 300, q * 0.6, 40, seed=3))

@v
def V_dance(sc):
    u, t = sc.u, sc.t; cast(sc); pins_under(sc, None, 10, 1.0); sc.strike = True
    for i, (nm, x) in enumerate((("kid", 300), ("papa", 700), ("ziggy", 1150))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st], feet=FL - (14 if st % 2 else 0))
    sc.A["frog"].update(x=880, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "STRIKE DANCE!", u + 0.4, BLUE, y=470))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word("WIGGLE!", 1400, 380, 110, PINK, u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc); pins_under(sc, None, 10, 0.6); sc.strike = True
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 300), ("papa", 700)):
        sc.A[nm].update(x=x + 60 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["ziggy"].update(x=1150 + 80 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 50, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True)
    sc.A["frog"].update(x=900, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=380)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 300, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "BOWLING PARTY!", u + 0.4, PINK, y=470))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); pins_under(sc); sc.strike = True
    sc.A["papa"].update(x=660); sc.A["kid"].update(x=300); sc.A["frog"].update(x=880)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["ziggy"].update(x=1150, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Ziggy will be back! Zig-zag... ZOOM!", 70, ZIG, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["ziggy"].update(zoom=1.0, laugh=False, arm=60, arm_l=-60)

# ---------------- render ----------------
def ball_hat(d, a):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 200 * s; bball(d, x, top + 10, 44, BLUE, 0.4)
def popbox_hat(d, a, k):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 205 * s
    popcorn_box(d, x, top + 60 - 300 * (1 - k) ** 2, 0.9, 0.0)
def shoe_hat(d, a):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 210 * s; shoe(d, x, top + 30, 1.3, -0.3)
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = TL[beat] + u
    sc.bg = "alley"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.ballhat = False; sc.pincrown = False; sc.popbox = 0.0; sc.shoehat = False; sc.strike = False
    V[beat](sc)
    if sc.bg == "alley": img = ALLEY.copy()
    elif sc.bg == "hall": img = HALL.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    if sc.bg == "alley" and sc.strike:
        for x in (360, 960, 1560): scoreboard(d, x, 100, ["X", "X", "X"])
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and a["feet"] <= FL + 20 and not a.get("nodraw") and not a.get("noshadow"):
            ST.shadow(d, a, FL + 4, (190, 150, 100))
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.ballhat: ball_hat(d, a)
            if sc.pincrown: pin_crown(d, a)
            if sc.popbox > 0: popbox_hat(d, a, sc.popbox)
            if sc.shoehat: shoe_hat(d, a)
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
                if a_ is None or a_.get("hide") or a_.get("nodraw"): continue
                hx, hy = ST.head_top(a_); hx, hy = cmap(hx, hy)
                if beat.startswith("try") and not sc.hook and hy < 470: hx = min(hx, W - 530)
                if who == "papa" and (sc.ballhat or sc.pincrown or sc.popbox > 0 or sc.shoehat): hy -= 120
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 1350, 620
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "PIN PAPA!", RED, rw_txt="Earlier that morning...")
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- covers ----------------
_stick = TY._stick
def _alley_bg(cx, cy, blur=3):
    img = ALLEY.copy(); img = img.filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 225, 150), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=140)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """PIN PAPA?! - Papa crashing into the pins, pins flying everywhere, a pin crown, STRIKE."""
    img = _alley_bg(960, 560); d = ImageDraw.Draw(img)
    rnd = random.Random(5)
    for k in range(9): pin(d, rnd.uniform(1150, 1850), rnd.uniform(380, 900), 1.2, rnd.uniform(-2.5, 2.5))
    _stick(img, B.char_layer("papa", 0.95, arm=170, arm_l=-170, mouth=1.0, brows=1, mirror=True), 820, 1180, 14, rot=-12); d = ImageDraw.Draw(img)
    for k in range(3): pin(d, 760 + 80 * k, 420 - (16 if k == 1 else 0), 0.8, (k - 1) * 0.35)
    bball(d, 1150, 960, 90, RED, 0.5)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.ziggy_sticker(img, 0.5, 1700, 1080, 14, t=0.3, laugh=True, arm=170, arm_l=-60); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["PIN", "PAPA?!"], 330, 30, [190, 190], [(255, 255, 255), RED])
    B.bubble(d, 1640, 90, "STRIKE!", ORANGE, 1.1)
    return S.thumb_save(img, path)
def thumb_b(path):
    """POPCORN PAPA - popcorn explosion, popcorn box on Papa's head."""
    img = _alley_bg(960, 520); d = ImageDraw.Draw(img)
    popcorn_cart(d, 1450, 1060, 1.4)
    rnd = random.Random(8)
    for k in range(70): popcorn(d, rnd.uniform(400, 1900), rnd.uniform(150, 1000), 22)
    _stick(img, B.char_layer("papa", 0.95, laugh=True, arm=175, arm_l=-175), 900, 1180, 14); d = ImageDraw.Draw(img)
    popcorn_box(d, 900, B.head_y(0.95, 1180) - 205 * 0.95 + 70, 1.2)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=1.0, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["POPCORN", "PAPA?!"], 330, 30, [160, 190], [(255, 255, 255), ORANGE])
    B.bubble(d, 1700, 90, "POP!", RED, 1.2)
    return S.thumb_save(img, path)
def thumb_c(path):
    """SLIPPY PAPA - Papa sliding down the lane toward the pins, shoes flying."""
    img = _alley_bg(1100, 560); d = ImageDraw.Draw(img)
    for i, (x, b, s) in enumerate(PIN_POS): pin(d, x - 60, b + 120, s * 1.3)
    _stick(img, B.char_layer("papa", 0.95, arm=170, arm_l=-170, mouth=1.0, brows=1, mirror=True), 900, 1180, 14, rot=-25); d = ImageDraw.Draw(img)
    TY.ST.whoosh_lines(d, 520, 700, -1, 4, 200)
    S.ziggy_sticker(img, 0.5, 260, 1080, 14, t=0.2, mouth=1.0, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SLIPPY", "PAPA?!"], 330, 30, [180, 190], [(255, 255, 255), PINK])
    B.bubble(d, 1700, 90, "WHOOSH!", BLUE, 1.1)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_b(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_bowling_mix_up", (W, H))
