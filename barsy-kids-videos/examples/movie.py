"""Papa's Movie Theater Mix-Up! - 16:9 story cartoon, ~8 min (2026-12-23, third long video of the day, special place:
Cammy returns, Ziggy visits at the end).
Setting: a cozy town MOVIE THEATER LOBBY (red-and-gold walls, a trailer screen on the wall, a row of red folding seats,
a soda counter, a red popcorn cart, a SPACE PUPPY cardboard face-hole standee, starry purple carpet), the big SCREEN
ROOM for the dance + party, and a scrolling THEATER HALLWAY for the chase (SCREEN 1/2/3 doors, posters).
Story: movie night! PLAN ticket / popcorn / seat / glasses = MOVIE! -> Cammy blinks out of a poster -> SONG 1
"Movie Night" -> count 5 popcorn pops -> TRY 1 the soda button sticks, FIZZ... FOAM = FIZZY PAPA -> TRY 2 the folding
seat snaps shut = FOLDED PAPA -> call & response TICKET! POPCORN! SHHH! -> which popcorn bucket is Froggy under?
-> TRY 3 the popcorn cart rolls away with Papa on it, popcorn snow everywhere = CART PAPA (hook), he flies into the
standee = POSTER PAPA -> sub BONK -> TRY 4 the 3D glasses: things fly out of the screen, Papa dodges and flips =
UPSIDE-DOWN PAPA -> sad -> Cammy: WAIT in line / a SMALL snack / SIT and relax / TOGETHER -> SONG 2 "Ten Popcorn
Pops" -> TWIST Froggy rides away in a popcorn bucket on the snack cart -> CHASE down the hallway (velvet rope HOP,
low sign DUCK, popcorn spill SLIDE, mop bucket = MOP PAPA) -> QUIZ "What do we say in the movie?" -> Cammy turns
STOP-sign red, the cart stops -> share one bucket, Ziggy zooms in -> movie wiggle dance in the screen room ->
reprise party -> outro.
Hook (first 5 s): CART PAPA! -> "How did THIS happen?!" -> "Earlier that evening..."."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import toys as TY
import lights as LT
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE
heart, arc, hop, badge_ui, cheer = TY.heart, TY.arc, TY.hop, TY.badge_ui, TY.cheer
whoa, chimes, bonk, plop, squeak = TY.whoa, TY.chimes, TY.bonk, TY.plop, TY.squeak
Tf = LT.Tf

W, H = 1920, 1080
FL = 950
PX, PS = 820, 0.74
BX, KS = 300, 0.62
FX, FS = 500, 0.5
CX, CS = 1600, 0.38
ZX, ZS = 1830, 0.4
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); MINT = (25, 160, 110); PINK = (240, 100, 160); TEAL = (20, 140, 155); VIO = (150, 60, 190)
GOLD = (255, 200, 60); MAROON = (150, 40, 60); CREAM = (255, 248, 220); SEAT = (200, 40, 55); FOAMC = (250, 250, 245)
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]
SCR = (480, 110, 1000, 420)     # trailer screen in the lobby
SODAX, CTOP = 1250, 700         # soda counter
POPX = 1300                     # popcorn cart
STX = 1820                      # SPACE PUPPY standee
SEATX = [110, 240, 370]         # folding seats (lobby)

mel = S.mel
SONG1 = [
    mel("Pop ~corn, tick ~ets, mov ~ie night!", "G4 C5 E5 C5 D5 B4 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Dim the lights and hold on tight!", "A4 C5 F5 E5 D5 C5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Find a seat and grab a snack,", "E5 E5 G5 E5 F5 D5 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Pop, pop, pop and crunch, crunch, crack!", "C5 C5 C5 E5 G5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Cam ~my blinks and turns bright red,", "A5 G5 F5 E5 D5 E5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Then turns blue from tail to head!", "G5 F5 E5 D5 C5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("On the screen the sto ~ry goes,", "E5 G5 A5 G5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Mov ~ie night with all our friends!", "F5 E5 D5 E5 G5 B4 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, pop ~corn, nice and hot,", "C5 D5 E5 G5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, pop ~ping in the pot!", "D5 E5 F5 A5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, jump ~ing way up high,", "E5 F5 G5 B5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Fluf ~fy pop ~corn, my, oh my!", "C6 A5 G5 E5 F5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, they pop and hop,", "G5 G5 A5 G5 E5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, and then we stop!", "A5 A5 B5 A5 F5 E5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Ten big pops, now count with me,", "E6 D6 C6 A5 G5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Crunch ~y snacks for you and me!", "C5 E5 G5 F5 D5 B4 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Mov ~ie fun with Cam ~my, hey!", "E5 F5 G5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 112, 112, 120
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 16.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 21.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 17.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 17.0), ("chase", 47.0),
         ("quiz", 15.0), ("land", 18.0), ("final", 19.0), ("dance", 14.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
LEAN3, ROLL3, RIDE3, CRASH3, FACE3 = 1.6, 2.6, 3.4, 11.6, 12.4     # try3
JUMPS = (6.0, 7.6, 9.2)
HOOK_BEAT, HOOK_U = "try3", 6.6
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Movie night!"), ("open", 3.6, "papa", "I'll get the best snacks!"), ("open", 6.4, "kid", "Tickets, popcorn, seats!"),
    ("open", 9.2, "papa", "Easy! Watch me!"),
    ("plan", 0.6, "papa", "Ticket, popcorn, seat..."), ("plan", 4.4, "kid", "...and 3D glasses!"), ("plan", 8.4, "star", "Movie time!"),
    ("meet", 0.6, "kid", "That poster is blinking!"), ("meet", 3.2, "cammy", "Blink-blink... COLOR SWITCH!"), ("meet", 6.6, "kid", "Cammy! Hi!"),
    ("meet", 8.8, "cammy", "I love movie night!"), ("meet", 11.6, "papa", "Popcorn for everyone!"),
    ("count", 0.6, "cammy", "Let's count pops!"), ("count", 9.0, "kid", "FIVE pops!"),
    ("try1", 0.6, "papa", "First, a big soda!"), ("try1", 4.6, "kid", "Papa, it won't stop!"), ("try1", 8.2, "papa", "Fizzy... hic!"),
    ("try1", 11.0, "cammy", "A FIZZY PAPA!"), ("try1", 15.0, "kid", "Papa has a foam beard!"), ("try1", 18.2, "papa", "Bubbly, right?"),
    ("try2", 0.6, "papa", "Now, a comfy seat!"), ("try2", 3.6, "papa", "Ahh, so soft..."), ("try2", 7.0, "kid", "Papa! Where are you?"),
    ("try2", 10.0, "cammy", "A FOLDED PAPA!"), ("try2", 15.0, "papa", "Help! I'm a sandwich!"),
    ("callresp", 0.6, "cammy", "Say it with us!"), ("callresp", 4.6, "cammy", "Now POPCORN!"), ("callresp", 8.6, "kid", "And... shhh!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "cammy", "Under a bucket!"), ("froggy", 7.0, "cammy", "Which bucket is Froggy?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Surprise!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.4, "papa", "More popcorn, please!"), ("try3", 2.0, "kid", "Papa, the cart!"), ("try3", 3.6, "papa", "WHOA! It's rolling!"),
    ("try3", 14.4, "kid", "Papa is in the poster!"), ("try3", 16.6, "cammy", "A POSTER PAPA!"), ("try3", 18.8, "papa", "I'm a movie star!"),
    ("try4", 0.4, "papa", "Now my 3D glasses!"), ("try4", 3.6, "kid", "It's only a movie!"), ("try4", 7.2, "papa", "A giant fish!"),
    ("try4", 13.0, "cammy", "An UPSIDE-DOWN PAPA!"), ("try4", 15.6, "papa", "The movie is upside down!"),
    ("sad", 1.0, "papa", "Movie night is too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "cammy", "I know movie tricks!"), ("lesson", 3.6, "cammy", "Wait in line... small snack..."), ("lesson", 7.2, "cammy", "...sit and relax!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "cammy", "Let's count pops!"),
    ("twist", 0.6, "kid", "Look! Froggy!"), ("twist", 2.6, "frog", "Ribbit! A popcorn bed!"), ("twist", 5.6, "kid", "The cart is rolling!"),
    ("twist", 8.6, "papa", "Come back, snack cart!"), ("twist", 11.6, "cammy", "Follow that cart!"), ("twist", 13.8, "cammy", "COLOR SWITCH... GO!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "cammy", "A rope! HOP!"), ("chase", 12.4, "kid", "A low sign!"),
    ("chase", 16.6, "cammy", "DUCK!"), ("chase", 22.0, "kid", "Popcorn on the floor!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "cammy", "The mop! Look out!"), ("chase", 36.6, "papa", "Mop hair!"), ("chase", 39.4, "cammy", "Blink-blink!"),
    ("chase", 44.0, "kid", "Almost there!"),
    ("land", 0.8, "cammy", "I have an idea!"), ("land", 3.0, "cammy", "Red means STOP!"), ("land", 7.4, "kid", "The cart is stopping!"),
    ("land", 10.8, "papa", "Hooray for Cammy!"), ("land", 14.2, "kid", "The best idea!"),
    ("final", 0.6, "cammy", "Now, all together!"), ("final", 4.0, "kid", "One bucket to share!"), ("final", 7.2, "papa", "Crunch, crunch!"),
    ("final", 11.0, "ziggy", "Zig-zag... ZOOM!"), ("final", 13.4, "kid", "Ziggy is here!"), ("final", 16.0, "cammy", "Movie time!"),
    ("dance", 1.8, "cammy", "Movie wiggle dance!"), ("dance", 5.0, "kid", "Wiggle, wiggle!"), ("dance", 9.2, "papa", "I'm a dancing star!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def kernel(d, x, y, r=14, col=CREAM):
    for (dx, dy) in ((-0.5, 0.1), (0.45, 0.15), (0.0, -0.45)):
        d.ellipse([x + dx * r - r * 0.62, y + dy * r - r * 0.62, x + dx * r + r * 0.62, y + dy * r + r * 0.62], fill=col, outline=(210, 180, 110), width=1 if r < 12 else 2)
    d.ellipse([x - r * 0.25, y - r * 0.15, x + r * 0.25, y + r * 0.3], fill=(255, 215, 90))
def popcorn_heap(d, x, base, w, h, seed=1):
    rnd = random.Random(seed)
    d.chord([x - w / 2, base - h, x + w / 2, base + h], 180, 360, fill=CREAM)
    n = int(w * h / 900) + 6
    for k in range(n):
        a = rnd.uniform(math.pi, 2 * math.pi); r = math.sqrt(rnd.uniform(0, 1))
        kernel(d, x + w / 2 * r * math.cos(a), base + h * r * math.sin(a), 13)
def bucket(d, x, base, s=1.0, full=True, up=True, col=RED):
    """a red-and-white striped popcorn bucket (up=False: upside-down, opening at the bottom)."""
    tw, bw, h = 90 * s, 66 * s, 170 * s
    if up: top, bot, wt, wb = base - h, base, tw, bw
    else: top, bot, wt, wb = base - h, base, bw, tw
    pts = [(x - wt, top), (x + wt, top), (x + wb, bot), (x - wb, bot)]
    d.polygon(pts, fill=(255, 255, 255), outline=OUTL)
    for k in range(5):
        if k % 2 == 0:
            q0, q1 = k / 5, (k + 1) / 5
            d.polygon([(x - wt + 2 * wt * q0, top), (x - wt + 2 * wt * q1, top), (x - wb + 2 * wb * q1, bot), (x - wb + 2 * wb * q0, bot)], fill=col)
    d.line(pts + pts[:1], fill=OUTL, width=max(2, int(5 * s)))
    if up and full:
        rnd = random.Random(int(x))
        for k in range(9): kernel(d, x - tw * 0.8 + tw * 1.6 * k / 8, top - 8 * s - 14 * s * math.sin(math.pi * k / 8) * (1 + (k % 2)), 16 * s)
    if not up: d.rectangle([x - wt - 6 * s, top - 8 * s, x + wt + 6 * s, top + 6 * s], fill=col, outline=OUTL, width=max(2, int(3 * s)))
def popcart(d, x, base, s=1.0, part="all", fill=1.0, t=0.0, roll=0.0):
    """a red popcorn cart: wagon base on wheels, a glass box full of popcorn on top."""
    T = Tf(x, base, s, 0.0)
    if part in ("back", "all"):
        gl = [T(-150, -560), T(150, -560), T(150, -260), T(-150, -260)]
        d.polygon(gl, fill=(230, 245, 255), outline=OUTL); d.line(gl + gl[:1], fill=OUTL, width=6)
        fy = -260 - 280 * fill
        if fill > 0.05:
            rnd = random.Random(7)
            d.rectangle([*T(-144, fy), *T(144, -264)], fill=CREAM)
            for k in range(int(30 * fill)):
                px, py = T(rnd.uniform(-135, 135), rnd.uniform(fy + 10, -270)); kernel(d, px, py, 16 * s)
        kx, ky = T(0, -500); d.ellipse([kx - 50 * s, ky - 30 * s, kx + 50 * s, ky + 40 * s], fill=(170, 170, 180), outline=OUTL, width=4)
        rf = [T(-180, -560), T(180, -560), T(120, -640), T(-120, -640)]
        d.polygon(rf, fill=RED, outline=OUTL); d.line(rf + rf[:1], fill=OUTL, width=5)
        B.big_text(d, T(0, -600), "POPCORN", int(42 * s), YEL, 1.0)
    if part in ("front", "all"):
        bx = [T(-190, -260), T(190, -260), T(190, -70), T(-190, -70)]
        d.polygon(bx, fill=RED, outline=OUTL); d.line(bx + bx[:1], fill=OUTL, width=6)
        d.line([T(-190, -230), T(190, -230)], fill=GOLD, width=max(3, int(10 * s)))
        for k in range(3): B.star(d, *T(-110 + 110 * k, -150), 22 * s, GOLD)
        for sx in (-1, 1):
            wx, wy = T(sx * 120, -50); r = 52 * s
            d.ellipse([wx - r, wy - r, wx + r, wy + r], fill=(60, 60, 70), outline=OUTL, width=5)
            d.ellipse([wx - r * 0.45, wy - r * 0.45, wx + r * 0.45, wy + r * 0.45], fill=GOLD)
            for j in range(3): a = roll + j * 2.1; d.line([(wx, wy), (wx + r * 0.85 * math.cos(a), wy + r * 0.85 * math.sin(a))], fill=(200, 200, 210), width=4)
        hx, hy = T(190, -200); d.line([(hx, hy), (hx + 70 * s, hy - 90 * s)], fill=OUTL, width=10)
def counter(d, x=SODAX, top=CTOP):
    d.rectangle([x - 150, top, x + 150, FL + 10], fill=MAROON, outline=OUTL, width=6)
    d.rectangle([x - 170, top - 26, x + 170, top + 6], fill=GOLD, outline=OUTL, width=5)
    for k in range(3): B.star(d, x - 90 + 90 * k, top + 120, 22, GOLD)
def soda_machine(d, x=SODAX, top=CTOP, lit=0.0, t=0.0):
    d.rounded_rectangle([x - 120, top - 300, x + 120, top - 26], radius=20, fill=(70, 140, 220), outline=OUTL, width=6)
    d.rounded_rectangle([x - 100, top - 280, x + 100, top - 190], radius=14, fill=(255, 255, 255), outline=OUTL, width=4)
    B.big_text(d, (x, top - 235), "SODA", 44, RED, 1.0)
    for k, c in enumerate((RED, ORANGE, GREEN)):
        nx = x - 70 + 70 * k; d.rectangle([nx - 16, top - 180, nx + 16, top - 140], fill=(200, 200, 210), outline=OUTL, width=3)
        d.ellipse([nx - 20, top - 128, nx + 20, top - 92], fill=c if not (k == 0 and lit > 0) else (255, 255, 120), outline=OUTL, width=3)
def cup(d, x, base, s=1.0, col=RED, foam=0.0):
    pts = [(x - 60 * s, base - 170 * s), (x + 60 * s, base - 170 * s), (x + 44 * s, base), (x - 44 * s, base)]
    d.polygon(pts, fill=(255, 255, 255), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=max(2, int(5 * s)))
    d.rectangle([x - 54 * s, base - 120 * s, x + 54 * s, base - 70 * s], fill=col)
    d.line([(x + 10 * s, base - 170 * s), (x + 34 * s, base - 250 * s)], fill=PINK, width=max(3, int(10 * s)))
    if foam > 0:
        for k in range(5):
            r = (26 + 10 * foam) * s; fx = x - 50 * s + 25 * k * s; fy = base - 175 * s - 18 * foam * s * (k % 2)
            d.ellipse([fx - r, fy - r, fx + r, fy + r], fill=FOAMC, outline=(200, 200, 210), width=2)
def foam_blob(d, x, y, R, t=0.0, seed=1):
    rnd = random.Random(seed)
    for k in range(12):
        a = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(0.2, 0.8) * R; rr = R * rnd.uniform(0.25, 0.45)
        cx, cy = x + r * math.cos(a), y + r * math.sin(a) * 0.8
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=FOAMC, outline=(205, 205, 215), width=3)
    for k in range(5):
        q = (t * 0.7 + k / 5) % 1.0; bx, by = x + (k - 2) * R * 0.35, y - R * 0.6 - 160 * q; r = 10 + 12 * q
        d.ellipse([bx - r, by - r, bx + r, by + r], outline=(150, 200, 240), width=max(1, int(4 * (1 - q)) + 1))
def seat(d, x, base, fold=0.0, col=SEAT):
    """a red theater seat; fold 0 = seat down (flat), 1 = seat snapped up."""
    d.rounded_rectangle([x - 62, base - 300, x + 62, base - 120], radius=26, fill=col, outline=OUTL, width=5)
    d.rectangle([x - 70, base - 130, x - 56, base], fill=(60, 60, 70), outline=OUTL, width=3); d.rectangle([x + 56, base - 130, x + 70, base], fill=(60, 60, 70), outline=OUTL, width=3)
    if fold < 0.5: d.rounded_rectangle([x - 62, base - 140 - 20 * fold, x + 62, base - 100], radius=16, fill=(230, 70, 80), outline=OUTL, width=5)
    else: d.rounded_rectangle([x - 50, base - 280, x + 50, base - 120], radius=16, fill=(230, 70, 80), outline=OUTL, width=5)
STS = 0.85
def standee(x=STX, base=FL + 10, face=True, wob=0.0, s=STS):
    """the SPACE PUPPY cardboard face-hole board as an RGBA layer (the face hole is see-through)."""
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    T = Tf(x, base, s, wob)
    bd = [T(-170, 0), T(-170, -620), T(170, -620), T(170, 0)]
    d.polygon(bd, fill=(40, 50, 110, 255), outline=OUTL); d.line(bd + bd[:1], fill=OUTL, width=6)
    for k in range(9): B.star(d, *T(-140 + (k * 97) % 280, -600 + (k * 61) % 560), 12, (255, 255, 200))
    # astronaut puppy body (suit) under the hole
    su = [T(-110, -380), T(110, -380), T(130, -60), T(-130, -60)]
    d.polygon(su, fill=(240, 240, 245, 255), outline=OUTL); d.line(su + su[:1], fill=OUTL, width=5)
    d.rounded_rectangle([*T(-50, -300), *T(50, -220)], radius=10, fill=(90, 160, 235), outline=OUTL, width=4)
    for sx in (-1, 1):
        ax0, ay0 = T(sx * 110, -360); ax1, ay1 = T(sx * 160, -460); d.line([(ax0, ay0), (ax1, ay1)], fill=OUTL, width=int(40 * s)); d.line([(ax0, ay0), (ax1, ay1)], fill=(240, 240, 245), width=int(30 * s))
    hx, hy = T(0, -470)
    R1, R2 = 130 * s, 78 * s
    d.ellipse([hx - R1, hy - R1, hx + R1, hy + R1], fill=(190, 225, 255, 255), outline=OUTL, width=6)
    if face: d.ellipse([hx - R2, hy - R2, hx + R2, hy + R2], fill=(0, 0, 0, 0), outline=OUTL, width=5)
    else: d.ellipse([hx - R2, hy - R2, hx + R2, hy + R2], fill=(200, 160, 110), outline=OUTL, width=5)
    for sx in (-1, 1):
        ex, ey = T(sx * 85, -580); d.ellipse([ex - 34 * s, ey - 50 * s, ex + 34 * s, ey + 50 * s], fill=(170, 120, 80), outline=OUTL, width=4)
    tx_, ty_ = T(0, -680); d.rounded_rectangle([tx_ - 170 * s, ty_ - 40 * s, tx_ + 170 * s, ty_ + 40 * s], radius=20, fill=GOLD, outline=OUTL, width=5)
    B.big_text(d, (tx_, ty_), "SPACE PUPPY", int(40 * s), RED, 1.0)
    return L, (hx, hy)
def glasses3d(d, a):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]) - 10 * s; k = s / 0.74
    for sx, col in ((-1, (230, 60, 60)), (1, (60, 160, 235))):
        cx = x + sx * 62 * k; d.rounded_rectangle([cx - 52 * k, hy - 36 * k, cx + 52 * k, hy + 36 * k], radius=int(14 * k), fill=col, outline=OUTL, width=6)
        d.line([(cx - 30 * k, hy - 18 * k), (cx - 10 * k, hy - 26 * k)], fill=(255, 255, 255), width=5)
    d.line([(x - 10 * k, hy - 10 * k), (x + 10 * k, hy - 10 * k)], fill=OUTL, width=8)
def rocket(d, x, y, s=1.0, rot=0.0, t=0.0):
    T = Tf(x, y, s, rot)
    bd = [T(0, -120), T(45, -50), T(45, 70), T(-45, 70), T(-45, -50)]
    d.polygon(bd, fill=(240, 240, 250), outline=OUTL); d.line(bd + bd[:1], fill=OUTL, width=max(2, int(5 * s)))
    d.polygon([T(0, -120), T(30, -70), T(-30, -70)], fill=RED, outline=OUTL)
    wx, wy = T(0, -10); r = 22 * s; d.ellipse([wx - r, wy - r, wx + r, wy + r], fill=(90, 170, 240), outline=OUTL, width=max(2, int(4 * s)))
    for sx in (-1, 1): d.polygon([T(sx * 45, 20), T(sx * 85, 90), T(sx * 45, 70)], fill=RED, outline=OUTL)
    fl = 40 + 20 * math.sin(t * 30); d.polygon([T(-28, 72), T(28, 72), T(0, 72 + fl)], fill=ORANGE, outline=(255, 200, 60))
def fishy(d, x, y, s=1.0, col=ORANGE):
    d.polygon([(x - 90 * s, y), (x - 150 * s, y - 50 * s), (x - 150 * s, y + 50 * s)], fill=(70, 130, 235), outline=OUTL)
    d.ellipse([x - 100 * s, y - 60 * s, x + 100 * s, y + 60 * s], fill=col, outline=OUTL, width=max(2, int(5 * s)))
    d.ellipse([x + 30 * s, y - 30 * s, x + 64 * s, y + 4 * s], fill=(255, 255, 255), outline=OUTL, width=max(2, int(3 * s)))
    d.ellipse([x + 44 * s, y - 20 * s, x + 60 * s, y - 4 * s], fill=OUTL)
    d.arc([x + 40 * s, y + 4 * s, x + 90 * s, y + 34 * s], 20, 160, fill=OUTL, width=max(2, int(4 * s)))
def beachball(d, x, y, s=1.0, rot=0.0):
    r = 90 * s
    for k in range(6): d.pieslice([x - r, y - r, x + r, y + r], rot * 57 + 60 * k, rot * 57 + 60 * k + 60, fill=RC[k], outline=OUTL)
    d.ellipse([x - r, y - r, x + r, y + r], outline=OUTL, width=max(2, int(5 * s)))
    d.ellipse([x - r * 0.2, y - r * 0.2, x + r * 0.2, y + r * 0.2], fill=(255, 255, 255), outline=OUTL)
def screen_show(d, t, mode="trailer", box=SCR):
    x0, y0, x1, y1 = box
    d.rectangle([x0 - 18, y0 - 18, x1 + 18, y1 + 18], fill=(40, 30, 40), outline=OUTL, width=6)
    d.rectangle([x0, y0, x1, y1], fill=(20, 30, 80))
    rnd = random.Random(3); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; w, h = x1 - x0, y1 - y0
    for k in range(18): sx, sy = x0 + rnd.uniform(10, w - 10), y0 + rnd.uniform(10, h - 10); r = 3 + 2 * math.sin(t * 3 + k); d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 220))
    if mode == "trailer":
        a = t * 0.9; rocket(d, cx + w * 0.32 * math.cos(a), cy + h * 0.25 * math.sin(a), 0.45 * h / 310, a + math.pi, t)
        B.big_text(d, (cx, y1 - 40), "COMING SOON!", int(36 * h / 310), GOLD, 1.0)
    elif mode == "end":
        for k in range(5): B.star(d, cx - w * 0.4 + w * 0.2 * k, y0 + 50 + 20 * math.sin(t * 3 + k), 24 * h / 310, RC[k])
        B.rainbow_text(d, cx, cy, "MOVIE NIGHT!", int(80 * h / 310), 1.0)
    elif mode == "3d":
        d.ellipse([cx - 60, cy - 60, cx + 60, cy + 60], fill=(60, 80, 160))
    elif mode == "dark":
        d.rectangle([x0, y0, x1, y1], fill=(10, 10, 20))
def rope_stand(d, x, base):
    for sx in (-1, 1):
        px = x + sx * 160; d.rectangle([px - 10, base - 220, px + 10, base], fill=GOLD, outline=OUTL, width=4)
        d.ellipse([px - 22, base - 246, px + 22, base - 202], fill=GOLD, outline=OUTL, width=4); d.ellipse([px - 50, base - 14, px + 50, base + 10], fill=GOLD, outline=OUTL, width=4)
    d.line([(x - 160, base - 200), (x, base - 150), (x + 160, base - 200)], fill=OUTL, width=18, joint="curve")
    d.line([(x - 160, base - 200), (x, base - 150), (x + 160, base - 200)], fill=SEAT, width=11, joint="curve")

# Papa overlays
def fizzy(d, a, t, k=1.0):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    foam_blob(d, x, hy - 160 * s, 150 * s * k, t, 2)
    for j in range(6):
        bx = x - 110 * s + 44 * s * j; by = hy + 80 * s + 18 * math.sin(j * 1.7) * s; r = (34 + 8 * (j % 2)) * s * k
        if r > 3: d.ellipse([bx - r, by - r, bx + r, by + r], fill=FOAMC, outline=(205, 205, 215), width=3)
def mop_hair(d, a, t):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 150 * s
    for j in range(14):
        an = -math.pi + j * math.pi / 13; sw = 12 * math.sin(t * 6 + j)
        x0, y0 = x + 120 * s * math.cos(an), top + 70 * s * math.sin(an) + 40
        d.line([(x0, y0), (x0 + 1.3 * (x0 - x) * 0.4 + sw, y0 + 170 * s)], fill=OUTL, width=20)
        d.line([(x0, y0), (x0 + 1.3 * (x0 - x) * 0.4 + sw, y0 + 170 * s)], fill=(235, 235, 220), width=13)
    d.ellipse([x - 110 * s, top - 40 * s, x + 110 * s, top + 70 * s], fill=(235, 235, 220), outline=OUTL, width=4)
    d.line([(x, top - 30 * s), (x + 60, top - 260)], fill=OUTL, width=22); d.line([(x, top - 30 * s), (x + 60, top - 260)], fill=(90, 160, 230), width=14)

# ---------------- the lobby ----------------
def wallpaper(d, x0, x1, top=0, bot=834):
    d.rectangle([x0, top, x1, bot], fill=MAROON)
    for k in range(int(x0) // 120 * 120, int(x1) + 1, 120):
        d.line([(k, top), (k, 520)], fill=(170, 55, 75), width=8)
        B.star(d, k + 60, 160 + 120 * ((k // 120) % 2), 10, GOLD)
    d.rectangle([x0, 520, x1, 548], fill=GOLD, outline=OUTL, width=3)
    d.rectangle([x0, 548, x1, bot], fill=(110, 30, 45))
    for k in range(int(x0) // 160 * 160, int(x1) + 1, 160): d.rectangle([k + 20, 580, k + 140, bot - 30], outline=(150, 50, 65), width=5)
def carpet(d, y=834):
    d.rectangle([0, y - 22, W, y + 4], fill=GOLD, outline=OUTL, width=3)
    d.rectangle([0, y + 4, W, H], fill=(85, 45, 130)); d.line([(0, y + 4), (W, y + 4)], fill=OUTL, width=4)
    rnd = random.Random(5)
    for k in range(60):
        px, py = rnd.uniform(0, W), rnd.uniform(y + 20, H)
        if k % 3 == 0: B.star(d, px, py, 12, (150, 110, 200))
        else: d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=(120, 80, 170))
def bulbs(d, y=40):
    d.rectangle([0, y - 26, W, y + 26], fill=(120, 30, 45))
    for k in range(24): bx = 40 + 80 * k; d.ellipse([bx - 14, y - 14, bx + 14, y + 14], fill=(255, 240, 160), outline=(200, 150, 60), width=3)
def poster(d, x0, y0, x1, y1, kind=0):
    d.rectangle([x0 - 12, y0 - 12, x1 + 12, y1 + 12], fill=GOLD, outline=OUTL, width=5)
    d.rectangle([x0, y0, x1, y1], fill=[(255, 200, 80), (80, 190, 210), (240, 120, 160)][kind])
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if kind == 0:
        for k in range(3): d.ellipse([cx - 50 + 40 * k - 30, cy - 10, cx - 50 + 40 * k + 30, cy + 50], fill=(110, 200, 110), outline=OUTL, width=3)
        B.big_text(d, (cx, y0 + 40), "DINO DANCE", 28, RED, 1.0)
    elif kind == 1:
        fishy(d, cx, cy + 20, 0.55); B.big_text(d, (cx, y0 + 40), "FISHY FUN", 28, BLUE, 1.0)
    else:
        rocket(d, cx, cy + 20, 0.6, 0.3); B.big_text(d, (cx, y0 + 40), "ROCKET RACE", 26, (90, 30, 120), 1.0)
def make_lobby():
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    wallpaper(d, 0, W); bulbs(d)
    poster(d, 1080, 140, 1230, 380, 0); poster(d, 1400, 140, 1550, 380, 1)
    carpet(d)
    return img
LOBBY = make_lobby()
def make_screen_room():
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 834], fill=(60, 30, 80))
    for k in range(0, W, 120): d.line([(k, 0), (k, 834)], fill=(75, 40, 100), width=10)
    for side in (-1, 1):
        x0 = 0 if side < 0 else W - 330
        d.rectangle([x0, 0, x0 + 330, 834], fill=SEAT)
        for j in range(5): xx = x0 + 30 + 65 * j; d.line([(xx, 0), (xx + 10 * side, 834)], fill=(160, 25, 40), width=10)
    bulbs(d, 30)
    d.rectangle([0, 812, W, 834], fill=GOLD, outline=OUTL, width=3)
    d.rectangle([0, 834, W, H], fill=(85, 45, 130)); d.line([(0, 834), (W, 834)], fill=OUTL, width=4)
    for k in range(7): seat(d, 70 + 60 * k if k < 3 else W - 70 - 60 * (k - 3), FL + 120, 0.0)
    return img
SROOM = make_screen_room()
BIG = (420, 90, 1500, 640)

TILE_KIND = ["doors", "posters", "doors", "snacks", "posters", "doors"]
def make_tile(kind, i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    wallpaper(d, 0, W); bulbs(d)
    if kind == "doors":
        for j, x in enumerate((420, 1300)):
            d.rectangle([x - 150, 300, x + 150, 834], fill=(60, 30, 50), outline=OUTL, width=6)
            d.line([(x, 300), (x, 834)], fill=OUTL, width=5)
            for sx in (-1, 1): d.ellipse([x + sx * 30 - 12, 560, x + sx * 30 + 12, 584], fill=GOLD, outline=OUTL)
            d.rounded_rectangle([x - 120, 210, x + 120, 280], radius=14, fill=(255, 245, 220), outline=OUTL, width=4)
            B.big_text(d, (x, 245), "SCREEN " + str((i * 2 + j) % 3 + 1), 38, RED, 1.0)
    elif kind == "posters":
        for j in range(3): poster(d, 230 + 560 * j, 150, 450 + 560 * j, 470, (i + j) % 3)
    else:
        d.rectangle([300, 560, 1600, 834], fill=MAROON, outline=OUTL, width=6); d.rectangle([280, 534, 1620, 566], fill=GOLD, outline=OUTL, width=5)
        for k in range(6): bucket(d, 420 + 220 * k, 534, 0.6, True, True, RC[k % 3] if k % 2 else RED)
    carpet(d)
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

# ---------------- audio ----------------
def swish(mix, st, amp=0.25): mix.add(st, S.whoosh(0.4, amp, True, seed=int(st * 7) % 50 + 2))
def pops(mix, st, n=6, amp=0.2, gap=0.12):
    for k in range(n): mix.pop(st + gap * k + 0.03 * ((k * 7) % 3), amp * (0.7 + 0.3 * (k % 2)))
def fizz(mix, st, dur=1.0, amp=0.08):
    rnd = np.random.default_rng(int(st * 10) % 999); n = int(dur * K.SR)
    x = rnd.normal(0, 1, n) * np.linspace(1, 0.3, n) * amp
    x = np.convolve(x, np.ones(4) / 4, mode="same"); mix.add(st, x)
def hic(mix, st, amp=0.4, seed=3): mix.add(st, K.word([(0, "i"), (1, "i")], [(0, 520), (1, 700)], 0.12, amp, seed), 0.8, mouth="papa")
def switch(mix, st, amp=0.2): S.cammy_switch_sfx(mix, st, amp)
def blink(mix, st, amp=0.15): S.cammy_blink_sfx(mix, st, amp)
def rattle(mix, a, b, amp=0.05):
    t = a
    while t < b: mix.tone(t, 180 + 30 * ((t * 13) % 2), 0.05, amp, "wood"); t += 0.09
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
    ST.bed(mix, T, T + 12, "happy", 0.32, 112); chimes(mix, T + 0.4); mix.add(T + 1.6, B.word_yay(), 0.6, mouth="kid")
    pops(mix, T + 6.6, 4, 0.12); mix.add(T + 10.2, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 100)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
REVEAL_U = 3.2
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + REVEAL_U, "sneaky", 0.34)
    for st in (0.4, 1.6): blink(mix, T + st, 0.18)
    mix.riser(T + 2.2, 1.0, 0.12); switch(mix, T + REVEAL_U + 0.4, 0.3)
    mix.pop(T + REVEAL_U + 1.2, 0.5); mix.boing(T + REVEAL_U + 1.3, 0.4); chimes(mix, T + REVEAL_U + 1.4, 0.12)
    ST.bed(mix, T + REVEAL_U + 1.4, T + 16, "happy", 0.34, 116)
    mix.add(T + 7.6, B.word_yay(), 0.9, mouth="kid"); pops(mix, T + 12.4, 8, 0.15); mix.add(T + 13.8, B.load_clip("ha_ha_ha"), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["cammy"] * 2 + ["all"] * 2, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 3: pops(mix, L["t0"], 3, 0.15, 0.27)
        if L["li"] in (4, 5): switch(mix, L["t1"] - 0.8, 0.1)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k, st in enumerate(COUNT_C): mix.pop(T + st, 0.4); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock"); mix.tone(T + st + 0.7, 300, 0.06, 0.08, "wood")
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
PUSH1, STUCK1, BLAST1 = 1.6, 3.6, 6.4
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + STUCK1, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.tone(T + PUSH1, 900, 0.06, 0.15, "wood"); fizz(mix, T + PUSH1 + 0.1, STUCK1 - PUSH1, 0.05)
    for k in range(4): mix.tone(T + STUCK1 + 0.3 * k, 900, 0.06, 0.12, "wood")
    ST.bed(mix, T + STUCK1, T + BLAST1, "chase", 0.32); fizz(mix, T + STUCK1, BLAST1 - STUCK1, 0.1); mix.riser(T + STUCK1, BLAST1 - STUCK1, 0.12)
    S.hit(mix, T + BLAST1, 0.6); mix.add(T + BLAST1, S.whoosh(0.8, 0.5, True, seed=11)); fizz(mix, T + BLAST1, 2.5, 0.12)
    mix.add(T + BLAST1 + 0.3, whoa(), 0.8, mouth="papa")
    ST.bed(mix, T + BLAST1 + 1.4, T + 21, "happy", 0.3, 112)
    for k in range(3): hic(mix, T + 8.9 + 0.9 * k, 0.4, k); mix.pop(T + 9.0 + 0.9 * k, 0.15)
    mix.add(T + 12.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
SIT2, SNAP2, OUT2 = 2.6, 5.0, 14.6
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + SNAP2, "calm", 0.3, 100); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.thud(T + SIT2, 0.3); mix.add(T + SIT2 + 0.2, S.whistle_slide(500, 380, 0.6, 0.06))
    for k in range(3): mix.tone(T + 3.6 + 0.4 * k, 250, 0.08, 0.05, "wood")
    S.hit(mix, T + SNAP2, 0.6); mix.tone(T + SNAP2, 150, 0.3, 0.25, "bass"); mix.add(T + SNAP2 + 0.1, whoa(4), 0.8, mouth="papa")
    ST.bed(mix, T + SNAP2 + 0.8, T + OUT2, "sneaky", 0.3, 104)
    for k in range(10): mix.tone(T + 7.6 + 0.5 * k, 300 + 30 * (k % 2), 0.08, 0.06, "wood")
    mix.add(T + 11.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.boing(T + OUT2, 0.6); mix.pop(T + OUT2, 0.4); ST.bed(mix, T + OUT2, T + 21, "happy", 0.3, 112)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    mix.tone(T + 1.6, 1200, 0.1, 0.1, "glock"); pops(mix, T + 5.6, 8, 0.15); mix.add(T + 9.6, S.whoosh(0.8, 0.08, False, seed=4))
    chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
FRX = [950, 1250, 1550]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); mix.thud(T + 2.0, 0.3)
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.12)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12)
    mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + ROLL3, "happy", 0.34, 116); S.banner_sfx(mix, T + 0.1, 0.5)
    mix.tone(T + LEAN3, 700, 0.08, 0.1, "wood"); mix.tone(T + LEAN3 + 0.3, 500, 0.08, 0.1, "wood")
    mix.add(T + ROLL3, S.whistle_slide(300, 900, 0.8, 0.1)); mix.add(T + ROLL3 + 0.6, whoa(), 0.8, mouth="papa")
    ST.bed(mix, T + RIDE3, T + CRASH3, "chase", 0.4); rattle(mix, T + ROLL3, T + CRASH3, 0.06)
    for k in range(int((CRASH3 - RIDE3) / 0.5)): pops(mix, T + RIDE3 + 0.5 * k, 2, 0.08, 0.2)
    for j in JUMPS: mix.boing(T + j, 0.35); mix.thud(T + j + 0.6, 0.25)
    mix.add(T + 7.6, whoa(6), 0.7, mouth="papa")
    S.hit(mix, T + CRASH3, 0.7); mix.thud(T + CRASH3, 0.5); mix.add(T + CRASH3 + 0.1, S.whistle_slide(400, 1300, 0.6, 0.12))
    mix.pop(T + FACE3, 0.5); mix.boing(T + FACE3 + 0.05, 0.4); chimes(mix, T + FACE3 + 0.3, 0.12)
    ST.bed(mix, T + FACE3 + 0.6, T + 22, "happy", 0.3, 116); mix.add(T + 15.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.clap(T + 19.4 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
GLS4, OBJ4, FLIP4 = 1.0, (2.6, 5.6, 8.4), 10.8
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + OBJ4[0], "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.5); mix.pop(T + GLS4, 0.3); mix.chime(T + GLS4 + 0.1, (1046.5, 1318.5), 0.08)
    ST.bed(mix, T + OBJ4[0], T + FLIP4 + 0.6, "sneaky", 0.34, 104)
    for k, st in enumerate(OBJ4): mix.add(T + st, S.whistle_slide(300 + 100 * k, 1400, 1.4, 0.1)); mix.add(T + st + 1.3, S.whoosh(0.5, 0.4, True, seed=k + 5)); mix.add(T + st + 1.4, whoa(k + 2), 0.7, mouth="papa")
    mix.thud(T + FLIP4, 0.4); mix.add(T + FLIP4, S.whistle_slide(1200, 300, 0.6, 0.1)); bonk(mix, T + FLIP4 + 0.6, 0.5)
    ST.bed(mix, T + FLIP4 + 0.8, T + 19, "happy", 0.3, 112); mix.add(T + 12.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("WAIT in line", 1.0, 3.0), ("a SMALL snack", 3.6, 5.0), ("SIT and relax", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100); switch(mix, T + 0.2, 0.1)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    blink(mix, T + 18.6, 0.12)
GL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): GL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["cammy"] * 2 + ["all"] * 6, chords=("C", "G", "F", "C"))
    for k, ht in enumerate(GL_T): mix.pop(ht, 0.25); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPIN_U, AWAY_U = 2.0, 4.2
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + AWAY_U, "happy", 0.32, 112); mix.boing(T + HOPIN_U, 0.5); pops(mix, T + HOPIN_U + 0.7, 4, 0.1)
    mix.add(T + AWAY_U, S.whistle_slide(300, 900, 0.8, 0.1)); rattle(mix, T + AWAY_U, T + 12, 0.05)
    ST.bed(mix, T + AWAY_U + 0.4, T + 17, "chase", 0.34); switch(mix, T + 14.0, 0.2)
ROPE_U, SIGN_U, SPILL_U, MOP_U = 8.0, 17.0, 26.0, 32.0
HX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    rattle(mix, T, T + 47, 0.02)
    bu = ROPE_U + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = SIGN_U + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = SPILL_U + PAPA_LAG; mix.add(T + tu, S.whistle_slide(500, 1400, 1.0, 0.12)); pops(mix, T + tu, 6, 0.1); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = MOP_U + PAPA_LAG; mix.thud(T + su, 0.3); mix.add(T + su, S.whoosh(0.6, 0.2, False, seed=3)); mix.pop(T + su + 0.3, 0.3)
    switch(mix, T + 39.6, 0.2); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); chimes(mix, T + 11.2); mix.riser(T + 12.0, 2.5, 0.12)
RED_U, CARTIN_U, STOP_U, HOPF_U = 1.6, 3.6, 7.0, 8.6
@a
def A_land(mix, T):
    ST.bed(mix, T, T + RED_U, "sneaky", 0.34, 104); switch(mix, T + RED_U, 0.3)
    rattle(mix, T + CARTIN_U, T + STOP_U, 0.06); mix.add(T + STOP_U - 0.4, S.whistle_slide(900, 300, 0.5, 0.1)); mix.thud(T + STOP_U, 0.3)
    ST.bed(mix, T + STOP_U, T + 18, "happy", 0.3, 116)
    mix.boing(T + HOPF_U, 0.5); mix.pop(T + HOPF_U + 0.7, 0.5); chimes(mix, T + HOPF_U + 0.8, 0.14)
    mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
SHARE_U, ZIG_U, GO_U = 4.0, 10.4, 16.0
@a
def A_final(mix, T):
    ST.bed(mix, T, T + ZIG_U, "calm", 0.32, 100)
    for k in range(6): mix.tone(T + SHARE_U + 1.0 + 0.5 * k, 400 + 50 * (k % 3), 0.05, 0.08, "wood")
    S.ziggy_zoom_sfx(mix, T + ZIG_U, 0.2); ST.bed(mix, T + ZIG_U + 0.6, T + 19, "happy", 0.34, 116)
    pops(mix, T + 12.0, 6, 0.12); mix.add(T + 14.4, B.word_yay(), 1.0, mouth="kid"); mix.add(T + 17.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(7): pops(mix, T + 2 * k + 0.5, 2, 0.05)
    switch(mix, T + 4.0, 0.12); mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); switch(mix, e + 3.0, 0.16); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    switch(mix, T + 9.0, 0.16)

MOUTH = {}

# ---------------- scene helpers ----------------
def cam_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=True); k.update(kw); s = k.pop("s", CS)
    return sc.actor("cammy", "cammy", x, feet, s, **k)
def lobby(sc, cart=True, soda=False, seats=True, stand=True, screen="trailer", fill=1.0, fold=None):
    t = sc.t
    sc.back.append(lambda img, d: screen_show(d, t, screen))
    if seats: sc.back.append(lambda img, d: [seat(d, x, FL - 10, (fold or [0, 0, 0])[i]) for i, x in enumerate(SEATX)])
    if soda: sc.back.append(lambda img, d: (counter(d), soda_machine(d, t=t)))
    if cart: sc.back.append(lambda img, d: (popcart(d, POPX, FL + 10, 1.0, "back", fill, t), popcart(d, POPX, FL + 10, 1.0, "front", fill, t)))
    if stand: sc.back.append(lambda img, d: img.paste(*(lambda L: (L[0], (0, 0), L[0]))(standee())))
def cast(sc, papa=True, kid=True, frog=True, star=True, cammy=None):
    t = sc.t; br = math.sin(t * 2.2)
    if cammy is None: cammy = sc.te >= TL["meet"] + REVEAL_U
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 1120 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if cammy: cam_at(sc, CX, FL, z=3, arm=30 + 8 * br)
def hand(px, feet=FL, s=PS): return px + 230 * s / 0.74, B.head_y(s, feet) + 250 * s / 0.74
V = {}
def v(f): V[f.__name__[2:]] = f; return f

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; lobby(sc); cast(sc, cammy=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    if u < 3.4: Kd.update(arm=170, arm_l=-170, laugh=u > 0.8, feet=hop(u, 6, 30))
    if 3.6 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True)
    if 6.4 < u < 9.0: Kd.update(arm=170, arm_l=-60, mouth=0.8)
    if u > 9.2: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 560, "Movie Night!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)
    if 6.6 < u < 7.4: sc.word("TICKETS!", 740, 500, 90, GOLD, u - 6.6)
    if 7.4 < u < 8.2: sc.word("POPCORN!", POPX, 250, 90, RED, u - 7.4)
    if 8.2 < u < 9.0: sc.word("SEATS!", 260, 500, 90, PURP, u - 8.2)
    if 6.6 < u < 7.4: sc.over.append(lambda img, d: [d.rounded_rectangle([600 + 90 * k, 600 - 10 * k, 680 + 90 * k, 650 - 10 * k], radius=8, fill=GOLD, outline=OUTL, width=4) for k in range(2)])

@v
def V_sub(sc): lobby(sc); cast(sc, cammy=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0: d.rounded_rectangle([cx - 40, cy - 22, cx + 40, cy + 22], radius=6, fill=GOLD, outline=OUTL, width=4); d.line([(cx + 14, cy - 22), (cx + 14, cy + 22)], fill=OUTL, width=3)
        elif k == 1: bucket(d, cx, cy + 40, 0.4)
        elif k == 2: d.rounded_rectangle([cx - 30, cy - 40, cx + 30, cy + 30], radius=12, fill=SEAT, outline=OUTL, width=4)
        elif k == 3:
            for sx, col in ((-1, (230, 60, 60)), (1, (60, 160, 235))): d.rounded_rectangle([cx + sx * 24 - 20, cy - 14, cx + sx * 24 + 20, cy + 14], radius=6, fill=col, outline=OUTL, width=3)
        else: d.rectangle([cx - 44, cy - 30, cx + 44, cy + 30], fill=(20, 30, 80), outline=OUTL, width=4); B.star(d, cx, cy, 18, GOLD)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        B.big_text(d, (cx, cy + 100), ["TICKET", "POPCORN", "SEAT", "GLASSES", "MOVIE!"][k], 32, BLUE if k < 4 else ORANGE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; lobby(sc); cast(sc, cammy=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1300, 330, 1000, 330, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=230); sc.A["frog"].update(x=400)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1300, 600), "= MOVIE NIGHT!", 80, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; lobby(sc); cast(sc, cammy=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -20))
    PSX, PSY = 1475, 392
    if u < REVEAL_U:
        bl = any(st < u < st + 0.18 or st + 0.36 < u < st + 0.54 for st in (0.4, 1.6))
        cam_at(sc, PSX, PSY, fade=1.0, blink=bl, look=(-30, 0), z=5, noshadow=True, s=0.25)
        if 0.4 < u < 2.0: sc.word("BLINK-BLINK!", PSX, 100, 90, VIO, u - 0.4)
        Kd.update(arm=150, arm_l=-40)
    else:
        q = u - REVEAL_U
        if q < 1.4:
            k = clamp(q / 1.2); fx, fy = arc((PSX, PSY), (CX, FL), k, 160)
            cam_at(sc, fx, fy, fade=1 - k, shimmer=1.0 - 0.5 * k, arm=170, arm_l=-170, z=5, noshadow=True)
            sc.over.append(lambda img, d: [B.star(d, fx + 220 * math.cos(j * 1.25 + q * 4), fy - 260 + 160 * math.sin(j * 1.25 + q * 4), 26, RC[j % 6]) for j in range(6)])
            sc.word("COLOR SWITCH!", 1250, 250, 120, VIO, q)
        else:
            cam_at(sc, CX, FL, laugh=6.6 < u < 8.6 or u > 13.0, arm=160 if u < 9.0 else 95, arm_l=-60, wink=10.0 < u < 10.8, z=6)
            if 6.6 < u < 9.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 26))
            if 11.6 < u < 14.0:
                P.update(arm=150, arm_l=-150, laugh=True)
                sc.over.append(lambda img, d: [bucket(d, 640 + 160 * k, 760 - 30 * abs(math.sin(u * 5 + k)), 0.55, True, True) for k in range(3)])
                sc.word("POPCORN FOR ALL!", 960, 300, 90, ORANGE, u - 11.6)
            if u > 12.8: Kd.update(laugh=True)

@v
def V_song1(sc):
    t = sc.t; lobby(sc); cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 320), ("papa", 820)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    C = sc.A["cammy"]; C.update(x=CX, laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30, run=0.5)
    sc.A["frog"].update(x=500, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li == 4: C.update(col=(235, 50, 50))
    if li == 5: C.update(col=(70, 140, 235))
    if li in (2, 3, 6, 7):
        for k in range(4):
            q = (ph * 0.3 + k / 4) % 1.0
            sc.over.append(lambda img, d, q=q, k=k: kernel(d, *arc((POPX - 60 + 40 * k, 480), (POPX - 260 + 160 * k, 860), q, 180), 18))

@v
def V_count(sc):
    u, t = sc.u, sc.t; lobby(sc); cast(sc); C = sc.A["cammy"]
    sc.A["kid"].update(look=(30, -10)); sc.A["papa"].update(look=(30, -10))
    n = sum(1 for st in COUNT_C if u >= st + 0.3)
    def kernels(img, d):
        for k, st in enumerate(COUNT_C):
            q = clamp((u - st) / 0.8)
            if u > st:
                x, y = arc((POPX, 500), (900 + 150 * k, 300 - 30 * (k % 2)), q, 200)
                kernel(d, x, y, 34 + 4 * math.sin(t * 5 + k))
    sc.over.append(kernels)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), 900 + 150 * k, 180, 110, RED, u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
        if st < u < st + 0.3: sc.word("POP!", POPX, 420, 80, ORANGE, u - st)
    def ui(img, d):
        for k in range(5):
            x = 100 + k * 110
            d.ellipse([x - 40, 60, x + 40, 140], fill=(255, 245, 200) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: kernel(d, x, 100, 22)
        if u > 8.6: B.big_text(d, (W / 2, 560), "5 pops!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        C.update(laugh=True, shimmer=1.0 if 9.4 < u < 10.4 else 0.0)

# ---------------- TRY 1: the soda button sticks -> FIZZY PAPA ----------------
@v
def V_try1(sc):
    u, t = sc.u, sc.t; P = sc.A
    lobby(sc, cart=False, soda=True); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["cammy"]
    badge_ui(sc, 1, "A BIG SODA!", BLUE, None if u < 19.0 else False)
    px = 960; P.update(x=px, look=(30, -10)); C.update(x=1780)
    cupx, cupb = SODAX - 70, CTOP - 26
    if u < BLAST1:
        lvl = clamp((u - PUSH1) / 1.6) if u > PUSH1 else 0.0
        foam = clamp((u - STUCK1) / (BLAST1 - STUCK1)) if u > STUCK1 else 0.0
        P.update(arm=150 if u < PUSH1 + 0.3 else 95, arm_l=-40, laugh=u < STUCK1, brows=1 if u > STUCK1 else 0, mouth=0.7 if u > STUCK1 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        def f(img, d):
            if u > PUSH1: d.rectangle([cupx - 8, CTOP - 140, cupx + 8, cupb - 160 * lvl * 0.4], fill=(150, 60, 40))
            cup(d, cupx, cupb, 0.9, RED, foam * 3)
            if foam > 0: foam_blob(d, cupx, cupb - 170 - 160 * foam, 60 + 160 * foam, t, 4)
        sc.over.append(f)
        if PUSH1 < u < PUSH1 + 1.0: sc.word("PUSH!", SODAX, 330, 100, BLUE, u - PUSH1)
        if u > STUCK1:
            sc.word("STUCK!", SODAX + 120, 260, 110, RED, u - STUCK1)
            if u > STUCK1 + 1.0: sc.word("FIZZ... FIZZ...", 1250, 420, 90, BLUE, u - STUCK1 - 1.0)
            Kd.update(arm=170, arm_l=-60, brows=1); C.update(shock=True)
            sc.shake = 2 * foam
    else:
        q = u - BLAST1
        if q < 1.6:
            sc.over.append(lambda img, d: foam_blob(d, px + (cupx - px) * (1 - clamp(q / 0.5)), 520, 260 + 140 * math.sin(math.pi * min(1, q / 1.2)), t, 6))
            if q < 1.0: sc.word("WHOOSH!", 1250, 250, 150, BLUE, q); sc.shake = 10 * (1 - q)
        sc.fizzy = clamp((q - 0.6) / 0.6)
        sc.over.append(lambda img, d: cup(d, cupx, cupb, 0.9, RED, 1.0))
        P.update(arm=60, arm_l=-60, brows=1 if q < 4 else 0, blink=1.6 < q < 2.2, laugh=u > 18.2, tilt=4 * math.sin(q * 3))
        for k in range(3):
            if 2.5 + 0.9 * k < q < 3.1 + 0.9 * k: sc.word("HIC!", px + 160, 330 - 40 * k, 90, TEAL, q - 2.5 - 0.9 * k); P.update(feet=FL - 30)
        if 4.6 < q < 7.6: sc.word("FIZZY PAPA!", 1250, 250, 130, BLUE, q - 4.6)
        if q > 2.0: cheer(sc, "kid", u) if q < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 4.6: C.update(laugh=True)
        if u > 18.2: P.update(arm=150, arm_l=-60)

# ---------------- TRY 2: the folding seat snaps shut -> FOLDED PAPA ----------------
@v
def V_try2(sc):
    u, t = sc.u, sc.t
    fold = [0.0, 0.0, 0.0]
    if SNAP2 <= u < OUT2: fold[1] = 1.0
    lobby(sc, fold=fold); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["cammy"]
    badge_ui(sc, 2, "A COMFY SEAT!", PURP, None if u < 19.0 else False)
    Kd.update(x=620, look=(-40, -10), mirror=False); sc.A["frog"].update(x=760)
    sx = SEATX[1]
    if u < SIT2:
        P.update(x=820 - (820 - sx) * ease(clamp((u - 0.8) / 1.6)) if u > 0.8 else 820, mirror=False, run=0.6 if 0.8 < u < 2.4 else 0.0, laugh=True, arm=150, arm_l=-40)
    elif u < SNAP2:
        P.update(x=sx, feet=FL - 20 + 6 * math.sin(u * 5), mirror=True, laugh=True, blink=True, arm=95, arm_l=-95, z=1)
        if u > SIT2 + 0.3: sc.word("AHHH...", sx + 60, 330, 90, PURP, u - SIT2 - 0.3)
        sc.mid.append(lambda img, d: d.rounded_rectangle([sx - 120, FL - 150, sx + 120, FL - 100], radius=16, fill=(230, 70, 80), outline=OUTL, width=5))
    elif u < OUT2:
        q = u - SNAP2
        P.update(x=sx, feet=FL - 10, mirror=True, mouth=0.9 if q < 1.4 else None, brows=1 if q < 7 else 0, arm=20, arm_l=-20, laugh=q > 9.0, z=1)
        if P.get("mouth") is None: P.pop("mouth", None)
        def sandwich(img, d):
            hy = B.head_y(PS, FL - 10); top = hy + 110 * PS
            d.rounded_rectangle([sx - 130, top, sx + 130, FL - 70], radius=24, fill=(230, 70, 80), outline=OUTL, width=6)
            d.rounded_rectangle([sx - 140, top - 20, sx + 140, top + 20], radius=14, fill=SEAT, outline=OUTL, width=5)
            for j in range(2):
                kx = sx - 60 + 120 * j; ky = FL - 40 + 12 * math.sin(t * 14 + j * 2)
                d.ellipse([kx - 34, ky - 22, kx + 34, ky + 22], fill=(255, 255, 255), outline=OUTL, width=4)
        sc.mid.append(sandwich)
        if q < 1.0: sc.word("SNAP!", sx + 80, 300, 150, RED, q); sc.shake = 8 * (1 - q)
        if 2.6 < q < 5.6: sc.word("FOLDED PAPA!", 760, 250, 130, SEAT, q - 2.6)
        if q > 1.6: cheer(sc, "kid", u) if q < 5 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 2.4: C.update(laugh=True)
        if 5.6 < q < 8.6: sc.word("WIGGLE, WIGGLE!", 760, 420, 90, ORANGE, q - 5.6)
    else:
        q = u - OUT2; fx, fy = arc((sx, FL - 10), (820, FL), clamp(q / 0.8), 300)
        P.update(x=fx, feet=fy, arm=170, arm_l=-170, laugh=q > 0.8, mirror=True, noshadow=q < 0.8)
        if q < 1.2: sc.word("BOING!", 600, 300, 130, PINK, q)
        if q > 1.0: Kd.update(laugh=True, arm=170, arm_l=-170); C.update(laugh=True)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; lobby(sc); cast(sc); C = sc.A["cammy"]
    def f(img, d):
        if 1.4 < u < 4.4:
            B.big_text(d, (W / 2, 160), "TICKET!", 160, GOLD, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
            d.rounded_rectangle([860, 280, 1060, 360], radius=10, fill=GOLD, outline=OUTL, width=5); d.line([(1010, 280), (1010, 360)], fill=OUTL, width=3)
        if 5.4 < u < 8.4:
            B.big_text(d, (W / 2, 160), "POPCORN!", 150, RED, pop(u - 5.4, 0.3))
            for k in range(8): kernel(d, 760 + 55 * k, 300 - 40 * abs(math.sin(u * 6 + k)), 22)
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "SHHH!", 170, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, VIO, y=300))
    for nm in ("kid", "papa", "cammy"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: a_.update(arm=150 + 25 * math.sin(u * 7), arm_l=-60)
        if 5.4 < u < 8.4: a_.update(arm=95 + 30 * math.sin(u * 9), arm_l=-95 - 30 * math.sin(u * 9), laugh=True)
        if 9.4 < u < 13.4: a_.update(arm=120, arm_l=-30, blink=True, laugh=False)

# ---------------- which bucket is Froggy under? ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; lobby(sc, cart=False, soda=False); cast(sc); F = sc.A["frog"]; C = sc.A["cammy"]
    sc.A["papa"].update(x=560, look=(40, -20)); C.update(x=1800, look=(-30, -10)); sc.A["kid"].update(x=230, look=(40, -20))
    wig = 10.4 < u < 11.0
    lift = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0
    sh = 4.0 < u < 7.0
    def buckets(img, d):
        for i, x in enumerate(FRX):
            xx = x + (90 * math.sin(u * 5 + i * 2.1) if sh else 0); yy = FL + 10 - (12 * abs(math.sin(t * 20)) if (wig and i == 0) else 0) - (240 * lift if i == 1 else 0)
            bucket(d, xx, yy, 1.3, False, False, [RED, BLUE, (230, 150, 30)][i])
    sc.over.append(buckets)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (FRX[1], FL + 5), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=FRX[1], feet=FL + 5 - 60 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=0, noshadow=True)
        sc.word("SURPRISE!", FRX[1], 380, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, FRX[1], 600, u - 11.6, 26, seed=4))
    if sh: sc.word("SHUFFLE, SHUFFLE!", 1250, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Which bucket is Froggy?", 100, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, FRX[i], 640, 90, [RED, BLUE, ORANGE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", FRX[0], 560, 90, PINK, u - 10.4)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the runaway popcorn cart -> CART PAPA (hook) -> POSTER PAPA ----------------
def cart_x(u):
    if u < ROLL3: return POPX
    if u < RIDE3: return POPX - 160 * ease((u - ROLL3) / (RIDE3 - ROLL3))
    q = u - RIDE3; L = CRASH3 - RIDE3
    # left across the lobby, then back right to the standee
    if q < L * 0.45: return POPX - 160 - 440 * ease(q / (L * 0.45))
    return POPX - 600 + (STX - 200 - POPX + 600) * ease((q - L * 0.45) / (L * 0.55))
def cart_y(u):
    for j in JUMPS:
        if j <= u < j + 0.6: return FL + 10 - 160 * math.sin(math.pi * (u - j) / 0.6)
    return FL + 10
@v
def V_try3(sc):
    u, t = sc.u, sc.t; P = sc.A
    crashed = u >= CRASH3
    lobby(sc, cart=False, stand=False); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["cammy"]; F = sc.A["frog"]
    badge_ui(sc, 3, "MORE POPCORN!", RED, None if u < 20.0 else False)
    Kd.update(x=190, look=(30, -20)); F.update(x=330); C.update(x=470, look=(30, -20), mirror=False)
    wob = 0.08 * math.exp(-(u - CRASH3) * 2) * math.sin((u - CRASH3) * 12) if crashed else 0.0
    L, (hx, hy) = standee(STX, FL + 10, True, wob)
    cx = cart_x(u); cy = cart_y(u); roll = -(cx - POPX) / 52; flip_ = u > RIDE3 + (CRASH3 - RIDE3) * 0.45
    fillk = clamp(1 - (u - RIDE3) / 8) if u > RIDE3 else 1.0
    if not crashed:
        sc.back.append(lambda img, d: img.paste(L, (0, 0), L))
        sc.back.append(lambda img, d: popcart(d, cx, cy, 1.0, "back", fillk, t, roll))
        if u < ROLL3:
            P.update(x=POPX - 300, arm=150 if u < LEAN3 else 95, arm_l=-40, laugh=u < LEAN3, tilt=-10 if u > LEAN3 else 0, look=(40, 0))
            if LEAN3 < u: sc.word("CLICK!", POPX + 120, 560, 90, ORANGE, u - LEAN3)
        else:
            on = u > RIDE3 - 0.2
            pf = cy - 230 if on else FL
            px_ = cx - 40 if on else POPX - 300 + (cx - 40 - POPX + 300) * clamp((u - ROLL3) / 0.8)
            P.update(x=px_, feet=pf, noshadow=on, mirror=not flip_, arm=170, arm_l=-170 if u < 7.6 else -60, mouth=1.0 if u < 7.6 else None, laugh=u > 7.6, brows=1 if u < 7.6 else 0, tilt=(-10 if flip_ else 10) + 4 * math.sin(u * 9), z=2)
            if P.get("mouth") is None: P.pop("mouth", None)
            if u > RIDE3:
                sc.over.append(lambda img, d: [kernel(d, *arc((cx + 40 * ((k % 3) - 1), cy - 520), (cx + (-1 if not flip_ else 1) * (200 + 60 * k) + 30 * math.sin(k), cy - 40), ((t * 1.4 + k / 9) % 1.0), 220 + 30 * (k % 3)), 18) for k in range(9)])
                sc.over.append(lambda img, d: ST.whoosh_lines(d, cx + (180 if not flip_ else -180), cy - 200, -1 if not flip_ else 1, 3, 140))
        sc.mid.append(lambda img, d: popcart(d, cx, cy, 1.0, "front", fillk, t, roll))
        for j in JUMPS:
            if j - 0.4 < u < j + 0.8: sc.back.append(lambda img, d, j=j: bucket(d, cart_x(j + 0.3), FL + 10, 0.7, True, False))
            if j < u < j + 0.8 and not sc.hook: sc.word("BUMP!", cart_x(j), 330, 100, ORANGE, u - j)
        if not sc.hook and RIDE3 < u < RIDE3 + 2.4: sc.word("CART PAPA!", 1350, 520, 130, RED, u - RIDE3)
        if u > RIDE3 + 1.0: cheer(sc, "kid", u) if u > 7.6 else Kd.update(arm=170, arm_l=-60, mouth=0.9, brows=1)
        C.update(laugh=u > 7.6, arm=170, arm_l=-170)
        if u > RIDE3: sc.back.append(lambda img, d: popcorn_heap(d, 1150, FL + 40, 1100 * clamp((u - RIDE3) / 8), 60 * clamp((u - RIDE3) / 8), 3))
    else:
        q = u - CRASH3
        sc.back.append(lambda img, d: popcorn_heap(d, 1150, FL + 40, 1100, 60, 3))
        sc.back.append(lambda img, d: (popcart(d, STX - 330, FL + 10, 1.0, "back", 0.0, t), popcart(d, STX - 330, FL + 10, 1.0, "front", 0.0, t)))
        if q < 0.8:
            fx, fy = arc((STX - 360, FL - 230), (STX, FL - 40), q / 0.8, 260); P.update(x=fx, feet=fy, noshadow=True, arm=170, arm_l=-170, mouth=1.0, rot=-200 * q / 0.8, cy=fy - 280)
            sc.mid.append(lambda img, d: img.paste(L, (0, 0), L))
            sc.word("CRASH!", STX - 200, 280, 150, RED, q); sc.shake = 10 * (1 - q)
        else:
            # Papa behind the board, his face in the hole
            r = q - 0.8; feet = FL + (hy - B.head_y(PS, FL)) + 10
            P.update(x=hx, feet=feet, z=0, noshadow=True, mouth=0.9 if r < 1.2 else None, laugh=r > 2.2, brows=1 if r < 2 else 0, look=(0, 0))
            if P.get("mouth") is None: P.pop("mouth", None)
            sc.posterpapa = (L, hx, hy)
            if r < 1.2: sc.word("POP!", hx, hy - 220, 120, PINK, r)
            if 1.4 < r < 4.4: sc.word("POSTER PAPA!", 1150, 250, 130, ORANGE, r - 1.4)
        sc.over.append(lambda img, d: [kernel(d, (k * 263) % W, (q * 300 + k * 97) % 900, 16) for k in range(24)] if q < 4 else None)
        if q > 1.0: cheer(sc, "kid", u) if q < 5 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 2.0: C.update(laugh=True)

@v
def V_bonk(sc):
    lobby(sc); cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 300))

# ---------------- TRY 4: the 3D glasses -> UPSIDE-DOWN PAPA ----------------
@v
def V_try4(sc):
    u, t = sc.u, sc.t; lobby(sc, screen="3d"); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["cammy"]
    badge_ui(sc, 4, "3D GLASSES!", TEAL, None if u < 17.0 else False)
    Kd.update(x=300, look=(30, -20)); C.update(x=1660)
    px = 900; P.update(x=px, look=(-20, -30))
    sc.glasses = u > GLS4 and u < FLIP4
    scx, scy = (SCR[0] + SCR[2]) / 2, (SCR[1] + SCR[3]) / 2
    for k, st in enumerate(OBJ4):
        q = (u - st) / 1.6
        if 0 <= q < 1.0:
            s = 0.25 + 2.4 * q * q; ox, oy = scx + (px + 60 * (k - 1) - scx) * q, scy + (B.head_y(PS, FL) - scy) * q
            if k == 0: sc.over.append(lambda img, d, ox=ox, oy=oy, s=s: rocket(d, ox, oy, s, 2.2, t))
            elif k == 1: sc.over.append(lambda img, d, ox=ox, oy=oy, s=s: fishy(d, ox, oy, s))
            else: sc.over.append(lambda img, d, ox=ox, oy=oy, s=s, q=q: beachball(d, ox, oy, s, q * 8))
            P.update(brows=1, mouth=0.8, arm=170, arm_l=-170)
            if q > 0.7: P.update(feet=FL + 40 if k != 1 else FL - 180 * math.sin(math.pi * (q - 0.7) / 0.3), tilt=[25, 0, -25][k])
            sc.word(["A ROCKET!", "A FISH!", "A BALL!"][k], 1250, 280, 110, [RED, ORANGE, BLUE][k], u - st)
            if q > 0.85: sc.flash = 0.3
    if u < OBJ4[0]: P.update(arm=150, arm_l=-150, laugh=True)
    if GLS4 < u < GLS4 + 1.4: sc.word("3D!", px + 200, 330, 120, TEAL, u - GLS4)
    if u > FLIP4:
        q = u - FLIP4
        if q < 0.6: P.update(rot=180 * q / 0.6, x=px - 120 * q, arm=170, arm_l=-170, mouth=1.0)
        else: P.update(rot=180, x=px - 72, arm=170, arm_l=-170, mouth=0.9 if q < 1.6 else None, laugh=q > 4.8, brows=1 if q < 3 else 0)
        if P.get("mouth") is None: P.pop("mouth", None)
        if 0.6 < q < 1.6: sc.word("FLIP!", px - 72, 260, 130, PURP, q - 0.6); sc.shake = 6 * (1.6 - q)
        if 1.6 < q < 4.6: sc.word("UPSIDE-DOWN PAPA!", 1150, 250, 110, TEAL, q - 1.6)
        if q > 1.6:
            sc.over.append(lambda img, d: glasses3d(d, dict(x=px - 72, s=PS, feet=FL - 2 * (FL - B.head_y(PS, FL)) + 150)))
        if q > 1.2: cheer(sc, "kid", u) if q < 5 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 2.0: C.update(laugh=True)
    elif u > OBJ4[0]: Kd.update(arm=170, arm_l=-60, brows=1)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; lobby(sc); cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=820, feet=FL)
    sc.A["cammy"].update(look=(-10, 20), brows=2)
    sc.A["kid"].update(brows=2, look=(20, 10), x=480, arm=120, arm_l=-30); sc.A["frog"].update(x=260)
    sc.back.append(lambda img, d: popcorn_heap(d, 900, FL + 40, 900, 40, 3))

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; lobby(sc); cast(sc); C = sc.A["cammy"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    C.update(arm=150, arm_l=-40, look=(-10, 10)); P.update(look=(30, 10))
    def steps(img, d):
        if u > 10.6: return
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 96 + k * 82; kk = pop(u - st, 0.3)
            d.rounded_rectangle([30, y - 36, 30 + 640 * kk, y + 36], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (78, y), str(k + 1), 54, ORANGE, kk); B.big_text(d, (350, y), lab, 40, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(608, y), (625, y + 18 * c), (653, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    if 1.0 < u < 3.6: sc.word("WAIT...", 1170, 420, 90, BLUE, u - 1.0); P.update(arm=30, arm_l=-30, blink=True)
    elif 3.6 <= u < 5.4: sc.word("SMALL SNACK!", 1170, 420, 90, RED, u - 3.6); sc.over.append(lambda img, d: bucket(d, hand(820)[0], hand(820)[1] + 60, 0.5))
    elif 5.4 <= u < 7.4: sc.word("RELAX!", 1170, 420, 100, PURP, u - 5.4); [sc.A[n].update(laugh=True, blink=True) for n in ("kid", "papa")]
    elif 7.4 <= u < 10.6: C.update(laugh=True, arm=170, arm_l=-170)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: C.update(laugh=True, feet=hop(u, 6, 30), shimmer=1.0)

@v
def V_song2(sc):
    t = sc.t; u = sc.u; lobby(sc); cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in GL_T if t >= x)
    def kernels(img, d):
        for k in range(10):
            sx = 640 + 120 * k; sy = 230 + 40 * math.sin(k * 0.9) + 10 * math.sin(t * 3 + k)
            if k < n:
                q = clamp((t - GL_T[k]) / 0.5)
                x, y = arc((POPX, 480), (sx, sy), q, 160)
                kernel(d, x, y, 30 + 4 * math.sin(t * 5 + k))
    sc.over.append(kernels)
    for nm, x in (("kid", 300), ("papa", 760)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["cammy"].update(laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, run=0.4, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20, col=[None, (235, 50, 50), (255, 200, 50), (70, 140, 235)][int(ph / 8) % 4])
    sc.A["frog"].update(x=520, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(GL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), 640 + 120 * k, 420, 100, [RED, BLUE, YEL, GREEN, PURP][k % 5], t - ht)
    def ui(img, d):
        for k in range(10):
            x = W / 2 - 405 + k * 90
            d.ellipse([x - 34, 60, x + 34, 128], fill=(255, 245, 200) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: kernel(d, x, 94, 18)
    sc.ui.append(ui)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy rides away in a popcorn bucket on the snack cart ----------------
def snack_cart(d, x, base, t=0.0, roll=0.0, frog=True):
    d.rounded_rectangle([x - 150, base - 190, x + 150, base - 70], radius=14, fill=GOLD, outline=OUTL, width=6)
    B.big_text(d, (x, base - 130), "SNACKS", 40, RED, 1.0)
    for sx in (-1, 1):
        wx, wy = x + sx * 100, base - 40; d.ellipse([wx - 40, wy - 40, wx + 40, wy + 40], fill=(60, 60, 70), outline=OUTL, width=5)
        for j in range(3): a = roll + j * 2.1; d.line([(wx, wy), (wx + 34 * math.cos(a), wy + 34 * math.sin(a))], fill=(200, 200, 210), width=4)
    bucket(d, x - 70, base - 190, 0.6, True, True, BLUE)
    if not frog: bucket(d, x + 60, base - 190, 0.75, True, True)
SCX0 = 1200
def scart_x(u):
    if u < AWAY_U: return SCX0
    q = u - AWAY_U; return SCX0 + 120 * q + 30 * q * q
@v
def V_twist(sc):
    u, t = sc.u, sc.t; lobby(sc); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; C = sc.A["cammy"]
    C.update(x=1660)
    x = scart_x(u); roll = (x - SCX0) / 40
    frog_in = u > HOPIN_U + 0.8
    if x < W + 300: sc.mid.append(lambda img, d: snack_cart(d, x, FL + 10, t, roll, frog_in))
    if u < HOPIN_U: cheer(sc, "kid", u)
    elif u < HOPIN_U + 0.8:
        fx, fy = arc((FX, FL + 5), (SCX0 + 60, FL - 260), (u - HOPIN_U) / 0.8, 420); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif x < W + 200: F.update(x=x + 60, feet=FL - 250 + 4 * math.sin(t * 4), z=0, noshadow=True, s=0.4)
    else: F.update(nodraw=True)
    if HOPIN_U < u < HOPIN_U + 0.8: sc.mid = sc.mid[::-1]
    if F.get("z") == 0 and not F.get("nodraw"):
        sc.over.append(lambda img, d: frog_bucket(d, x + 60, FL - 180, t))
    if HOPIN_U + 0.8 < u < HOPIN_U + 2.0: sc.word("PLOP!", SCX0 + 60, 400, 110, GREEN, u - HOPIN_U - 0.8)
    if AWAY_U < u < AWAY_U + 1.6: sc.word("ROLL, ROLL!", 1300, 300, 110, RED, u - AWAY_U)
    if u > AWAY_U and x < W + 200: sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 220, FL - 150, 1, 2, 100))
    if u > 5.4: P.update(arm=170, arm_l=-60, look=(40, -10), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -10), laugh=False)
    if 11.6 < u < 14.0: C.update(laugh=True, run=1.0)
    if 13.8 < u < 14.8: C.update(shimmer=1.0, laugh=False, mouth=0.8)
    if u > 14.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=1120 + 1500 * ease(clamp((u - 15.4) / 2.0)))
        C.update(x=1660 + 500 * ease(clamp((u - 14.6) / 1.4)), run=1.0)

# ---------------- chase down the theater hallway ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=95 + 10 * math.sin(u * 4), arm_l=-95 - 10 * math.sin(u * 4), brows=1, look=(30, -20), tilt=10 + 3 * math.sin(u * 4), run=1.0); p.update(kw)
    return sc.actor("papa", "papa", PXC + 30 * math.sin(u * 1.3), FL - abs(math.sin(u * 5)) * 14, PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=95 + 10 * math.sin(u * 4 + 1), arm_l=-95 - 10 * math.sin(u * 4 + 1), look=(30, -20), tilt=10, run=1.0); k.update(kw)
    return sc.actor("kid", "kid", KXC + 30 * math.sin(u * 1.3 + 1), FL - abs(math.sin(u * 5 + 1)) * 14, KS, **k)
def frog_bucket(d, x, base, t=0.0):
    bucket(d, x, base, 0.75, False, True)
    for k in range(4): kernel(d, x - 50 + 33 * k, base - 128 - 6 * abs(math.sin(t * 5 + k)), 15)
def cart_ahead(sc, x, u, t):
    sc.over.append(lambda img, d: (snack_cart(d, x, FL + 10, t, u * 8), frog_bucket(d, x + 60, FL - 180, t)))
    sc.actor("frog", "frog", x + 60, FL - 250 + 6 * math.sin(t * 6), 0.4, z=0, noshadow=True)
def low_sign(d, x):
    d.line([(x - 160, 0), (x - 160, 420)], fill=OUTL, width=8); d.line([(x + 160, 0), (x + 160, 420)], fill=OUTL, width=8)
    d.rounded_rectangle([x - 260, 400, x + 260, 520], radius=20, fill=(255, 245, 220), outline=OUTL, width=6)
    B.big_text(d, (x, 460), "THIS WAY!", 56, RED, 1.0); d.polygon([(x + 190, 440), (x + 240, 460), (x + 190, 480)], fill=RED)
def mop_bucket(d, x, base):
    d.polygon([(x - 90, base - 150), (x + 90, base - 150), (x + 70, base), (x - 70, base)], fill=YEL, outline=OUTL)
    d.line([(x - 90, base - 150), (x + 90, base - 150), (x + 70, base), (x - 70, base), (x - 90, base - 150)], fill=OUTL, width=5)
    d.line([(x, base - 140), (x + 70, base - 560)], fill=OUTL, width=22); d.line([(x, base - 140), (x + 70, base - 560)], fill=(90, 160, 230), width=14)
    for j in range(9): d.line([(x - 50 + 12 * j, base - 150), (x - 60 + 15 * j, base - 90)], fill=(235, 235, 220), width=10)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    cart_ahead(sc, chase_hx(u), u, t)
    P = papa_runner(sc, u); Kd = kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(ROPE_U); bu = ROPE_U + PAPA_LAG
    if -600 < xb < W + 600: sc.back.append(lambda img, d: rope_stand(d, xb, FL + 20))
    if bu - 0.3 < u < bu + 0.9:
        q = (u - bu + 0.3) / 1.2; P.update(feet=FL - 320 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True); sc.word("HOP!", PXC, 200, 120, VIO, u - bu + 0.3)
    kq = u - bu - 0.95
    if 0 < kq < 1.2: Kd.update(feet=FL - 300 * math.sin(math.pi * kq / 1.2), noshadow=True)
    xg = at(SIGN_U); gu = SIGN_U + PAPA_LAG
    if -700 < xg < W + 700: sc.mid.append(lambda img, d: low_sign(d, xg))
    if gu - 0.5 < u < gu + 0.6:
        P.update(feet=FL + 50, tilt=32, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 230, 120, RED, u - gu + 0.5)
    kd = u - gu - 0.95
    if -0.5 < kd < 0.6: Kd.update(feet=FL + 30, tilt=30)
    xw = at(SPILL_U); tu = SPILL_U + PAPA_LAG
    if -700 < xw < W + 700: sc.back.append(lambda img, d: popcorn_heap(d, xw, FL + 30, 640, 50, 9))
    if tu - 0.2 < u < tu + 1.6:
        P.update(tilt=-25, arm=170, arm_l=-170, mouth=0.9, feet=FL - 10, run=0.0)
        if u < tu + 1.0: sc.over.append(lambda img, d: [kernel(d, *arc((PXC, FL), (PXC - 200 + 70 * k, FL - 40), ((u - tu + 0.2) * 1.2 + k / 6) % 1.0, 200), 16) for k in range(6)])
        if u < tu + 1.4: sc.word("SLIDE!", PXC + 330, 380, 120, ORANGE, u - tu + 0.2)
    xs = at(MOP_U); su = MOP_U + PAPA_LAG
    if -500 < xs < W + 500 and u < su + 0.3: sc.mid.append(lambda img, d: mop_bucket(d, xs + 60, FL + 10))
    elif -500 < xs < W + 500: sc.mid.append(lambda img, d: d.polygon([(xs - 30, FL - 140), (xs + 150, FL - 140), (xs + 130, FL + 10), (xs - 10, FL + 10)], fill=YEL, outline=OUTL))
    if su < u < su + 1.2:
        P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("FLOP!", PXC + 200, 260, 110, BLUE, u - su)
    if u > su + 0.3: sc.mop = True
    cxx = PXC + 330 + 20 * math.sin(u * 2); ckw = dict(run=1.0, z=3)
    if 39.4 < u < 41.0:
        ckw.update(shimmer=1.0, z=7)
        sc.word("BLINK-BLINK!", 1250, 250, 100, VIO, u - 39.4)
    cam_at(sc, cxx, FL - abs(math.sin(u * 9)) * 20, **ckw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT CART!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    cart_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    papa_runner(sc, u); kid_runner(sc, u); sc.mop = True
    cam_at(sc, PXC + 330, FL, run=1.0, z=3)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        B.big_text(d, (cx, cy), ["SHHH!", "MOO!", "ROAR!"][i], int(60 * s), [PURP, (120, 90, 60), GREEN][i], 1.0)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What do we say in the movie?", 84, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Shhh!"), ("B", "Moo!"), ("C", "Roar!")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "SHHH! (quietly)", 110, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; lobby(sc, cart=False)
    redk = clamp((u - RED_U) / 0.8) if u > RED_U else 0.0
    cc = tuple(int(S.CAM_V[i] * (1 - redk) + (235, 40, 40)[i] * redk) for i in range(3))
    if u < CARTIN_U: x = W + 300
    elif u < STOP_U: x = W + 300 - (W + 300 - 1350) * ease((u - CARTIN_U) / (STOP_U - CARTIN_U))
    else: x = 1350 + 10 * math.sin((u - STOP_U) * 10) * max(0.0, 1 - (u - STOP_U) * 2)
    sc.mid.append(lambda img, d: snack_cart(d, x, FL + 10, t, (x - 1350) / 40, True))
    if u < HOPF_U:
        sc.actor("frog", "frog", x + 60, FL - 250 + 4 * math.sin(t * 4), 0.4, z=0, noshadow=True)
        sc.over.append(lambda img, d: frog_bucket(d, x + 60, FL - 180, t))
    else:
        sc.over.append(lambda img, d: frog_bucket(d, x + 60, FL - 180, t))
        q = u - HOPF_U; fx, fy = arc((x + 60, FL - 250), (560, FL - 120), clamp(q / 0.7), 320)
        sc.actor("frog", "frog", fx, fy if q < 0.7 else FL - 120 - 20 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45, z=8, noshadow=True)
        if 0.6 < q < 1.4: sc.over.append(lambda img, d: K.confetti(d, 560, FL - 300, q - 0.6, 30, seed=5))
        if 0.7 < q < 2.2: sc.word("GOT YOU!", 560, 330, 120, GREEN, q - 0.7)
    stop_pose = u > RED_U and u < 10.0
    cam_at(sc, 1060, FL, col=cc if u < 13.0 else None, shimmer=1.0 if RED_U - 0.2 < u < RED_U + 0.6 or 13.0 < u < 13.6 else 0.0, mirror=True, arm=170 if stop_pose else 95, arm_l=-170 if stop_pose else -60, mouth=0.9 if 3.0 < u < 4.6 else None, laugh=u > STOP_U + 0.4, z=6)
    if sc.A["cammy"].get("mouth") is None: sc.A["cammy"].pop("mouth", None)
    if RED_U < u < RED_U + 1.4: sc.word("RED!", 1060, 300, 130, RED, u - RED_U)
    if 3.0 < u < STOP_U + 1.0:
        sc.ui.append(lambda img, d: (d.regular_polygon((1060, 200, 90), 8, rotation=22.5, fill=RED, outline=(255, 255, 255)), B.big_text(d, (1060, 200), "STOP", 50, (255, 255, 255), 1.0)))
    if STOP_U < u < STOP_U + 1.2: sc.word("SCREECH!", 1500, 420, 110, ORANGE, u - STOP_U)
    sc.actor("papa", "papa", 760, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170 if u > HOPF_U else 30, arm_l=-170 if u > HOPF_U else -30, laugh=u > 10.4, look=(30, -10))
    sc.actor("kid", "kid", 420, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=5, mirror=True, arm=150 if u > HOPF_U + 0.5 else 40, arm_l=-150 if u > HOPF_U + 0.5 else -30, laugh=u > 10.4, look=(30, -20))
    sc.mop = u < 11.0
    sc.actor("star", "star", 300 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 900 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 1.2: sc.ui.append(lambda img, d: S.banner(d, W, "CAMMY HAS AN IDEA!", u + 0.6, VIO, y=300))

@v
def V_final(sc):
    u, t = sc.u, sc.t; lobby(sc); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["cammy"]
    P.update(x=820); Kd.update(x=420); C.update(x=1150); sc.A["frog"].update(x=620)
    if u < SHARE_U:
        P.update(arm=30, arm_l=-30, blink=1.0 < u < 3.0)
        if 1.0 < u < 3.6: sc.word("WAIT IN LINE...", 820, 330, 90, BLUE, u - 1.0)
    bx = 620
    sc.over.append(lambda img, d: bucket(d, bx, FL - 300 + 6 * math.sin(t * 3), 0.9))
    if u > SHARE_U:
        for i, nm in enumerate(("kid", "papa", "cammy")):
            st = SHARE_U + 1.0 + 0.5 * i
            if st < u < st + 0.5: sc.A[nm].update(arm=95, arm_l=-60)
            if u > st + 0.5: sc.A[nm].update(laugh=True)
        if SHARE_U + 1.0 < u < SHARE_U + 4.0: sc.word("CRUNCH, CRUNCH!", 960, 330, 90, ORANGE, u - SHARE_U - 1.0)
    if u > ZIG_U:
        q = u - ZIG_U; zx = 2150 - 450 * ease(clamp(q / 1.0)) + (60 * math.sin(q * 14) if q < 1.0 else 0)
        sc.actor("ziggy", "ziggy", zx, FL, ZS, z=5, mirror=True, run=1.0 if q < 1.0 else 0.0, laugh=q > 1.0, arm=150, arm_l=-150 if q > 1.6 else -60)
        if 0.2 < q < 1.8: sc.word("ZIG-ZAG ZOOM!", 1600, 380, 90, GREEN, q - 0.2)
        if 1.6 < q < 3.6: sc.over.append(lambda img, d: [kernel(d, *arc((bx, FL - 480), (1700, FL - 380), ((q - 1.6) * 0.8 + k / 5) % 1.0, 200), 18) for k in range(5)])
    if u > GO_U:
        sc.word("MOVIE TIME!", 960, 250, 130, PURP, u - GO_U)
        for nm in ("kid", "papa"): sc.A[nm].update(arm=170, arm_l=-170, laugh=True)

def friends(sc, ph=0.0, dance=False, t=0.0):
    sc.actor("ziggy", "ziggy", ZX - 60, FL - (abs(math.sin(ph * math.pi / 2)) * 40 if dance else 0), ZS, z=3, mirror=True, laugh=True, run=0.5 if dance else 0.0, arm=150 + (25 * math.sin(ph * math.pi / 2) if dance else 0), arm_l=-150)
def room(sc, mode="end"):
    sc.bg = "sroom"; t = sc.t
    sc.back.append(lambda img, d: screen_show(d, t, mode, BIG))
@v
def V_dance(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc)
    for i, (nm, x) in enumerate((("kid", 420), ("papa", 760), ("cammy", 1250))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st], feet=FL - (24 if st % 2 else 0))
    sc.A["cammy"].update(col=[None, (235, 50, 50), (255, 200, 50), (70, 140, 235)][int(u) % 4])
    friends(sc, u * 2, True, t); sc.A["ziggy"].update(x=1560)
    sc.A["frog"].update(x=1000, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=700)
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "MOVIE WIGGLE DANCE!", u + 0.4, RED, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word("WIGGLE!", 960, 230, 110, PINK, u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; room(sc); cast(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 420), ("papa", 760)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["cammy"].update(x=1250 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 50, arm=150 + 25 * sw, arm_l=-150, laugh=True, run=0.5, shimmer=0.8)
    friends(sc, ph, True, t); sc.A["ziggy"].update(x=1560)
    sc.A["frog"].update(x=1000, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=700)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    sc.over.append(lambda img, d: [kernel(d, (k * 233 + t * 80) % W, (k * 97 + t * 160) % 800, 16) for k in range(14)])
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "MOVIE PARTY!", u + 0.4, RED, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; room(sc, "stars"); cast(sc)
    sc.A["papa"].update(x=760); sc.A["kid"].update(x=420); sc.A["frog"].update(x=1000)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["cammy"].update(x=1250, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    friends(sc, 0.0, False, t); sc.A["ziggy"].update(x=1560)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.A["star"].update(x=960, feet=700)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Cammy will be back! COLOR SWITCH!", 66, VIO, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["cammy"].update(shimmer=1.0, laugh=False)

# ---------------- render ----------------
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = TL[beat] + u
    sc.bg = "lobby"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.fizzy = 0.0; sc.glasses = False; sc.mop = False; sc.posterpapa = None
    V[beat](sc)
    img = LOBBY.copy() if sc.bg == "lobby" else (SROOM.copy() if sc.bg == "sroom" else strip_bg(sc.scroll))
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    shc = (65, 30, 100)
    for a in acts:
        if a["feet"] > FL - 300 and a["feet"] <= FL + 40 and not a.get("nodraw") and not a.get("noshadow") and a["kind"] != "custom":
            ST.shadow(d, a, FL + 4, shc)
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.posterpapa is not None: L, hx, hy = sc.posterpapa; img.paste(L, (0, 0), L); d = ImageDraw.Draw(img)
            if sc.fizzy > 0: fizzy(d, a, t, sc.fizzy)
            if sc.glasses: glasses3d(d, a)
            if sc.mop: mop_hair(d, a, t)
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
                if who == "papa" and (sc.fizzy > 0 or sc.mop): hy -= 150
                if who == "papa" and abs(a_.get("rot", 0.0)) > 90: hy = B.head_y(PS, FL) - 120
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 760, 620
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.35, 1.4, 0.8, (0.4,), 34)
        img = ST.hook_ui(img, t, "CART PAPA!", RED, rw_txt="Earlier that evening...")
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- covers ----------------
_stick = TY._stick
def _lobby_bg(cx, cy, blur=3):
    img = LOBBY.copy(); d = ImageDraw.Draw(img); screen_show(d, 0.5, "trailer"); img = img.filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 240, 200), (255, 200, 120), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=130)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """CART PAPA?! - Papa riding the runaway popcorn cart, popcorn flying everywhere."""
    img = _lobby_bg(1000, 520); d = ImageDraw.Draw(img)
    popcorn_heap(d, 960, 1110, 1900, 120, 4)
    cx, cb = 1020, 1060
    popcart(d, cx, cb, 1.15, "back", 0.7, 0.3, 0.5)
    _stick(img, B.char_layer("papa", 0.9, mouth=1.0, brows=1, arm=170, arm_l=-170, mirror=True), cx - 60, cb - 250, 14, rot=-10); d = ImageDraw.Draw(img)
    popcart(d, cx, cb, 1.15, "front", 0.7, 0.3, 0.5)
    for k in range(26): kernel(d, 500 + (k * 137) % 1100, 120 + (k * 89) % 520, 26)
    ST.whoosh_lines(d, 1380, 700, -1, 4, 200)
    S.cammy_sticker(img, 0.46, 1750, 1085, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 220, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["CART", "PAPA?!"], 330, 30, [190, 190], [RED, ORANGE])
    B.bubble(d, 1640, 90, "WHEEE!", RED, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """FIZZY PAPA?! - a soda foam explosion, Papa with a foam beard."""
    img = _lobby_bg(1000, 540); d = ImageDraw.Draw(img)
    a_ = dict(x=880, feet=1180, s=0.95)
    foam_blob(d, 1300, 500, 300, 0.3, 6)
    _stick(img, B.char_layer("papa", 0.95, mouth=1.0, brows=1, arm=170, arm_l=-170, mirror=True), 880, 1180, 14); d = ImageDraw.Draw(img)
    fizzy(d, a_, 0.3, 1.0)
    cup(d, 1300, 1060, 1.5, RED, 1.0)
    S.cammy_sticker(img, 0.45, 1760, 1080, 12, t=0.3, laugh=True, arm=170, arm_l=-60); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["FIZZY", "PAPA?!"], 380, 30, [190, 190], [BLUE, RED])
    B.bubble(d, 1680, 90, "HIC!", ORANGE, 1.1)
    return S.thumb_save(img, path)
def thumb_c(path):
    """POSTER PAPA?! - Papa's face in the SPACE PUPPY board, popcorn raining."""
    img = _lobby_bg(1000, 520); d = ImageDraw.Draw(img)
    L, (hx, hy) = standee(1000, 1180, True, 0.0)
    _stick(img, B.char_layer("papa", 0.9, mouth=1.0, brows=1, mirror=True), hx, hy + (FL - B.head_y(0.9, FL)) + 20, 0); d = ImageDraw.Draw(img)
    img.paste(L, (0, 0), L); d = ImageDraw.Draw(img)
    for k in range(22): kernel(d, 450 + (k * 151) % 1100, 120 + (k * 83) % 700, 24)
    S.cammy_sticker(img, 0.46, 1650, 1085, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["POSTER", "PAPA?!"], 360, 30, [160, 180], [ORANGE, RED])
    B.bubble(d, 1680, 90, "OOPS!", PINK, 1.1)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_movie_theater_mix_up", (W, H))
