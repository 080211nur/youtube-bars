"""Papa's Canoe Trip Mix-Up! (Meet Oscar the Otter) - 16:9 story cartoon, ~8 min (2026-12-28, first long video of the
day: debut of OSCAR THE OTTER, the juggling otter who catches anything that falls).
Setting: OUTDOORS a sunny LAKE (far shore with round trees, a wooden DOCK on the left, lily pads, cattails, a red CANOE
tied to the dock), a scrolling LAKESIDE PATH for the chase (the lake behind, the canoe drifting in it), and the lake
shore picnic for the ending.
Story: canoe day! PLAN life vests / paddles / canoe / picnic = CANOE TRIP! -> the picnic apples roll off the dock... SPLASH
-> "Squeak-squeak... JUGGLE TIME!" an otter pops up juggling them: meet Oscar -> SONG 1 "Paddle Paddle" -> Oscar juggles
and we count 5 apples -> TRY 1 Papa steps into the canoe, it wobbles and wobbles... SPLASH, he pops up with a lily pad
hat = LILY PAPA -> TRY 2 Papa paddles on ONE side only, the canoe spins round and round = DIZZY PAPA -> call & response
PADDLE! SPLASH! ROW! -> which bucket is Froggy under? -> TRY 3 Papa stands up to grab the floating paddle, the canoe
flips and he walks out of the lake WEARING the canoe = CANOE PAPA (hook) -> sub BONK -> TRY 4 Papa tries to net the
paddle, a big fish jumps into the net and the net flips onto his head = FISHY PAPA -> sad -> Oscar's tips: WEAR a life
vest / SIT in the middle / PADDLE both sides / TOGETHER -> SONG 2 "Count the Strokes" -> TWIST the rope comes loose and
Froggy drifts away in the canoe -> CHASE along the lakeside path (log HOP, low branch DUCK, mud SLIDE, cattails = CATTAIL
PAPA) -> QUIZ "Who lives in the lake?" -> Oscar swims, pushes the canoe to the shore, Froggy flies out and Oscar juggles
him with the apples onto Papa's head -> a proper paddle all together + shore picnic -> paddle dance -> reprise party -> outro.
Hook (first 5 s): CANOE PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
swish, squeak, juggle, binks, splash = LK.swish, LK.squeak, LK.juggle, LK.binks, LK.splash
RED, BLUE, ORANGE, GREEN, PURP, YEL, PINK, TEAL, MAG, GOLD = LK.RED, LK.BLUE, LK.ORANGE, LK.GREEN, LK.PURP, LK.YEL, LK.PINK, LK.TEAL, LK.MAG, LK.GOLD
RC = LK.RC
OSC = LK.OSC
APPLE = (230, 50, 50); APPLES = [(230, 50, 50), (120, 200, 60), (255, 200, 40), (230, 50, 50), (120, 200, 60)]
CANOE_R = (215, 60, 50); CANOE_D = (160, 35, 30)
LAKE = (95, 170, 230); LAKE_D = (60, 130, 200)
PLANK = (200, 150, 95); PLANK_D = (150, 105, 60)
VEST = (255, 140, 40)

W, H = 1920, 1080
FL = 950
PX, PS = 860, 0.74
BX, KS = 300, 0.62
FX, FS = 470, 0.5
NX, NS = 1170, 0.42                 # Oscar
DOCK_X1 = 1240                      # the dock ends here, the lake is to the right
WL = FL + 40                        # water line in front of the dock (scene y)
CANX = 1560                         # canoe tied at the end of the dock
SHADOW = (150, 160, 185)

mel = S.mel
SONG1 = [
    mel("Pad ~dle, pad ~dle, splish and splash,", "G5 E5 G5 E5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Off we go in one big dash!", "D5 E5 G5 A5 G5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Rip ~ples dan ~cing in the sun,", "B4 D5 G5 G5 A5 B5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Ca ~noe day is so much fun!", "A5 A5 G5 E5 D5 E5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Os ~car jug ~gles one, two, three,", "D6 B5 A5 G5 A5 B5 D6", ".5 .5 .5 .5 1 1 4"),
    mel("Ap ~ples fly ~ing, look and see!", "C6 B5 A5 G5 A5 F#5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Left side, right side, row and row,", "G5 G5 A5 A5 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Down the riv ~er, here we go!", "E5 G5 A5 B5 A5 F#5 G5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, dip the pad ~dle in,", "C5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, watch the cir ~cles spin!", "D5 F5 A5 A5 G5 F5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, glid ~ing past the shore,", "E5 G5 C6 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Os ~car squeaks for pad ~dling more!", "F5 F5 E5 D5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, the lake is wide,", "G5 G5 C6 E6 D6 C6 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, we reach the side!", "A5 B5 C6 A5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Count the strokes from one to ten,", "F5 A5 C6 C6 A5 G5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Let's go pad ~dle round a ~gain!", "G5 A5 B5 D6 C6 B5 C6", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Down the riv ~er, home we go!", "E5 G5 A5 B5 D6 B5 G5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 116, 108, 120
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
REACH3, TIP3, FLIP3, RISE3, OUT3 = 0.6, 1.6, 2.1, 3.0, 5.4        # try3 (the flipped canoe)
HOOK_BEAT, HOOK_U = "try3", 3.4
HOOK_WORD, HOOK_COL, HOOK_CX, HOOK_CY, HOOK_RW = "CANOE PAPA!", RED, 1480, 470, "Earlier that morning..."
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "It's canoe day!"), ("open", 3.8, "papa", "To the lake!"), ("open", 7.0, "kid", "Let's go, Papa!"),
    ("plan", 0.6, "papa", "Life vests, paddles..."), ("plan", 4.4, "kid", "...the canoe..."), ("plan", 8.4, "star", "And a picnic!"),
    ("meet", 0.4, "kid", "Oh no! The apples!"), ("meet", 3.4, "oscar", "Squeak-squeak... JUGGLE TIME!"), ("meet", 7.0, "kid", "Who's that?!"),
    ("meet", 9.2, "oscar", "I'm Oscar! I catch things!"), ("meet", 12.4, "papa", "Thank you, Oscar!"), ("meet", 14.6, "kid", "Hooray!"),
    ("count", 0.6, "oscar", "Count my apples!"), ("count", 9.0, "kid", "FIVE apples!"),
    ("try1", 0.2, "papa", "Into the canoe!"), ("try1", 3.0, "papa", "Whoa! Wobble wobble!"), ("try1", 8.6, "kid", "Papa fell in!"),
    ("try1", 11.0, "oscar", "A LILY PAPA!"), ("try1", 13.6, "frog", "Ribbit! Nice hat!"), ("try1", 16.8, "papa", "Ha ha! So wet!"),
    ("try2", 0.2, "papa", "Now, paddle!"), ("try2", 3.0, "kid", "Round and round!"), ("try2", 7.4, "papa", "I'm so dizzy!"),
    ("try2", 10.4, "oscar", "Paddle BOTH sides!"), ("try2", 14.0, "papa", "Left... right!"), ("try2", 17.2, "kid", "Yay, Papa!"),
    ("callresp", 0.6, "oscar", "Say it with us!"), ("callresp", 4.6, "oscar", "Now SPLASH!"), ("callresp", 8.6, "kid", "And... ROW!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "oscar", "Under a bucket!"), ("froggy", 7.0, "oscar", "Which bucket?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Peekaboo!"), ("froggy", 14.4, "oscar", "Squeak-squeak!"),
    ("try3", 0.2, "papa", "My paddle!"), ("try3", 7.6, "kid", "Papa is a CANOE!"),
    ("try3", 10.0, "oscar", "Squeak! A canoe hat!"), ("try3", 12.6, "frog", "Ribbit! Hello in there!"), ("try3", 15.4, "papa", "Where am I?"),
    ("try3", 18.4, "oscar", "Over here, Papa!"),
    ("try4", 0.4, "papa", "I'll net the paddle!"), ("try4", 4.2, "kid", "A big fish!"), ("try4", 7.6, "kid", "Papa got a fish hat!"),
    ("try4", 10.0, "frog", "Ribbit! Fishy!"), ("try4", 12.6, "oscar", "A FISHY PAPA!"), ("try4", 15.6, "papa", "Bye-bye, fishy!"),
    ("sad", 1.0, "papa", "Canoes are too tricky..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "oscar", "Four easy tips!"), ("lesson", 3.6, "oscar", "Vest on, sit down..."), ("lesson", 7.2, "oscar", "...both sides, together!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "oscar", "Let's count strokes!"),
    ("twist", 0.6, "kid", "Ready to go!"), ("twist", 2.6, "frog", "Ribbit! I'm the captain!"), ("twist", 5.6, "kid", "The rope came loose!"),
    ("twist", 8.6, "papa", "Froggy, come back!"), ("twist", 11.6, "oscar", "Follow that canoe!"), ("twist", 13.8, "oscar", "Squeak... GO!"),
    ("chase", 2.4, "papa", "Wait, Froggy!"), ("chase", 7.0, "oscar", "A log! HOP!"), ("chase", 12.4, "kid", "A branch!"),
    ("chase", 16.6, "oscar", "DUCK!"), ("chase", 22.0, "kid", "Mud!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "oscar", "Cattails! Look out!"), ("chase", 36.6, "papa", "I'm all fluffy!"), ("chase", 40.4, "oscar", "I'll swim! Squeak!"),
    ("land", 0.8, "kid", "The canoe is stuck!"), ("land", 3.0, "oscar", "I'll push it!"), ("land", 7.4, "kid", "Froggy is flying!"),
    ("land", 10.2, "oscar", "JUGGLE TIME!"), ("land", 14.2, "papa", "You saved him!"),
    ("final", 0.6, "oscar", "Vests on!"), ("final", 3.6, "kid", "Sit in the middle!"), ("final", 7.0, "papa", "Both sides... TOGETHER!"),
    ("final", 11.0, "oscar", "Picnic time!"), ("final", 15.4, "kid", "Best canoe day ever!"),
    ("dance", 1.8, "oscar", "Paddle dance!"), ("dance", 5.0, "kid", "Left! Right!"), ("dance", 9.2, "oscar", "Squeak-squeak!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def apple(d, x, y, r=26, col=APPLE):
    d.ellipse([x - r, y - r * 0.9, x + r, y + r], fill=col, outline=OUTL, width=4)
    d.line([(x, y - r * 0.8), (x + 4, y - r * 1.3)], fill=(110, 70, 40), width=5)
    d.ellipse([x + 4, y - r * 1.35, x + r * 0.9, y - r * 0.95], fill=(90, 180, 70), outline=OUTL, width=2)
    d.ellipse([x - r * 0.55, y - r * 0.5, x - r * 0.2, y - r * 0.15], fill=(255, 255, 255))
def canoe(d, x, wl, s=1.0, rot=0.0, flip=False, squash=1.0, col=CANOE_R):
    """a red canoe; (x, wl) = middle of the gunwale line. flip = upside down (hull on top). squash 0..1 = side view
    width (for the spin)."""
    ca, sa = math.cos(rot), math.sin(rot); sg = -1 if flip else 1
    def P(px, py): px *= squash; py *= sg; return (x + (px * ca - py * sa) * s, wl + (px * sa + py * ca) * s)
    hull = [P(-330, -50)] + [P(-330 + 660 * q, 115 * math.sin(math.pi * q) ** 0.55 + 10) for q in [k / 16 for k in range(1, 16)]] + [P(330, -50)]
    rim = [P(330, -50), P(270, 0), P(-270, 0), P(-330, -50)]
    d.polygon(hull + rim[1:3], fill=col, outline=OUTL); d.line(hull + rim, fill=OUTL, width=max(3, int(7 * s)))
    d.line([P(-270, 6), P(270, 6)], fill=(250, 240, 220), width=max(3, int(14 * s)))
    d.line([P(-250, 50), P(250, 50)], fill=CANOE_D, width=max(2, int(6 * s)))
    if not flip:
        for bx in (-110, 110): d.line([P(bx, 0), P(bx, 24)], fill=PLANK_D, width=max(3, int(10 * s)))
def paddle(d, x, y, s=1.0, rot=0.0):
    ca, sa = math.cos(rot), math.sin(rot)
    def P(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    d.line([P(0, -170), P(0, 90)], fill=OUTL, width=max(3, int(18 * s))); d.line([P(0, -170), P(0, 90)], fill=PLANK, width=max(2, int(11 * s)))
    blade = [P(-30, 80), P(30, 80), P(26, 190), P(0, 215), P(-26, 190)]
    d.polygon(blade, fill=(255, 200, 60), outline=OUTL); d.line(blade + blade[:1], fill=OUTL, width=max(2, int(5 * s)))
    d.line([P(-20, -170), P(20, -170)], fill=OUTL, width=max(3, int(16 * s)))
def lily(d, x, y, r=60, flower=False):
    d.pieslice([x - r, y - r * 0.4, x + r, y + r * 0.4], 30, 360, fill=(80, 175, 80), outline=OUTL, width=4)
    if flower:
        for k in range(6):
            a = k * math.pi / 3; d.ellipse([x + 18 * math.cos(a) - 14, y - 18 + 8 * math.sin(a) - 10, x + 18 * math.cos(a) + 14, y - 18 + 8 * math.sin(a) + 10], fill=(255, 170, 200), outline=OUTL, width=2)
        d.ellipse([x - 9, y - 27, x + 9, y - 9], fill=YEL)
def bucket(d, x, base, s=1.0, col=BLUE, lift=0.0):
    y = base - 230 * s * lift
    d.polygon([(x - 90 * s, y), (x + 90 * s, y), (x + 70 * s, y - 160 * s), (x - 70 * s, y - 160 * s)], fill=col, outline=OUTL)
    d.line([(x - 90 * s, y), (x + 90 * s, y), (x + 70 * s, y - 160 * s), (x - 70 * s, y - 160 * s), (x - 90 * s, y)], fill=OUTL, width=6)
    d.rectangle([x - 74 * s, y - 150 * s, x + 74 * s, y - 128 * s], fill=tuple(int(v * 0.8) for v in col))
    d.arc([x - 60 * s, y - 40 * s, x + 60 * s, y + 70 * s], 200, 340, fill=OUTL, width=5)
def vest_on(d, a):
    """a small orange life vest (two chest panels + strap) over Papa / Barsy (post_actor)."""
    x, s, f = a["x"], a["s"], a["feet"]
    if a["kind"] not in ("papa", "kid"): return
    hy = B.head_y(s, f); k = s / 0.74 if a["kind"] == "papa" else s / 0.74 * 0.85
    top = hy + (205 if a["kind"] == "papa" else 190) * k; h = 120 * k
    for sx in (-1, 1):
        x0, x1 = x + sx * 30 * k, x + sx * 105 * k
        d.rounded_rectangle([min(x0, x1), top, max(x0, x1), top + h], radius=int(18 * k), fill=VEST, outline=OUTL, width=4)
        d.line([(min(x0, x1) + 8 * k, top + h * 0.45), (max(x0, x1) - 8 * k, top + h * 0.45)], fill=(255, 235, 150), width=max(3, int(8 * k)))
    d.line([(x - 30 * k, top + h * 0.7), (x + 30 * k, top + h * 0.7)], fill=(70, 70, 80), width=max(3, int(8 * k)))
def big_fish(d, x, y, s=1.0, rot=0.0, col=(255, 160, 50)):
    ca, sa = math.cos(rot), math.sin(rot)
    def P(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    body = [P(-90 + 180 * q, 50 * math.sin(math.pi * q) * (1 if k < 9 else -1)) for k, q in enumerate([j / 8 for j in range(9)] + [j / 8 for j in range(8, -1, -1)])]
    d.polygon(body, fill=col, outline=OUTL); d.line(body + body[:1], fill=OUTL, width=max(2, int(5 * s)))
    tail = [P(-80, 0), P(-150, -50), P(-140, 0), P(-150, 50)]
    d.polygon(tail, fill=col, outline=OUTL); d.line(tail + tail[:1], fill=OUTL, width=max(2, int(5 * s)))
    ex, ey = P(50, -12); d.ellipse([ex - 12 * s, ey - 12 * s, ex + 12 * s, ey + 12 * s], fill=(255, 255, 255), outline=OUTL, width=3)
    d.ellipse([ex - 5 * s, ey - 5 * s, ex + 5 * s, ey + 5 * s], fill=OUTL)
    mx, my = P(86, 10); d.arc([mx - 16 * s, my - 14 * s, mx + 8 * s, my + 10 * s], 300, 60, fill=OUTL, width=3)
def net_on(d, a, t, fish=True):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    cx_, cy_ = x, hy - 120 * sc_
    d.ellipse([cx_ - 200 * sc_, cy_ - 50 * sc_, cx_ + 200 * sc_, cy_ + 50 * sc_], outline=OUTL, width=max(4, int(14 * sc_)))
    for k in range(9):
        q = k / 8; xx = cx_ - 190 * sc_ + 380 * sc_ * q
        d.line([(xx, cy_), (cx_ + (xx - cx_) * 0.7, hy + 140 * sc_)], fill=(250, 250, 250), width=3)
    for k in range(3): d.arc([cx_ - 190 * sc_, cy_ + (40 + 50 * k) * sc_ - 40, cx_ + 190 * sc_, cy_ + (40 + 50 * k) * sc_ + 40], 0, 180, fill=(250, 250, 250), width=3)
    d.line([(cx_ + 190 * sc_, cy_), (cx_ + 420 * sc_, cy_ - 200 * sc_)], fill=PLANK_D, width=max(4, int(16 * sc_)))
    if fish: big_fish(d, cx_ + 20 * sc_, cy_ - 70 * sc_ - 10 * abs(math.sin(t * 12)), 0.8 * sc_, 0.3 * math.sin(t * 14))
def lily_hat(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    d.pieslice([x - 140 * sc_, hy - 230 * sc_, x + 140 * sc_, hy - 150 * sc_], 30, 360, fill=(80, 175, 80), outline=OUTL, width=4)
    for k in range(3):
        q = ((t * 1.5 + k / 3) % 1.0); dx = (-110 + 110 * k) * sc_
        d.ellipse([x + dx - 9, hy - 160 * sc_ + 300 * q * sc_ - 13, x + dx + 9, hy - 160 * sc_ + 300 * q * sc_ + 13], fill=(140, 200, 255), outline=OUTL, width=2)
def canoe_hat(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    canoe(d, x, hy - 120 * sc_, 0.95 * sc_, 0.05 * math.sin(t * 3), flip=True)
    lily(d, x + 90 * sc_, hy - 200 * sc_, 50 * sc_, True)
    for k in range(4):
        q = ((t * 1.3 + k / 4) % 1.0); dx = (-260 + 170 * k) * sc_
        d.ellipse([x + dx - 9, hy - 110 * sc_ + 260 * q * sc_ - 13, x + dx + 9, hy - 110 * sc_ + 260 * q * sc_ + 13], fill=(140, 200, 255), outline=OUTL, width=2)
def cattails_on(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    for j, (dx, dy, r) in enumerate(((-80, -200, -0.4), (40, -230, 0.2), (150, -170, 0.6), (-190, 120, -0.9), (200, 200, 0.9))):
        cx_, cy_ = x + dx * sc_, hy + dy * sc_; ca, sa = math.cos(r), math.sin(r)
        d.line([(cx_ - 90 * sa * sc_, cy_ + 90 * ca * sc_), (cx_ + 90 * sa * sc_, cy_ - 90 * ca * sc_)], fill=(90, 150, 60), width=6)
        d.ellipse([cx_ - 18 * sc_, cy_ - 40 * sc_, cx_ + 18 * sc_, cy_ + 40 * sc_], fill=(140, 85, 45), outline=OUTL, width=3)
    for k in range(10):
        a_ = k * 0.63 + t; d.ellipse([x + 230 * sc_ * math.cos(a_) - 6, hy + 120 * sc_ * math.sin(a_) - 6, x + 230 * sc_ * math.cos(a_) + 6, hy + 120 * sc_ * math.sin(a_) + 6], fill=(255, 250, 235))
def splash_burst(d, x, y, r, n=14, seed=3):
    rnd = random.Random(seed)
    for j in range(n):
        a_ = math.pi * (1.05 + 0.9 * j / (n - 1)); rr = r * (0.6 + 0.5 * rnd.random())
        px_, py_ = x + rr * math.cos(a_), y + rr * math.sin(a_) * 1.2
        d.ellipse([px_ - 16, py_ - 22, px_ + 16, py_ + 22], fill=(170, 220, 255), outline=OUTL, width=3)
def make_lake(sun=False):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    LK.sky(d, W, 560); LK.cloud(d, 330, 130, 0.9); LK.cloud(d, 1500, 100, 0.75)
    d.ellipse([1640, 40, 1800, 200], fill=(255, 220, 80), outline=(255, 190, 60), width=8)
    # far shore with round trees (no mountains)
    d.rectangle([0, 470, W, 560], fill=(120, 190, 100))
    for k in range(14):
        tx = 60 + 140 * k + 30 * math.sin(k * 2.3); r = 60 + 18 * math.sin(k * 1.7)
        d.rectangle([tx - 8, 470, tx + 8, 520], fill=(130, 90, 60))
        d.ellipse([tx - r, 470 - 1.6 * r, tx + r, 490], fill=(70 + 15 * (k % 3), 160 + 10 * (k % 2), 80), outline=OUTL, width=3)
    lake = B.gradient(W, H - 540, (140, 205, 245), LAKE_D).convert("RGB"); img.paste(lake, (0, 540)); d = ImageDraw.Draw(img)
    d.line([(0, 541), (W, 541)], fill=(255, 255, 255), width=4)
    for k in range(26):
        y = 580 + 18 * k * (1 + k / 30); xs = (k * 173) % W
        d.arc([xs - 70, y - 8, xs + 70, y + 8], 200, 340, fill=(200, 235, 255), width=3)
    for (lx, ly, r, f) in ((1380, 700, 50, False), (1720, 640, 40, True), (1850, 760, 60, False), (1450, 1040, 70, True), (980, 620, 40, False)):
        lily(d, lx, ly, r, f)
    for cx_ in (60, 120, 1880):     # cattails
        for j in range(4):
            x = cx_ + 20 * j; top = 560 + 30 * (j % 2)
            d.line([(x, 760), (x + 6, top)], fill=(90, 150, 60), width=6)
            d.ellipse([x - 10, top + 20, x + 16, top + 90], fill=(140, 85, 45), outline=OUTL, width=3)
    # the dock
    for px_ in range(80, DOCK_X1, 230):
        d.rectangle([px_ - 14, FL + 20, px_ + 14, H], fill=PLANK_D, outline=OUTL, width=3)
    d.polygon([(0, FL - 30), (DOCK_X1, FL - 30), (DOCK_X1 + 30, FL + 30), (0, FL + 30)], fill=PLANK, outline=OUTL)
    for k in range(0, DOCK_X1, 120): d.line([(k, FL - 30), (k + 10, FL + 30)], fill=PLANK_D, width=4)
    d.rectangle([0, FL + 30, DOCK_X1 + 30, FL + 52], fill=PLANK_D, outline=OUTL, width=4)
    d.line([(0, FL - 30), (DOCK_X1, FL - 30)], fill=OUTL, width=5)
    d.rectangle([DOCK_X1 - 30, FL - 120, DOCK_X1 + 4, FL - 20], fill=PLANK_D, outline=OUTL, width=4)       # post with the rope
    if sun:
        for k in range(16):
            a_ = k * math.pi / 8; d.line([(1720 + 100 * math.cos(a_), 120 + 100 * math.sin(a_)), (1720 + 140 * math.cos(a_), 120 + 140 * math.sin(a_))], fill=(255, 210, 80), width=6)
    return img
LAKEBG = make_lake()
def water_front(img, x0=DOCK_X1 + 30, y0=WL, t=0.0):
    """semi-transparent water surface in front of things standing in the lake."""
    ov = Image.new("RGBA", (W - x0, H - y0), (90, 165, 228, 215)); od = ImageDraw.Draw(ov)
    for k in range(6):
        y = 10 + 22 * k; ph = t * 2 + k
        od.arc([20 + 40 * math.sin(ph), y - 6, 240 + 40 * math.sin(ph), y + 6], 200, 340, fill=(210, 240, 255, 255), width=3)
        od.arc([360 - 30 * math.sin(ph), y + 4, 560 - 30 * math.sin(ph), y + 14], 200, 340, fill=(210, 240, 255, 255), width=3)
    od.line([(0, 0), (W, 0)], fill=(230, 248, 255, 255), width=5)
    img.paste(ov, (x0, y0), ov)

# the lakeside path strip
def make_tile(i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    LK.sky(d, W, 520); LK.cloud(d, 300 + 800 * (i % 2), 110, 0.8)
    d.rectangle([0, 430, W, 520], fill=(120, 190, 100))
    for k in range(10):
        tx = 100 + 200 * k + 40 * math.sin(k * 3 + i); r = 70 + 20 * math.sin(k + i)
        d.ellipse([tx - r, 430 - 1.5 * r, tx + r, 450], fill=(80, 165, 80), outline=OUTL, width=3)
    lake = B.gradient(W, 300, (140, 205, 245), LAKE_D).convert("RGB"); img.paste(lake, (0, 500)); d = ImageDraw.Draw(img)
    for k in range(12): d.arc([(k * 197 + 90 * i) % W - 60, 560 + 18 * (k % 4) - 6, (k * 197 + 90 * i) % W + 60, 560 + 18 * (k % 4) + 6], 200, 340, fill=(210, 240, 255), width=3)
    d.rectangle([0, 790, W, H], fill=(150, 200, 100)); d.line([(0, 790), (W, 790)], fill=OUTL, width=4)
    d.polygon([(0, 850), (W, 850), (W, H), (0, H)], fill=(225, 195, 140)); d.line([(0, 850), (W, 850)], fill=(190, 160, 110), width=4)
    for k in range(8):
        fx = (k * 263 + 150 * i) % W; d.ellipse([fx - 12, 815 - 12, fx + 12, 815 + 12], fill=RC[(k + i) % 6], outline=OUTL, width=2)
    return img
_TILES = {}
def strip_bg(scroll):
    i0 = int(scroll // W); off = scroll - i0 * W
    for i in (i0 % 4, (i0 + 1) % 4):
        if i not in _TILES: _TILES[i] = make_tile(i)
    img = Image.new("RGB", (W, H)); img.paste(_TILES[i0 % 4], (int(-off), 0)); img.paste(_TILES[(i0 + 1) % 4], (int(W - off), 0))
    return img

# ---------------- audio ----------------
def build_audio(path): return LK.build_audio(sys.modules[__name__], path)
def plop(mix, st, amp=0.2): mix.pop(st, amp); mix.add(st, S.whistle_slide(900, 300, 0.25, amp * 0.3))
A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 116); chimes(mix, T + 0.3); mix.chime(T + 1.0, (1318.5, 1568.0, 2093.0), 0.08)
    mix.add(T + 9.6, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 104)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
ROLL_M, SPL_M, POP_M = 0.6, 1.8, 3.0
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 17, "happy", 0.34, 116); mix.add(T + ROLL_M, whoa(2), 0.6, mouth="kid")
    for k in range(3): plop(mix, T + SPL_M + 0.2 * k, 0.2)
    splash(mix, T + POP_M, 0.2); juggle(mix, T + POP_M + 0.3, 0.2); binks(mix, T + 4.6, 0.1, 6, 0.3)
    squeak(mix, T + 9.2, 0.1); mix.add(T + 14.8, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["oscar"] * 2 + ["all"] * 2, chords=("G", "C", "D", "G"))
    for L in L1:
        if L["li"] == 0: [plop(mix, L["t0"] + 0.26 * k, 0.08) for k in range(4)]
        if L["li"] == 4: binks(mix, L["t0"] + 4.0 * 60 / BPM1, 0.08, 3, 0.26)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 104)
    for k, st in enumerate(COUNT_C): LK.ding(mix, T + st, k, ("C5", "D5", "E5", "G5", "C6")); binks(mix, T + st + 0.2, 0.06, 1)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
STEP1, WOB1, FALL1, UP1, FROG1 = 1.2, 2.2, 6.0, 7.2, 12.8
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + WOB1, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5); mix.thud(T + STEP1 + 0.6, 0.2)
    ST.bed(mix, T + WOB1, T + FALL1, "sneaky", 0.3, 104)
    for k in range(8): mix.tone(T + WOB1 + 0.45 * k, 300 + 60 * (k % 2), 0.12, 0.06, "wood"); mix.boing(T + WOB1 + 0.45 * k, 0.08)
    mix.add(T + FALL1 - 0.3, whoa(3), 0.8, mouth="papa"); splash(mix, T + FALL1, 0.35)
    plop(mix, T + UP1, 0.3); ST.bed(mix, T + UP1, T + 21, "happy", 0.3, 116); mix.add(T + 8.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.boing(T + FROG1 + 0.4 * k, 0.12)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
SPIN2, FIX2 = 1.6, 12.0
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + SPIN2, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5)
    ST.bed(mix, T + SPIN2, T + 9.0, "chase", 0.3)
    for k in range(int((9.0 - SPIN2) / 0.35)): mix.add(T + SPIN2 + 0.35 * k, S.whistle_slide(900 + 50 * (k % 4), 1300, 0.25, 0.05)); plop(mix, T + SPIN2 + 0.35 * k, 0.05)
    mix.add(T + 7.6, whoa(4), 0.6, mouth="papa"); mix.chime(T + 8.6, (1568.0, 2093.0), 0.06)
    ST.bed(mix, T + 9.0, T + 21, "happy", 0.3, 112); squeak(mix, T + 10.4, 0.1)
    for k in range(6): plop(mix, T + FIX2 + 0.5 * k, 0.1)
    chimes(mix, T + 16.8, 0.12); mix.add(T + 17.2, B.word_yay(), 0.9, mouth="kid")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(4): plop(mix, T + 1.6 + 0.6 * k, 0.15)
    for k in range(3): splash(mix, T + 5.6 + 0.8 * k, 0.12)
    for k in range(3): mix.add(T + 9.6 + 0.9 * k, S.whoosh(0.35, 0.1, True, seed=k + 5))
    chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
BUCK = [700, 960, 1220]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); mix.thud(T + 2.0, 0.3)
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.12)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12); squeak(mix, T + 14.4, 0.1)
    mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + TIP3, "happy", 0.32, 116); S.banner_sfx(mix, T + 0.1, 0.5)
    ST.bed(mix, T + TIP3, T + RISE3, "sneaky", 0.3, 104)
    for k in range(3): mix.tone(T + TIP3 + 0.18 * k, 300 - 40 * k, 0.12, 0.08, "wood")
    mix.add(T + FLIP3 - 0.4, whoa(6), 0.8, mouth="papa"); mix.add(T + FLIP3 - 0.4, S.whoosh(0.4, 0.2, True, seed=9))
    splash(mix, T + FLIP3, 0.4); mix.thud(T + FLIP3, 0.3)
    for k in range(5): plop(mix, T + RISE3 + 0.45 * k, 0.1)
    ST.bed(mix, T + RISE3, T + 22, "happy", 0.3, 112); mix.add(T + 7.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    juggle(mix, T + 10.0, 0.14); mix.boing(T + 12.4, 0.4); mix.tone(T + 13.0, 330, 0.3, 0.1, "wood"); mix.tone(T + 13.4, 330, 0.3, 0.1, "wood")
    chimes(mix, T + 18.6, 0.12)
    for k in range(4): mix.clap(T + 19.6 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
SWING4, FISH4, FLIP4, SHAKE4 = 1.6, 3.8, 5.2, 14.6
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + FISH4, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(3): swish(mix, T + SWING4 + 0.6 * k, 0.12)
    splash(mix, T + FISH4, 0.3); mix.boing(T + FISH4 + 0.2, 0.3); mix.add(T + FLIP4, S.whoosh(0.3, 0.15, True, seed=4)); mix.thud(T + FLIP4 + 0.3, 0.25)
    mix.add(T + FLIP4 + 0.4, whoa(5), 0.8, mouth="papa")
    ST.bed(mix, T + FLIP4 + 0.6, T + 19, "happy", 0.3, 112)
    for k in range(12): mix.tone(T + 6.0 + 0.35 * k, 500 + 80 * (k % 3), 0.05, 0.06, "pluck")
    mix.add(T + 8.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); splash(mix, T + SHAKE4 + 0.4, 0.2)
    for k in range(4): mix.clap(T + 17.0 + 0.3 * k, 0.2)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("WEAR a life vest", 1.0, 3.0), ("SIT in the middle", 3.6, 5.0), ("PADDLE both sides", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T): LK.steps_audio(mix, T, STEPS); squeak(mix, T + 1.2, 0.08); binks(mix, T + 18.4, 0.08, 3)
CL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): CL_T += [_L["t0"], _L["t0"] + (0.5 if _L["li"] < 3 else 1.0) * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["oscar"] * 2 + ["all"] * 6, chords=("C", "F", "G", "C"))
    for k, ht in enumerate(CL_T): plop(mix, ht, 0.12); mix.tone(ht, NOTE[["G5", "A5", "B5", "C6", "D6", "E6", "F#6", "G6", "A5", "B5"][k]], 0.15, 0.07, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPIN_U, LOOSE_U, AWAY_U = 2.0, 4.6, 8.0
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + LOOSE_U, "happy", 0.32, 112); mix.boing(T + HOPIN_U, 0.5)
    mix.add(T + LOOSE_U, S.whistle_slide(1400, 600, 0.5, 0.08)); ST.bed(mix, T + LOOSE_U, T + AWAY_U, "sneaky", 0.3, 104)
    for k in range(10): plop(mix, T + LOOSE_U + 0.4 * k, 0.05)
    ST.bed(mix, T + AWAY_U, T + 17, "chase", 0.34); squeak(mix, T + 13.8, 0.12)
EV = [("hop", 8.0), ("duck", 17.0), ("slide", 26.0), ("bump", 32.0)]
HX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    bu = EV[0][1] + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = EV[1][1] + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = EV[2][1] + PAPA_LAG; mix.add(T + tu - 0.3, S.whistle_slide(600, 1400, 0.8, 0.1)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = EV[3][1] + PAPA_LAG; mix.thud(T + su, 0.3); mix.add(T + su + 0.1, S.whoosh(0.5, 0.15, False, seed=17))
    squeak(mix, T + 40.4, 0.14); splash(mix, T + 42.0, 0.2); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T): LK.quiz_audio(mix, T)
STUCK_U, PUSH_U, FLY_U, CATCH_U, HEAD_U = 1.4, 3.0, 6.6, 8.0, 12.0
@a
def A_land(mix, T):
    ST.bed(mix, T, T + STUCK_U, "chase", 0.3); mix.thud(T + STUCK_U, 0.3)
    ST.bed(mix, T + STUCK_U, T + FLY_U, "sneaky", 0.3, 104); splash(mix, T + PUSH_U - 0.6, 0.2)
    for k in range(5): plop(mix, T + PUSH_U + 0.5 * k, 0.1)
    mix.boing(T + FLY_U, 0.5); mix.add(T + FLY_U + 0.1, S.whistle_slide(800, 1800, 0.8, 0.1))
    juggle(mix, T + CATCH_U, 0.22); binks(mix, T + CATCH_U + 1.4, 0.1, 8, 0.3); ST.bed(mix, T + CATCH_U, T + 18, "happy", 0.3, 116)
    mix.boing(T + HEAD_U, 0.4); chimes(mix, T + HEAD_U + 0.2, 0.14); mix.add(T + HEAD_U + 1.0, B.word_yay(), 1.0, mouth="kid")
@a
def A_final(mix, T):
    ST.bed(mix, T, T + 19, "happy", 0.34, 108)
    for k in range(3): mix.pop(T + 1.0 + 0.4 * k, 0.3)
    for k in range(8): plop(mix, T + 7.4 + 0.45 * k, 0.1)
    mix.chime(T + 10.0, (1318.5, 1568.0, 2093.0, 2637.0), 0.12); juggle(mix, T + 11.4, 0.16); binks(mix, T + 12.8, 0.1, 6, 0.3)
    mix.add(T + 15.8, B.word_yay(), 1.0, mouth="kid"); [mix.clap(T + 16.4 + 0.3 * k, 0.2) for k in range(6)]
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(14): plop(mix, T + 0.5 + k, 0.1)
    mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T): LK.party_audio(mix, T, L3, BPM3, TL.dur["party"], chords=("G", "C", "D", "G"))
@a
def A_outro(mix, T): LK.outro_audio(mix, T)

MOUTH = {}

# ---------------- scene helpers ----------------
def os_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=False); k.update(kw); s = k.pop("s", NS)
    return sc.actor("oscar", "oscar", x, feet, s, **k)
def cast(sc, papa=True, kid=True, frog=True, star=True, oscar=True):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 960 + 30 * math.sin(t * 0.9), 220 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if oscar: os_at(sc, NX, FL, z=3, arm=30 + 8 * br)
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def setup(sc):
    sc.lily = False; sc.canoehat = False; sc.net = False; sc.fish = True; sc.cattails = False; sc.vests = False
    sc.wet = True; sc.canoe = (CANX, WL - 70, 0.0, False, 1.0); sc.sun = False; sc.rope = True
    sc.osjug = False
_SUNLAKE = {}
def background(sc):
    if sc.bg == "strip": return strip_bg(sc.scroll)
    if sc.sun:
        if "s" not in _SUNLAKE: _SUNLAKE["s"] = make_lake(True)
        img = _SUNLAKE["s"].copy()
    else: img = LAKEBG.copy()
    d = ImageDraw.Draw(img)
    d.line([(DOCK_X1 - 14, FL - 100), (CANX - 250, WL - 30)], fill=(230, 210, 160), width=6) if sc.canoe and sc.canoe[0] < CANX + 60 and not sc.canoe[3] and sc.rope else None
    return img
def post_actor(img, d, a, t, sc):
    if a["kind"] in ("papa", "kid") and sc.vests and abs(a.get("tilt", 0.0)) < 40: vest_on(d, a)
    if a["kind"] != "papa" or abs(a.get("tilt", 0.0)) > 60: return img
    if sc.lily: lily_hat(d, a, t)
    if sc.net: net_on(d, a, t, sc.fish)
    if sc.cattails: cattails_on(d, a, t)
    return img
def post_fx(img, sc):
    if sc.bg == "strip": return img
    if sc.wet: water_front(img, t=sc.t)
    if sc.canoe is not None:
        x, wl, rot, flip, sq = sc.canoe; d = ImageDraw.Draw(img); canoe(d, x, wl, 1.0, rot, flip, sq)
    if sc.canoehat:
        P = sc.A.get("papa")
        if P is not None and not P.get("nodraw"): canoe_hat(ImageDraw.Draw(img), P, sc.t)
    return img
def bubble_adjust(who, a, hx, hy, sc):
    if who == "oscar" and (sc.osjug or a.get("juggle", 0) > 0.05):
        hx = hx - 420 if hx > 700 else hx + 420; hy = max(hy, 330)
    if who == "papa" and (sc.canoehat or sc.net or sc.lily): hy -= 150
    return hx, max(150, hy)

# ---------------- beats ----------------
def basket(d, x, base, s=1.0, n=3):
    d.rounded_rectangle([x - 110 * s, base - 120 * s, x + 110 * s, base], radius=int(20 * s), fill=(210, 160, 90), outline=OUTL, width=5)
    for k in range(4): d.line([(x - 100 * s, base - 100 * s + 28 * k * s), (x + 100 * s, base - 100 * s + 28 * k * s)], fill=(170, 120, 60), width=4)
    d.arc([x - 80 * s, base - 220 * s, x + 80 * s, base - 60 * s], 180, 360, fill=OUTL, width=max(4, int(12 * s)))
    for k in range(n): apple(d, x - 50 * s + 50 * k * s, base - 125 * s, 24 * s, APPLES[k])
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, oscar=False); Kd = sc.A["kid"]; P = sc.A["papa"]; sc.rope = True
    sc.over.append(lambda img, d: basket(d, 620, FL - 10, 1.0))
    if u < 3.4: Kd.update(arm=170, arm_l=-60, laugh=u > 0.8, feet=hop(u, 6, 30), look=(30, -30))
    if 0.8 < u < 3.4: sc.word("CANOE DAY!", 1000, 300, 110, RED, u - 0.8)
    if 3.8 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True, look=(40, -10))
    if u > 7.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 30)); P.update(arm=150, arm_l=-150, laugh=True)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 620, "Lake Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc): sc.rope = True; cast(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_icon(d, k, cx, cy):
    if k == 0: d.rounded_rectangle([cx - 40, cy - 30, cx + 40, cy + 60], radius=14, fill=VEST, outline=OUTL, width=4); d.line([(cx - 40, cy + 15), (cx + 40, cy + 15)], fill=OUTL, width=5)
    elif k == 1: paddle(d, cx, cy - 10, 0.4, 0.5)
    elif k == 2: canoe(d, cx, cy + 10, 0.2)
    elif k == 3: basket(d, cx, cy + 50, 0.45)
    else: canoe(d, cx - 10, cy + 20, 0.17); heart(d, cx + 50, cy - 40, 18)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; sc.rope = True; cast(sc, oscar=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: LK.plan_card(d, 1240, 330, 1000, 330, step, u, ["VESTS", "PADDLES", "CANOE", "PICNIC", "CANOE TRIP!"], plan_icon))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=260); sc.A["frog"].update(x=420)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1240, 600), "= CANOE TRIP!", 80, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; sc.rope = True; cast(sc, oscar=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    Kd.update(x=380, look=(40, 0)); P.update(x=700, look=(40, 0)); sc.A["frog"].update(x=520)
    bx = 1000; nleft = 3 if u < ROLL_M else 0
    sc.over.append(lambda img, d: basket(d, bx, FL - 10, 1.0, nleft))
    # apples roll off the dock and plop into the lake
    if ROLL_M < u < SPL_M + 0.6:
        for k in range(3):
            q = clamp((u - ROLL_M - 0.15 * k) / (SPL_M - ROLL_M)); ax = bx + 30 + (DOCK_X1 + 120 - bx) * q
            ay = FL - 30 - 26 if ax < DOCK_X1 else FL - 56 + (ax - DOCK_X1) ** 2 / 40
            if ay < WL + 30: sc.over.append(lambda img, d, ax=ax, ay=ay, k=k: apple(d, ax, ay, 24, APPLES[k]))
        if u > SPL_M: sc.over.append(lambda img, d: splash_burst(d, DOCK_X1 + 140, WL, 90 * clamp((u - SPL_M) / 0.4), 10, 2))
        Kd.update(arm=170, arm_l=-170, mouth=0.9, brows=1); P.update(arm=150, arm_l=-150, mouth=0.8, brows=1)
    # Oscar pops out of the lake juggling the apples, then hops onto the dock
    if u > POP_M:
        q = u - POP_M
        if q < 3.6: ox, of = DOCK_X1 + 200, WL + 260 - 300 * ease(clamp(q / 0.5))
        else: ox, of = arc((DOCK_X1 + 200, WL - 40), (1120, FL), clamp((q - 3.6) / 0.8), 200)
        if q < 0.5: sc.over.append(lambda img, d: splash_burst(d, DOCK_X1 + 200, WL, 120, 12, 5))
        jg = 1.0 if q < 7.0 else 0.0
        os_at(sc, ox, of, z=5, juggle=jg, balls=[APPLES[0], APPLES[1], APPLES[2]], laugh=0.6 < q < 3.4, mirror=True, look=(-30, 0))
        if 0.4 < q < 2.8: sc.word("JUGGLE TIME!", 1250, 260, 110, OSC, q - 0.4)
        if 4.0 < q < 7.0: sc.word("WHO'S THAT?!", 700, 260, 100, RED, q - 4.0)
        if 6.4 < q < 9.0: sc.word("OSCAR THE OTTER!", 1150, 300, 90, OSC, q - 6.4)
        if q > 7.0: sc.over.append(lambda img, d: basket(d, bx, FL - 10, 1.0, 3))
    sc.wet = True; sc.canoe = (CANX, WL - 70, 0.04 * math.sin(t * 1.5), False, 1.0)
    if 12.0 < u < 14.4: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    if u > 14.4: Kd.update(laugh=True, arm=150, arm_l=-150); sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 5)) * 60)

@v
def V_song1(sc):
    t = sc.t; sc.rope = True; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 380), ("papa", 760)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    O = sc.A["oscar"]; O.update(x=1080 + 30 * math.sin(ph * math.pi / 4), laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li in (4, 5): O.update(juggle=1.0, balls=APPLES[:3], laugh=False, mouth=0.6)
    if li in (6, 7):
        for nm in ("kid", "papa"): sc.A[nm].update(arm=95 + 60 * math.sin(ph * math.pi), arm_l=-95 + 60 * math.sin(ph * math.pi), tilt=10 * math.sin(ph * math.pi))
    sc.canoe = (CANX, WL - 70 + 4 * math.sin(t * 2), 0.04 * math.sin(t * 1.5), False, 1.0)

@v
def V_count(sc):
    u, t = sc.u, sc.t; sc.rope = True; cast(sc); O = sc.A["oscar"]
    sc.A["kid"].update(look=(30, -10), x=300); sc.A["papa"].update(look=(30, -10), x=620); sc.A["frog"].update(x=440)
    n = sum(1 for st in COUNT_C if u >= st)
    O.update(x=1000, juggle=1.0 if n else 0.0, balls=APPLES[:max(1, n)], laugh=n == 5)
    for k, st in enumerate(COUNT_C):
        if st - 0.5 < u < st:
            q = clamp((u - st + 0.5) / 0.5); ex, ey = arc((620, 700), (1000, 560), q, 200)
            sc.over.append(lambda img, d, ex=ex, ey=ey, k=k: apple(d, ex, ey, 24, APPLES[k]))
            sc.A["papa"].update(arm=150, arm_l=-30)
        if st < u < st + 1.4: sc.word(str(k + 1), 1000, 260, 110, RC[k], u - st)
    sc.ui.append(LK.dots_ui(n, 5, draw=lambda d, x, cy: apple(d, x, cy, 18)))
    if u > 8.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 470), "5 apples!", 100, RED, pop(u - 8.6, 0.3)))
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)

# ---------------- TRY 1: the wobbly canoe -> SPLASH -> LILY PAPA ----------------
@v
def V_try1(sc):
    u, t = sc.u, sc.t; sc.rope = True; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["oscar"]; F = sc.A["frog"]
    Kd.update(x=420); F.update(x=560); O.update(x=760, mirror=True)
    badge_ui(sc, 1, "THE WOBBLE!", ORANGE, None if u < 19.0 else False)
    if u < STEP1: P.update(x=PX + (1150 - PX) * ease(clamp(u / STEP1)), mirror=False, run=0.5, look=(40, 0))
    elif u < WOB1:
        x_, f_ = arc((1150, FL), (CANX, WL - 40), clamp((u - STEP1) / 0.8), 120); P.update(x=x_, feet=f_, mirror=False, arm=95, arm_l=-95)
    elif u < FALL1:
        r = u - WOB1; rot = 0.25 * math.sin(r * 6) * (0.5 + r / 4)
        sc.canoe = (CANX, WL - 70, rot, False, 1.0)
        P.update(x=CANX + 200 * math.sin(rot), feet=WL - 40, tilt=-math.degrees(rot) * 1.6, arm=170 + 20 * math.sin(r * 9), arm_l=-170 + 20 * math.sin(r * 9 + 1), mouth=0.9, brows=1, mirror=False, z=0)
        if r < 2.0: sc.word("WOBBLE WOBBLE!", 1150, 340, 100, ORANGE, r % 2.0)
        if r > 0.6: Kd.update(arm=150, arm_l=-150, mouth=0.8, brows=1)
    elif u < UP1:
        r = u - FALL1; P.update(nodraw=True); sc.canoe = (CANX + 80 * r, WL - 70, -0.1 * (1 - r), False, 1.0)
        sc.over.append(lambda img, d: splash_burst(d, CANX - 150, WL, 60 + 160 * clamp(r / 0.4), 16, 7))
        sc.word("SPLASH!", 1450, 300, 140, BLUE, r); sc.shake = 6 * max(0.0, 1 - r)
    else:
        r = u - UP1; sc.canoe = (CANX + 96, WL - 70, 0.03 * math.sin(t), False, 1.0)
        rise = ease(clamp(r / 0.5)); sc.lily = True
        P.update(x=1420, feet=WL + 330 - 120 * rise, mirror=True, arm=150 if r > 1.2 else 95, arm_l=-150 if r > 1.2 else -95, laugh=r > 2.2, blink=r < 0.6, mouth=0.8 if 0.6 < r < 2.2 else None, z=0)
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 0.5: sc.over.append(lambda img, d: splash_burst(d, 1420, WL, 140, 14, 8))
        if 1.0 < r < 4.6 and not sc.hook: sc.word("LILY PAPA!", 900, 300, 120, GREEN, r - 1.0)
        if r > 1.0: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 2.0: O.update(laugh=True, arm=170, arm_l=-170)
        if u > FROG1:
            q = u - FROG1; hy = B.head_y(PS, P["feet"])
            fx, fy = arc((560, FL + 5), (1420 + 60, hy - 210), clamp(q / 0.8), 300)
            F.update(x=fx, feet=fy if q < 0.8 else hy - 210 - 20 * abs(math.sin(q * 5)), z=9, noshadow=True, laugh=q > 0.8)
            if 1.0 < q < 3.0: sc.word("RIBBIT!", 1500, 260, 100, GREEN, q - 1.0)

# ---------------- TRY 2: one side only -> the canoe spins -> DIZZY PAPA ----------------
@v
def V_try2(sc):
    u, t = sc.u, sc.t; sc.rope = True; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["oscar"]; F = sc.A["frog"]
    Kd.update(x=420); F.update(x=560); O.update(x=900, mirror=True)
    badge_ui(sc, 2, "THE PADDLE!", YEL, None if u < 19.0 else False)
    cx_ = CANX - 60
    if u < SPIN2: sq, mir, spin = 1.0, False, 0.0
    elif u < 9.0:
        r = u - SPIN2; ang = r * 4.2 * min(1.0, r / 1.0); sq = math.cos(ang); mir = sq < 0; spin = 1.0
    elif u < FIX2: sq, mir, spin = 1.0, False, 0.0
    else: sq, mir, spin = 1.0, False, 0.0
    sc.canoe = (cx_ + (25 * min(u - FIX2, 6.0) if u > FIX2 else 0), WL - 70, 0.03 * math.sin(t * 2), False, max(0.4, abs(sq)))
    px_ = sc.canoe[0]
    P.update(x=px_, feet=WL - 40, z=0, mirror=mir, arm=60, arm_l=-150, look=(30, 0))
    pang = -0.5 + 0.4 * math.sin(t * 6)
    def pad(img, d):
        side = 1 if not mir else -1
        paddle(d, px_ + side * 170, WL - 120, 0.9, pang * side)
    sc.over.append(pad)
    if spin:
        r = u - SPIN2; P.update(tilt=8 * math.sin(r * 5), mouth=0.8 if r > 4 else None, laugh=r < 4, blink=False)
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 2.4: sc.word("ROUND AND ROUND!", 1100, 260, 100, ORANGE, r)
        if 5.6 < r < 7.4 and not sc.hook: sc.word("DIZZY PAPA!", 1000, 280, 120, PURP, r - 5.6)
        if r > 3.6: sc.over.append(lambda img, d: [K.star(d, px_ + 120 * math.cos(t * 5 + j * 2.1), B.head_y(PS, WL - 40) - 200 + 30 * math.sin(t * 5 + j * 2.1), 18, YEL) for j in range(3)] if hasattr(K, "star") else [heart(d, px_ + 120 * math.cos(t * 5 + j * 2.1), B.head_y(PS, WL - 40) - 200, 16, YEL) for j in range(3)])
        if r > 1.6: cheer(sc, "kid", u)
    if 9.0 < u < FIX2:
        r = u - 9.0; P.update(brows=1, blink=True, tilt=6 * math.sin(r * 3))
        O.update(arm=170, arm_l=-60, mouth=0.7)
        sc.word("BOTH SIDES!", 900, 300, 110, OSC, r - 1.2) if r > 1.2 else None
    if u > FIX2:
        r = u - FIX2; left = (r * 1.6) % 2 < 1
        P.update(mirror=False, laugh=r > 2.0, arm=60, arm_l=-150)
        sc.over.pop()
        sc.over.append(lambda img, d: paddle(d, px_ + (170 if left else -170), WL - 120, 0.9, (-0.5 if left else 0.5) + 0.3 * math.sin(t * 6)))
        sc.word("LEFT!" if left else "RIGHT!", 1250, 300, 110, GREEN if left else BLUE, (r * 1.6) % 1.0) if r < 4.4 else None
        if r > 4.8: cheer(sc, "kid", u); O.update(laugh=True, arm=170, arm_l=-170)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; sc.rope = True; cast(sc)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "PADDLE!", 170, ORANGE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "SPLASH!", 170, BLUE, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "ROW!", 180, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, OSC, y=300))
    for nm in ("kid", "papa", "oscar"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: sw = math.sin(u * 5); a_.update(arm=95 + 50 * sw, arm_l=-95 + 50 * sw, tilt=10 * sw, mouth=0.8)
        if 5.4 < u < 8.4: a_.update(arm=170, arm_l=-170, feet=FL - 40 * abs(math.sin(u * 5)), laugh=True)
        if 9.4 < u < 13.4: op = (u * 1.25) % 1 < 0.5; a_.update(arm=95 if op else 40, arm_l=-95 if op else -40, laugh=True)
    if 5.4 < u < 8.4: sc.over.append(lambda img, d: splash_burst(d, 1500, WL, 160 * abs(math.sin((u - 5.4) * 2.1)), 14, int(u * 3)))

@v
def V_froggy(sc):
    u, t = sc.u, sc.t; sc.rope = True; cast(sc); F = sc.A["frog"]; O = sc.A["oscar"]
    sc.A["papa"].update(x=420, look=(40, -20)); O.update(x=1500 - 40, feet=WL - 40, look=(-30, 10), mirror=True); sc.A["kid"].update(x=180, look=(40, -20))
    sc.canoe = (1460, WL - 70, 0.03 * math.sin(t * 2), False, 1.0)
    wig = 10.4 < u < 11.0; lift = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0; sh = 4.0 < u < 7.0
    def bks(img, d):
        for i, x in enumerate(BUCK):
            xx = x + (90 * math.sin(u * 5 + i * 2.1) if sh else 0) + (10 * math.sin(t * 25) if (wig and i == 2) else 0)
            bucket(d, xx, FL - 10, 0.75, [RED, YEL, BLUE][i], lift if i == 1 else 0.0)
    sc.over.append(bks)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (BUCK[1], FL - 60), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=BUCK[1], feet=FL - 10 - 120 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
        sc.word("PEEKABOO!", BUCK[1], 340, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, BUCK[1], 600, u - 11.6, 26, seed=4))
    if sh: sc.word("SHUFFLE, SHUFFLE!", 960, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (900, 140), "Which bucket is Froggy under?", 84, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, BUCK[i], 600, 90, [RED, ORANGE, BLUE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", BUCK[2], 560, 90, PINK, u - 10.4)
    if u > 13.6: O.update(laugh=True, juggle=1.0 if u < 16 else 0.0)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the canoe flips -> Papa walks out WEARING it = CANOE PAPA (hook) ----------------
PADX = 1800
@v
def V_try3(sc):
    u, t = sc.u, sc.t; sc.rope = True; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["oscar"]; F = sc.A["frog"]
    Kd.update(x=480); F.update(x=620); O.update(x=860, mirror=True)
    badge_ui(sc, 3, "THE FLIP!", RED, None if u < 20.0 else False)
    if u < FLIP3:
        sc.over.append(lambda img, d: paddle(d, PADX + 10 * math.sin(t * 2), WL - 10, 0.9, 1.45))
        if u < TIP3:
            sc.canoe = (CANX, WL - 70, 0.03 * math.sin(t * 2), False, 1.0)
            P.update(x=CANX, feet=WL - 40, z=0, mirror=False, arm=95, arm_l=-30, look=(40, 10), tilt=-8 * clamp((u - REACH3) / 0.6))
        else:
            r = (u - TIP3) / (FLIP3 - TIP3); rot = 0.6 * r * r
            sc.canoe = (CANX + 40 * r, WL - 70, rot, False, 1.0)
            P.update(x=CANX + 120 * r, feet=WL - 40 - 60 * r, z=0, mirror=False, arm=170, arm_l=-170, mouth=0.9, brows=1, tilt=-20 - 50 * r)
            sc.word("UH-OH!", 1100, 300, 110, RED, u - TIP3)
    elif u < RISE3:
        r = (u - FLIP3) / (RISE3 - FLIP3); P.update(nodraw=True)
        sc.canoe = (CANX + 40 + 60 * r, WL - 80, 0.6 + (math.pi - 0.6) * ease(clamp(r / 0.5)), False, 1.0) if r < 0.5 else (CANX + 100, WL - 80, 0.0, True, 1.0)
        sc.over.append(lambda img, d: splash_burst(d, CANX + 80, WL, 80 + 200 * clamp(r / 0.5), 18, 11))
        sc.word("SPLOOOSH!", 1400, 260, 140, BLUE, u - FLIP3); sc.shake = 8 * max(0.0, 1 - r)
    else:
        r = u - RISE3; sc.canoe = None; sc.canoehat = True
        if r < OUT3 - RISE3:
            q = r / (OUT3 - RISE3); x_ = CANX + 100 - (CANX + 100 - 1360) * ease(q); f_ = WL + 300 - 280 * ease(q)
        else: x_, f_ = 1360, WL + 20
        P.update(x=x_, feet=f_, z=0, mirror=True, arm=150 + 15 * math.sin(r * 5), arm_l=-150 - 15 * math.sin(r * 5), tilt=6 * math.sin(r * 4),
                 mouth=0.8 if r < 1.6 else None, laugh=r > 6.0, blink=r < 0.4)
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 0.4: sc.over.append(lambda img, d: splash_burst(d, x_, WL, 150, 14, 12))
        if 0.6 < r < 4.2 and not sc.hook: sc.word("CANOE PAPA!", 760, 300, 120, RED, r - 0.6)
        if r > 1.2: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if 10.0 - RISE3 < r: O.update(juggle=1.0 if r < 11.4 else 0.0, laugh=True)
        if 12.0 < u:
            q = u - 12.0; hy = B.head_y(PS, P["feet"])
            fx, fy = arc((620, FL + 5), (x_ - 40, hy - 260), clamp(q / 0.7), 300)
            F.update(x=fx, feet=fy if q < 0.7 else hy - 255 - 10 * abs(math.sin(q * 6)), z=9, noshadow=True, laugh=q > 0.7)
            if 0.7 < q < 2.0: sc.word("KNOCK KNOCK!", 1150, 200, 90, GREEN, q - 0.7)
        if 15.4 < u < 18.0: P.update(brows=1, look=(-30, -10))
        if u > 18.4: P.update(laugh=True, arm=170, arm_l=-170); O.update(laugh=True, arm=170, arm_l=-60)

@v
def V_bonk(sc):
    sc.rope = True; cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 180))

# ---------------- TRY 4: the net + a big fish = FISHY PAPA ----------------
@v
def V_try4(sc):
    u, t = sc.u, sc.t; sc.rope = True; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["oscar"]; F = sc.A["frog"]
    Kd.update(x=300); F.update(x=440); O.update(x=620, mirror=True)
    badge_ui(sc, 4, "THE NET!", TEAL, None if u < 17.0 else False)
    P.update(x=1080, mirror=False, look=(40, 10))
    hy = B.head_y(PS, FL)
    padx = 1560 + 30 * math.sin(t)
    if u < FLIP4: sc.over.append(lambda img, d: paddle(d, padx, WL - 10, 0.9, 1.45))
    if u < FLIP4:
        sw = math.sin((u - SWING4) * 5.2) if u > SWING4 else 0.0
        nx_, ny_ = 1080 + 200 + 260 * (0.5 + 0.5 * sw), WL - 60
        def netd(img, d, nx_=nx_, ny_=ny_):
            d.line([(1140, hy + 220), (nx_, ny_)], fill=PLANK_D, width=14)
            d.ellipse([nx_ - 90, ny_ - 30, nx_ + 90, ny_ + 30], outline=OUTL, width=8)
            for k in range(5): d.line([(nx_ - 80 + 40 * k, ny_), (nx_ - 40 + 20 * k, ny_ + 110)], fill=(250, 250, 250), width=3)
        sc.over.append(netd)
        P.update(arm=120, arm_l=-60)
        if u > SWING4: sc.word("SWISH!", 1500, 300, 100, TEAL, (u - SWING4) % 0.6)
        if u > FISH4:
            q = u - FISH4; fx, fy = arc((1700, WL + 40), (nx_, ny_ - 20), clamp(q / 0.9), 380)
            sc.over.append(lambda img, d: big_fish(d, fx, fy, 1.1, -0.6 + q))
            if q < 0.5: sc.over.append(lambda img, d: splash_burst(d, 1700, WL, 120, 12, 14))
            sc.word("A BIG FISH!", 1300, 240, 110, ORANGE, q)
            Kd.update(arm=170, arm_l=-170, mouth=0.9, brows=1)
    else:
        r = u - FLIP4; sc.net = True; sc.fish = r < SHAKE4 - FLIP4
        P.update(arm=150 + 20 * math.sin(r * 8), arm_l=-150 - 20 * math.sin(r * 8 + 1), mouth=0.8 if r < 1.6 else None, laugh=r > 2.0, blink=r < 0.5, tilt=5 * math.sin(r * 9))
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 1.2: sc.word("FLOP!", 1300, 280, 120, ORANGE, r)
        if 6.0 - FLIP4 < r < 9.0 - FLIP4: sc.word("FLIP-FLAP!", 1350, 300, 100, ORANGE, r - (6.0 - FLIP4))
        if 7.2 < u < 12.0 and not sc.hook: sc.word("FISHY PAPA!", 600, 300, 110, ORANGE, u - 7.2)
        if r > 1.4: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if u > SHAKE4:
            q = u - SHAKE4; fx, fy = arc((1100, hy - 200), (1650, WL + 30), clamp(q / 0.9), 300)
            if q < 0.9: sc.over.append(lambda img, d: big_fish(d, fx, fy, 1.0, q * 4))
            elif q < 1.5: sc.over.append(lambda img, d: splash_burst(d, 1650, WL, 120, 12, 16))
            P.update(arm=170, arm_l=-60, laugh=True)
            if q > 0.9 and q < 3: sc.word("BYE-BYE, FISHY!", 1300, 260, 90, BLUE, q - 0.9)
        O.update(laugh=r > 1.0, arm=170, arm_l=-170)
        F.update(feet=FL + 5 - abs(math.sin(u * 5)) * 60, laugh=True)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; sc.rope = True; cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=860, feet=FL)
    sc.A["oscar"].update(x=1100, look=(-10, 20), brows=2, mirror=False)
    sc.A["kid"].update(brows=2, look=(20, 10), x=560, arm=120, arm_l=-30); sc.A["frog"].update(x=680)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; sc.rope = True; cast(sc); O = sc.A["oscar"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    O.update(x=1100, arm=150, arm_l=-40, look=(-10, 10)); P.update(look=(30, 10), x=820); Kd.update(x=520); sc.A["frog"].update(x=650)
    sc.ui.append(LK.steps_ui(u, STEPS))
    if 1.0 < u < 3.6: sc.vests = True; sc.word("VEST ON!", 820, 300, 90, ORANGE, u - 1.0)
    elif 3.6 <= u < 5.4: sc.vests = True; sc.word("SIT DOWN!", 1450, 300, 90, BLUE, u - 3.6)
    elif 5.4 <= u < 7.4:
        sc.vests = True; sc.word("BOTH SIDES!", 1450, 300, 90, GREEN, u - 5.4)
        lt = (u * 1.5) % 2 < 1; sc.over.append(lambda img, d: paddle(d, CANX + (170 if lt else -170), WL - 120, 0.9, -0.5 if lt else 0.5))
    elif 7.4 <= u < 10.6: sc.vests = True; O.update(laugh=True, arm=170, arm_l=-170); sc.word("TOGETHER!", 1100, 300, 90, PURP, u - 7.4)
    sc.vests = u > 1.0
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: O.update(laugh=True, juggle=1.0)

@v
def V_song2(sc):
    t = sc.t; u = sc.u; sc.rope = True; cast(sc); sc.vests = True; b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in CL_T if t >= x)
    sc.canoe = (1530, WL - 70, 0.04 * math.sin(t * 2), False, 1.0)
    def row(img, d):
        d.rounded_rectangle([440, 40, 1560, 200], radius=40, fill=(255, 255, 255), outline=OUTL, width=6)
        for k in range(10):
            x, y = 520 + 110 * k, 120
            if k < n: q = pop(t - CL_T[k], 0.3); paddle(d, x, y - 20, 0.32 * (0.6 + 0.4 * q), 0.4)
            else: d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(215, 225, 240))
    sc.ui.append(row)
    jump = any(ht < t < ht + 0.45 for ht in CL_T)
    for nm, x in (("kid", 1420), ("papa", 1640)):
        sc.A[nm].update(x=x, feet=WL - 40, z=0, laugh=True, mirror=False, arm=95 + 60 * math.sin(ph * math.pi), arm_l=-95 + 60 * math.sin(ph * math.pi), tilt=8 * math.sin(ph * math.pi))
    sc.over.append(lambda img, d: [paddle(d, x + 160, WL - 100, 0.8, -0.5 + 0.5 * math.sin(ph * math.pi)) for x in (1420, 1640)])
    sc.A["oscar"].update(x=1000, laugh=True, juggle=1.0, feet=FL - (30 if jump else 0))
    sc.A["frog"].update(x=780, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(CL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), 520 + 110 * k, 290, 90, RC[k % 6], t - ht)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: the rope comes loose, Froggy drifts away in the canoe ----------------
def canoe_x(u):
    if u < LOOSE_U: return CANX
    return CANX + 40 * (u - LOOSE_U) + 30 * (u - LOOSE_U) ** 2
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cxx = canoe_x(u); sc.rope = u < LOOSE_U; sc.vests = True
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; O = sc.A["oscar"]
    P.update(x=820); Kd.update(x=520); O.update(x=1060, mirror=False); F.update(x=660)
    sc.canoe = (cxx, WL - 70, 0.04 * math.sin(t * 2), False, 1.0) if cxx < W + 400 else None
    top = WL - 40
    if u < HOPIN_U: cheer(sc, "kid", u)
    elif u < HOPIN_U + 0.8: fx, fy = arc((660, FL + 5), (CANX, top), (u - HOPIN_U) / 0.8, 320); F.update(x=fx, feet=fy, z=9, noshadow=True)
    elif cxx < W + 300: F.update(x=cxx, feet=top + 3 * math.sin(t * 3), z=0, noshadow=True, arm=150, arm_l=-150, laugh=True)
    else: F.update(nodraw=True)
    if LOOSE_U < u < LOOSE_U + 1.6: sc.word("UH-OH! THE ROPE!", 1150, 300, 100, RED, u - LOOSE_U)
    if LOOSE_U + 1.6 < u < AWAY_U + 1: sc.word("DRIFT, DRIFT...", 1300, 330, 100, BLUE, u - LOOSE_U - 1.6)
    if u > LOOSE_U: P.update(arm=170, arm_l=-60, look=(40, 0), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, 0), laugh=False)
    if 11.6 < u < 14.0: O.update(laugh=True, arm=170, arm_l=-60)
    if u > 14.0:
        P.update(x=820 + 1400 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8, mirror=False)
        Kd.update(x=520 + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8, mirror=False)
        sc.A["star"].update(x=960 + 1000 * ease(clamp((u - 15.4) / 2.0)))
        O.update(x=1060 + 1200 * ease(clamp((u - 14.6) / 1.6)), run=1.0, mirror=True)

# ---------------- chase along the lakeside path ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def canoe_ahead(sc, x, u, t):
    sc.back.append(lambda img, d: canoe(d, x, 700 + 6 * math.sin(t * 2), 0.6, 0.05 * math.sin(t * 2)))
    sc.actor("frog", "frog", x, 690 + 6 * math.sin(t * 2), 0.32, z=0, noshadow=True, arm=150, arm_l=-150, laugh=True)
def log_obs(d, x):
    d.rounded_rectangle([x - 200, FL - 110, x + 200, FL - 10], radius=50, fill=(150, 100, 60), outline=OUTL, width=6)
    d.ellipse([x + 150, FL - 110, x + 250, FL - 10], fill=(220, 180, 120), outline=OUTL, width=6)
    for k in range(3): d.arc([x + 165 + 10 * k, FL - 95 + 10 * k, x + 235 - 10 * k, FL - 25 - 10 * k], 0, 360, fill=(170, 120, 70), width=3)
def branch(d, x):
    d.rectangle([x + 240, 200, x + 300, FL - 80], fill=(130, 90, 60), outline=OUTL, width=5)
    d.line([(x + 270, FL - 560), (x - 320, FL - 520)], fill=OUTL, width=40); d.line([(x + 270, FL - 560), (x - 320, FL - 520)], fill=(130, 90, 60), width=28)
    for k in range(6): d.ellipse([x - 320 + 100 * k - 60, FL - 640, x - 320 + 100 * k + 60, FL - 520], fill=(80, 165, 80), outline=OUTL, width=3)
    d.ellipse([x + 120, 60, x + 420, 330], fill=(80, 165, 80), outline=OUTL, width=4)
def mud(d, x):
    d.ellipse([x - 260, FL - 30, x + 260, FL + 40], fill=(130, 90, 55), outline=OUTL, width=5)
    for k in range(4): d.ellipse([x - 180 + 110 * k, FL - 10, x - 140 + 110 * k, FL + 10], fill=(160, 115, 75))
def cattail_patch(d, x):
    for j in range(12):
        xx = x - 180 + 32 * j; top = FL - 330 - 40 * (j % 3)
        d.line([(xx, FL), (xx + 8, top)], fill=(90, 150, 60), width=8)
        d.ellipse([xx - 14, top + 20, xx + 22, top + 110], fill=(140, 85, 45), outline=OUTL, width=3)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED; sc.wet = False; sc.vests = True; sc.canoe = None
    canoe_ahead(sc, chase_hx(u), u, t)
    P = LK.runner(sc, "papa", PXC, FL, PS, u); Kd = LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    def at(ev): return gx(ev) - sc.scroll
    evs = [("hop", EV[0][1], log_obs, "back", "HOP!", PURP), ("duck", EV[1][1], branch, "over", "DUCK!", GREEN),
           ("slide", EV[2][1], mud, "under", "SLIDE!", ORANGE), ("bump", EV[3][1], cattail_patch, "mid", "FLUFF!", (140, 85, 45))]
    if LK.chase_events(sc, P, Kd, u, PAPA_LAG, PXC, FL, evs, at): sc.cattails = True
    su = EV[3][1] + PAPA_LAG
    if su < u < su + 1.6: sc.word("CATTAIL PAPA!", 1450, 430, 100, (140, 85, 45), u - su - 0.3)
    if u < 40.4: os_at(sc, PXC + 330 + 20 * math.sin(u * 2), FL - abs(math.sin(u * 5 + 2)) * 18, z=3, mirror=True, run=1.0, arm=95, arm_l=-95, tilt=8)
    else:
        q = u - 40.4; ox, oy = arc((PXC + 330, FL), (PXC + 700, 720), clamp(q / 0.8), 260)
        if q < 0.8: os_at(sc, ox, oy, z=3, mirror=True, arm=170, arm_l=-170, tilt=-40)
        else: os_at(sc, PXC + 700 + 300 * (q - 0.8), 760, z=0, mirror=True, arm=170, arm_l=-60, laugh=True, s=0.3)
        if 0.6 < q < 1.4: sc.back.append(lambda img, d: splash_burst(d, PXC + 700, 710, 100, 10, 21))
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT CANOE!", u + 0.3, RED, y=300))

def quiz_icon(d, i, cx, cy, s):
    if i == 0: big_fish(d, cx, cy, 0.8 * s)
    elif i == 1:
        d.rounded_rectangle([cx - 80 * s, cy - 30 * s, cx + 80 * s, cy + 30 * s], radius=int(20 * s), fill=RED, outline=OUTL, width=4)
        d.polygon([(cx - 50 * s, cy - 30 * s), (cx + 30 * s, cy - 30 * s), (cx + 10 * s, cy - 70 * s), (cx - 40 * s, cy - 70 * s)], fill=(200, 235, 255), outline=OUTL)
        for wx in (-45, 45): d.ellipse([cx + wx * s - 22 * s, cy + 12 * s, cx + wx * s + 22 * s, cy + 56 * s], fill=(60, 60, 70), outline=OUTL, width=3)
    else:
        d.polygon([(cx - 70 * s, cy + 40 * s), (cx + 70 * s, cy + 40 * s), (cx + 60 * s, cy - 20 * s), (cx - 60 * s, cy - 20 * s)], fill=(250, 210, 230), outline=OUTL)
        d.rectangle([cx - 60 * s, cy - 40 * s, cx + 60 * s, cy - 20 * s], fill=(255, 255, 255), outline=OUTL, width=3)
        d.ellipse([cx - 14 * s, cy - 70 * s, cx + 14 * s, cy - 42 * s], fill=RED, outline=OUTL, width=3)
@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED; sc.wet = False; sc.vests = True; sc.canoe = None
    canoe_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    LK.runner(sc, "papa", PXC, FL, PS, u); LK.runner(sc, "kid", KXC, FL, KS, u, 1.0); sc.cattails = True
    sc.veil = 0.55; sc.bubbles = False
    def q(img, d):
        B.big_text(d, (W / 2, 120), "Who lives in the lake?", 90, BLUE, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "A fish"), ("B", "A car"), ("C", "A cake")], u - 1.0, 0 if u > 11.0 else None, quiz_icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "A FISH! Splish, splash!", 100, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.rope = False; sc.vests = True; sc.cattails = u < HEAD_U; sc.wet = True
    cxx = 2100 - (2100 - 1450) * ease(clamp(u / STUCK_U))
    if u > PUSH_U: cxx = 1450 - 150 * ease(clamp((u - PUSH_U) / 2.4))
    sc.canoe = (cxx, WL - 70, 0.05 * math.sin(t * 3) + (0.1 * math.sin(t * 20) if STUCK_U < u < PUSH_U else 0), False, 1.0)
    top = WL - 40
    # Oscar swims in from the right and pushes the canoe to the dock
    if u > STUCK_U:
        q = u - STUCK_U; ox = 2050 - (2050 - (cxx + 300)) * ease(clamp(q / 1.4))
        os_at(sc, ox, WL + 200, z=0, mirror=True, arm=150, arm_l=-60, laugh=q > 1.6, s=NS)
        if PUSH_U < u < PUSH_U + 2.4: sc.word("PUSH! SQUEAK!", 1400, 300, 100, OSC, u - PUSH_U)
    # Froggy: bouncing in the canoe -> flies out -> juggled by Oscar with two apples -> lands on Papa's head
    hy = B.head_y(PS, FL)
    if u < FLY_U: sc.actor("frog", "frog", cxx, top + 3 * math.sin(t * 3) - (abs(math.sin(t * 6)) * 60 if u > PUSH_U + 2.4 else 0), 0.5, z=0, noshadow=True, arm=150, arm_l=-150, laugh=True)
    elif u < CATCH_U:
        q = (u - FLY_U) / (CATCH_U - FLY_U); fx, fy = arc((cxx, top), (cxx + 300, WL - 500), q, 400)
        sc.actor("frog", "frog", fx, fy, 0.5, z=9, noshadow=True, rot=q * 360, laugh=True)
        sc.word("WHEEE!", 1300, 260, 120, GREEN, u - FLY_U)
    elif u < HEAD_U:
        q = u - CATCH_U; jx, jy = cxx + 300, WL - 330
        def jug(img, d, q=q):
            LK.juggle_loop(d, jx, jy, sc.t, ["frog", APPLES[0], APPLES[1]], 300, 260,
                           draw=lambda d, ix, iy, it, k: apple(d, ix, iy, 26, it) if it != "frog" else None)
        sc.osjug = True; sc.over.append(jug)
        ph = (sc.t * 1.6) % 1.0
        if ph < 0.5: qq = ph / 0.5; fxx = jx - 150 + 300 * qq; fyy = jy - 4 * 260 * qq * (1 - qq)
        else: qq = (ph - 0.5) / 0.5; fxx = jx + 150 - 300 * qq; fyy = jy + 30 * math.sin(math.pi * qq)
        sc.actor("frog", "frog", fxx, fyy + 60, 0.42, z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
        if q < 2.4: sc.word("JUGGLE TIME!", 1250, 220, 110, OSC, q)
    else:
        q = u - HEAD_U; fx, fy = arc((cxx + 300, WL - 330), (PX, hy - 240), clamp(q / 0.8), 300)
        sc.actor("frog", "frog", fx, fy if q < 0.8 else hy - 240 - 20 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.5, z=8, noshadow=True, laugh=True)
    sc.actor("papa", "papa", PX, hop(u, 6, 30) if HEAD_U + 0.8 < u < HEAD_U + 3 else FL, PS, z=4, mirror=False, arm=170 if u > FLY_U else 30, arm_l=-170 if u > FLY_U else -30,
             laugh=u > HEAD_U + 0.6, look=(40, -20), brows=1 if FLY_U < u < HEAD_U else 0, mouth=0.9 if FLY_U < u < CATCH_U else None) if True else None
    if sc.A["papa"].get("mouth") is None: sc.A["papa"].pop("mouth", None)
    sc.actor("kid", "kid", 520, hop(u, 7, 40) if HEAD_U + 0.8 < u < HEAD_U + 4 else FL, KS, z=5, mirror=False, arm=150 if u > FLY_U else 40, arm_l=-150 if u > FLY_U else -30, laugh=u > HEAD_U + 0.6, look=(30, -20))
    sc.actor("star", "star", 700 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > HEAD_U + 1.4: sc.over.append(lambda img, d: [heart(d, 600 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])

# ---------------- FINAL: a proper paddle all together + the shore picnic ----------------
@v
def V_final(sc):
    u, t = sc.u, sc.t; sc.rope = u < 6.0; sc.vests = True; sc.sun = True
    if u < 10.0:
        cxx = CANX - 40 + (0 if u < 6.8 else 60 * (u - 6.8)); sc.canoe = (cxx, WL - 70, 0.04 * math.sin(t * 2), False, 1.0)
        cast(sc, papa=False, kid=False, frog=False)
        if u < 2.4:
            for k, (nm, x0) in enumerate((("kid", 420), ("papa", 760))): sc.actor(nm, nm, x0, FL, PS if nm == "papa" else KS, z=1, mirror=False, laugh=True, arm=150, arm_l=-60)
            if u > 0.6: sc.word("VESTS ON!", 900, 300, 100, ORANGE, u - 0.6)
        else:
            q = clamp((u - 2.4) / 1.2)
            for nm, off in (("kid", -150), ("papa", 120)):
                x0 = 420 if nm == "kid" else 760; x_, f_ = arc((x0, FL), (cxx + off, WL - 40), q, 160)
                sc.actor(nm, nm, x_ if q < 1 else cxx + off, f_ if q < 1 else WL - 40, PS if nm == "papa" else KS, z=0, mirror=False, laugh=True,
                         arm=95 + 60 * math.sin(t * 3) if u > 6.8 else 150, arm_l=-95 + 60 * math.sin(t * 3) if u > 6.8 else -60)
            sc.actor("frog", "frog", cxx + 10, WL - 40, 0.42, z=0, noshadow=True, laugh=True, arm=150, arm_l=-150)
            if u > 6.8: sc.over.append(lambda img, d: [paddle(d, cxx + off + 150, WL - 100, 0.8, -0.5 + 0.5 * math.sin(t * 3)) for off in (-150, 120)])
            if 3.6 < u < 6.4: sc.word("SIT IN THE MIDDLE!", 900, 300, 90, BLUE, u - 3.6)
            if 7.0 < u < 9.6: sc.word("TOGETHER!", 1100, 260, 120, PURP, u - 7.0)
        sc.A["oscar"].update(x=960, laugh=True, arm=170, arm_l=-60)
    else:
        sc.canoe = None; sc.wet = True; r = u - 10.0
        cast(sc); sc.A["papa"].update(x=760, laugh=True, arm=150, arm_l=-60); sc.A["kid"].update(x=420, laugh=True)
        O = sc.A["oscar"]; O.update(x=1080, juggle=1.0, balls=[APPLES[0], (240, 220, 150), APPLES[1], (255, 200, 40)], laugh=True)
        sc.under.append(lambda img, d: (d.rectangle([300, FL - 30, 1240, FL + 10], fill=(240, 90, 90)), [d.rectangle([300 + 80 * k, FL - 30, 340 + 80 * k, FL + 10], fill=(255, 255, 255)) for k in range(12)]))
        sc.over.append(lambda img, d: basket(d, 560, FL + 20, 0.9, 3))
        if r < 2.4: sc.word("PICNIC TIME!", 900, 280, 110, ORANGE, r)
        if r > 4.0: cheer(sc, "kid", u)
        if u > 15.4: sc.word("BEST CANOE DAY!", 900, 260, 100, OSC, u - 15.4)

@v
def V_dance(sc):
    u, t = sc.u, sc.t; sc.sun = True; sc.vests = True; cast(sc)
    for i, (nm, x) in enumerate((("kid", 420), ("papa", 780), ("oscar", 1120))):
        sw = math.sin(u * math.pi * 1.0 + i)
        sc.A[nm].update(x=x, arm=95 + 60 * sw, arm_l=-95 + 60 * sw, laugh=True, tilt=14 * sw)
        sc.A[nm].update(feet=FL - (30 if int(u * 2 + i) % 2 else 0))
    sc.A["frog"].update(x=600, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=600)
    sc.over.append(lambda img, d: [paddle(d, x + 150, FL - 160, 0.8, -0.5 + 0.5 * math.sin(u * math.pi + i)) for i, x in enumerate((420, 780))])
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "PADDLE DANCE!", u + 0.4, OSC, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word(["LEFT!", "RIGHT!", "SPLASH!"][j], 960, 200, 120, [GREEN, BLUE, ORANGE][j], u - st)
    if 6 < u < 12: sc.over.append(lambda img, d: splash_burst(d, 1500, WL, 120 * abs(math.sin(u * 2)), 12, int(u)))

@v
def V_party(sc):
    t, u = sc.t, sc.u; sc.sun = True; cast(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 420), ("papa", 780)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["oscar"].update(x=1120 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 30, juggle=1.0, laugh=True)
    sc.A["frog"].update(x=600, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=600)
    sc.canoe = (CANX, WL - 70, 0.04 * math.sin(t * 2), False, 1.0)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "LAKE PARTY!", u + 0.4, OSC, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; sc.sun = True; cast(sc)
    sc.A["papa"].update(x=780); sc.A["kid"].update(x=420); sc.A["frog"].update(x=600)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["oscar"].update(x=1120, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.A["star"].update(x=960, feet=600)
    sc.canoe = (CANX, WL - 70, 0.04 * math.sin(t * 2), False, 1.0)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Vest on, sit down... see you soon!", 64, OSC, pop(u - 9.0, 0.3)))

def frame(t): return LK.frame(sys.modules[__name__], t)

# ---------------- covers ----------------
_stick = TY._stick
def _lake_bg(cx, cy, blur=3):
    img = make_lake(True).filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 220, 140), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=110)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """CANOE PAPA?! - Papa walks out of the lake wearing the upside-down canoe, Froggy knocking on it."""
    img = _lake_bg(1000, 420); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.8, mirror=True, mouth=0.9, arm=165, arm_l=-165, brows=1), 1000, 1230, 12); d = ImageDraw.Draw(img)
    canoe_hat(d, dict(x=1000, s=0.8, feet=1230), 0.3)
    water_front(img, 0, 960, 0.3); d = ImageDraw.Draw(img)
    splash_burst(d, 1000, 965, 300, 18, 3)
    S.oscar_sticker(img, 0.5, 1740, 1070, 12, t=0.9, juggle=1.0, laugh=True); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=0.9, arm=170, arm_l=-60), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    _stick(img, B.frog_img(0.5, 0.0), 1180, 470, 10); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["CANOE", "PAPA?!"], 360, 30, [170, 180], [RED, BLUE])
    B.bubble(d, 1640, 90, "SPLOOSH!", BLUE, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """FISHY PAPA?! - a big fish in the net on Papa's head."""
    img = _lake_bg(1000, 420); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.85, mirror=True, mouth=0.9, arm=170, arm_l=-170, brows=1), 1000, 1220, 12); d = ImageDraw.Draw(img)
    net_on(d, dict(x=1000, s=0.85, feet=1220), 0.2, True)
    S.oscar_sticker(img, 0.5, 1740, 1070, 12, t=0.9, juggle=1.0, laugh=True); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["FISHY", "PAPA?!"], 360, 30, [170, 180], [ORANGE, BLUE])
    B.bubble(d, 1640, 90, "FLIP-FLAP!", ORANGE, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """MEET OSCAR! - Oscar juggling apples and Froggy over the lake, Papa splashing."""
    img = _lake_bg(1000, 420); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.72, mirror=True, laugh=True, arm=170, arm_l=-170), 520, 1150, 12, rot=-8); d = ImageDraw.Draw(img)
    lily_hat(d, dict(x=520, s=0.72, feet=1150), 0.3)
    S.oscar_sticker(img, 0.75, 1250, 1100, 14, t=0.9, juggle=1.0, laugh=True, balls=[APPLES[0], APPLES[1], APPLES[2]]); d = ImageDraw.Draw(img)
    water_front(img, 0, 990, 0.3); d = ImageDraw.Draw(img)
    _stick(img, B.frog_img(0.5, 0.3), 1560, 330, 10); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 1760, 1100, 12, rot=-6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["MEET", "OSCAR!"], 360, 30, [170, 180], [BLUE, OSC])
    B.bubble(d, 1640, 90, "JUGGLE!", RED, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_c(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_canoe_trip_mix_up", (W, H))
