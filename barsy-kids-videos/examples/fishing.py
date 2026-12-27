"""Papa's Fishing Trip Mix-Up! (Meet Cammy the Chameleon) - 16:9 story cartoon, ~8 min (2026-12-23, first long video of
the day: debut of CAMMY THE CHAMELEON, Dex visits at the end).
Setting: OUTDOORS a sunny LAKE (far round trees, a wooden dock, reeds and cattails, lily pads, a grassy bank) and a
scrolling LAKESIDE TRAIL for the chase (water on top, a sandy path, logs, reeds, a fishing net between posts).
Story: a fishing trip! PLAN rod / cast / wait / reel = FISH! -> two eyes blink in the bush... WHO'S THAT? ->
"Blink-blink... COLOR SWITCH!" it's Cammy (green, yellow, blue, violet) -> SONG 1 "Fishing Day" -> count 5 jumping fish
-> TRY 1 Papa reels SO hard, a muddy boot flies out = BOOT PAPA -> TRY 2 Papa leans over the water... SPLASH = LILY PAPA
(lily pad hat) -> call & response CAST! WAIT! REEL! -> which lily pad is Froggy under? -> TRY 3 a GIANT fish pulls Papa
across the lake = SKI PAPA (hook), he skips like a stone and lands with a little fish on his head -> sub BONK -> TRY 4
the rowboat leaks: SQUIRT, the boat sinks = SINKING PAPA with Froggy on his head -> sad -> Cammy: a GENTLE cast / sit
QUIET / WAIT and watch / TOGETHER -> SONG 2 "Ten Little Fishies" -> TWIST Froggy rides away on a duck -> CHASE on the
lakeside trail (log HOP, net DUCK, mud SPLASH, reeds = CATTAIL PAPA) -> QUIZ "Where do fish live?" -> Cammy turns
duck-yellow and says QUACK, the duck swims back -> fish the right way, a tiny fish says hi and swims free, Dex visits
-> fishy wiggle dance -> reprise party -> outro.
Hook (first 5 s): SKI PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
PX, PS = 700, 0.74
BX, KS = 300, 0.62
FX, FS = 480, 0.5
CX, CS = 1500, 0.38
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); MINT = (25, 160, 110); PINK = (240, 100, 160); TEAL = (20, 140, 155); VIO = (150, 60, 190)
WATER = (90, 170, 235); WATER2 = (60, 140, 215); FOAM = (235, 248, 255); LILY = (80, 175, 80); BOOT = (150, 95, 55)
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]
WL = 560          # far waterline
BANK = 880        # where the grass bank starts

mel = S.mel
SONG1 = [
    mel("To the lake, hoo ~ray, hoo ~ray!", "E4 G4 C5 C5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Fish ~ing, fish ~ing, sun ~ny day!", "F5 E5 D5 C5 D5 E5 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Cast the line out, swish, swish, swish,", "A4 C5 F5 F5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Wait for a lit ~tle fish ~y!", "G4 B4 D5 F5 E5 D5 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Cam ~my blinks and switch ~es too,", "E5 E5 G5 E5 D5 C5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Pur ~ple, green and yel ~low, blue!", "F5 F5 A5 F5 E5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Splash and swim and wig ~gle too,", "G5 F5 E5 D5 C5 B4 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Fish ~ing day with me and you!", "C5 E5 G5 A5 G5 E5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, lit ~tle fish ~ies swim,", "G4 C5 E5 E5 F5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, wig ~gle out and in!", "A4 D5 F5 F5 G5 F5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, bub ~bles, blub, blub, blub,", "B4 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Hel ~lo fish ~ies, splish and splash!", "C6 B5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, they jump so high,", "E5 G5 C6 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, they wave good ~bye!", "F5 A5 D6 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Ten lit ~tle fish, one, two, three,", "C6 C6 G5 E5 F5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Swim ~ming hap ~py, swim ~ming free!", "F5 E5 D5 C5 D5 E5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Fish ~ing fun with Cam ~my, hey!", "E5 F5 G5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 112, 112, 120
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
CAST3_U, TUG_U, FLY_U, SKI_U, STOP_U, SKIP_U, FLOP_U = 0.6, 3.4, 4.4, 5.0, 11.6, 12.0, 13.6     # try3
JUMPS = (7.0, 8.6, 10.2)
HOOK_BEAT, HOOK_U = "try3", 6.6
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Fishing day!"), ("open", 3.6, "papa", "I'm a fishing champ!"), ("open", 6.4, "kid", "Rod, bucket, lake!"),
    ("open", 9.2, "papa", "Easy! Watch me!"),
    ("plan", 0.6, "papa", "Rod, cast, then wait..."), ("plan", 4.4, "kid", "...and reel it in!"), ("plan", 8.4, "star", "A little fish!"),
    ("meet", 0.6, "kid", "Look! Eyes in the bush!"), ("meet", 3.0, "papa", "A talking bush?!"), ("meet", 5.2, "kid", "Who's that?!"),
    ("meet", 6.8, "cammy", "Blink-blink... COLOR SWITCH!"), ("meet", 10.4, "cammy", "I'm Cammy!"), ("meet", 12.6, "cammy", "I can change colors!"),
    ("meet", 15.2, "kid", "WOW! Hi, Cammy!"),
    ("count", 0.6, "cammy", "Let's count fish!"), ("count", 9.0, "kid", "FIVE fish!"),
    ("try1", 0.6, "papa", "First, a big cast!"), ("try1", 5.0, "kid", "A bite! A bite!"), ("try1", 6.0, "papa", "It's a big one!"),
    ("try1", 11.2, "cammy", "A BOOT PAPA!"), ("try1", 15.0, "kid", "Papa has a boot hat!"), ("try1", 18.2, "papa", "Nice hat, right?"),
    ("try2", 0.6, "papa", "I see a fish!"), ("try2", 3.0, "kid", "Papa, careful!"), ("try2", 10.6, "kid", "Papa! Are you okay?"),
    ("try2", 12.8, "cammy", "A LILY PAPA!"), ("try2", 16.6, "papa", "Ribbit... I mean, help!"),
    ("callresp", 0.6, "cammy", "Fish with us!"), ("callresp", 4.6, "cammy", "Now WAIT!"), ("callresp", 8.6, "kid", "And REEL!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "cammy", "Under a lily pad!"), ("froggy", 7.0, "cammy", "Which one is Froggy?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Surprise!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.4, "papa", "The BIGGEST fish!"), ("try3", 2.0, "kid", "Wiggle, wiggle..."), ("try3", 3.6, "papa", "WHOA! Pull!"),
    ("try3", 14.4, "kid", "Papa has a fish hat!"), ("try3", 16.4, "cammy", "So silly, Papa!"), ("try3", 18.6, "papa", "Bye-bye, fishy!"),
    ("try4", 0.6, "papa", "Row, row, row!"), ("try4", 3.6, "kid", "Papa, a hole!"), ("try4", 11.0, "kid", "Papa is sinking!"),
    ("try4", 13.0, "cammy", "A SINKING PAPA!"), ("try4", 15.6, "papa", "I'm still rowing!"),
    ("sad", 1.0, "papa", "Fishing is too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "cammy", "I know fishing tricks!"), ("lesson", 3.6, "cammy", "Cast gently... shh..."), ("lesson", 7.2, "cammy", "...and wait and watch!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "cammy", "Let's count fish!"),
    ("twist", 0.6, "kid", "Look! A duck!"), ("twist", 2.6, "frog", "Ribbit! Duck ride!"), ("twist", 5.6, "kid", "Froggy! Come back!"),
    ("twist", 8.6, "papa", "The duck is swimming away!"), ("twist", 11.6, "cammy", "Follow that duck!"), ("twist", 13.8, "cammy", "COLOR SWITCH... GO!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "cammy", "A log! HOP!"), ("chase", 12.4, "kid", "A fishing net!"),
    ("chase", 16.6, "cammy", "DUCK!"), ("chase", 22.0, "kid", "Mud! Uh-oh!"), ("chase", 27.4, "papa", "Splashy!"),
    ("chase", 31.4, "cammy", "The reeds! Look out!"), ("chase", 36.6, "papa", "A cattail hat!"), ("chase", 39.4, "cammy", "Blink-blink!"),
    ("chase", 44.0, "kid", "Almost there!"),
    ("land", 0.8, "cammy", "I have an idea!"), ("land", 3.0, "cammy", "QUACK! QUACK!"), ("land", 7.4, "kid", "The duck is coming!"),
    ("land", 10.8, "papa", "Hooray for Cammy!"), ("land", 14.2, "kid", "The best idea!"),
    ("final", 0.6, "cammy", "Now, all together!"), ("final", 4.0, "kid", "Shh... wait..."), ("final", 7.2, "papa", "Hello, little fish!"),
    ("final", 11.0, "dex", "Tiny... ROAR!"), ("final", 13.4, "kid", "Dex is here!"), ("final", 16.0, "cammy", "Bye-bye, fishy!"),
    ("dance", 1.8, "cammy", "Fishy wiggle dance!"), ("dance", 5.0, "kid", "Wiggle, wiggle!"), ("dance", 9.2, "papa", "I'm a dancing fish!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def fish(d, x, y, s=1.0, col=(255, 150, 40), rot=0.0, flip=False, mouth=0.0, wink=False, fin=(70, 130, 235)):
    """a smiley cartoon fish (head toward +x unless flip)."""
    fx = -1 if flip else 1
    T = Tf(x, y, s, rot if not flip else -rot)
    def P(px, py): return T(px * fx, py)
    tail = [P(-80, 0), P(-150, -55), P(-135, 0), P(-150, 55)]
    d.polygon(tail, fill=fin, outline=OUTL); d.line(tail + tail[:1], fill=OUTL, width=max(2, int(5 * s)))
    top = [P(-20, -46), P(10, -88), P(45, -44)]
    d.polygon(top, fill=fin, outline=OUTL); d.line(top + top[:1], fill=OUTL, width=max(2, int(4 * s)))
    body = [P(95 * math.cos(a), 56 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 28)]
    d.polygon(body, fill=col, outline=OUTL); d.line(body, fill=OUTL, width=max(2, int(6 * s)))
    for k in range(2):
        st = [P(-30 + 30 * k, -48), P(-38 + 30 * k, 0), P(-30 + 30 * k, 48)]
        d.line(st, fill=tuple(min(255, c + 60) for c in col), width=max(2, int(9 * s)), joint="curve")
    ex, ey = P(48, -14); r = 17 * s
    if wink: d.arc([ex - r, ey - r, ex + r, ey + r], 200, 340, fill=OUTL, width=max(2, int(5 * s)))
    else:
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=(255, 255, 255), outline=OUTL, width=max(2, int(3 * s)))
        d.ellipse([ex - r * 0.5 + 3 * s * fx, ey - r * 0.5, ex + r * 0.5 + 3 * s * fx, ey + r * 0.5], fill=OUTL)
    if mouth > 0.1:
        mx, my = P(84, 14); rr = 12 * s * (0.6 + mouth)
        d.ellipse([mx - rr, my - rr, mx + rr, my + rr], fill=(150, 40, 70), outline=OUTL, width=max(2, int(3 * s)))
    else:
        d.line([P(62, 20), P(76, 28), P(90, 18)], fill=OUTL, width=max(2, int(4 * s)), joint="curve")
    cx_, cy_ = P(34, 18); d.ellipse([cx_ - 10 * s, cy_ - 6 * s, cx_ + 10 * s, cy_ + 6 * s], fill=(255, 130, 160))
def boot(d, x, y, s=1.0, rot=0.0):
    T = Tf(x, y, s, rot)
    pts = [T(-50, -150), T(40, -150), T(40, -20), T(120, -10), T(130, 40), T(-50, 40)]
    d.polygon(pts, fill=BOOT, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=max(2, int(6 * s)))
    sole = [T(-54, 26), T(134, 26), T(134, 48), T(-54, 48)]
    d.polygon(sole, fill=(90, 60, 40), outline=OUTL)
    for k in range(4): d.line([T(-30, -120 + 28 * k), T(20, -110 + 28 * k)], fill=(255, 235, 180), width=max(2, int(6 * s)))
    d.polygon([T(-50, -150), T(40, -150), T(36, -130), T(-46, -130)], fill=(120, 75, 45))
def lily(d, x, y, s=1.0, flower=True, col=LILY):
    d.pieslice([x - 110 * s, y - 36 * s, x + 110 * s, y + 36 * s], 300, 250, fill=col, outline=OUTL, width=max(2, int(4 * s)))
    d.line([(x, y), (x + 70 * s, y - 20 * s)], fill=(60, 140, 60), width=max(1, int(3 * s)))
    if flower:
        for k in range(6):
            a = k * math.pi / 3; px, py = x - 30 * s + 22 * s * math.cos(a), y - 26 * s + 12 * s * math.sin(a)
            d.ellipse([px - 16 * s, py - 12 * s, px + 16 * s, py + 12 * s], fill=(255, 160, 200), outline=OUTL, width=2)
        d.ellipse([x - 40 * s, y - 34 * s, x - 20 * s, y - 18 * s], fill=YEL)
def mduck(d, x, y, s=1.0, flip=False, t=0.0, col=(255, 255, 255)):
    """a white lake duck swimming (y = waterline), faces right unless flip."""
    fx = -1 if flip else 1; b = 3 * math.sin(t * 4)
    def P(px, py): return (x + px * fx * s, y + (py + b) * s)
    body = [P(-90, -10), P(-110, -60), P(-60, -40), P(40, -50), P(90, -30), P(80, 10), P(-70, 12)]
    d.polygon(body, fill=col, outline=OUTL); d.line(body + body[:1], fill=OUTL, width=max(2, int(5 * s)))
    d.arc([min(P(-40, -50)[0], P(40, 0)[0]), P(0, -50)[1], max(P(-40, -50)[0], P(40, 0)[0]), P(0, 0)[1]], 20 if fx > 0 else 0, 180 if fx > 0 else 160, fill=(215, 220, 230), width=max(2, int(6 * s)))
    hx, hy = P(70, -95); r = 42 * s
    d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=col, outline=OUTL, width=max(2, int(5 * s)))
    bk = [P(102, -100), P(150, -88), P(102, -78)]
    d.polygon(bk, fill=ORANGE, outline=OUTL); d.line(bk + bk[:1], fill=OUTL, width=max(2, int(3 * s)))
    ex, ey = P(82, -106); d.ellipse([ex - 7 * s, ey - 7 * s, ex + 7 * s, ey + 7 * s], fill=OUTL)
    d.ellipse([hx - 10 * s + 6 * fx * s, hy + 6 * s, hx + 14 * s + 6 * fx * s, hy + 18 * s], fill=(255, 150, 170))
def boat(d, x, base, s=1.0, tilt=0.0, part="front", col=(220, 60, 60)):
    T = Tf(x, base, s, tilt)
    if part in ("back", "all"):
        rim = [T(-280, -150), T(280, -150), T(260, -120), T(-260, -120)]
        d.polygon(rim, fill=(150, 90, 60), outline=OUTL)
        d.polygon([T(-40, -150), T(40, -150), T(40, -110), T(-40, -110)], fill=(190, 130, 80), outline=OUTL)
    if part in ("front", "all"):
        hull = [T(-300, -140), T(300, -140), T(200, 0), T(-200, 0)]
        d.polygon(hull, fill=col, outline=OUTL); d.line(hull + hull[:1], fill=OUTL, width=max(2, int(7 * s)))
        d.line([T(-280, -100), T(280, -100)], fill=(255, 255, 255), width=max(2, int(14 * s)))
        d.line([T(-300, -140), T(300, -140)], fill=(150, 90, 60), width=max(2, int(16 * s)))
def oar(d, x0, y0, x1, y1, s=1.0):
    d.line([(x0, y0), (x1, y1)], fill=OUTL, width=int(18 * s)); d.line([(x0, y0), (x1, y1)], fill=(205, 150, 95), width=int(10 * s))
    a = math.atan2(y1 - y0, x1 - x0); ca, sa = math.cos(a), math.sin(a)
    pts = [(x1 + (-20 * ca - 30 * sa) * s, y1 + (-20 * sa + 30 * ca) * s), (x1 + (80 * ca - 30 * sa) * s, y1 + (80 * sa + 30 * ca) * s),
           (x1 + (80 * ca + 30 * sa) * s, y1 + (80 * sa - 30 * ca) * s), (x1 + (-20 * ca + 30 * sa) * s, y1 + (-20 * sa - 30 * ca) * s)]
    d.polygon(pts, fill=(205, 150, 95), outline=OUTL)
def rod_line(d, hx, hy, tx, ty, bx=None, by=None, bend=0.0, reel=0.0):
    """fishing rod from the hand (hx, hy) to the tip (tx, ty); line from the tip to (bx, by) with a red/white bobber."""
    mx, my = (hx + tx) / 2 + bend * 0.3 * (ty - hy) * -0.0, (hy + ty) / 2 + bend * 60
    pts = [(hx, hy), (mx, my), (tx, ty)]
    d.line(pts, fill=OUTL, width=16, joint="curve"); d.line(pts, fill=(60, 120, 200), width=9, joint="curve")
    rx, ry = hx + (tx - hx) * 0.12, hy + (ty - hy) * 0.12 + 16
    d.ellipse([rx - 20, ry - 20, rx + 20, ry + 20], fill=(200, 200, 210), outline=OUTL, width=4)
    a = reel * 8; d.line([(rx, ry), (rx + 18 * math.cos(a), ry + 18 * math.sin(a))], fill=OUTL, width=5)
    if bx is not None:
        d.line([(tx, ty), ((tx + bx) / 2, max(ty, by) - 20 * (1 - bend)), (bx, by)], fill=(250, 250, 250), width=3, joint="curve")
        d.chord([bx - 18, by - 18, bx + 18, by + 18], 180, 360, fill=RED, outline=OUTL, width=3)
        d.chord([bx - 18, by - 18, bx + 18, by + 18], 0, 180, fill=(255, 255, 255), outline=OUTL, width=3)
def ripples(d, x, y, t, n=2, w=120, col=FOAM):
    for k in range(n):
        q = (t * 0.8 + k / n) % 1.0; rw = w * (0.3 + q)
        d.arc([x - rw, y - rw * 0.22, x + rw, y + rw * 0.22], 200, 340, fill=col, width=max(1, int(5 * (1 - q)) + 1))
def splash_drops(d, x, y, q, n=12, R=360, col=WATER):
    if q < 0 or q > 1: return
    for k in range(n):
        a = math.pi * (0.05 + 0.9 * k / (n - 1)); r = 60 + R * q
        px, py = x + r * math.cos(a), y - r * math.sin(a) * 0.9 + 300 * q * q; rr = 22 * (1 - q) + 6
        d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=(190, 225, 255), outline=(80, 150, 220), width=2)
def big_splash(d, x, y, q, w=260):
    if q < 0 or q > 1: return
    h = 260 * math.sin(math.pi * min(1, q * 1.4)); k = 1 - q
    crown = [(x - w * (0.6 + 0.4 * q), y)]
    for j in range(7): crown += [(x - w * 0.5 + w * j / 6 - 15, y - h * (0.6 + 0.4 * (j % 2))), (x - w * 0.5 + w * j / 6 + 15, y - h * 0.5)]
    crown += [(x + w * (0.6 + 0.4 * q), y)]
    if h > 6: d.polygon(crown, fill=(200, 232, 255), outline=(80, 150, 220))
    splash_drops(d, x, y - 30, q, 14, 380)
    d.ellipse([x - w * (0.6 + q), y - 26 * k - 6, x + w * (0.6 + q), y + 26 * k + 6], outline=FOAM, width=6)
def spray(d, x, y, t, dirx=-1, n=14, seed=3):
    rnd = random.Random(seed)
    for k in range(n):
        q = (t * 2.2 + k / n) % 1.0; a = rnd.uniform(0.3, 1.1)
        px = x + dirx * (60 + 380 * q) * math.cos(a) + rnd.uniform(-20, 20); py = y - (260 * q * math.sin(a) - 420 * q * q) - 20
        r = 18 * (1 - q) + 5; d.ellipse([px - r, py - r, px + r, py + r], fill=(220, 240, 255), outline=(90, 160, 225), width=2)
def drips(d, x, y, t, n=7, w=300):
    for k in range(n):
        q = (t * 1.2 + k / n) % 1.0; px = x + (k - n / 2) * w / n; py = y + 420 * q
        d.ellipse([px - 9, py - 14, px + 9, py + 10], fill=(150, 205, 250), outline=(60, 130, 210), width=2)
def water_patch(img, x0, x1, y, t=0.0):
    """the lake + bank drawn again IN FRONT of whatever sits in the water (from y down to the bottom)."""
    x0, x1, y = int(max(0, x0)), int(min(W, x1)), int(y)
    if x1 <= x0: return
    img.paste(LAKE.crop((x0, y, x1, H)), (x0, y)); d = ImageDraw.Draw(img)
    for k in range(int((x1 - x0) / 140) + 1):
        xx = x0 + 70 + 140 * k + 40 * math.sin(t * 1.5 + k)
        if xx < x1 - 40: d.arc([xx - 50, y + 8, xx + 50, y + 30], 200, 340, fill=FOAM, width=4)
    d.line([(x0 + 20, y + 2), (x1 - 20, y + 2)], fill=FOAM, width=5)
def tackle(d, x, base):
    d.rectangle([x - 80, base - 80, x + 80, base], fill=(60, 160, 110), outline=OUTL, width=5)
    d.rectangle([x - 80, base - 80, x + 80, base - 60], fill=(40, 130, 90), outline=OUTL, width=4)
    d.arc([x - 34, base - 120, x + 34, base - 60], 180, 360, fill=OUTL, width=8)
def pail(d, x, base, s=1.0, col=(70, 130, 235), fishy=False, t=0.0):
    d.polygon([(x - 70 * s, base - 120 * s), (x + 70 * s, base - 120 * s), (x + 55 * s, base), (x - 55 * s, base)], fill=col, outline=OUTL)
    d.line([(x - 70 * s, base - 120 * s), (x + 70 * s, base - 120 * s), (x + 55 * s, base), (x - 55 * s, base), (x - 70 * s, base - 120 * s)], fill=OUTL, width=5)
    d.ellipse([x - 70 * s, base - 136 * s, x + 70 * s, base - 104 * s], fill=WATER, outline=OUTL, width=4)
    d.arc([x - 70 * s, base - 200 * s, x + 70 * s, base - 60 * s], 180, 360, fill=OUTL, width=6)
def bush(d, x, base, s=1.0, col=(70, 165, 75)):
    for (dx, dy, r) in ((-110, -70, 90), (0, -120, 110), (110, -70, 90), (-50, -40, 80), (60, -40, 80)):
        d.ellipse([x + dx * s - r * s, base + dy * s - r * s, x + dx * s + r * s, base + dy * s + r * s], fill=col, outline=OUTL, width=5)
    for (dx, dy, r) in ((-110, -70, 90), (0, -120, 110), (110, -70, 90), (-50, -40, 80), (60, -40, 80)):
        d.ellipse([x + dx * s - r * s + 6, base + dy * s - r * s + 6, x + dx * s + r * s - 6, base + dy * s + r * s - 6], fill=col)
    for (dx, dy) in ((-60, -110), (40, -160), (120, -90), (-140, -60)): d.ellipse([x + dx * s - 12, base + dy * s - 12, x + dx * s + 12, base + dy * s + 12], fill=(255, 110, 140))
def cattails(d, x, base, n=5, h=260, t=0.0, s=1.0):
    for k in range(n):
        xx = x + (k - n / 2) * 34 * s; sw = 10 * math.sin(t * 2 + k); top = base - h * s * (0.8 + 0.2 * ((k * 7) % 3) / 2)
        d.line([(xx, base), (xx + sw, top)], fill=(70, 140, 60), width=max(3, int(8 * s)))
        d.rounded_rectangle([xx + sw - 13 * s, top - 10 * s, xx + sw + 13 * s, top + 70 * s], radius=int(12 * s), fill=(140, 85, 45), outline=OUTL, width=3)
        d.line([(xx + sw - 4, base - 40), (xx + sw * 0.5 - 40 * s, base - h * 0.5 * s)], fill=(90, 165, 70), width=max(3, int(7 * s)))
def tree(d, x, base, s=1.0, col=(70, 170, 80)):
    d.rectangle([x - 22 * s, base - 200 * s, x + 22 * s, base], fill=(140, 95, 60), outline=OUTL, width=4)
    for (dx, dy, r) in ((-60, -230, 90), (60, -230, 90), (0, -310, 110)):
        d.ellipse([x + (dx - r) * s, base + (dy - r) * s, x + (dx + r) * s, base + (dy + r) * s], fill=col, outline=OUTL, width=5)
def log(d, x, base, w=360, moss=True):
    d.rounded_rectangle([x - w / 2, base - 90, x + w / 2, base], radius=45, fill=(160, 105, 60), outline=OUTL, width=6)
    d.ellipse([x + w / 2 - 70, base - 90, x + w / 2 + 10, base], fill=(225, 180, 120), outline=OUTL, width=5)
    d.ellipse([x + w / 2 - 50, base - 70, x + w / 2 - 10, base - 20], outline=(170, 120, 70), width=4)
    if moss:
        for k in range(4): d.chord([x - w / 2 + 40 + 70 * k, base - 110, x - w / 2 + 110 + 70 * k, base - 70], 180, 360, fill=(110, 185, 80))

# Papa overlays
def boot_hat(d, a, t):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 175 * s
    boot(d, x - 10, top + 40, 1.15, -0.15 + 0.05 * math.sin(t * 3)); drips(d, x - 10, top, t, 5, 320)
def lily_hat(d, a, t):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 200 * s
    lily(d, x, top + 10, 1.4, True)
def fish_hat(d, a, t, k=1.0):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 215 * s
    fish(d, x, top - 10 - 20 * abs(math.sin(t * 7)), 0.85 * k, (255, 200, 60), 0.15 * math.sin(t * 9), False, 0.0, False)
def cattail_hat(d, a, t):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 160 * s
    for k in range(5):
        xx = x - 120 + 60 * k; ang = (k - 2) * 0.35; tx, ty = xx + 140 * math.sin(ang), top - 150 * math.cos(ang)
        d.line([(xx, top + 20), (tx, ty)], fill=(70, 140, 60), width=8)
        d.rounded_rectangle([tx - 13, ty - 12, tx + 13, ty + 54], radius=12, fill=(140, 85, 45), outline=OUTL, width=3)

# ---------------- the lake ----------------
def sky(d, y1=WL):
    for y in range(0, y1, 4): q = y / y1; d.rectangle([0, y, W, y + 4], fill=(int(110 + 90 * q), int(185 + 50 * q), 255))
def make_lake():
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img); sky(d)
    d.ellipse([1580, 50, 1760, 230], fill=(255, 225, 90), outline=(255, 190, 60), width=6)
    for (x, y, s) in ((300, 130, 0.6), (900, 90, 0.5), (1350, 170, 0.45)): K.cloud(d, x, y, s)
    for (x0, x1, top, col) in ((-300, 900, 420, (150, 210, 120)), (600, 2200, 440, (130, 200, 110))):
        d.ellipse([x0, top, x1, top + 400], fill=col, outline=OUTL, width=4)
    for k in range(9): tree(d, 120 + 225 * k, WL + 10, 0.55 + 0.1 * (k % 2), [(70, 170, 80), (60, 150, 75), (90, 180, 90)][k % 3])
    d.rectangle([0, WL, W, BANK], fill=WATER)
    for y in range(WL, BANK, 3):
        q = (y - WL) / (BANK - WL); d.line([(0, y), (W, y)], fill=(int(150 - 60 * q), int(205 - 35 * q), int(250 - 15 * q)))
    d.line([(0, WL), (W, WL)], fill=OUTL, width=4)
    for k in range(14):
        xx = (k * 173) % W; yy = WL + 30 + (k * 53) % 280
        d.arc([xx - 60, yy - 8, xx + 60, yy + 8], 200, 340, fill=FOAM, width=4)
    # dock going back into the lake (left)
    dk = [(40, BANK), (420, BANK), (330, WL + 140), (140, WL + 140)]
    for j in range(6):
        y0 = WL + 140 + (BANK - WL - 140) * j / 6; d.line([(140 - 100 * j / 6, y0), (330 + 90 * j / 6, y0)], fill=OUTL, width=3)
    d.polygon(dk, fill=(205, 155, 100), outline=OUTL); d.line(dk + dk[:1], fill=OUTL, width=5)
    for j in range(1, 7):
        y0 = WL + 140 + (BANK - WL - 140) * j / 7; d.line([(140 - 100 * j / 7, y0), (330 + 90 * j / 7, y0)], fill=(170, 120, 75), width=4)
    for (px, py) in ((140, WL + 140), (330, WL + 140)): d.rectangle([px - 10, py - 60, px + 10, py + 30], fill=(150, 100, 60), outline=OUTL, width=3)
    for (x, y, s) in ((980, 740, 0.7), (1700, 690, 0.6), (620, 810, 0.8)): lily(d, x, y, s, flower=x != 620)
    # the grassy bank in front
    d.rectangle([0, BANK, W, H], fill=(120, 195, 90))
    d.chord([-200, BANK - 30, W + 200, BANK + 60], 180, 360, fill=(120, 195, 90))
    d.arc([-200, BANK - 30, W + 200, BANK + 60], 180, 360, fill=OUTL, width=5)
    for k in range(30):
        gx_ = (k * 131) % W; gy = BANK + 60 + (k * 47) % 160
        d.line([(gx_, gy), (gx_ - 8, gy - 22)], fill=(90, 165, 70), width=4); d.line([(gx_, gy), (gx_ + 8, gy - 22)], fill=(90, 165, 70), width=4)
    for k in range(8):
        fx_ = 80 + 250 * k; fy = BANK + 150 + 40 * (k % 2)
        for j in range(5): a = j * 2 * math.pi / 5; d.ellipse([fx_ + 14 * math.cos(a) - 10, fy + 14 * math.sin(a) - 10, fx_ + 14 * math.cos(a) + 10, fy + 14 * math.sin(a) + 10], fill=RC[k % 6])
        d.ellipse([fx_ - 8, fy - 8, fx_ + 8, fy + 8], fill=YEL)
    cattails(d, 560, BANK + 10, 5, 250); cattails(d, 1870, BANK + 10, 4, 230)
    tackle(d, 1760, FL + 30); pail(d, 1640, FL + 40, 0.8)
    return img
LAKE = make_lake()

TILE_KIND = ["reeds", "trees", "reeds", "dock", "trees", "reeds"]
def make_tile(kind, i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img); sky(d, 520)
    for (x, y, s) in ((300 + 400 * (i % 2), 130, 0.55), (1300, 100, 0.45)): K.cloud(d, x, y, s)
    for k in range(6): tree(d, 150 + 330 * k + 60 * (i % 2), 530, 0.5 + 0.1 * (k % 2), [(70, 170, 80), (60, 150, 75), (90, 180, 90)][(k + i) % 3])
    d.rectangle([0, 520, W, 830], fill=WATER); d.line([(0, 520), (W, 520)], fill=OUTL, width=4)
    for y in range(520, 830, 3):
        q = (y - 520) / 310; d.line([(0, y), (W, y)], fill=(int(150 - 60 * q), int(205 - 35 * q), int(250 - 15 * q)))
    for k in range(10): xx = (k * 211 + 90 * i) % W; yy = 560 + (k * 61) % 220; d.arc([xx - 60, yy - 8, xx + 60, yy + 8], 200, 340, fill=FOAM, width=4)
    if kind == "reeds":
        for k in range(3): cattails(d, 300 + 650 * k, 840, 5, 240)
        lily(d, 900, 640, 0.6); lily(d, 1500, 700, 0.7)
    elif kind == "trees":
        for k in range(2): tree(d, 450 + 900 * k, 845, 1.0)
        bush(d, 1250, 850, 0.6)
    else:
        d.polygon([(700, 840), (1100, 840), (1040, 560), (760, 560)], fill=(205, 155, 100), outline=OUTL)
        for j in range(6): yy = 560 + 46 * j; d.line([(760 - 10 * j, yy), (1040 + 10 * j, yy)], fill=(170, 120, 75), width=4)
        boat(d, 1450, 760, 0.6, 0.0, "all", (90, 150, 235))
    d.rectangle([0, 830, W, 900], fill=(120, 195, 90)); d.line([(0, 832), (W, 832)], fill=OUTL, width=5)
    d.rectangle([0, 900, W, H], fill=(225, 195, 140)); d.line([(0, 900), (W, 900)], fill=OUTL, width=4)
    for k in range(10): d.ellipse([k * 200 + 40, 980 + 30 * (k % 2), k * 200 + 70, 1000 + 30 * (k % 2)], fill=(200, 170, 120))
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
TRAIL_WATER = 700   # duck waterline in the trail tiles

# ---------------- audio ----------------
def splash(mix, st, amp=0.5): mix.add(st, S.whoosh(0.6, amp, False, seed=21)); mix.thud(st, amp * 0.6); mix.pop(st + 0.05, amp * 0.5)
def swish(mix, st, amp=0.25): mix.add(st, S.whoosh(0.4, amp, True, seed=int(st * 7) % 50 + 2))
def reel(mix, a, b, amp=0.05):
    t = a
    while t < b: mix.tone(t, 900, 0.03, amp, "wood"); t += 0.07
def quack(mix, st, amp=0.5, seed=7): mix.add(st, K.word([(0, "a"), (0.5, "a"), (1, "o")], [(0, 760), (1, 520)], 0.2, amp, seed))
def blub(mix, st, n=4, amp=0.12):
    for k in range(n): mix.pop(st + 0.18 * k, amp); mix.tone(st + 0.18 * k, 300 + 80 * k, 0.06, amp * 0.5, "pluck")
def switch(mix, st, amp=0.2): S.cammy_switch_sfx(mix, st, amp)
def blink(mix, st, amp=0.15): S.cammy_blink_sfx(mix, st, amp)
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
    for k in range(3): quack(mix, T + 4.4 + 0.3 * k, 0.15, k)
    mix.add(T + 10.2, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 100)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
REVEAL_U = 6.8
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + REVEAL_U, "sneaky", 0.34)
    for st in (0.3, 2.2, 4.4): blink(mix, T + st, 0.18)
    mix.riser(T + 5.6, 1.2, 0.12); switch(mix, T + REVEAL_U + 0.6, 0.3)
    for k in range(3): switch(mix, T + 12.8 + 0.6 * k, 0.12)
    mix.pop(T + REVEAL_U + 1.6, 0.5); mix.boing(T + REVEAL_U + 1.7, 0.4); chimes(mix, T + REVEAL_U + 1.8, 0.12)
    ST.bed(mix, T + REVEAL_U + 1.8, T + 17, "happy", 0.34, 116)
    mix.add(T + 9.2, B.load_clip("ha_ha_ha"), 0.9, mouth="kid"); mix.add(T + 15.0, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["cammy"] * 2 + ["all"] * 2, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 2:
            for k in range(3): swish(mix, L["t0"] + 2.0 + 0.5 * k, 0.1)
        if L["li"] in (4, 5): switch(mix, L["t1"] - 0.8, 0.1)
        if L["li"] == 6: splash(mix, L["t0"] + 0.4, 0.2)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k, st in enumerate(COUNT_C): splash(mix, T + st, 0.12); plop(mix, T + st + 0.7, 0.2); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
CAST1, BITE1, REEL1, YANK1, LAND1 = 1.6, 5.0, 5.6, 7.0, 8.0
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + BITE1, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    swish(mix, T + CAST1, 0.3); plop(mix, T + CAST1 + 0.7, 0.3)
    for k in range(3): blub(mix, T + BITE1 + 0.1 * k, 1, 0.1)
    ST.bed(mix, T + BITE1, T + YANK1, "chase", 0.32); reel(mix, T + REEL1, T + YANK1, 0.06)
    splash(mix, T + YANK1, 0.4); mix.add(T + YANK1 + 0.1, S.whistle_slide(400, 1200, 0.8, 0.1))
    bonk(mix, T + LAND1, 0.6); mix.add(T + LAND1 + 0.2, whoa(), 0.8, mouth="papa")
    ST.bed(mix, T + LAND1 + 1.0, T + 21, "happy", 0.3, 112); mix.add(T + 12.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(6): mix.pop(T + 13.0 + 0.35 * k, 0.05)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
LEAN2, FALL2, UP2 = 1.6, 4.0, 7.4
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + FALL2, "sneaky", 0.3, 104); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(4): mix.tone(T + LEAN2 + 0.5 * k, 300 + 30 * k, 0.12, 0.06, "wood")
    mix.add(T + FALL2 - 0.3, S.whistle_slide(900, 300, 0.4, 0.1)); mix.add(T + FALL2 - 0.2, whoa(4), 0.8, mouth="papa")
    splash(mix, T + FALL2 + 0.2, 0.7); blub(mix, T + FALL2 + 1.4, 6, 0.12)
    mix.pop(T + UP2, 0.6); mix.boing(T + UP2 + 0.05, 0.4); splash(mix, T + UP2, 0.3)
    ST.bed(mix, T + UP2 + 0.8, T + 21, "happy", 0.3, 112); mix.add(T + 11.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(5): mix.pop(T + 14.0 + 0.4 * k, 0.05)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    swish(mix, T + 1.6, 0.25); plop(mix, T + 2.4, 0.3); reel(mix, T + 9.6, T + 12.4, 0.06)
    chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
FRX = [1000, 1300, 1600]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); plop(mix, T + 2.0, 0.4)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    blub(mix, T + 10.4, 3, 0.1); mix.pop(T + 11.8, 0.5); splash(mix, T + 11.8, 0.2); chimes(mix, T + 12.0, 0.12)
    mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + TUG_U, "happy", 0.34, 116); S.banner_sfx(mix, T + 0.1, 0.5)
    swish(mix, T + CAST3_U, 0.4); plop(mix, T + CAST3_U + 0.8, 0.3)
    for k in range(3): mix.tone(T + 2.0 + 0.4 * k, 600, 0.08, 0.06, "toy")
    mix.tone(T + TUG_U, 110, 0.4, 0.25, "bass"); S.hit(mix, T + TUG_U, 0.5); mix.add(T + TUG_U + 0.1, whoa(), 0.8, mouth="papa")
    reel(mix, T + TUG_U, T + FLY_U, 0.1); mix.add(T + FLY_U, S.whistle_slide(300, 1500, 0.6, 0.14)); splash(mix, T + SKI_U, 0.6)
    ST.bed(mix, T + SKI_U, T + STOP_U, "chase", 0.4)
    mix.add(T + SKI_U, S.whoosh(STOP_U - SKI_U, 0.1, False, seed=9))
    for j in JUMPS: splash(mix, T + j, 0.35); mix.boing(T + j + 0.1, 0.3); splash(mix, T + j + 1.0, 0.25)
    mix.add(T + 8.0, whoa(6), 0.7, mouth="papa")
    mix.pop(T + STOP_U, 0.6); S.hit(mix, T + STOP_U, 0.4)
    for k in range(3): splash(mix, T + SKIP_U + 0.45 * k, 0.25); mix.boing(T + SKIP_U + 0.45 * k, 0.25)
    mix.thud(T + FLOP_U, 0.5); mix.pop(T + FLOP_U + 0.3, 0.4); chimes(mix, T + FLOP_U + 0.4, 0.12)
    ST.bed(mix, T + FLOP_U + 0.6, T + 22, "happy", 0.3, 116); mix.add(T + 15.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    plop(mix, T + 19.6, 0.3); blub(mix, T + 20.0, 3, 0.08)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
HOLE4, SINK4 = 2.6, 7.0
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + HOLE4, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(4): mix.tone(T + 0.6 + 0.5 * k, 220, 0.1, 0.06, "wood"); splash(mix, T + 0.8 + 0.5 * k, 0.06)
    for k in range(4): mix.add(T + HOLE4 + 1.1 * k, S.whistle_slide(1300, 700, 0.5, 0.1)); mix.pop(T + HOLE4 + 1.1 * k, 0.3)
    ST.bed(mix, T + HOLE4, T + SINK4 + 3.0, "sneaky", 0.34, 100); mix.riser(T + SINK4 - 1.0, 3.0, 0.1)
    for k in range(10): mix.pop(T + SINK4 + 0.3 * k, 0.08); mix.tone(T + SINK4 + 0.3 * k, 700 - 40 * k, 0.08, 0.05, "pluck")
    mix.boing(T + 11.4, 0.4); ST.bed(mix, T + SINK4 + 3.0, T + 19, "happy", 0.3, 112); mix.add(T + 12.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(6): mix.tone(T + 13.0 + 0.5 * k, 220, 0.1, 0.05, "wood")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("a GENTLE cast", 1.0, 3.0), ("sit QUIET", 3.6, 5.0), ("WAIT and watch", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100); switch(mix, T + 0.2, 0.1)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    swish(mix, T + 1.4, 0.12); plop(mix, T + 2.2, 0.2); blink(mix, T + 18.6, 0.12)
GL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): GL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["cammy"] * 2 + ["all"] * 6, chords=("C", "G", "F", "C"))
    for k, ht in enumerate(GL_T): plop(mix, ht, 0.12); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPC_U, SWIM_U = 3.0, 4.2
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + SWIM_U, "happy", 0.32, 112); quack(mix, T + 0.6, 0.4); quack(mix, T + 1.0, 0.3, 3)
    mix.boing(T + HOPC_U, 0.5); plop(mix, T + HOPC_U + 0.9, 0.3)
    quack(mix, T + SWIM_U, 0.5, 5); mix.add(T + SWIM_U, S.whistle_slide(300, 900, 0.8, 0.1))
    ST.bed(mix, T + SWIM_U + 0.4, T + 17, "chase", 0.34); switch(mix, T + 14.0, 0.2)
POOL_U, BR_U, SPR_U, MAIL_U = 8.0, 17.0, 26.0, 32.0
WX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (WX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    for k in range(int(47 / 3.0)): quack(mix, T + 1.0 + 3.0 * k, 0.12, k)
    bu = POOL_U + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = BR_U + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25)); mix.tone(T + gu + 0.1, 700, 0.1, 0.1, "wood")
    tu = SPR_U + PAPA_LAG; splash(mix, T + tu, 0.5); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = MAIL_U + PAPA_LAG; mix.add(T + su, S.whoosh(0.8, 0.3, False, seed=3)); bonk(mix, T + su + 0.3, 0.5)
    switch(mix, T + 39.6, 0.2); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); chimes(mix, T + 11.2); mix.riser(T + 12.0, 2.5, 0.12)
YELLOW_U, TURN_U, ARRIVE_U, HOPF_U = 1.6, 4.6, 8.0, 9.0
@a
def A_land(mix, T):
    ST.bed(mix, T, T + YELLOW_U, "sneaky", 0.34, 104); switch(mix, T + YELLOW_U, 0.3)
    quack(mix, T + 3.0, 0.5, 2); quack(mix, T + 3.5, 0.5, 6); quack(mix, T + TURN_U, 0.4, 8); quack(mix, T + TURN_U + 0.4, 0.4, 9)
    ST.bed(mix, T + TURN_U, T + ARRIVE_U, "happy", 0.32, 112)
    mix.boing(T + HOPF_U, 0.5); mix.pop(T + HOPF_U + 0.7, 0.5); chimes(mix, T + HOPF_U + 0.8, 0.14)
    ST.bed(mix, T + ARRIVE_U, T + 18, "happy", 0.3, 116); mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
    for k in range(3): quack(mix, T + 13.0 + 0.4 * k, 0.2, 11 + k)
BITEF_U, DEX_U = 6.4, 10.4
@a
def A_final(mix, T):
    ST.bed(mix, T, T + DEX_U, "calm", 0.32, 100)
    swish(mix, T + 1.0, 0.15); plop(mix, T + 1.8, 0.25)
    for k in range(3): mix.tone(T + 4.0 + 0.5 * k, 1200, 0.05, 0.03, "glock")
    blub(mix, T + BITEF_U, 3, 0.1); mix.pop(T + BITEF_U + 0.8, 0.4); chimes(mix, T + BITEF_U + 0.9, 0.12)
    S.dex_stomp_sfx(mix, T + DEX_U - 0.6, 0.1, 3); S.dex_rawr_sfx(mix, T + 11.4, 0.2, 1)
    ST.bed(mix, T + DEX_U + 0.4, T + 19, "happy", 0.34, 116)
    plop(mix, T + 16.4, 0.3); mix.add(T + 14.4, B.word_yay(), 1.0, mouth="kid"); mix.add(T + 17.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(7): blub(mix, T + 2 * k + 0.5, 2, 0.05)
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
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=False); k.update(kw)
    return sc.actor("cammy", "cammy", x, feet, CS, **k)
def cast(sc, papa=True, kid=True, frog=True, star=True, cammy=None):
    t = sc.t; br = math.sin(t * 2.2)
    if cammy is None: cammy = sc.te >= TL["meet"] + REVEAL_U
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 520 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if cammy: cam_at(sc, CX, FL, z=3, arm=30 + 8 * br)
def hand(px, feet=FL, s=PS): return px + 230 * s / 0.74, B.head_y(s, feet) + 250 * s / 0.74
def papa_rod(sc, px, tip=(380, -330), bob=None, bend=0.0, reel_=0.0, feet=FL, where="over"):
    hx, hy = hand(px, feet); tx, ty = hx + tip[0], hy + tip[1]
    f = lambda img, d: rod_line(d, hx, hy, tx, ty, *(bob if bob else (None, None)), bend=bend, reel=reel_)
    (sc.over if where == "over" else sc.mid).append(f)
    return tx, ty
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def lake_life(sc):
    t = sc.t
    def f(img, d):
        for k, (x, y) in enumerate(((1250, 700), (820, 640), (1550, 780))): ripples(d, x + 30 * math.sin(t * 0.3 + k), y, t + k, 2, 90)
    sc.back.append(f)

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, cammy=False); Kd = sc.A["kid"]; P = sc.A["papa"]; lake_life(sc)
    if u < 3.4: Kd.update(arm=170, arm_l=-170, laugh=u > 0.8, feet=hop(u, 6, 30))
    if 3.6 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True)
    if 6.4 < u < 9.0: Kd.update(arm=170, arm_l=-60, mouth=0.8)
    if u > 9.2: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    if u < 9.2: papa_rod(sc, PX, (300, -380))
    dx = 2000 - 260 * u
    if -300 < dx < 2200: sc.back.append(lambda img, d: [mduck(d, dx + 150 * k, 700 + 10 * k, 0.6 - 0.15 * (k > 0), True, t + k) for k in range(3)])
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 210, "Fishing Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)
    if 6.6 < u < 7.4: sc.word("ROD!", 1210, 520, 100, BLUE, u - 6.6)
    if 7.4 < u < 8.2: sc.word("BUCKET!", 1500, 520, 100, ORANGE, u - 7.4)
    if 8.2 < u < 9.0: sc.word("LAKE!", 1100, 420, 100, TEAL, u - 8.2)

@v
def V_sub(sc): cast(sc, cammy=False); lake_life(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0:
            d.line([(cx - 36, cy + 44), (cx + 10, cy - 30), (cx + 34, cy - 44)], fill=OUTL, width=9, joint="curve"); d.line([(cx + 34, cy - 44), (cx + 34, cy + 20)], fill=OUTL, width=2)
            d.ellipse([cx - 30, cy + 14, cx - 6, cy + 38], fill=(200, 200, 210), outline=OUTL, width=3); d.chord([cx + 24, cy + 12, cx + 44, cy + 32], 180, 360, fill=RED)
        elif k == 1: d.arc([cx - 40, cy - 40, cx + 40, cy + 40], 200, 340, fill=OUTL, width=6); d.polygon([(cx + 30, cy - 40), (cx + 46, cy - 26), (cx + 26, cy - 22)], fill=OUTL)
        elif k == 2: B.big_text(d, (cx, cy), "zzz", 34, PURP, 1.0)
        elif k == 3:
            d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=(200, 200, 210), outline=OUTL, width=4); d.line([(cx, cy), (cx + 20, cy - 14)], fill=OUTL, width=5)
        else: fish(d, cx, cy, 0.4)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        B.big_text(d, (cx, cy + 100), ["ROD", "CAST", "WAIT", "REEL", "FISH!"][k], 36, BLUE if k < 4 else ORANGE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, cammy=False); lake_life(sc)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1360, 330, 1000, 330, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=230)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1360, 600), "= A LITTLE FISH!", 80, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

BUSHX = 1500
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, cammy=False); P = sc.A["papa"]; Kd = sc.A["kid"]; lake_life(sc)
    sc.back.append(lambda img, d: bush(d, BUSHX + 40, FL + 20, 1.1))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -10), brows=1 if u < REVEAL_U + 1 else 0)
    if u < REVEAL_U:
        bl = any(st < u < st + 0.18 or st + 0.36 < u < st + 0.54 for st in (0.3, 2.2, 4.4))
        cam_at(sc, BUSHX, FL - 20, fade=1.0, col=(70, 165, 75), blink=bl, look=(-30 + 30 * math.sin(u * 2), 0), arm=20, arm_l=-20, z=5)
        if u > 0.6: Kd.update(arm=170, arm_l=-60, mouth=0.8 if u < 2.0 else None)
        if Kd.get("mouth") is None: Kd.pop("mouth", None)
        if 0.3 < u < 1.8: sc.word("BLINK-BLINK!", BUSHX, 420, 100, VIO, u - 0.3)
        if 3.0 < u < 5.0: P.update(arm=170, arm_l=-60, mouth=0.8, brows=1)
        if 5.2 < u < 6.8: sc.word("WHO'S THAT?!", 960, 250, 140, ORANGE, u - 5.2)
    else:
        q = u - REVEAL_U
        if q < 1.6:
            k = clamp(q / 1.4); fade = 1 - k
            cam_at(sc, BUSHX, FL - 20 * (1 - k), fade=fade, shimmer=1.0 - k * 0.3 if q < 1.2 else 0.0, col=(70, 165, 75) if q < 0.3 else None, arm=170, arm_l=-170, shock=True, z=5)
            sc.over.append(lambda img, d: [B.star(d, BUSHX + 220 * math.cos(j * 1.25 + q * 4), FL - 260 + 160 * math.sin(j * 1.25 + q * 4), 26, RC[j % 6]) for j in range(6)])
            sc.word("COLOR SWITCH!", 960, 250, 130, VIO, q)
        else:
            # after the reveal: switching green -> yellow -> blue -> violet
            cols = [(80, 190, 90), (255, 200, 50), (70, 140, 235), None]
            ci = 3 if u < 12.8 or u > 14.6 else int((u - 12.8) / 0.6)
            cam_at(sc, BUSHX - 100, FL, col=cols[ci], laugh=8.6 < u < 10.2 or u > 15.0, arm=160 if u < 9.0 else 95, arm_l=-60, wink=10.2 < u < 11.0, z=6)
            if 1.6 < q < 3.6: sc.word("SURPRISE!", 640, 250, 130, PINK, q - 1.6)
            if 9.0 < u < 12.6: sc.ui.append(lambda img, d: ST.name_card(d, 1380, 200, "CAMMY", "the Chameleon!", u - 9.0, VIO))
            if 12.8 < u < 14.6: sc.word(["GREEN!", "YELLOW!", "BLUE!"][min(2, ci)], 1050, 420, 100, [GREEN, ORANGE, BLUE][min(2, ci)], (u - 12.8) % 0.6)
            if 9.2 < u < 11.0: P.update(laugh=True); Kd.update(laugh=True)
            if u > 15.0: cheer(sc, "kid", u); P.update(laugh=True, arm=150, arm_l=-150)

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2); lake_life(sc)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 320), ("papa", 700)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    C = sc.A["cammy"]; C.update(x=1560, laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30, run=0.5)
    sc.A["frog"].update(x=480, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li in (4, 5): C.update(shimmer=1.0)
    if li in (2, 3, 6, 7):
        for k in range(3):
            q = (ph * 0.25 + k / 3) % 1.0
            sc.back.append(lambda img, d, q=q, k=k: fish(d, *arc((900 + 300 * k, 760), (1050 + 300 * k, 760), q, 220), 0.5, RC[k + 2], (q - 0.5) * 1.4))

@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); C = sc.A["cammy"]; lake_life(sc)
    sc.A["papa"].update(x=560, look=(30, -10)); sc.A["kid"].update(x=240, look=(30, -10)); C.update(x=1640, arm=95, arm_l=-95, mirror=True)
    n = sum(1 for st in COUNT_C if u >= st + 0.5)
    def fishes(img, d):
        for k, st in enumerate(COUNT_C):
            q = (u - st) / 1.0; x0 = 820 + 170 * k
            if 0 <= q < 1:
                fx, fy = arc((x0, 760), (x0 + 120, 760), q, 260); fish(d, fx, fy, 0.55, RC[k], (q - 0.5) * 1.6)
                if q < 0.25: big_splash(d, x0, 780, q * 2, 90)
                if q > 0.8: big_splash(d, x0 + 120, 780, (q - 0.8) * 2.5, 70)
    sc.back.append(fishes)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), 820 + 170 * k + 60, 430, 110, VIO, u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    def ui(img, d):
        for k in range(5):
            x = 100 + k * 110
            d.ellipse([x - 40, 60, x + 40, 140], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: fish(d, x, 100, 0.3, RC[k])
        if u > 8.6: B.big_text(d, (W / 2, 240), "5 fish!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        C.update(laugh=True, shimmer=1.0 if 9.4 < u < 10.4 else 0.0)

# ---------------- TRY 1: reel SO hard -> BOOT PAPA ----------------
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["cammy"]; lake_life(sc)
    badge_ui(sc, 1, "THE BIG CAST!", BLUE, None if u < 19.0 else False)
    Kd.update(x=230); sc.A["frog"].update(x=400); C.update(x=1640, mirror=True, look=(-30, 0))
    px = 760; P.update(x=px)
    BOBX = 1240
    if u < CAST1:
        P.update(arm=150, arm_l=-40, laugh=True, look=(40, -10))
        papa_rod(sc, px, (-120, -420))
    elif u < BITE1:
        q = u - CAST1
        if q < 0.7: bx, by = arc(hand(px), (BOBX, 760), q / 0.7, 300); papa_rod(sc, px, (380, -300), (bx, by))
        else: papa_rod(sc, px, (380, -300), (BOBX, 760 + 5 * math.sin(u * 3)))
        if q < 1.0: sc.word("SWISH!", 1100, 350, 110, BLUE, q)
        P.update(arm=95, arm_l=-60, look=(40, 10))
        if u > 3.0: sc.A["kid"].update(look=(40, 0))
    elif u < YANK1:
        q = u - BITE1; dip = 18 * abs(math.sin(q * 12))
        bend = clamp((u - REEL1) / 0.6) if u > REEL1 else 0.3
        papa_rod(sc, px, (380 - 120 * bend, -300 + 160 * bend), (BOBX, 770 + dip), bend, u * 4)
        P.update(arm=95, arm_l=-60, brows=1, mouth=0.6, tilt=-6 * bend, x=px - 30 * bend)
        if q < 1.0: sc.word("BLUB!", BOBX, 600, 100, TEAL, q)
        if u > REEL1: sc.word("REEL, REEL!", 1150, 330, 110, ORANGE, u - REEL1)
        Kd.update(arm=170, arm_l=-60, mouth=0.8 if q < 1.2 else None)
        if Kd.get("mouth") is None: Kd.pop("mouth", None)
    else:
        q = u - YANK1; hy0 = B.head_y(PS, FL) - 175 * PS
        if q < 1.0:
            papa_rod(sc, px, (200, -440), None, 0.0)
            bx, by = arc((BOBX, 760), (px - 10, hy0 + 40), q, 520)
            sc.over.append(lambda img, d: boot(d, bx, by, 1.15, q * 6))
            if q < 0.6: sc.over.append(lambda img, d: big_splash(d, BOBX, 790, q / 0.6, 160))
            P.update(arm=170, arm_l=-170, look=(30, -40), brows=1, mouth=0.9, tilt=-8)
            if q < 1.0: sc.word("YANK!", 1200, 330, 130, RED, q)
        else:
            sc.boothat = u < 20.4
            r = q - 1.0
            if r < 1.0: sc.word("BONK!", px, 250, 150, ORANGE, r); sc.shake = 8 * (1 - r)
            if r < 0.8: sc.over.append(lambda img, d: ST.dizzy(d, px, B.head_y(PS, FL) - 260, t, 110, 4))
            if 1.6 < r < 4.6: sc.word("BOOT PAPA!", 1250, 250, 130, BOOT, r - 1.6)
            P.update(brows=1 if r < 3 else 0, arm=60 + 10 * math.sin(r * 5), arm_l=-60, laugh=u > 18.2, tilt=5 * math.sin(r * 3))
            if r > 2.4: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
            if r > 2.0: C.update(laugh=True)
            if u > 18.2: P.update(arm=150, arm_l=-60)
            if 4.0 < r < 9.0: sc.back.append(lambda img, d: fish(d, BOBX + 60, 740 - 20 * abs(math.sin(r * 4)), 0.6, (255, 180, 60), 0.2 * math.sin(r * 8), True, 0.9 if int(r * 3) % 2 else 0.2))
            if 4.4 < r < 6.4: sc.word("HA HA!", BOBX + 60, 600, 80, TEAL, r - 4.4)

# ---------------- TRY 2: lean over the water... SPLASH -> LILY PAPA ----------------
SPX = 1250
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["cammy"]; lake_life(sc)
    badge_ui(sc, 2, "LOOK CLOSER!", TEAL, None if u < 19.0 else False)
    Kd.update(x=230); sc.A["frog"].update(x=400); C.update(x=1700, mirror=True, look=(-30, 0))
    sc.back.append(lambda img, d: fish(d, SPX + 40 + 60 * math.sin(t), 800, 0.5, (255, 120, 150), 0.0, int(t) % 4 < 2))
    if u < FALL2:
        lean = clamp((u - LEAN2) / 1.6) if u > LEAN2 else 0.0
        P.update(x=900 + 150 * lean, tilt=-22 * lean - (8 * math.sin(u * 14) if u > FALL2 - 1.0 else 0), arm=95, arm_l=-95, look=(40, 40), brows=1 if lean > 0.5 else 0, mouth=0.4 if lean > 0.5 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        if u < LEAN2: P.update(arm=150, arm_l=-40, laugh=True)
        if 1.8 < u < 3.6: sc.word("LEAN... LEAN...", 1250, 330, 90, TEAL, u - 1.8)
        if u > 3.0: Kd.update(arm=170, arm_l=-60, brows=1)
        if u > FALL2 - 1.0: sc.word("WOBBLE!", 1300, 420, 100, ORANGE, u - FALL2 + 1.0)
    elif u < UP2:
        q = u - FALL2
        if q < 0.4: fx, fy = arc((1050, FL), (SPX, 900), q / 0.4, 200); P.update(x=fx, feet=fy, tilt=-60 * q / 0.4, arm=170, arm_l=-170, mouth=0.9, noshadow=True)
        else: P.update(nodraw=True)
        sc.over.append(lambda img, d: big_splash(d, SPX, 840, clamp((q - 0.2) / 1.2), 260))
        if 0.2 < q < 1.4: sc.word("SPLASH!", SPX, 330, 160, BLUE, q - 0.2); sc.shake = 10 * (1 - (q - 0.2) / 1.2)
        if q > 1.4:
            sc.back.append(lambda img, d: [d.ellipse([SPX - 60 + 40 * k - 10, 820 - ((q * 160 + 60 * k) % 160) - 10, SPX - 60 + 40 * k + 10, 820 - ((q * 160 + 60 * k) % 160) + 10], outline=FOAM, width=4) for k in range(4)])
            if q < 3.0: sc.word("BLUB BLUB...", SPX, 560, 90, TEAL, q - 1.4)
        Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9); C.update(shock=True)
    else:
        q = u - UP2; rise = ease(clamp(q / 0.4))
        feet = 1200 - 240 * rise
        P.update(x=SPX, feet=feet, arm=170 if q < 2 else 95, arm_l=-170 if q < 2 else -60, mouth=0.9 if q < 1.4 else None, brows=1 if q < 3 else 0, laugh=q > 9.0, z=1, noshadow=True)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.lily = True
        sc.mid.append(lambda img, d: water_patch(img, SPX - 330, SPX + 330, 800, t))
        sc.over.append(lambda img, d: drips(d, SPX, B.head_y(PS, feet) - 120, t, 7, 320))
        if q < 1.0: sc.word("POP!", SPX, 260, 140, PINK, q)
        if 2.0 < q < 5.0: sc.word("LILY PAPA!", 1250, 250, 130, LILY, q - 2.0)
        if q > 1.4: cheer(sc, "kid", u) if q < 3.4 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 3.6: C.update(laugh=True)
        if q > 10.0:
            sc.frog_on = None

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); C = sc.A["cammy"]; C.update(x=1640, mirror=True); lake_life(sc)
    P = sc.A["papa"]; P.update(x=760)
    st = 0 if u < 1.4 else (1 if u < 5.4 else (2 if u < 9.4 else 3))
    if st == 0: papa_rod(sc, 760, (-100, -420))
    elif st == 1: papa_rod(sc, 760, (380, -300), (1300, 770))
    elif st == 2: papa_rod(sc, 760, (380, -300), (1300, 770 + 4 * math.sin(u * 3)))
    else:
        bend = 0.6 + 0.2 * math.sin(u * 8); papa_rod(sc, 760, (300, -200), (1300 - 300 * clamp((u - 9.4) / 3), 780), bend, u * 5)
        if u > 12.0: sc.over.append(lambda img, d: fish(d, 1000, 660 - 30 * abs(math.sin(u * 6)), 0.5, (255, 200, 60), 0.3 * math.sin(u * 10)))
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "CAST!", 160, BLUE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "WAIT... SHHH!", 140, PURP, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "REEL!", 170, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "FISH WITH US!", u + 0.6, VIO, y=300))
    for nm in ("kid", "papa", "cammy"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: a_.update(arm=170 - 80 * clamp((u % 1.0) / 0.4), arm_l=-60)
        if 5.4 < u < 8.4: a_.update(arm=30, arm_l=-30, blink=True, laugh=False)
        if 9.4 < u < 13.4: a_.update(arm=95 + 30 * math.sin(u * 12), arm_l=-95 - 30 * math.sin(u * 12), laugh=True, feet=hop(u, 5, 20))

# ---------------- which lily pad is Froggy under? ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; C = sc.A["cammy"]; lake_life(sc)
    sc.A["papa"].update(x=560, look=(40, -20)); C.update(x=1790, look=(-30, -10), mirror=True); sc.A["kid"].update(x=230, look=(40, -20))
    wig = 10.4 < u < 11.0
    pop1 = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0
    sh = 4.0 < u < 7.0
    def pads(img, d):
        for i, x in enumerate(FRX):
            xx = x + (60 * math.sin(u * 5 + i * 2) if sh else 0); yy = 800 - (14 * abs(math.sin(t * 20)) if (wig and i == 0) else 0) - (40 * pop1 if i == 1 else 0)
            lily(d, xx, yy, 1.25, i != 1 or pop1 < 0.5)
    sc.back.append(pads)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (FRX[1], 800), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=FRX[1], feet=760 - 150 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=8, noshadow=True)
        sc.word("SURPRISE!", FRX[1], 430, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, FRX[1], 600, u - 11.6, 26, seed=4))
    if sh: sc.word("SWISH, SWISH!", 1300, 330, 100, TEAL, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Which one is Froggy?", 110, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, FRX[i], 640, 90, [RED, BLUE, ORANGE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", FRX[0], 560, 90, PINK, u - 10.4)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the GIANT fish -> SKI PAPA (hook) ----------------
GFX = 1260
def ski_x(u): return 880 + 120 * math.sin((u - SKI_U) * 0.9)
def gfish_xy(u):
    """the giant fish: under water between jumps, arcing out at JUMPS."""
    px = ski_x(u)
    for j in JUMPS:
        if j <= u < j + 1.0: q = u - j; return arc((px + 420, 790), (px + 640, 790), q, 330), (q - 0.5) * 1.5, True
    return (px + 520, 800), 0.0, False
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["cammy"]; lake_life(sc)
    badge_ui(sc, 3, "THE BIGGEST FISH!", ORANGE, None if u < 20.0 else False)
    Kd.update(x=220, look=(30, -10)); sc.A["frog"].update(x=400); C.update(x=1740, mirror=True, look=(-30, -10))
    hy = B.head_y(PS, FL)
    if u < TUG_U:
        px = 760; P.update(x=px)
        if u < CAST3_U: papa_rod(sc, px, (-120, -420)); P.update(arm=150, arm_l=-40, laugh=True)
        else:
            q = u - CAST3_U
            if q < 0.8: bx, by = arc(hand(px), (GFX, 780), q / 0.8, 360); papa_rod(sc, px, (380, -300), (bx, by))
            else: papa_rod(sc, px, (380, -300), (GFX, 780 + 8 * math.sin(u * 6)))
            P.update(arm=95, arm_l=-60, look=(40, 10))
            if 1.6 < u < 3.2: sc.word("WIGGLE...", GFX, 560, 90, TEAL, u - 1.6); sc.back.append(lambda img, d: d.ellipse([GFX + 60 - 120, 790, GFX + 60 + 140, 860], fill=(70, 120, 190)))
    elif u < SKI_U:
        q = u - TUG_U
        if u < FLY_U:
            px = 760 + 220 * ease(q); P.update(x=px, tilt=-25, arm=170, arm_l=-170, mouth=1.0, brows=1, run=1.0)
            papa_rod(sc, px, (380, -150), (GFX + 60, 800), 1.0, u * 8)
            if q < 1.0: sc.word("GULP!", GFX, 500, 140, ORANGE, q); sc.shake = 8
            Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9); C.update(shock=True)
        else:
            r = (u - FLY_U) / (SKI_U - FLY_U); fx, fy = arc((980, FL), (ski_x(SKI_U), 845), r, 220)
            P.update(x=fx, feet=fy, tilt=-15, arm=170, arm_l=-170, mouth=1.0, noshadow=True)
            papa_rod(sc, fx, (380, -100), (GFX + 400, 800), 1.0)
            sc.word("ZOOM!", 1350, 330, 150, RED, u - FLY_U)
    elif u < STOP_U:
        px = ski_x(u); P.update(x=px, feet=845 + 8 * math.sin(u * 9), tilt=-14 + 4 * math.sin(u * 5), arm=95 + 15 * math.sin(u * 7), arm_l=-60, mouth=1.0 if u < 8.6 else None, laugh=u > 8.6, brows=1 if u < 8.6 else 0, noshadow=True, z=2)
        if P.get("mouth") is None: P.pop("mouth", None)
        (gx_, gy_), grot, up = gfish_xy(u)
        papa_rod(sc, px, (360, -160), (gx_ - 60, gy_ + 10), 1.0)
        sc.mid.append(lambda img, d: water_patch(img, px - 230, px + 230, 830, t))
        sc.mid.append(lambda img, d: (d.rounded_rectangle([px - 150, 828, px - 20, 848], radius=10, fill=(255, 200, 60), outline=OUTL, width=4), d.rounded_rectangle([px + 20, 822, px + 150, 842], radius=10, fill=(255, 200, 60), outline=OUTL, width=4)))
        sc.over.append(lambda img, d: spray(d, px - 120, 830, t, -1, 16))
        sc.back.append(lambda img, d: [d.arc([px - 300 - 200 * k - ((t * 600) % 200), 806 + 20 * k, px - 100 - 200 * k - ((t * 600) % 200), 840 + 20 * k], 200, 340, fill=FOAM, width=6) for k in range(3)])
        def gf(img, d):
            if up: fish(d, gx_, gy_, 1.6, (255, 150, 40), grot, False, 0.8, False)
            else: d.ellipse([gx_ - 160, gy_ - 20, gx_ + 160, gy_ + 30], fill=(70, 120, 190)); d.polygon([(gx_ - 10, gy_ - 10), (gx_ + 30, gy_ - 90), (gx_ + 70, gy_ - 10)], fill=(70, 130, 235), outline=OUTL)
        (sc.over if up else sc.back).append(gf)
        for j in JUMPS:
            if j < u < j + 0.5: sc.over.append(lambda img, d, j=j: big_splash(d, ski_x(j) + 420, 800, (u - j) * 2, 150))
        if not sc.hook and SKI_U < u < SKI_U + 2.6: sc.word("SKI PAPA!", 1250, 250, 140, ORANGE, u - SKI_U)
        if 8.6 < u < 10.6: sc.word("WHEEE!", 600, 300, 120, BLUE, u - 8.6)
        cheer(sc, "kid", u) if u > SKI_U + 1.0 else None
        C.update(x=1880, laugh=u > SKI_U + 1.4, arm=170, arm_l=-170)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, px - 330, 620, -1, 4, 160))
    elif u < FLOP_U:
        q = u - STOP_U
        if q < 0.4: sc.over.append(lambda img, d: fish(d, ski_x(STOP_U) + 560, 700 - 260 * q, 1.6, (255, 150, 40), -0.6, False, 0.0, True)); sc.word("BYE!", 1500, 360, 120, ORANGE, q)
        if u < SKIP_U: P.update(x=ski_x(STOP_U), feet=845, tilt=10, arm=170, arm_l=-170, mouth=1.0, noshadow=True)
        else:
            r = u - SKIP_U; k_ = int(r / 0.45); f_ = (r % 0.45) / 0.45
            x0 = ski_x(STOP_U) - 120 * k_; x1 = x0 - 120
            if k_ < 3:
                fx, fy = arc((x0, 845), (x1, 845), f_, 140 - 30 * k_); P.update(x=fx, feet=fy, rot=-360 * f_ if k_ == 2 else 0.0, cy=fy - 280, arm=170, arm_l=-170, mouth=1.0, noshadow=True)
                if f_ < 0.3: sc.over.append(lambda img, d, x0=x0: big_splash(d, x0, 850, f_ * 2, 120))
                sc.word("SKIP!", x0, 330 + 40 * k_, 100, BLUE, f_)
            else:
                fx, fy = arc((x0, 845), (900, FL), clamp((r - 1.35) / 0.25), 200); P.update(x=fx, feet=fy, arm=170, arm_l=-170, mouth=1.0, noshadow=True)
        Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
    else:
        q = u - FLOP_U; P.update(x=900, feet=FL, arm=150, arm_l=-150, laugh=q > 1.6, tilt=6 * math.sin(q * 3), z=3)
        sc.fishhat = u < 19.6
        if q < 1.0: sc.word("FLOP!", 900, 260, 140, PURP, q); sc.shake = 6 * (1 - q)
        if 1.0 < q < 4.0: sc.word("FISH HAT PAPA!", 1250, 250, 110, ORANGE, q - 1.0)
        if q > 1.0: cheer(sc, "kid", u) if q < 4 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 2.0: C.update(laugh=True)
        if u > 19.6:
            r = u - 19.6; fx, fy = arc((900, B.head_y(PS, FL) - 240), (1250, 820), clamp(r / 0.7), 260)
            if r < 0.8: sc.over.append(lambda img, d: fish(d, fx, fy, 0.85, (255, 200, 60), r * 3))
            if 0.7 < r < 1.6: sc.over.append(lambda img, d: big_splash(d, 1250, 830, (r - 0.7) / 0.9, 80))

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]; lake_life(sc)
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 300))

# ---------------- TRY 4: the leaky rowboat -> SINKING PAPA ----------------
BTX = 1200; BTB = 870
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["cammy"]; F = sc.A["frog"]; lake_life(sc)
    badge_ui(sc, 4, "THE ROWBOAT!", RED, None if u < 17.0 else False)
    Kd.update(x=240, look=(40, -10)); F.update(x=420); C.update(x=1780, mirror=True, look=(-30, -10))
    sink = clamp((u - SINK4) / 3.0) * 250 if u > SINK4 else 0.0
    bx = BTX + 30 * math.sin(u * 1.2); bb = BTB + sink + 6 * math.sin(u * 2)
    pfeet = bb - 40
    P.update(x=bx, feet=pfeet, s=0.66, noshadow=True, z=1, mirror=True, look=(-20, 10))
    sc.back.append(lambda img, d: boat(d, bx, bb, 1.0, 0.0, "back"))
    sc.mid.append(lambda img, d: boat(d, bx, bb, 1.0, 0.0, "front"))
    row = math.sin(u * 3)
    sc.mid.append(lambda img, d: (oar(d, bx - 200, bb - 150, bx - 360 - 40 * row, bb - 20, 1.0), oar(d, bx + 200, bb - 150, bx + 360 + 40 * row, bb - 20, 1.0)))
    if sink > 0: sc.mid.append(lambda img, d: water_patch(img, bx - 420, bx + 420, 830, t))
    P.update(arm=95 + 40 * row, arm_l=-95 + 40 * row)
    if u < HOLE4:
        P.update(laugh=True)
        if u < 2.0: sc.word("ROW, ROW!", 1250, 330, 100, BLUE, u)
    else:
        for k in range(4):
            st = HOLE4 + 1.1 * k; q = u - st
            if 0 < q < 0.8 and u < SINK4 + 0.5:
                hx_ = bx - 80 + 60 * k; hy_ = bb - 150
                sc.over.append(lambda img, d, hx_=hx_, q=q: [d.ellipse([hx_ + 30 * j * q - 12, hy_ - 400 * q + 300 * (j / 4) * q - 12, hx_ + 30 * j * q + 12, hy_ - 400 * q + 300 * (j / 4) * q + 12], fill=(190, 225, 255), outline=(80, 150, 220), width=2) for j in range(5)])
                if k == 0: sc.word("SQUIRT!", 1450, 360, 120, BLUE, q)
                P.update(mouth=0.9, brows=1, blink=q < 0.3)
        if u < SINK4: P.update(arm=150, arm_l=-60)
        if 4.0 < u < 6.4: sc.word("BAIL! BAIL!", 1500, 300, 100, ORANGE, u - 4.0)
        if u > SINK4:
            q = u - SINK4
            if q < 3.0: sc.word("GLUG, GLUG...", 1450, 330, 100, TEAL, q)
            if 3.6 < q < 6.6: sc.word("SINKING PAPA!", 1250, 250, 120, BLUE, q - 3.6)
            P.update(arm=95 + 40 * row, arm_l=-95 + 40 * row, laugh=q > 8.0)
            if q > 4.4:
                r = q - 4.4; top = B.head_y(0.66, pfeet) - 175 * 0.66
                if r < 0.8: fx, fy = arc((420, FL), (bx, top + 20), r / 0.8, 380); F.update(x=fx, feet=fy, z=8, noshadow=True)
                else: F.update(x=bx, feet=top + 20, z=8, noshadow=True, s=0.42)
                if 0.8 < r < 2.4: sc.word("RIBBIT!", bx, 340, 100, GREEN, r - 0.8)
            if q > 2.0: cheer(sc, "kid", u) if q < 5 else Kd.update(laugh=True, arm=170, arm_l=-170)
            if q > 3.0: C.update(laugh=True)
        Kd.update(arm=170, arm_l=-60, brows=1) if u < SINK4 + 2.0 else None

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); lake_life(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760, feet=FL)
    sc.A["cammy"].update(look=(-10, 20), brows=2, x=1650, mirror=True)
    sc.A["kid"].update(brows=2, look=(20, 10), x=440, arm=120, arm_l=-30); sc.A["frog"].update(x=230)
    sc.over.append(lambda img, d: drips(d, 760, B.head_y(PS, FL) - 200, t, 5, 260))

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); C = sc.A["cammy"]; P = sc.A["papa"]; Kd = sc.A["kid"]; lake_life(sc)
    C.update(x=1500, arm=150, arm_l=-40, look=(-10, 10), mirror=True); P.update(x=700, look=(30, 10)); Kd.update(x=300)
    def steps(img, d):
        if u > 10.6: return
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 96 + k * 82; kk = pop(u - st, 0.3)
            d.rounded_rectangle([30, y - 36, 30 + 640 * kk, y + 36], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (78, y), str(k + 1), 54, ORANGE, kk); B.big_text(d, (350, y), lab, 40, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(608, y), (625, y + 18 * c), (653, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    if u < 3.6:
        q = clamp((u - 1.0) / 0.8); bx, by = arc(hand(700), (1150, 780), q, 160); papa_rod(sc, 700, (380, -300), (bx, by))
    else: papa_rod(sc, 700, (380, -300), (1150, 780 + 4 * math.sin(u * 2)))
    if 1.0 < u < 3.6: sc.word("GENTLE...", 1150, 420, 90, BLUE, u - 1.0); C.update(arm=95)
    elif 3.6 <= u < 5.4: sc.word("SHHH...", 1150, 420, 90, PURP, u - 3.6); C.update(arm=95, blink=True); [sc.A[n].update(blink=True) for n in ("kid", "papa")]
    elif 5.4 <= u < 7.4: sc.word("WAIT AND WATCH!", 1150, 420, 80, TEAL, u - 5.4); [sc.A[n].update(look=(40, 30)) for n in ("kid", "papa")]
    elif 7.4 <= u < 10.6: C.update(laugh=True, arm=170, arm_l=-170)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: C.update(laugh=True, feet=hop(u, 6, 30), shimmer=1.0)

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; lake_life(sc)
    L = K.line_at(L2, t); n = sum(1 for x in GL_T if t >= x)
    def fishes(img, d):
        for k in range(10):
            fx_ = 900 + 100 * (k % 5) + (50 if k >= 5 else 0) + 20 * math.sin(t * 2 + k); fy = 680 + (90 if k >= 5 else 0) + 10 * math.sin(t * 3 + k)
            if k < n:
                hp = max(0.0, 1 - (t - GL_T[k]) / 0.5) if t - GL_T[k] < 0.5 else 0.0
                fish(d, fx_, fy - 120 * math.sin(math.pi * hp), 0.38, RC[k % 6], 0.2 * math.sin(t * 4 + k), k % 2 == 1)
    sc.back.append(fishes)
    for nm, x in (("kid", 300), ("papa", 640)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["cammy"].update(x=1650, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, run=0.4, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20, col=[None, (80, 190, 90), (255, 200, 50), (70, 140, 235)][int(ph / 8) % 4])
    sc.A["frog"].update(x=470, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(GL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), 1100, 480, 100, [RED, BLUE, YEL, GREEN, PURP][k % 5], t - ht)
    def ui(img, d):
        for k in range(10):
            x = W / 2 - 405 + k * 90
            d.ellipse([x - 34, 60, x + 34, 128], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: fish(d, x, 94, 0.26, RC[k % 6])
    sc.ui.append(ui)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy rides away on a duck ----------------
def duck_x(u): return 1350 + (0 if u < SWIM_U else 70 * (u - SWIM_U) ** 2 + 90 * (u - SWIM_U))
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; C = sc.A["cammy"]; lake_life(sc)
    C.update(x=1050)
    x = duck_x(u) if u > 0.6 else 1350 + 500 * (1 - u / 0.6)
    if u < 2.0: cheer(sc, "kid", u)
    elif HOPC_U <= u < HOPC_U + 0.9:
        fx, fy = arc((FX, FL + 5), (x + 10, 720), (u - HOPC_U) / 0.9, 360); F.update(x=fx, feet=fy, z=6, noshadow=True)
    if x < W + 300:
        sc.mid.append(lambda img, d: mduck(d, x, 800, 1.2, False, t))
        if u > HOPC_U + 0.9: F.update(x=x - 10, feet=712 + 4 * math.sin(t * 4), z=7, noshadow=True, s=0.42)
        if SWIM_U < u: sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 200, 760, 1, 2, 100)); sc.back.append(lambda img, d: ripples(d, x - 160, 810, t, 3, 140))
    else: F.update(nodraw=True)
    if 0.4 < u < 1.8: sc.word("QUACK!", 1500, 480, 110, ORANGE, u - 0.4)
    if SWIM_U < u < SWIM_U + 1.4: sc.word("WHEEE!", 1300, 300, 130, RED, u - SWIM_U)
    if u > 5.4: P.update(arm=170, arm_l=-60, look=(40, -10), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -10), laugh=False)
    if 11.6 < u < 14.0: C.update(laugh=True, run=1.0)
    if 13.8 < u < 14.8: C.update(shimmer=1.0, laugh=False, mouth=0.8)
    if u > 14.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=520 + 1500 * ease(clamp((u - 15.4) / 2.0)))
        C.update(x=1050 + 900 * ease(clamp((u - 14.6) / 1.4)), run=1.0, mirror=True)

# ---------------- chase on the lakeside trail ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_dk(u):
    x = WX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=95 + 10 * math.sin(u * 4), arm_l=-95 - 10 * math.sin(u * 4), brows=1, look=(30, -20), tilt=10 + 3 * math.sin(u * 4), run=1.0); p.update(kw)
    return sc.actor("papa", "papa", PXC + 30 * math.sin(u * 1.3), FL - abs(math.sin(u * 5)) * 14, PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=95 + 10 * math.sin(u * 4 + 1), arm_l=-95 - 10 * math.sin(u * 4 + 1), look=(30, -20), tilt=10, run=1.0); k.update(kw)
    return sc.actor("kid", "kid", KXC + 30 * math.sin(u * 1.3 + 1), FL - abs(math.sin(u * 5 + 1)) * 14, KS, **k)
def frog_duck(sc, x, t):
    sc.back.append(lambda img, d: mduck(d, x, TRAIL_WATER + 40, 1.0, False, t))
    sc.back.append(lambda img, d: ripples(d, x - 140, TRAIL_WATER + 50, t, 3, 120))
    return sc.actor("frog", "frog", x - 10, TRAIL_WATER - 40 + 4 * math.sin(t * 4), 0.36, z=0, noshadow=True)
def net(d, x, t):
    for sx in (-1, 1): d.rectangle([x + sx * 260 - 14, 420, x + sx * 260 + 14, FL + 10], fill=(150, 100, 60), outline=OUTL, width=5)
    sag = 20 * math.sin(t * 2)
    pts = [(x - 260, 470), (x, 520 + sag), (x + 260, 470)]
    for k in range(9):
        q = k / 8; xx = x - 260 + 520 * q; yy = 470 + (50 + sag) * math.sin(math.pi * q)
        d.line([(xx, yy), (xx + 10, yy + 170)], fill=(240, 240, 240), width=4)
    for j in range(4):
        d.line([(x - 260, 500 + 45 * j), (x, 550 + sag + 45 * j), (x + 260, 500 + 45 * j)], fill=(240, 240, 240), width=4, joint="curve")
    d.line(pts, fill=(200, 150, 90), width=8, joint="curve")
    fish(d, x + 120, 640, 0.35, (255, 180, 60), 0.4)
def mud(d, x, base, w=520):
    d.ellipse([x - w / 2, base - 40, x + w / 2, base + 40], fill=(140, 100, 70), outline=OUTL, width=4)
    d.ellipse([x - w / 4, base - 22, x + w / 8, base + 2], fill=(170, 130, 95))
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    sx = chase_dk(u); frog_duck(sc, sx, t)
    P = papa_runner(sc, u); Kd = kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(POOL_U); bu = POOL_U + PAPA_LAG
    if -600 < xb < W + 600: sc.back.append(lambda img, d: log(d, xb, FL + 20, 380))
    if bu - 0.3 < u < bu + 0.9:
        q = (u - bu + 0.3) / 1.2; P.update(feet=FL - 300 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True); sc.word("HOP!", PXC, 200, 120, VIO, u - bu + 0.3)
    kq = u - bu - 0.95
    if 0 < kq < 1.2: Kd.update(feet=FL - 280 * math.sin(math.pi * kq / 1.2), noshadow=True)
    xg = at(BR_U); gu = BR_U + PAPA_LAG
    if -700 < xg < W + 700: sc.mid.append(lambda img, d: net(d, xg, t))
    if gu - 0.5 < u < gu + 0.6:
        P.update(feet=FL + 50, tilt=32, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 230, 120, RED, u - gu + 0.5)
    kd = u - gu - 0.95
    if -0.5 < kd < 0.6: Kd.update(feet=FL + 30, tilt=30)
    xw = at(SPR_U); tu = SPR_U + PAPA_LAG
    if -600 < xw < W + 600: sc.back.append(lambda img, d: mud(d, xw, FL + 20, 560))
    if tu - 0.2 < u < tu + 1.6:
        P.update(tilt=-20 * math.sin((u - tu) * 6), arm=170, arm_l=-170, mouth=0.9, feet=FL - 10)
        if u < tu + 1.0: sc.over.append(lambda img, d: splash_drops(d, PXC, FL, (u - tu + 0.2) / 1.2, 12, 300, (150, 110, 80)))
        if u < tu + 1.4: sc.word("SPLOOSH!", PXC + 330, 380, 120, BOOT, u - tu + 0.2)
    xs = at(MAIL_U); su = MAIL_U + PAPA_LAG
    if -500 < xs < W + 500: sc.mid.append(lambda img, d: cattails(d, xs + 80, FL + 30, 9, 420, t, 1.3))
    if su < u < su + 1.2:
        P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("SWISH!", PXC + 100, 260, 120, GREEN, u - su)
        if u - su < 0.6: sc.over.append(lambda img, d: ST.dizzy(d, PXC, B.head_y(PS, FL) - 200, t, 90, 4))
    if u > su + 0.4: sc.cattail = True
    cxx = PXC + 330 + 20 * math.sin(u * 2); ckw = dict(run=1.0, mirror=True, z=3)
    if 39.4 < u < 41.0:
        ckw.update(shimmer=1.0, z=7)
        sc.word("BLINK-BLINK!", 1250, 250, 100, VIO, u - 39.4)
    cam_at(sc, cxx, FL - abs(math.sin(u * 9)) * 20, **ckw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT DUCK!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    sx = min(chase_dk(min(u + 2.0, 44.0)), WX + 300); frog_duck(sc, sx, t)
    papa_runner(sc, u); kid_runner(sc, u); sc.cattail = True
    cam_at(sc, PXC + 330, FL, run=1.0, mirror=True, z=3)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0:
            d.rounded_rectangle([cx - 90 * s, cy - 50 * s, cx + 90 * s, cy + 60 * s], radius=int(20 * s), fill=WATER, outline=OUTL, width=4)
            fish(d, cx, cy + 5 * s, 0.55 * s, ORANGE)
        elif i == 1: tree(d, cx, cy + 70 * s, 0.45 * s)
        else: boot(d, cx - 20 * s, cy + 30 * s, 0.6 * s, 0.0)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "Where do fish live?", 90, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "In the water"), ("B", "In a tree"), ("C", "In a boot")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "IN THE WATER!", 110, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; lake_life(sc)
    yel = clamp((u - YELLOW_U) / 0.8) if u > YELLOW_U else 0.0
    cc = tuple(int(S.CAM_V[i] * (1 - yel) + (255, 215, 60)[i] * yel) for i in range(3))
    # the duck swims in from the right, turns at TURN_U and comes to the bank
    if u < TURN_U: dx = 2100 - 120 * u; flip = True
    elif u < ARRIVE_U: dx = 2100 - 120 * TURN_U - 400 * ease((u - TURN_U) / (ARRIVE_U - TURN_U)); flip = True
    else: dx = 2100 - 120 * TURN_U - 400 + 15 * math.sin(u); flip = True
    sc.back.append(lambda img, d: mduck(d, dx, 820, 1.2, flip, t))
    for k in range(3):
        if u > TURN_U: sc.back.append(lambda img, d, k=k: mduck(d, dx + 200 + 110 * k + 40 * math.sin(t + k), 840, 0.45, True, t + k, (255, 220, 90)))
    if u < HOPF_U: sc.actor("frog", "frog", dx - 10, 770 + 4 * math.sin(t * 4), 0.42, z=7, noshadow=True)
    else:
        q = u - HOPF_U; fx, fy = arc((dx - 10, 770), (560, FL - 120), clamp(q / 0.7), 320)
        sc.actor("frog", "frog", fx, fy if q < 0.7 else FL - 120 - 20 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45, z=8, noshadow=True)
        if q < 1.4 and q > 0.6: sc.over.append(lambda img, d: K.confetti(d, 560, FL - 300, q - 0.6, 30, seed=5))
        if 0.7 < q < 2.2: sc.word("GOT YOU!", 560, 330, 120, GREEN, q - 0.7)
    cam_at(sc, 1500, FL, col=cc, shimmer=1.0 if YELLOW_U - 0.2 < u < YELLOW_U + 0.6 else 0.0, mirror=False, arm=95 if u < 7 else 150, arm_l=-60, mouth=0.9 if 3.0 < u < 4.4 else None, laugh=u > ARRIVE_U, z=6)
    if sc.A["cammy"].get("mouth") is None: sc.A["cammy"].pop("mouth", None)
    if YELLOW_U < u < YELLOW_U + 1.4: sc.word("DUCK YELLOW!", 1450, 300, 110, ORANGE, u - YELLOW_U)
    if 3.0 < u < 4.6: sc.word("QUACK! QUACK!", 1250, 420, 100, ORANGE, u - 3.0)
    sc.actor("papa", "papa", 760, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170 if u > HOPF_U else 30, arm_l=-170 if u > HOPF_U else -30, laugh=u > 10.4, look=(30, -10))
    sc.actor("kid", "kid", 480, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=5, mirror=True, arm=150 if u > HOPF_U + 0.5 else 40, arm_l=-150 if u > HOPF_U + 0.5 else -30, laugh=u > 10.4, look=(30, -20))
    sc.cattail = u < 11.0
    sc.actor("star", "star", 300 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 900 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 1.2: sc.ui.append(lambda img, d: S.banner(d, W, "CAMMY HAS AN IDEA!", u + 0.6, VIO, y=300))

@v
def V_final(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["cammy"]; lake_life(sc)
    P.update(x=700); Kd.update(x=300); C.update(x=1440, mirror=True); sc.A["frog"].update(x=470)
    if u < BITEF_U:
        q = clamp((u - 1.0) / 0.8); bx, by = arc(hand(700), (1350, 780), q, 160) if u > 1.0 else hand(700)
        papa_rod(sc, 700, (380, -300), (bx, by) if u > 1.0 else None)
        if 3.4 < u < 6.2: [sc.A[n].update(blink=True) for n in ("kid", "papa", "cammy")]; sc.word("SHHH...", 1100, 400, 100, PURP, u - 3.4)
    elif u < DEX_U:
        q = u - BITEF_U; bend = 0.5
        if q < 1.2:
            papa_rod(sc, 700, (300, -220), (1350 - 300 * q, 790), bend, u * 4)
        else:
            papa_rod(sc, 700, (380, -360), None)
            fx, fy = hand(700)[0] + 380, hand(700)[1] - 260
            sc.over.append(lambda img, d: (d.line([(fx, fy - 60), (fx, fy - 20)], fill=(250, 250, 250), width=3), fish(d, fx, fy + 10, 0.5, (255, 200, 60), 0.1 * math.sin(u * 6), True, 0.8 if int(u * 3) % 2 else 0.1)))
        for nm in ("kid", "papa"): sc.A[nm].update(laugh=q > 1.4, arm=150 if nm == "kid" else 95, arm_l=-60)
    else:
        q = u - DEX_U
        ex = 2150 - 350 * ease(clamp(q / 1.2))
        sc.actor("dex", "dex", ex, FL, 0.36, z=5, mirror=True, run=1.0 if q < 1.2 else 0.0, roar=1.0 if 0.8 < q < 2.4 else 0.0, laugh=q > 2.4, arm=150, arm_l=-60)
        if 0.8 < q < 2.4: sc.word("TINY ROAR!", 1650, 380, 100, MINT, q - 0.8)
        for nm in ("kid", "papa"): sc.A[nm].update(arm=150, arm_l=-150, laugh=True, look=(40, 0))
        C.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 5, 20) if q > 3.0 else FL)
        if q < 5.6:
            papa_rod(sc, 700, (380, -360), None)
            fx, fy = hand(700)[0] + 380, hand(700)[1] - 240
            sc.over.append(lambda img, d: fish(d, fx, fy, 0.5, (255, 200, 60), 0.1 * math.sin(u * 6), True, 0.0, q > 3.0))
        else:
            r = q - 5.6; fx, fy = arc((hand(700)[0] + 380, hand(700)[1] - 240), (1300, 800), clamp(r / 0.8), 200)
            if r < 0.9: sc.over.append(lambda img, d: fish(d, fx, fy, 0.5, (255, 200, 60), r * 3, True))
            if 0.8 < r < 1.8: sc.over.append(lambda img, d: big_splash(d, 1300, 820, (r - 0.8), 70))
            if 0.6 < r < 2.6: sc.word("SWIM FREE!", 1300, 330, 110, TEAL, r - 0.6)
            if r > 1.0: sc.over.append(lambda img, d: K.confetti(d, 1300, 300, (r - 1.0) * 0.6, 40, seed=3))

def friends(sc, ph=0.0, dance=False, t=0.0):
    sc.actor("dex", "dex", 1560, FL - (abs(math.sin(ph * math.pi / 2)) * 40 if dance else 0), 0.36, z=3, mirror=True, laugh=True, run=0.5 if dance else 0.0, arm=150 + (25 * math.sin(ph * math.pi / 2) if dance else 0), arm_l=-150)
@v
def V_dance(sc):
    u, t = sc.u, sc.t; cast(sc); lake_life(sc)
    for i, (nm, x) in enumerate((("kid", 260), ("papa", 620), ("cammy", 1100))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st], feet=FL - (24 if st % 2 else 0))
    sc.A["cammy"].update(col=[None, (80, 190, 90), (255, 200, 50), (70, 140, 235)][int(u) % 4])
    friends(sc, u * 2, True, t)
    sc.A["frog"].update(x=850, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.back.append(lambda img, d: [fish(d, *arc((1200 + 160 * k, 780), (1320 + 160 * k, 780), (u * 0.7 + k * 0.33) % 1.0, 200), 0.4, RC[k + 1], ((u * 0.7 + k * 0.33) % 1.0 - 0.5) * 1.5) for k in range(3)])
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "FISHY WIGGLE DANCE!", u + 0.4, TEAL, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word("WIGGLE!", 1300, 230, 110, PINK, u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc); lake_life(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 260), ("papa", 620)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["cammy"].update(x=1100 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 50, arm=150 + 25 * sw, arm_l=-150, laugh=True, run=0.5, shimmer=0.8)
    friends(sc, ph, True, t)
    sc.A["frog"].update(x=850, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "LAKE PARTY!", u + 0.4, BLUE, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); lake_life(sc)
    sc.A["papa"].update(x=620); sc.A["kid"].update(x=260); sc.A["frog"].update(x=850)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["cammy"].update(x=1100, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    friends(sc, 0.0, False, t)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Cammy will be back! COLOR SWITCH!", 66, VIO, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["cammy"].update(shimmer=1.0, laugh=False)

# ---------------- render ----------------
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = TL[beat] + u
    sc.bg = "lake"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.boothat = False; sc.lily = False; sc.fishhat = False; sc.cattail = False
    V[beat](sc)
    img = LAKE.copy() if sc.bg == "lake" else strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    shc = (90, 160, 70) if sc.bg == "lake" else (190, 160, 110)
    for a in acts:
        if a["feet"] > FL - 300 and a["feet"] <= FL + 40 and not a.get("nodraw") and not a.get("noshadow") and a["kind"] != "custom":
            ST.shadow(d, a, FL + 4, shc)
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.boothat: boot_hat(d, a, t)
            if sc.lily: lily_hat(d, a, t)
            if sc.fishhat: fish_hat(d, a, t)
            if sc.cattail: cattail_hat(d, a, t)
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
                if who == "papa" and (sc.boothat or sc.lily or sc.fishhat or sc.cattail): hy -= 130
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 1150, 600
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.35, 1.4, 0.8, (0.4,), 34)
        img = ST.hook_ui(img, t, "SKI PAPA!", ORANGE, rw_txt="Earlier that morning...")
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- covers ----------------
_stick = TY._stick
def _lake_bg(cx, cy, blur=3):
    img = LAKE.copy().filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 225, 150), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=130)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """SKI PAPA?! - a GIANT fish leaping out of the lake pulling Papa on water skis, spray everywhere, Cammy rainbow-shimmering."""
    img = _lake_bg(1100, 520); d = ImageDraw.Draw(img)
    d.ellipse([220, 840, 1700, 1300], fill=WATER, outline=FOAM, width=10)
    for k in range(6): d.arc([330 + 210 * k, 900 + 40 * (k % 2), 470 + 210 * k, 940 + 40 * (k % 2)], 200, 340, fill=FOAM, width=6)
    for k in range(3): d.arc([300 - 60 * k, 930 + 30 * k, 700 - 60 * k, 1010 + 30 * k], 190, 350, fill=FOAM, width=8)
    big_splash(d, 1440, 860, 0.35, 220)
    fish(d, 1460, 470, 2.6, (255, 150, 40), -0.35, False, 1.0, False)
    _stick(img, B.char_layer("papa", 0.9, mouth=1.0, brows=1, arm=170, arm_l=-60, mirror=True), 760, 980, 14, rot=-14); d = ImageDraw.Draw(img)
    d.line([(980, 520), (1250, 470)], fill=(255, 255, 255), width=5)
    d.line([(700, 690), (990, 520)], fill=OUTL, width=18); d.line([(700, 690), (990, 520)], fill=(60, 120, 200), width=10)
    for (x0, y0) in ((560, 972), (760, 966)): d.rounded_rectangle([x0, y0, x0 + 220, y0 + 34], radius=16, fill=(255, 200, 60), outline=OUTL, width=5)
    spray(d, 560, 960, 0.4, -1, 20, 5); spray(d, 600, 960, 0.9, -1, 16, 8)
    S.cammy_sticker(img, 0.44, 1760, 1075, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.55, mirror=True, laugh=True, arm=170, arm_l=-170), 200, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SKI", "PAPA?!"], 330, 30, [190, 190], [ORANGE, BLUE])
    B.bubble(d, 1640, 90, "WHEEE!", RED, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """BOOT PAPA?! - a dripping boot flying onto Papa's head, a laughing fish, Cammy pointing."""
    img = _lake_bg(960, 540); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.95, mouth=1.0, brows=1, arm=170, arm_l=-170, mirror=True), 900, 1180, 14); d = ImageDraw.Draw(img)
    boot_hat(d, dict(x=900, feet=1180, s=0.95), 0.3)
    big_splash(d, 1420, 820, 0.3, 160); fish(d, 1420, 640, 1.5, (255, 180, 60), 0.2, True, 1.0)
    S.cammy_sticker(img, 0.45, 1740, 1080, 12, t=0.3, laugh=True, arm=170, arm_l=-60); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BOOT", "PAPA?!"], 380, 30, [190, 190], [ORANGE, BOOT])
    B.bubble(d, 1680, 90, "BONK!", RED, 1.1)
    return S.thumb_save(img, path)
def thumb_c(path):
    """WHO'S THAT?! - only two eyes in the bush... and Cammy popping out in rainbow colours next to Papa and Barsy."""
    img = _lake_bg(1200, 540); d = ImageDraw.Draw(img)
    bush(d, 1400, 1100, 1.8)
    for k, cc in enumerate(((80, 190, 90), (255, 200, 50), None)):
        S.cammy_sticker(img, 0.5, 1180 + 260 * k, 1090 - 30 * k, 12, t=0.3 + k, laugh=k == 2, arm=170, arm_l=-170, col=cc, shock=k < 2); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.8, mouth=1.0, brows=1, arm=170, arm_l=-60, mirror=True), 560, 1140, 14); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.55, mirror=True, mouth=1.0, arm=170, arm_l=-170), 190, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["COLOR", "SWITCH?!"], 360, 30, [150, 150], [VIO, ORANGE])
    B.bubble(d, 1680, 90, "WHO?!", PINK, 1.1)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_fishing_trip_mix_up", (W, H))
