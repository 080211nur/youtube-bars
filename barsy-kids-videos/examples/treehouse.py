"""Papa's Treehouse Mix-Up! (Meet Sunny the Duckling) - 16:9 story cartoon, ~8 min (2026-12-26, first long video of
the day: debut of SUNNY THE DUCKLING, Ollie the Owl pops out of the tree at the end).
Setting: OUTDOORS a sunny BACKYARD (blue sky, a white picket fence, a big oak tree with a half-built treehouse floor up
high, a leaning ladder, a pile of planks, a green paint can, a little inflatable kiddie pool, a red wagon), a scrolling
NEIGHBORHOOD street (lawns, houses, mailboxes, trees) for the chase.
Story: treehouse day! PLAN floor / walls / roof / flag = TREEHOUSE! -> bubbles in the kiddie pool... WHO'S THAT?! ->
"Quack-quack... SPLISH-SPLASH!" it's Sunny -> SONG 1 "Build It Up High!" -> count 5 planks -> TRY 1 Papa steps on a plank
seesaw, the paint can flies... onto his head = PAINT PAPA (Sunny splashes him clean) -> TRY 2 the ladder tips back...
into the kiddie pool = POOL PAPA -> call & response TAP! SAW! BUILD! -> which paint can is Froggy in? -> TRY 3 the
pulley bucket is too heavy, Papa goes UP and bobs = YO-YO PAPA (hook), he lets go, Sunny's SPLISH-SPLASH catches him ->
sub BONK -> TRY 4 the hammer bounces, the planks fall like dominoes = PLANK PAPA -> sad -> Sunny: MEASURE first / ONE
board at a time / HOLD the ladder / TOGETHER -> SONG 2 "Ten Little Leaves" -> TWIST Froggy rides the red wagon out of
the gate -> CHASE down the street (hedge HOP, low branch DUCK, sprinkler SLIDE, leaf pile = LEAF PAPA) -> QUIZ "Where do
birds build their homes?" -> Sunny's splash stops the wagon -> the treehouse goes up, TA-DA! Ollie pops out of the tree
-> hammer dance -> reprise party -> outro.
Hook (first 5 s): YO-YO PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
swish, splash, quack = LK.swish, LK.splash, LK.quack
RED, BLUE, ORANGE, GREEN, PURP, YEL, PINK, TEAL, MAG, GOLD = LK.RED, LK.BLUE, LK.ORANGE, LK.GREEN, LK.PURP, LK.YEL, LK.PINK, LK.TEAL, LK.MAG, LK.GOLD
RC = LK.RC
SUC = (225, 130, 0)            # Sunny's text colour

W, H = 1920, 1080
FL = 950
PX, PS = 980, 0.74
BX, KS = 180, 0.62
FX, FS = 340, 0.5
UX, US = 1720, 0.42            # Sunny
OLX, OS = 1500, 0.36           # Ollie (in the tree hole at the end)
POOLX, POOLS = 600, 0.72       # kiddie pool
TX = 1400                      # tree trunk centre
PLAT = 420                     # treehouse floor height
LADB, LADT = (1150, FL + 6), (1250, PLAT + 10)
HANG = 533
SHADOW = (90, 150, 80)
PAINT = (70, 190, 90)

mel = S.mel
SONG1 = [
    mel("Up, up, up, we build so high,", "C5 C5 E5 G5 C6 B5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Board by board up to the sky!", "A5 A5 G5 F5 E5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Tap the ham ~mer, tap, tap, tap,", "F5 F5 F5 A5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Hold the lad ~der, up we hop!", "D5 E5 F5 G5 A5 B5 C6", ".5 .5 .5 .5 1 1 4"),
    mel("Sun ~ny splash ~es, quack, quack, quack,", "E5 G5 A5 C6 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Count the boards and stack them back!", "F5 A5 G5 F5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Up, up, up, hoo ~ray, hoo ~ray,", "C6 C6 C6 B5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Tree ~house fun for us to ~day!", "F5 E5 D5 G5 G5 B4 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, lit ~tle leaves come down,", "B4 B4 D5 G5 F#5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, red and gold and brown,", "C5 C5 E5 A5 G5 F#5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, twirl ~ing in the air,", "D5 D5 F#5 A5 G5 F#5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Sun ~ny catch ~es one with care!", "E5 G5 F#5 E5 D5 C5 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, they float and play,", "G4 B4 D5 G5 A5 G5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten land soft as hay!", "E5 D5 C5 B4 C5 D5 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Ten bright leaves be ~neath the tree,", "B4 D5 G5 G5 F#5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Jump in the pile, one, two, three!", "C5 E5 D5 B4 A4 B4 G4", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Tree ~house fun with Sun ~ny, yay!", "F5 E5 D5 G5 G5 B4 C5", "1 .5 1 .5 .5 .5 4")]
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
PULL3, YANK3, TOP3, LET3, STOMP3, CATCH3 = 1.4, 3.6, 4.6, 8.0, 8.2, 9.0       # try3 (pulley)
HOOK_BEAT, HOOK_U = "try3", 5.0
HOOK_WORD, HOOK_COL, HOOK_CX, HOOK_CY, HOOK_RW = "YO-YO PAPA!", ORANGE, 1400, 440, "Earlier that morning..."
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Papa, look! A big tree!"), ("open", 3.6, "papa", "Let's build a treehouse!"), ("open", 6.4, "kid", "Way up high!"),
    ("open", 9.0, "papa", "Easy! Watch me!"),
    ("plan", 0.6, "papa", "Floor, walls, roof..."), ("plan", 4.4, "kid", "...and a flag on top!"), ("plan", 8.4, "star", "A treehouse!"),
    ("meet", 0.4, "kid", "Bubbles in the pool!"), ("meet", 3.0, "papa", "Who's that?!"), ("meet", 5.8, "sunny", "Quack-quack... SPLISH-SPLASH!"),
    ("meet", 9.0, "sunny", "I'm Sunny the Duckling!"), ("meet", 11.6, "kid", "Hi, Sunny!"), ("meet", 13.6, "sunny", "Can I help build?"),
    ("meet", 15.4, "papa", "Yes, please!"),
    ("count", 0.6, "sunny", "Let's count the planks!"), ("count", 9.0, "kid", "FIVE planks!"),
    ("try1", 0.6, "papa", "First, a plank!"), ("try1", 2.4, "papa", "Step right here..."), ("try1", 6.6, "kid", "The paint can!"),
    ("try1", 9.6, "sunny", "A PAINT PAPA!"), ("try1", 12.4, "frog", "Ribbit! Peek-a-boo!"), ("try1", 14.4, "sunny", "I'll wash you!"),
    ("try1", 18.0, "papa", "Squeaky clean!"),
    ("try2", 0.4, "papa", "Now, the ladder!"), ("try2", 3.0, "papa", "Up, up, up!"), ("try2", 5.6, "kid", "Papa, it's tipping!"),
    ("try2", 10.4, "sunny", "A POOL PAPA!"), ("try2", 12.4, "frog", "Ribbit! Swim time!"), ("try2", 16.6, "papa", "I'm all wet!"),
    ("callresp", 0.6, "sunny", "Say it with us!"), ("callresp", 4.6, "sunny", "Now SAW!"), ("callresp", 8.6, "kid", "And... BUILD!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "sunny", "In a paint can!"), ("froggy", 7.0, "sunny", "Which can is Froggy?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Surprise!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.2, "papa", "Now, the pulley!"), ("try3", 2.0, "papa", "Pull, pull, pull!"), ("try3", 6.0, "kid", "Papa is a yo-yo!"),
    ("try3", 8.2, "sunny", "Quack-quack... SPLISH-SPLASH!"), ("try3", 12.4, "kid", "What a splash!"), ("try3", 15.0, "papa", "I'm a duck too!"),
    ("try3", 18.0, "sunny", "Quack, quack, Papa!"),
    ("try4", 0.4, "papa", "Last, the hammer!"), ("try4", 3.6, "papa", "Tap... tap... BOING!"), ("try4", 8.6, "kid", "Papa? Where are you?"),
    ("try4", 10.6, "sunny", "A PLANK PAPA!"), ("try4", 15.4, "papa", "Plank-tastic!"),
    ("sad", 1.0, "papa", "Treehouses are too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "sunny", "I know builder tricks!"), ("lesson", 3.6, "sunny", "Measure first..."), ("lesson", 7.2, "sunny", "...hold the ladder!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "sunny", "Let's count leaves!"),
    ("twist", 0.6, "kid", "Look! Froggy!"), ("twist", 2.6, "frog", "Ribbit! Wheee!"), ("twist", 5.6, "kid", "The red wagon!"),
    ("twist", 8.6, "papa", "Our planks!"), ("twist", 11.6, "sunny", "Follow that wagon!"), ("twist", 13.8, "sunny", "Quack-quack... GO!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "sunny", "A hedge! HOP!"), ("chase", 12.4, "kid", "A low branch!"),
    ("chase", 16.6, "sunny", "DUCK!"), ("chase", 22.0, "kid", "The sprinkler!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "sunny", "Leaves! Look out!"), ("chase", 36.6, "papa", "I'm a leaf monster!"), ("chase", 40.4, "kid", "It's turning back!"),
    ("land", 0.8, "kid", "Here it comes!"), ("land", 3.0, "sunny", "SPLISH-SPLASH!"), ("land", 7.4, "kid", "It stopped!"),
    ("land", 10.8, "papa", "Hooray for Sunny!"), ("land", 14.2, "kid", "The best splash!"),
    ("final", 0.6, "sunny", "Now, all together!"), ("final", 3.6, "kid", "The walls!"), ("final", 7.0, "papa", "The roof!"),
    ("final", 11.0, "kid", "Who's in the tree?"), ("final", 13.4, "papa", "It's Ollie!"), ("final", 16.0, "sunny", "Party time!"),
    ("dance", 1.8, "sunny", "Hammer dance!"), ("dance", 5.0, "kid", "Tap, tap!"), ("dance", 9.2, "papa", "Saw, saw!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def tree(d, t=0.0, plat=True):
    d.polygon([(TX - 95, FL + 10), (TX + 95, FL + 10), (TX + 70, 260), (TX - 70, 260)], fill=(150, 100, 60), outline=OUTL)
    d.line([(TX - 95, FL + 10), (TX - 70, 260)], fill=OUTL, width=7); d.line([(TX + 95, FL + 10), (TX + 70, 260)], fill=OUTL, width=7)
    for k in range(5): d.arc([TX - 40 + 20 * (k % 2), 400 + 100 * k, TX + 10 + 20 * (k % 2), 440 + 100 * k], 200, 340, fill=(115, 75, 45), width=5)
    d.ellipse([TX + 6, 560, TX + 60, 640], fill=(70, 45, 30), outline=OUTL, width=5)          # the hole
    d.line([(TX + 60, 300), (TX + 320, 200)], fill=OUTL, width=40); d.line([(TX + 60, 300), (TX + 320, 200)], fill=(150, 100, 60), width=28)   # branch
    for (bx, by, r) in ((TX - 260, 170, 150), (TX - 60, 90, 180), (TX + 180, 110, 170), (TX + 380, 190, 130), (TX - 380, 290, 110), (TX + 70, 230, 150)):
        d.ellipse([bx - r - 6, by - r - 6, bx + r + 6, by + r + 6], fill=OUTL)
    for (bx, by, r) in ((TX - 260, 170, 150), (TX - 60, 90, 180), (TX + 180, 110, 170), (TX + 380, 190, 130), (TX - 380, 290, 110), (TX + 70, 230, 150)):
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=(80, 175, 80))
    for k in range(8): d.arc([TX - 300 + 90 * k, 120 + 40 * (k % 3), TX - 240 + 90 * k, 160 + 40 * (k % 3)], 200, 340, fill=(55, 140, 60), width=5)
    for k in range(5): d.ellipse([TX - 250 + 130 * k - 14, 230 + 30 * (k % 2) - 14, TX - 250 + 130 * k + 14, 230 + 30 * (k % 2) + 14], fill=RED, outline=OUTL, width=3)
    if plat:
        d.rectangle([TX - 230, PLAT, TX + 230, PLAT + 34], fill=(200, 140, 80), outline=OUTL, width=6)
        for k in range(1, 6): d.line([(TX - 230 + 77 * k, PLAT), (TX - 230 + 77 * k, PLAT + 34)], fill=OUTL, width=3)
        for sx in (-1, 1): d.line([(TX + sx * 200, PLAT + 34), (TX + sx * 90, PLAT + 160)], fill=(150, 100, 60), width=16)
def ladder(d, b=LADB, top=LADT):
    dx, dy = top[0] - b[0], top[1] - b[1]; ln = math.hypot(dx, dy); px, py = -dy / ln * 46, dx / ln * 46
    for s_ in (-1, 1): d.line([(b[0] + s_ * px, b[1] + s_ * py), (top[0] + s_ * px, top[1] + s_ * py)], fill=OUTL, width=18)
    for s_ in (-1, 1): d.line([(b[0] + s_ * px, b[1] + s_ * py), (top[0] + s_ * px, top[1] + s_ * py)], fill=(230, 180, 90), width=10)
    for k in range(1, 9):
        q = k / 9; cx_, cy_ = b[0] + dx * q, b[1] + dy * q
        d.line([(cx_ - px, cy_ - py), (cx_ + px, cy_ + py)], fill=OUTL, width=12); d.line([(cx_ - px, cy_ - py), (cx_ + px, cy_ + py)], fill=(230, 180, 90), width=6)
def plank(d, x, y, ang=0.0, ln=300, col=(220, 160, 90)):
    ca, sa = math.cos(ang), math.sin(ang); hw = 22
    pts = [(x - ca * ln / 2 - sa * hw, y - sa * ln / 2 + ca * hw), (x + ca * ln / 2 - sa * hw, y + sa * ln / 2 + ca * hw),
           (x + ca * ln / 2 + sa * hw, y + sa * ln / 2 - ca * hw), (x - ca * ln / 2 + sa * hw, y - sa * ln / 2 - ca * hw)]
    d.polygon(pts, fill=col, outline=OUTL); d.line(pts + [pts[0]], fill=OUTL, width=5)
    for q in (-0.3, 0.3): d.ellipse([x + ca * ln * q - 5, y + sa * ln * q - 5, x + ca * ln * q + 5, y + sa * ln * q + 5], fill=OUTL)
def plank_pile(d, x, base, n=5):
    for k in range(n): plank(d, x + (k % 2) * 12, base - 24 - 44 * k, 0.0, 320, [(220, 160, 90), (200, 140, 75)][k % 2])
def paint_can(d, x, base, s=1.0, col=PAINT, up=True, lid=True):
    w, h = 70 * s, 110 * s
    if up:
        d.rectangle([x - w, base - h, x + w, base], fill=(200, 205, 215), outline=OUTL, width=max(3, int(6 * s)))
        d.rectangle([x - w, base - h * 0.75, x + w, base - h * 0.3], fill=col, outline=OUTL, width=max(2, int(4 * s)))
        d.ellipse([x - w, base - h - 18 * s, x + w, base - h + 18 * s], fill=(190, 195, 205) if lid else col, outline=OUTL, width=max(3, int(5 * s)))
        d.arc([x - w * 0.9, base - h - 70 * s, x + w * 0.9, base - h + 30 * s], 190, 350, fill=OUTL, width=max(3, int(5 * s)))
    else:
        d.rectangle([x - w, base - h, x + w, base], fill=(200, 205, 215), outline=OUTL, width=max(3, int(6 * s)))
        d.rectangle([x - w, base - h * 0.7, x + w, base - h * 0.25], fill=col, outline=OUTL, width=max(2, int(4 * s)))
        d.ellipse([x - w, base - h - 18 * s, x + w, base - h + 18 * s], fill=(190, 195, 205), outline=OUTL, width=max(3, int(5 * s)))
def wagon(d, x, base, s=1.0, t=0.0, moving=False, planks=True):
    if planks:
        for k in range(3): plank(d, x - 10 + 8 * k, base - 120 * s - 30 * k * s, 0.05 * (k - 1), 300 * s)
    d.polygon([(x - 160 * s, base - 150 * s), (x + 160 * s, base - 150 * s), (x + 145 * s, base - 50 * s), (x - 145 * s, base - 50 * s)], fill=RED, outline=OUTL)
    d.line([(x - 160 * s, base - 150 * s), (x + 160 * s, base - 150 * s), (x + 145 * s, base - 50 * s), (x - 145 * s, base - 50 * s), (x - 160 * s, base - 150 * s)], fill=OUTL, width=6)
    d.line([(x - 150 * s, base - 120 * s), (x + 150 * s, base - 120 * s)], fill=(255, 255, 255), width=6)
    d.line([(x + 150 * s, base - 80 * s), (x + 260 * s, base - 170 * s)], fill=OUTL, width=10)
    d.ellipse([x + 240 * s, base - 196 * s, x + 290 * s, base - 150 * s], fill=(60, 60, 70), outline=OUTL, width=4)
    for wx in (-100, 100):
        a = t * 12 if moving else 0.0
        d.ellipse([x + wx * s - 46 * s, base - 92 * s, x + wx * s + 46 * s, base], fill=(60, 60, 70), outline=OUTL, width=5)
        d.ellipse([x + wx * s - 18 * s, base - 64 * s, x + wx * s + 18 * s, base - 28 * s], fill=(200, 200, 210))
        d.line([(x + wx * s, base - 46 * s), (x + wx * s + 30 * s * math.cos(a), base - 46 * s + 30 * s * math.sin(a))], fill=(200, 200, 210), width=4)
def hammer(d, x, y, ang=0.0, s=1.0):
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    d.polygon([R(-10, 0), R(10, 0), R(10, 120), R(-10, 120)], fill=(200, 140, 80), outline=OUTL)
    d.polygon([R(-50, -26), R(50, -26), R(50, 6), R(-50, 6)], fill=(150, 155, 170), outline=OUTL)
def leaf(d, x, y, r, col, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang)
    pts = [(x + r * math.cos(a) * ca - r * 0.5 * math.sin(a) * sa, y + r * math.cos(a) * sa + r * 0.5 * math.sin(a) * ca) for a in [k * math.pi / 8 for k in range(16)]]
    d.polygon(pts, fill=col, outline=OUTL); d.line([(x - r * ca, y - r * sa), (x + r * ca, y + r * sa)], fill=OUTL, width=2)
LEAFC = [(235, 90, 50), (255, 180, 40), (200, 120, 40), (240, 140, 30)]
def paint_on(d, a, t, k):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    for j in range(7):
        dx = (-150 + 50 * j) * s; ln = (60 + 50 * ((j * 7) % 3)) * s * k
        d.rounded_rectangle([x + dx - 18 * s, hy - 160 * s, x + dx + 18 * s, hy - 160 * s + ln + 40 * s], radius=int(16 * s), fill=PAINT)
        d.ellipse([x + dx - 22 * s, hy - 160 * s + ln + 10 * s, x + dx + 22 * s, hy - 160 * s + ln + 50 * s], fill=PAINT)
    d.chord([x - 200 * s, hy - 300 * s, x + 200 * s, hy - 60 * s], 180, 360, fill=PAINT)
def bucket_on(d, a):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    w, top, bot = 190 * s, hy - 330 * s, hy - 110 * s
    d.polygon([(x - w, bot), (x + w, bot), (x + w * 0.8, top), (x - w * 0.8, top)], fill=(200, 205, 215), outline=OUTL)
    d.line([(x - w, bot), (x + w, bot), (x + w * 0.8, top), (x - w * 0.8, top), (x - w, bot)], fill=OUTL, width=7)
    d.rectangle([x - w * 0.92, bot - 120 * s, x + w * 0.92, bot - 50 * s], fill=PAINT)
    for j in range(5): d.rounded_rectangle([x - w + 80 * s * j, bot - 10, x - w + 80 * s * j + 30 * s, bot + (50 + 40 * (j % 2)) * s], radius=int(14 * s), fill=PAINT, outline=OUTL, width=3)
def leaves_on(d, a, t):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); rnd = random.Random(4)
    for j in range(26):
        ang = rnd.uniform(math.pi * 1.05, math.pi * 1.95); rr = rnd.uniform(0.85, 1.15)
        leaf(d, x + 250 * s * rr * math.cos(ang), hy - 40 * s + 250 * s * rr * math.sin(ang), 30, LEAFC[j % 4], ang)
    for j in range(5): leaf(d, x + (-120 + 60 * j) * s, hy + 230 * s + 10 * (j % 2), 26, LEAFC[j % 4], 0.4 * j)
def ducky(d, x, y, s=1.0):
    d.ellipse([x - 50 * s, y - 30 * s, x + 50 * s, y + 30 * s], fill=YEL, outline=OUTL, width=4)
    d.ellipse([x + 10 * s, y - 80 * s, x + 66 * s, y - 24 * s], fill=YEL, outline=OUTL, width=4)
    d.polygon([(x + 62 * s, y - 56 * s), (x + 92 * s, y - 50 * s), (x + 62 * s, y - 42 * s)], fill=ORANGE, outline=OUTL)
    d.ellipse([x + 38 * s, y - 64 * s, x + 48 * s, y - 54 * s], fill=OUTL)

# ---------------- backgrounds ----------------
def make_yard():
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    LK.sky(d, W, FL - 300)
    for (cx, cy, s) in ((300, 150, 1.1), (900, 90, 0.9), (1750, 380, 0.8)): LK.cloud(d, cx, cy, s)
    d.rectangle([0, FL - 300, W, H], fill=(110, 200, 95))
    # fence
    for x in range(-20, W, 90):
        d.polygon([(x, FL - 120), (x + 60, FL - 120), (x + 60, FL - 330), (x + 30, FL - 370), (x, FL - 330)], fill=(255, 255, 255), outline=OUTL)
        d.line([(x, FL - 120), (x, FL - 330), (x + 30, FL - 370), (x + 60, FL - 330), (x + 60, FL - 120)], fill=OUTL, width=4)
    for y in (FL - 290, FL - 190): d.rectangle([0, y, W, y + 24], fill=(255, 255, 255), outline=OUTL, width=3)
    d.rectangle([0, FL - 120, W, H], fill=(110, 200, 95)); d.line([(0, FL - 120), (W, FL - 120)], fill=(80, 160, 70), width=4)
    rnd = random.Random(2)
    for k in range(60):
        x, y = rnd.uniform(0, W), rnd.uniform(FL - 100, H - 20)
        d.line([(x, y), (x - 6, y - 16)], fill=(80, 165, 70), width=3); d.line([(x, y), (x + 6, y - 14)], fill=(80, 165, 70), width=3)
    for k in range(14):
        x, y = rnd.uniform(0, W), rnd.uniform(FL - 90, H - 30); col = RC[k % 6]
        for j in range(5): a = j * 1.2566; d.ellipse([x + 9 * math.cos(a) - 7, y + 9 * math.sin(a) - 7, x + 9 * math.cos(a) + 7, y + 9 * math.sin(a) + 7], fill=col)
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=YEL)
    # house corner on the left
    d.rectangle([-40, 120, 120, FL - 120], fill=(250, 220, 170), outline=OUTL, width=6)
    d.rectangle([20, 300, 100, 420], fill=(200, 235, 255), outline=OUTL, width=5)
    return img
YARD = make_yard()
HOUSES = [((255, 210, 200), (200, 80, 80)), ((200, 225, 255), (70, 100, 180)), ((255, 240, 190), (210, 140, 40)), ((215, 240, 210), (80, 150, 90))]
def make_street_tile(i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    LK.sky(d, W, FL - 250)
    LK.cloud(d, 400 + 300 * (i % 2), 120, 0.8)
    for k in range(2):
        wall, roof = HOUSES[(2 * i + k) % 4]; x0 = 120 + 960 * k; x1 = x0 + 700
        d.polygon([(x0 - 40, 360), ((x0 + x1) / 2, 160), (x1 + 40, 360)], fill=roof, outline=OUTL); d.line([(x0 - 40, 360), ((x0 + x1) / 2, 160), (x1 + 40, 360), (x0 - 40, 360)], fill=OUTL, width=6)
        d.rectangle([x0, 360, x1, FL - 260], fill=wall, outline=OUTL, width=6)
        for wx in (x0 + 80, x1 - 220): d.rectangle([wx, 420, wx + 140, 540], fill=(200, 235, 255), outline=OUTL, width=5); d.line([(wx + 70, 420), (wx + 70, 540)], fill=OUTL, width=4)
        d.rectangle([(x0 + x1) / 2 - 60, 500, (x0 + x1) / 2 + 60, FL - 260], fill=roof, outline=OUTL, width=5)
        d.rectangle([x1 + 80, FL - 400, x1 + 96, FL - 250], fill=(120, 90, 60), outline=OUTL, width=3)
        d.rounded_rectangle([x1 + 50, FL - 440, x1 + 130, FL - 390], radius=20, fill=RC[(i + k) % 6], outline=OUTL, width=4)
    d.rectangle([0, FL - 260, W, FL - 120], fill=(110, 200, 95))
    d.rectangle([0, FL - 120, W, H], fill=(215, 215, 220)); d.line([(0, FL - 120), (W, FL - 120)], fill=OUTL, width=4)
    for x in range(0, W, 200): d.line([(x, FL - 120), (x - 50, H)], fill=(190, 190, 200), width=4)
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
def tap(mix, st, amp=0.12): mix.tone(st, 900, 0.05, amp, "wood"); mix.tone(st + 0.01, 1800, 0.03, amp * 0.4, "glock")
def build_audio(path): return LK.build_audio(sys.modules[__name__], path)

A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112); chimes(mix, T + 0.3)
    for k in range(4): tap(mix, T + 6.6 + 0.3 * k)
    mix.add(T + 10.0, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 104)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
MEET_POP = 4.8
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + MEET_POP, "sneaky", 0.3, 104)
    for k in range(10): mix.pop(T + 0.3 + 0.4 * k, 0.12)
    quack(mix, T + 2.4, 0.08, 1)
    splash(mix, T + MEET_POP, 0.3); chimes(mix, T + MEET_POP + 1.2, 0.12)
    ST.bed(mix, T + MEET_POP + 1.0, T + 17, "happy", 0.34, 112)
    mix.add(T + 11.8, B.word_yay(), 0.9, mouth="kid"); quack(mix, T + 15.0, 0.1)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["sunny"] * 2 + ["all"] * 2, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 2: [tap(mix, L["t0"] + 2.0 * 60 / BPM1 + 0.27 * k, 0.1) for k in range(3)]
        if L["li"] == 4: [quack(mix, L["t0"] + 2.0 * 60 / BPM1 + 0.27 * k, 0.05, 1) for k in range(3)]
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 104)
    for k, st in enumerate(COUNT_C): LK.ding(mix, T + st, k, ("C5", "D5", "E5", "G5", "C6")); tap(mix, T + st, 0.1)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
STEP1, FLY1, SPLAT1, PEEK1, WASH1 = 2.4, 2.6, 4.2, 12.0, 15.0
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + STEP1, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.tone(T + STEP1, 300, 0.12, 0.12, "wood"); mix.boing(T + FLY1, 0.5); mix.add(T + FLY1, S.whistle_slide(500, 1500, 0.8, 0.1))
    mix.add(T + FLY1 + 0.8, S.whistle_slide(1500, 400, 0.8, 0.1)); bonk(mix, T + SPLAT1, 0.5)
    mix.add(T + SPLAT1 + 0.2, S.whoosh(0.4, 0.2, False, seed=3)); mix.add(T + SPLAT1 + 0.5, whoa(3), 0.8, mouth="papa")
    ST.bed(mix, T + SPLAT1 + 0.4, T + WASH1, "sneaky", 0.3, 104); mix.add(T + 7.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.boing(T + PEEK1, 0.4); mix.pop(T + PEEK1 + 0.4, 0.4)
    splash(mix, T + WASH1, 0.3); ST.bed(mix, T + WASH1 + 1.2, T + 21, "happy", 0.3, 112)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
CLIMB2, TIP2, FALL2, POOL2 = 1.6, 5.8, 6.4, 8.2
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + TIP2, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(8): mix.tone(T + CLIMB2 + 0.5 * k, 300 + 30 * k, 0.08, 0.08, "wood")
    for k in range(3): mix.tone(T + TIP2 - 0.4 + 0.2 * k, 220 - 30 * k, 0.15, 0.08, "wood")
    mix.add(T + FALL2, S.whistle_slide(1400, 300, 1.6, 0.12)); mix.add(T + FALL2 + 0.4, whoa(4), 0.8, mouth="papa")
    splash(mix, T + POOL2, 0.34); mix.thud(T + POOL2, 0.3)
    ST.bed(mix, T + POOL2 + 0.6, T + 21, "happy", 0.3, 112); mix.add(T + 9.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    quack(mix, T + 10.0, 0.1); mix.boing(T + 12.0, 0.4)
    for k in range(4): mix.pop(T + 16.8 + 0.2 * k, 0.15)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(6): tap(mix, T + 1.6 + 0.45 * k, 0.12)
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
    ST.bed(mix, T, T + YANK3, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(4): mix.tone(T + PULL3 + 0.5 * k, 500 + 40 * k, 0.1, 0.08, "wood")
    mix.add(T + YANK3, S.whistle_slide(300, 1500, 0.9, 0.12)); mix.add(T + YANK3 + 0.2, whoa(6), 0.8, mouth="papa")
    for k in range(6): mix.boing(T + TOP3 + 0.55 * k, 0.3)
    ST.bed(mix, T + TOP3, T + LET3, "chase", 0.32)
    mix.add(T + LET3, S.whistle_slide(1400, 300, 1.0, 0.12)); splash(mix, T + STOMP3, 0.34); mix.thud(T + CATCH3, 0.3)
    for k in range(3): mix.boing(T + CATCH3 + 0.4 + 0.5 * k, 0.3 - 0.07 * k)
    ST.bed(mix, T + CATCH3 + 0.4, T + 22, "happy", 0.3, 116); mix.add(T + 12.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    quack(mix, T + 18.4, 0.1)
    for k in range(4): mix.clap(T + 19.6 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
TAP4, BOING4, DOM4, FLUMP4, PEEK4 = 1.4, 3.6, 4.4, 6.0, 9.6
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + BOING4, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(4): tap(mix, T + TAP4 + 0.5 * k, 0.14)
    mix.boing(T + BOING4, 0.6); mix.add(T + BOING4, S.whistle_slide(600, 1600, 0.5, 0.1))
    for k in range(6): mix.tone(T + DOM4 + 0.26 * k, 400 - 30 * k, 0.1, 0.12, "wood")
    mix.thud(T + FLUMP4, 0.5); S.hit(mix, T + FLUMP4, 0.4)
    ST.bed(mix, T + FLUMP4 + 0.4, T + 19, "sneaky", 0.3, 104); mix.add(T + 7.4, whoa(2), 0.6, mouth="papa")
    mix.boing(T + PEEK4, 0.4); mix.add(T + 11.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(5): mix.tone(T + 12.6 + 0.3 * k, 300 + 50 * k, 0.1, 0.08, "wood")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("MEASURE first", 1.0, 3.0), ("ONE board", 3.6, 5.0), ("HOLD the ladder", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    LK.steps_audio(mix, T, STEPS)
    for k in range(3): tap(mix, T + 3.8 + 0.4 * k, 0.06)
    quack(mix, T + 18.6, 0.08)
CL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): CL_T += [_L["t0"], _L["t0"] + (0.5 if _L["li"] < 3 else 1.0) * _b]
LEAF10 = [(520 + 110 * k, 120) for k in range(10)]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["sunny"] * 2 + ["all"] * 6, chords=("G", "D", "C", "G"))
    for k, ht in enumerate(CL_T): mix.add(ht, S.whistle_slide(1400, 900, 0.3, 0.04)); mix.tone(ht, NOTE[["G5", "A5", "B5", "C6", "D6", "E6", "F#6", "G6", "A5", "B5"][k]], 0.15, 0.07, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPIN_U, ROLL_U, AWAY_U = 2.0, 3.6, 7.0
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + ROLL_U, "happy", 0.32, 112); mix.boing(T + HOPIN_U, 0.5); mix.thud(T + HOPIN_U + 0.8, 0.2)
    for k in range(int((AWAY_U - ROLL_U) / 0.12)): mix.tone(T + ROLL_U + 0.12 * k, 150 + 5 * k, 0.1, 0.05, "wood")
    ST.bed(mix, T + AWAY_U, T + 17, "chase", 0.34); quack(mix, T + 14.0, 0.1)
EV = [("hop", 8.0), ("duck", 17.0), ("slide", 26.0), ("bump", 32.0)]
HX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    bu = EV[0][1] + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = EV[1][1] + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = EV[2][1] + PAPA_LAG; splash(mix, T + tu - 0.5, 0.2); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = EV[3][1] + PAPA_LAG; mix.thud(T + su, 0.3); mix.add(T + su, S.whoosh(0.8, 0.3, False, seed=21))
    quack(mix, T + 39.6, 0.08); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T): LK.quiz_audio(mix, T)
POOF_U, BUMP_U, HOPF_U = 3.0, 5.0, 8.6
@a
def A_land(mix, T):
    ST.bed(mix, T, T + POOF_U, "chase", 0.3)
    for k in range(int(BUMP_U / 0.12)): mix.tone(T + 0.12 * k, 160, 0.1, 0.04, "wood")
    splash(mix, T + POOF_U, 0.34); mix.thud(T + BUMP_U, 0.4)
    for k in range(4): mix.pop(T + BUMP_U + 0.2 + 0.2 * k, 0.2)
    ST.bed(mix, T + BUMP_U, T + 18, "happy", 0.3, 116)
    mix.boing(T + HOPF_U, 0.5); mix.pop(T + HOPF_U + 0.7, 0.5); chimes(mix, T + HOPF_U + 0.8, 0.14)
    mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
TADA = [(1.4, "walls"), (4.6, "roof"), (7.8, "flag")]
OLL_U = 10.4
@a
def A_final(mix, T):
    ST.bed(mix, T, T + 19, "happy", 0.34, 108)
    for k, (st, _) in enumerate(TADA): mix.riser(T + st - 0.6, 0.6, 0.08); tap(mix, T + st, 0.14); mix.pop(T + st, 0.4); chimes(mix, T + st + 0.1, 0.1)
    S.ollie_hoot_sfx(mix, T + OLL_U + 0.4, 0.22, 2)
    mix.add(T + 14.4, B.word_yay(), 1.0, mouth="kid"); mix.add(T + 17.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(14): tap(mix, T + k + 0.5, 0.08)
    mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T): LK.party_audio(mix, T, L3, BPM3, TL.dur["party"])
@a
def A_outro(mix, T): LK.outro_audio(mix, T)

MOUTH = {}

# ---------------- scene helpers ----------------
def su_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=False); k.update(kw); s = k.pop("s", US)
    return sc.actor("sunny", "sunny", x, feet, s, **k)
def room(sc, lad=True, pool=True, wag=True, cans=True, pile=True, plat=True):
    t = sc.t
    sc.back.append(lambda img, d: tree(d, t, plat))
    if pile: sc.back.append(lambda img, d: plank_pile(d, 1760, FL + 4, 4))
    if lad: sc.back.append(lambda img, d: ladder(d))
    if wag: sc.back.append(lambda img, d: wagon(d, 1660, FL + 40, 0.6, t))
    if pool: sc.back.append(lambda img, d: LK.kiddie_pool(d, POOLX, FL + 40, POOLS))
    if cans: sc.back.append(lambda img, d: paint_can(d, 1110, FL + 30, 0.55))
def cast(sc, papa=True, kid=True, frog=True, star=True, sunny=True, owl=False):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 1000 + 30 * math.sin(t * 0.9), 200 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if sunny: su_at(sc, UX, FL, z=3, arm=30 + 8 * br)
    if owl: sc.actor("ollie", "ollie", OLX, FL, OS, z=0, arm=30 + 8 * br, arm_l=-30, look=(-14, 4), mirror=True)
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def setup(sc):
    sc.paint = 0.0; sc.bucket = False; sc.leaves = False
def background(sc):
    if sc.bg == "strip": return strip_bg(sc.scroll)
    return YARD.copy()
def post_actor(img, d, a, t, sc):
    if a["kind"] != "papa" or abs(a.get("rot", 0.0)) > 0.5: return img
    if sc.paint: paint_on(d, a, t, sc.paint)
    if sc.bucket: bucket_on(d, a)
    if sc.leaves: leaves_on(d, a, t)
    return img
def bubble_adjust(who, a, hx, hy, sc):
    if who == "papa" and (sc.bucket or sc.leaves): hy -= 160
    return hx, max(150, hy)

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc, sunny=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    Kd.update(x=420); sc.A["frog"].update(x=300)
    if u < 3.4: Kd.update(arm=170, arm_l=-170, laugh=u > 0.8, feet=hop(u, 6, 30), look=(40, -40))
    if 3.6 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True, look=(30, -40))
    if 6.4 < u < 9.0:
        Kd.update(arm=170, arm_l=-60, mouth=0.8); q = (u * 3) % 1
        sc.over.append(lambda img, d: hammer(d, 520, 520, -0.6 if q < 0.5 else -1.1, 0.9))
        sc.word("TAP! TAP!", 760, 300, 100, ORANGE, u - 6.4)
    if u > 9.2: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 620, "Treehouse Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc): room(sc); cast(sc, sunny=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_icon(d, k, cx, cy):
    if k == 0: plank(d, cx, cy + 20, 0.0, 120)
    elif k == 1:
        for j in range(3): plank(d, cx - 40 + 40 * j, cy, math.pi / 2, 100)
    elif k == 2: d.polygon([(cx - 60, cy + 30), (cx, cy - 40), (cx + 60, cy + 30)], fill=RED, outline=OUTL)
    elif k == 3:
        d.line([(cx - 20, cy + 50), (cx - 20, cy - 50)], fill=OUTL, width=6); d.polygon([(cx - 18, cy - 50), (cx + 50, cy - 30), (cx - 18, cy - 10)], fill=YEL, outline=OUTL)
    else:
        d.rectangle([cx - 46, cy - 20, cx + 46, cy + 40], fill=(220, 160, 90), outline=OUTL, width=4); d.polygon([(cx - 56, cy - 20), (cx, cy - 60), (cx + 56, cy - 20)], fill=RED, outline=OUTL)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc, sunny=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: LK.plan_card(d, 1240, 330, 1000, 330, step, u, ["FLOOR", "WALLS", "ROOF", "FLAG", "TREEHOUSE!"], plan_icon))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=260); sc.A["frog"].update(x=420)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1240, 600), "= TREEHOUSE!", 80, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc, sunny=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    Kd.update(x=200, look=(40, 0)); P.update(x=1000, look=(-40, 0), mirror=False); sc.A["frog"].update(x=340)
    if u < MEET_POP:
        sc.over.append(lambda img, d: [d.ellipse([POOLX - 150 + 70 * k - 14 - 8 * ((u * 3 + k) % 1), FL - 110 - 50 * ((u * 1.5 + k * 0.3) % 1) - 14, POOLX - 150 + 70 * k + 14, FL - 110 - 50 * ((u * 1.5 + k * 0.3) % 1) + 14], outline=(70, 150, 225), width=4) for k in range(5)])
        if u < 2.0: sc.word("BLUB... BLUB...", POOLX, 560, 90, BLUE, u - 0.2)
        if 2.8 < u: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 160), "WHO'S THAT?!", 140, RED, pop(u - 2.8, 0.3)))
        if u > 0.4: Kd.update(arm=150, arm_l=-40, mouth=0.6 if u < 2.8 else 0.0, brows=1)
        P.update(shock=u > 2.6, arm=150 if u > 2.6 else 30)
    else:
        q = u - MEET_POP
        jump = FL - 60 - 260 * math.sin(math.pi * clamp(q / 0.8)) if q < 0.8 else FL
        sx = POOLX + (760 - POOLX) * ease(clamp(q / 0.8))
        su_at(sc, sx, jump, z=7, splash=1.0 if q < 1.6 else max(0.0, 1 - (q - 1.6) / 0.6), arm=170 if q < 4.4 else 95, arm_l=-170 if q < 4.4 else -60,
              laugh=0.8 < q < 3.6, mirror=True, noshadow=q < 0.8)
        if q < 0.8: sc.over.append(lambda img, d: LK.splash_front(d, POOLX, FL - 30, 0.9 * (1 - q / 0.8), t, 240))
        if 0.8 < q < 2.6: sc.word("SPLISH-SPLASH!", 960, 260, 120, BLUE, q - 0.8)
        if 3.6 < q < 6.4: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Sunny the Duckling!", 100, SUC, pop(q - 3.6, 0.3)))
        if 6.6 < u < 9.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 26)); P.update(arm=150, arm_l=-150, laugh=True)
        if u > 11.6: Kd.update(laugh=True, arm=150, arm_l=-40)
        if 13.6 < u < 15.4: sc.over.append(lambda img, d: hammer(d, 860, 560, -0.4, 0.8))
        if u > 15.4: P.update(arm=170, arm_l=-40, laugh=True)

@v
def V_song1(sc):
    t = sc.t; room(sc); cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 300), ("papa", 960)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    C = sc.A["sunny"]; C.update(x=1640 + 40 * math.sin(ph * math.pi / 4), laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    sc.A["frog"].update(x=460, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li in (4, 5): C.update(splash=0.5 + 0.5 * abs(math.sin(ph * math.pi)), laugh=False, mouth=0.6)
    if li in (2, 3): sc.over.append(lambda img, d: hammer(d, 1120, 520, -0.5 + 0.5 * abs(math.sin(ph * math.pi)), 0.8))

@v
def V_count(sc):
    u, t = sc.u, sc.t; room(sc, pile=False); cast(sc); C = sc.A["sunny"]
    sc.A["kid"].update(look=(30, -40), x=260); sc.A["papa"].update(look=(30, -40), x=900); sc.A["frog"].update(x=420)
    n = sum(1 for st in COUNT_C if u >= st + 0.3)
    def planks(img, d):
        for k, st in enumerate(COUNT_C):
            if u > st:
                q = pop(u - st, 0.3); y = FL - 20 - 46 * k - 200 * (1 - clamp((u - st) / 0.4))
                plank(d, 1720 + 6 * (k % 2), y, 0.0, 320 * max(0.2, q), RC[k % 6] if u - st < 1.0 else (220, 160, 90))
    sc.under.append(planks)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), 1720, FL - 120 - 46 * k - 160, 100, RED, u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=170, arm_l=-40, feet=hop(u - st, 6, 30))
    sc.ui.append(LK.dots_ui(n, 5, draw=lambda d, x, cy: plank(d, x, cy, 0.0, 60)))
    if u > 8.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 620), "5 planks!", 100, ORANGE, pop(u - 8.6, 0.3)))
    C.update(x=1380)
    if 1.4 < u < 8.0: C.update(arm=150, arm_l=-40, look=(30, -10))
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        C.update(laugh=True, arm=170, arm_l=-170)

# ---------------- TRY 1: the plank seesaw -> the paint can flies -> PAINT PAPA ----------------
SSX = 1250                   # seesaw log
@v
def V_try1(sc):
    u, t = sc.u, sc.t; room(sc, cans=False); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["sunny"]; F = sc.A["frog"]
    Kd.update(x=200); F.update(x=360); C.update(x=1760)
    badge_ui(sc, 1, "THE PLANK!", ORANGE, None if u < 19.0 else False)
    px = SSX - 140
    tilt_ = 0.0 if u < STEP1 else -0.32
    def seesaw(img, d):
        d.ellipse([SSX - 50, FL - 70, SSX + 50, FL + 20], fill=(150, 100, 60), outline=OUTL, width=6)
        plank(d, SSX, FL - 80, tilt_ if u < STEP1 + 0.1 else 0.32 * (1 if u > STEP1 else 0), 360)
        if u < FLY1: paint_can(d, SSX + 150, FL - 120 + (0 if u < STEP1 else 0), 0.5)
    sc.back.append(seesaw)
    hy0 = B.head_y(PS, FL) - 160
    if u < STEP1:
        P.update(x=PX + (px - PX) * ease(clamp(u / 1.6)), run=0.6 if u < 1.6 else 0.0, laugh=True, arm=150, arm_l=-40)
    else:
        P.update(x=px)
        if u < SPLAT1:
            q = clamp((u - FLY1) / (SPLAT1 - FLY1))
            cx_, cy_ = arc((SSX + 150, FL - 120), (px, hy0), q, 640)
            sc.over.append(lambda img, d: paint_can(d, cx_, cy_, 0.5 + 0.4 * q, up=q < 0.5))
            P.update(look=(30, -40), mouth=0.6 if u > FLY1 + 0.4 else None, arm=95, arm_l=-95)
            if P.get("mouth") is None: P.pop("mouth", None)
            if u < FLY1 + 0.8: sc.word("BOING!", SSX + 150, 500, 100, PINK, u - STEP1)
            if FLY1 + 0.6 < u: sc.word("UH-OH!", 560, 260, 110, RED, u - FLY1 - 0.6)
        elif u < PEEK1 + 0.4:
            sc.bucket = True; sc.paint = clamp((u - SPLAT1) / 1.0); q = u - SPLAT1
            P.update(arm=95 + 60 * abs(math.sin(q * 3)), arm_l=-95 - 60 * abs(math.sin(q * 3 + 1)), tilt=8 * math.sin(q * 5), mouth=0.8)
            if q < 1.0: sc.word("CLONK!", px, 200, 140, RED, q); sc.shake = 6 * (1 - q)
            if 0.8 < q < 4.0: sc.word("PAINT PAPA!", 1300, 640, 120, GREEN, q - 0.8)
            if q > 1.6: cheer(sc, "kid", u) if q < 5 else Kd.update(laugh=True, arm=170, arm_l=-170)
            if q > 3.0: C.update(laugh=True)
            if PEEK1 - 1.0 < u:
                r = u - PEEK1 + 1.0; F.update(x=px - 200 + 200 * clamp(r), feet=FL + 5 - 420 * math.sin(math.pi * clamp(r / 1.0)), z=8, noshadow=True)
        else:
            r = u - PEEK1 - 0.4; sc.paint = 1.0 if u < WASH1 + 0.6 else max(0.0, 1 - (u - WASH1 - 0.6) / 0.6)
            F.update(x=px - 60, feet=B.head_y(PS, FL) - 290 - 30 * abs(math.sin(r * 5)), z=8, noshadow=True)
            if r < 1.6: sc.over.append(lambda img, d: paint_can(d, px + 200 + 300 * r, B.head_y(PS, FL) - 300 + 500 * r * r, 0.7, up=False))
            if r < 1.4: sc.word("POP!", px + 200, 260, 120, GREEN, r)
            P.update(blink=r < 0.6, laugh=r > 0.6 and u < WASH1, mouth=0.9 if WASH1 < u < WASH1 + 1.2 else None, arm=95, arm_l=-95)
            if P.get("mouth") is None: P.pop("mouth", None)
            if u > WASH1 - 1.2:
                w_ = u - WASH1; C.update(x=1500 + 0 * w_, splash=clamp(w_ / 0.3) * (1 - clamp((w_ - 1.4) / 0.6)) if w_ > 0 else 0.0, arm=170, arm_l=-170, mouth=0.8 if w_ < 1 else None)
                if C.get("mouth") is None: C.pop("mouth", None)
                if 0 < w_ < 1.8: sc.under.append(lambda img, d: LK.splash_back(d, px, FL + 10, clamp(w_ / 0.3) * (1 - clamp((w_ - 1.2) / 0.6)), t, 300))
                if 0 < w_ < 1.4: sc.word("SPLISH-SPLASH!", 960, 220, 110, BLUE, w_)
                if w_ > 2.0: P.update(laugh=True, arm=170, arm_l=-170); sc.over.append(lambda img, d: [B.star(d, px - 220 + 110 * k, B.head_y(PS, FL) - 260 + 30 * math.sin(t * 4 + k), 18, YEL) for k in range(5)])
            Kd.update(laugh=True, arm=170, arm_l=-170)

# ---------------- TRY 2: the ladder tips back... into the kiddie pool = POOL PAPA ----------------
def lad_top(u):
    if u < TIP2: return LADT
    ang0 = math.atan2(LADT[1] - LADB[1], LADT[0] - LADB[0]); ln = math.hypot(LADT[0] - LADB[0], LADT[1] - LADB[1])
    q = clamp((u - TIP2) / (POOL2 - TIP2)); q = q * q
    ang = ang0 + (-math.pi - 0.03 - ang0) * q if u < POOL2 else -math.pi - 0.03
    if TIP2 < u < FALL2: ang = ang0 - 0.05 * math.sin((u - TIP2) * 20)
    return (LADB[0] + ln * math.cos(ang), LADB[1] + ln * math.sin(ang))
@v
def V_try2(sc):
    u, t = sc.u, sc.t; top = lad_top(u)
    room(sc, lad=False, pool=False); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["sunny"]; F = sc.A["frog"]
    Kd.update(x=200); F.update(x=360); C.update(x=1760)
    sc.back.append(lambda img, d: ladder(d, LADB, top))
    sc.back.append(lambda img, d: LK.kiddie_pool(d, POOLX, FL + 40, POOLS))
    badge_ui(sc, 2, "THE LADDER!", BLUE, None if u < 19.0 else False)
    if u < CLIMB2: P.update(x=PX + (LADB[0] - PX) * ease(clamp(u / 1.2)), run=0.6 if u < 1.2 else 0.0, laugh=True, arm=150, arm_l=-40)
    elif u < POOL2:
        q = clamp((u - CLIMB2) / 3.4) if u < TIP2 else 0.62
        if u < TIP2: hx, hy = LADB[0] + (LADT[0] - LADB[0]) * q * 0.62 / 0.62 * 0.62 / max(0.62, 0.62) * 1.0, 0
        lq = 0.62 * q / 0.62 if u < TIP2 else 0.62
        gx_ = LADB[0] + (top[0] - LADB[0]) * min(lq, 0.62); gy_ = LADB[1] + (top[1] - LADB[1]) * min(lq, 0.62)
        hand = (LADB[0] + (top[0] - LADB[0]) * 0.95, LADB[1] + (top[1] - LADB[1]) * 0.95)
        if u < TIP2:
            P.update(x=gx_ + 20, feet=gy_ + 40, noshadow=True, z=5, arm=170 if (u * 3) % 1 < 0.5 else 140, arm_l=-140 if (u * 3) % 1 < 0.5 else -170, laugh=True, mirror=True)
            if u > 3.0: sc.word("UP, UP, UP!", 760, 300, 100, ORANGE, u - 3.0)
        else:
            P.update(x=hand[0], feet=min(hand[1] + HANG, FL + 20), noshadow=True, z=5, arm=170, arm_l=-170, mouth=0.9, brows=1, tilt=-30 * clamp((u - FALL2) / 1.2))
            if TIP2 < u < FALL2 + 0.6: sc.word("WOBBLE... WOBBLE...", 1500, 600, 90, RED, u - TIP2)
            if u > FALL2: sc.word("WHOAAA!", 900, 200, 130, RED, u - FALL2)
            Kd.update(arm=170, arm_l=-60, mouth=0.9, brows=1)
    else:
        r = u - POOL2
        P.update(x=POOLX + 20, feet=FL + 30, noshadow=True, z=5, arm=170 if r < 2 or r > 8 else 95, arm_l=-170 if r < 2 else -95, blink=r < 0.8, laugh=r > 1.4,
                 mouth=0.9 if r < 1.0 else None, tilt=6 * math.sin(r * 2))
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.mid.append(lambda img, d: d.chord([POOLX - 300 * POOLS, FL - 150, POOLX + 300 * POOLS, FL + 40], 0, 180, fill=(90, 185, 245), outline=OUTL, width=6))
        sc.mid.append(lambda img, d: d.chord([POOLX - 260 * POOLS, FL - 120, POOLX + 260 * POOLS, FL - 20], 0, 180, fill=LK.WATER))
        sc.mid.append(lambda img, d: ducky(d, POOLX + 30, B.head_y(PS, FL + 30) - 215, 1.1))
        if r < 1.4: sc.over.append(lambda img, d: LK.splash_front(d, POOLX, FL - 40, 1.0 - r / 1.4, t, 300)); sc.word("SPLOOSH!", POOLX, 220, 140, BLUE, r)
        if 1.2 < r < 4.4: sc.word("POOL PAPA!", 1250, 600, 120, BLUE, r - 1.2)
        if r > 0.8: cheer(sc, "kid", u) if r < 5 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 1.6: C.update(laugh=True, splash=0.3 * abs(math.sin(r * 3)))
        if 3.6 < r:
            q = r - 3.6; fx, fy = arc((360, FL + 5), (POOLX + 20, B.head_y(PS, FL + 30) - 300), clamp(q / 0.7), 300)
            F.update(x=fx, feet=fy if q < 0.7 else B.head_y(PS, FL + 30) - 300 - 20 * abs(math.sin(q * 5)), z=8, noshadow=True)
        if 8.4 < r: sc.over.append(lambda img, d: [d.ellipse([POOLX - 260 + 70 * k - 10, B.head_y(PS, FL) - 100 + 50 * ((r * 2 + k * 0.3) % 1) - 14, POOLX - 260 + 70 * k + 10, B.head_y(PS, FL) - 100 + 50 * ((r * 2 + k * 0.3) % 1) + 14], fill=LK.WATER, outline=OUTL, width=3) for k in range(8)] if r < 10 else None)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "TAP!", 170, ORANGE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "SAW!", 170, BLUE, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "BUILD!", 180, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, SUC, y=300))
    for nm in ("kid", "papa", "sunny"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: op = (u * 2.2) % 1 < 0.5; a_.update(arm=170 if op else 110, arm_l=-40, mouth=0.8 if op else 0.0)
        if 5.4 < u < 8.4: a_.update(arm=95 + 40 * math.sin(u * 8), arm_l=-60, laugh=True, tilt=10 * math.sin(u * 4))
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, feet=hop(u, 6, 40), laugh=True)

@v
def V_froggy(sc):
    u, t = sc.u, sc.t; room(sc, cans=False); cast(sc); F = sc.A["frog"]; C = sc.A["sunny"]
    sc.A["papa"].update(x=560, look=(40, -20)); C.update(x=760, look=(30, 10), mirror=True); sc.A["kid"].update(x=200, look=(40, -20))
    wig = 10.4 < u < 11.0; lift = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0; sh = 4.0 < u < 7.0
    def cans(img, d):
        for i, x in enumerate(FRX):
            xx = x + (90 * math.sin(u * 5 + i * 2.1) if sh else 0); yy = FL + 10 - (12 * abs(math.sin(t * 20)) if (wig and i == 0) else 0) - (260 * lift if i == 1 else 0)
            paint_can(d, xx, yy, 1.4, [RED, BLUE, PAINT][i])
    sc.over.append(cans)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (FRX[1], FL + 5), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=FRX[1], feet=FL + 5 - 60 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=0, noshadow=True)
        sc.word("SURPRISE!", FRX[1], 380, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, FRX[1], 600, u - 11.6, 26, seed=4))
    if sh: sc.word("SHUFFLE, SHUFFLE!", 1250, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Which can is Froggy?", 96, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, FRX[i], 620, 90, [RED, BLUE, GREEN][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", FRX[0], 560, 90, PINK, u - 10.4)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the pulley -> YO-YO PAPA (hook) -> Sunny's SPLISH-SPLASH catches him ----------------
PUX = 1560                    # pulley wheel on the branch
PUY = 70
RPX, BKX = PUX - 50, PUX + 50  # rope ends: Papa's side / bucket's side
def papa_hand_y(u):
    if u < YANK3: return FL - HANG
    if u < TOP3: return FL - HANG - (FL - HANG - (PUY + 50)) * ease(clamp((u - YANK3) / (TOP3 - YANK3)))
    if u < LET3: return PUY + 50 + 130 * abs(math.sin((u - TOP3) * 2.9))
    return None
def bucket_y(u):
    if u < PULL3: return FL - 10
    if u < YANK3: return FL - 10 - 260 * ease(clamp((u - PULL3) / (YANK3 - PULL3 - 0.2)))
    hy = papa_hand_y(u)
    if hy is None: return FL - 10
    return min(FL - 10, (FL - 10) - (hy - (PUY + 50)) * 1.0 + 0)
def bucket(d, x, base, full=True):
    d.polygon([(x - 80, base - 150), (x + 80, base - 150), (x + 64, base), (x - 64, base)], fill=(150, 150, 165), outline=OUTL)
    d.line([(x - 80, base - 150), (x + 80, base - 150), (x + 64, base), (x - 64, base), (x - 80, base - 150)], fill=OUTL, width=6)
    if full:
        for k in range(3): plank(d, x - 10 + 10 * k, base - 160 - 16 * k, math.pi / 2 + 0.2 * (k - 1), 150)
    d.arc([x - 80, base - 230, x + 80, base - 90], 190, 350, fill=OUTL, width=6)
@v
def V_try3(sc):
    u, t = sc.u, sc.t; room(sc, wag=False, pile=False, cans=False); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["sunny"]; F = sc.A["frog"]
    Kd.update(x=200); F.update(x=360); C.update(x=1150, mirror=True)
    badge_ui(sc, 3, "THE PULLEY!", GREEN, None if u < 20.0 else False)
    hy = papa_hand_y(u); by = bucket_y(u)
    def pulley(img, d):
        d.ellipse([PUX - 50, PUY - 50, PUX + 50, PUY + 50], fill=(170, 175, 190), outline=OUTL, width=7)
        d.ellipse([PUX - 14, PUY - 14, PUX + 14, PUY + 14], fill=OUTL)
        d.line([(PUX, PUY - 50), (PUX, 0)], fill=OUTL, width=10)
        if hy is not None: d.line([(RPX, PUY), (RPX, hy + 10)], fill=(200, 160, 100), width=8)
        else: d.line([(RPX, PUY), (RPX, FL - 300)], fill=(200, 160, 100), width=8)
        d.line([(BKX, PUY), (BKX, by - 220)], fill=(200, 160, 100), width=8)
        bucket(d, BKX + 30, by, full=u < LET3 + 0.4)
    sc.back.append(pulley)
    if hy is not None:
        P.update(x=RPX, feet=hy + HANG, noshadow=u > YANK3, z=5, arm=170, arm_l=-170, mirror=True,
                 laugh=u < YANK3, mouth=0.9 if u > YANK3 else None, brows=1 if u > YANK3 else 0, look=(0, -30))
        if P.get("mouth") is None: P.pop("mouth", None)
        if PULL3 < u < YANK3 and not sc.hook: sc.word("PULL! PULL!", 960, 300, 110, ORANGE, (u - PULL3) % 1.1)
        if YANK3 < u < TOP3 + 0.4 and not sc.hook: sc.word("WHOOOSH!", 960, 260, 120, BLUE, u - YANK3)
        if TOP3 + 0.4 < u < LET3 and not sc.hook: sc.word("YO-YO PAPA!", 900, 560, 120, ORANGE, u - TOP3 - 0.4)
        if u > TOP3: Kd.update(laugh=True, arm=170, arm_l=-170) if u > 5.6 else Kd.update(arm=170, arm_l=-60, mouth=0.9, brows=1)
        if u > LET3 - 0.6: C.update(x=1150 + 120 * ease(clamp((u - LET3 + 0.6) / 0.4)), arm=170, arm_l=-170, mouth=0.8)
    else:
        r = u - LET3; fall = clamp(r / (CATCH3 - LET3))
        feet = (PUY + 50 + HANG) + (FL - 220 - (PUY + 50 + HANG)) * fall ** 2 if u < CATCH3 else FL - 220 - 160 * abs(math.sin((u - CATCH3) * 4.5)) * max(0.0, 1 - (u - CATCH3) / 2.4)
        if u > CATCH3 + 2.6: feet = FL
        P.update(x=RPX, feet=feet, noshadow=True, z=5, arm=170, arm_l=-170, mouth=0.9 if u < CATCH3 + 0.6 else None, laugh=u > CATCH3 + 0.6, mirror=True)
        if P.get("mouth") is None: P.pop("mouth", None)
        k = clamp((u - STOMP3) / 0.4) * (1 - clamp((u - CATCH3 - 2.4) / 0.8))
        C.update(x=1110, splash=1.0 if u < CATCH3 + 1.6 else max(0.0, 1 - (u - CATCH3 - 1.6) / 0.6), arm=170, arm_l=-170, laugh=u > CATCH3 + 0.8,
                 mouth=0.8 if u < CATCH3 else None)
        if C.get("mouth") is None: C.pop("mouth", None)
        sc.under.append(lambda img, d: LK.splash_back(d, RPX, FL + 10, k, t, 360))
        sc.over.append(lambda img, d: LK.splash_front(d, RPX, FL + 10, k, t, 360))
        if STOMP3 < u < STOMP3 + 1.6 and not sc.hook: sc.word("SPLISH-SPLASH!", 960, 200, 120, BLUE, u - STOMP3)
        if CATCH3 < u < CATCH3 + 1.2: sc.word("SPLOOSH!", 640, 600, 120, SUC, u - CATCH3)
        if u > CATCH3 + 0.8: cheer(sc, "kid", u) if u < CATCH3 + 5 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if u > 15.0: P.update(arm=150 + 20 * math.sin(u * 8), arm_l=-150 - 20 * math.sin(u * 8))
        if u > 18.0: C.update(wink=u < 19.0)

@v
def V_bonk(sc):
    room(sc); cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 180))

# ---------------- TRY 4: the hammer bounces -> the planks fall like dominoes = PLANK PAPA ----------------
DOMX = [1480 + 90 * k for k in range(5)]
@v
def V_try4(sc):
    u, t = sc.u, sc.t; room(sc, pile=False); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["sunny"]; F = sc.A["frog"]
    Kd.update(x=200); F.update(x=360); C.update(x=760, mirror=True)
    badge_ui(sc, 4, "THE HAMMER!", RED, None if u < 17.0 else False)
    px = 1260; P.update(x=px)
    def dominos(img, d):
        for k, x in enumerate(DOMX[::-1]):
            kk = 4 - k; st = DOM4 + 0.26 * k
            if u < st: ang = 0.0
            elif u < FLUMP4: ang = min(1.2, (u - st) * 4)
            else: return
            pv = (x - 22, FL + 4); ln = 380
            cx_, cy_ = pv[0] - math.sin(ang) * ln / 2, pv[1] - math.cos(ang) * ln / 2
            plank(d, cx_, cy_, math.pi / 2 - ang, ln, [(220, 160, 90), (200, 140, 75)][kk % 2])
    sc.back.append(dominos)
    if u < BOING4:
        q = (u - TAP4) * 2 % 1 if u > TAP4 else 0.5
        P.update(arm=170 if q < 0.5 else 110, arm_l=-40, laugh=u < 2.8, look=(30, 20))
        sc.over.append(lambda img, d: (plank(d, px + 190, FL - 40, 0.0, 200), hammer(d, px + 160, B.head_y(PS, FL) + 220 + (0 if q < 0.5 else 70), -0.4 if q < 0.5 else 0.3, 0.9)))
        if TAP4 < u: sc.word("TAP... TAP...", 900, 430, 100, ORANGE, (u - TAP4) % 1.0)
    elif u < FLUMP4:
        q = u - BOING4; hx_, hy_ = arc((px + 160, FL - 300), (DOMX[-1] + 80, 200), clamp(q / 0.8), 400)
        sc.over.append(lambda img, d: hammer(d, hx_, hy_, q * 12, 0.9) if q < 0.8 else None)
        if q < 1.0: sc.word("BOING!", px + 200, 240, 130, PINK, q)
        if u > DOM4: sc.word("CLACK! CLACK! CLACK!", 1300, 420, 90, RED, u - DOM4)
        P.update(look=(60, -20), mouth=0.9, brows=1, arm=150, arm_l=-40, shock=u > DOM4)
        Kd.update(arm=170, arm_l=-60, mouth=0.9, brows=1)
    else:
        r = u - FLUMP4; P.update(nodraw=r < 8.4 or r > 0 and False)
        if r < 8.4:
            P.update(nodraw=False, feet=FL, arm=95, arm_l=-95, mouth=0.6 if 1.0 < r < 3 else None, blink=r < 1.0)
            if P.get("mouth") is None: P.pop("mouth", None)
        def pile(img, d):
            for k in range(5): plank(d, px + 8 * math.sin(k * 2), B.head_y(PS, FL) + 120 + 70 * k - 30, 0.06 * math.sin(k * 3 + 1), 420, [(220, 160, 90), (200, 140, 75)][k % 2])
        if r < 8.4: sc.mid.append(pile)
        else:
            q = r - 8.4; sc.under.append(lambda img, d: [plank(d, px + 380 + 20 * k, FL - 10 - 44 * k, 0.0, 380) for k in range(5)])
            P.update(laugh=True, arm=170, arm_l=-170, feet=hop(q, 5, 20) if q < 1.2 else FL)
        if r < 1.0: sc.word("FLUMP!", px, 200, 140, RED, r); sc.shake = 6 * (1 - r)
        if 1.0 < r < 4.4: sc.word("PLANK PAPA!", 960, 160, 120, ORANGE, r - 1.0)
        if PEEK4 - FLUMP4 < r < 8.4:
            q = r - (PEEK4 - FLUMP4); F.update(x=px + 40, feet=B.head_y(PS, FL) - 260 - 60 * abs(math.sin(q * 4)), z=8, noshadow=True)
            if q < 1.2: sc.word("RIBBIT!", px + 200, 260, 100, GREEN, q)
        if 5.6 < r < 8.4: C.update(x=px - 280, arm=150, arm_l=-150, look=(40, 0)); Kd.update(x=px - 480, arm=150, arm_l=-150, look=(40, 0))
        elif r > 0.6: cheer(sc, "kid", u) if r < 5 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 8.4: C.update(x=px - 280, laugh=True)
        if 6.0 < r < 8.4: sc.word("LIFT! LIFT!", 960, 300, 100, BLUE, (r - 6.0) % 1.2)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=940, feet=FL)
    sc.A["sunny"].update(x=1680, look=(-10, 20), brows=2, mirror=False)
    sc.A["kid"].update(brows=2, look=(20, 10), x=600, arm=120, arm_l=-30); sc.A["frog"].update(x=420)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); C = sc.A["sunny"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    C.update(x=1640, arm=150, arm_l=-40, look=(-10, 10)); P.update(look=(30, 10))
    sc.ui.append(LK.steps_ui(u, STEPS))
    if 1.0 < u < 3.6:
        sc.word("MEASURE!", 1160, 240, 90, BLUE, u - 1.0); C.update(arm=170, arm_l=-30)
        sc.over.append(lambda img, d: (d.rounded_rectangle([1000, 330, 1320, 380], radius=10, fill=YEL, outline=OUTL, width=5), [d.line([(1020 + 30 * k, 330), (1020 + 30 * k, 350 if k % 2 else 360)], fill=OUTL, width=3) for k in range(10)]))
    elif 3.6 <= u < 5.4: sc.word("ONE BOARD!", 1160, 240, 90, ORANGE, u - 3.6); sc.over.append(lambda img, d: plank(d, 1160, 380, 0.0, 300))
    elif 5.4 <= u < 7.4: sc.word("HOLD IT!", 1160, 240, 90, PURP, u - 5.4); sc.over.append(lambda img, d: ladder(d, (1100, 560), (1180, 300)))
    elif 7.4 <= u < 10.6: C.update(laugh=True, arm=170, arm_l=-170, splash=0.5)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: C.update(laugh=True, feet=FL - 40 * abs(math.sin(u * 5)))

@v
def V_song2(sc):
    t = sc.t; u = sc.u; room(sc); cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in CL_T if t >= x)
    def row(img, d):
        d.rounded_rectangle([440, 50, 1560, 190], radius=40, fill=(255, 255, 255), outline=OUTL, width=6)
        for k in range(10):
            x, y = LEAF10[k]
            if k < n:
                q = clamp((t - CL_T[k]) / 0.8); fx_, fy_ = x + 60 * math.sin(q * 6) * (1 - q), y - 300 * (1 - q) if q < 1 else y
                leaf(d, fx_, fy_ + 300 * 0, 34, LEAFC[k % 4], 0.6 * math.sin(q * 8) * (1 - q) + 0.5)
            else: d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(220, 230, 210))
    sc.ui.append(row)
    for nm, x in (("kid", 300), ("papa", 960)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["sunny"].update(x=1640, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20)
    sc.A["frog"].update(x=460, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(CL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), LEAF10[k][0], 260, 90, [RED, BLUE, ORANGE, GREEN, PURP][k % 5], t - ht)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy rides the red wagon out of the gate ----------------
WX0 = 1660
def wag_x(u):
    if u < ROLL_U: return WX0
    return WX0 + 100 * (u - ROLL_U) + 150 * (u - ROLL_U) ** 2
@v
def V_twist(sc):
    u, t = sc.u, sc.t; wx = wag_x(u)
    room(sc, wag=False); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; C = sc.A["sunny"]
    P.update(x=980); Kd.update(x=600); C.update(x=270, mirror=True); F.update(x=1300)
    if wx < W + 400: sc.mid.append(lambda img, d: wagon(d, wx, FL + 40, 0.6, t, u > ROLL_U))
    if u < HOPIN_U: cheer(sc, "kid", u)
    elif u < HOPIN_U + 0.8: fx, fy = arc((1300, FL + 5), (WX0, FL - 140), (u - HOPIN_U) / 0.8, 320); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif wx < W + 200: F.update(x=wx - 20, feet=FL - 150 + 4 * math.sin(t * 9), z=7, noshadow=True, arm=150, arm_l=-150, laugh=True)
    else: F.update(nodraw=True)
    if ROLL_U < u < AWAY_U: sc.word("ROLL, ROLL!", 1100, 300, 110, RED, u - ROLL_U); sc.over.append(lambda img, d: ST.whoosh_lines(d, wx - 260, FL - 150, 1, 3, 120))
    if AWAY_U - 1.0 < u < AWAY_U + 1.0: sc.word("WHEEE!", 1600, 400, 110, GREEN, u - AWAY_U + 1.0)
    if u > ROLL_U: P.update(arm=170, arm_l=-60, look=(40, 0), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, 0), laugh=False)
    if 11.6 < u < 14.0: C.update(laugh=True)
    if 13.8 < u < 14.8: C.update(splash=0.6, mouth=0.8)
    if u > 14.0:
        P.update(x=980 + 1300 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=600 + 1600 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=1000 + 1000 * ease(clamp((u - 15.4) / 2.0)))
        C.update(x=270 + 2000 * ease(clamp((u - 14.6) / 2.2)), run=1.0, mirror=True)

# ---------------- chase down the street ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def wagon_ahead(sc, x, u, t):
    sc.mid.append(lambda img, d: wagon(d, x, FL + 40, 0.6, t, True))
    sc.actor("frog", "frog", x - 20, FL - 150 + 4 * math.sin(t * 9), 0.45, z=0, noshadow=True, arm=150, arm_l=-150, laugh=True)
def hedge(d, x):
    for k in range(5): d.ellipse([x - 180 + 70 * k - 70, FL - 200 - 30 * (k % 2), x - 180 + 70 * k + 70, FL + 10], fill=(60, 150, 70), outline=OUTL, width=5)
    d.rectangle([x - 200, FL - 90, x + 200, FL + 10], fill=(60, 150, 70))
    for k in range(4): d.ellipse([x - 150 + 100 * k - 12, FL - 150 - 12, x - 150 + 100 * k + 12, FL - 150 + 12], fill=PINK, outline=OUTL, width=3)
def branch(d, x):
    d.rectangle([x + 200, FL - 700, x + 260, FL + 10], fill=(150, 100, 60), outline=OUTL, width=6)
    d.line([(x + 230, FL - 500), (x - 380, FL - 430)], fill=OUTL, width=40); d.line([(x + 230, FL - 500), (x - 380, FL - 430)], fill=(150, 100, 60), width=28)
    for k in range(7): d.ellipse([x - 380 + 90 * k - 60, FL - 520 - 30 * (k % 2), x - 380 + 90 * k + 60, FL - 410], fill=(80, 175, 80), outline=OUTL, width=4)
def sprinkler(d, x):
    d.ellipse([x - 330, FL - 18, x + 330, FL + 30], fill=LK.WATER, outline=OUTL, width=4)
    d.rectangle([x - 14, FL - 50, x + 14, FL], fill=(230, 200, 60), outline=OUTL, width=4)
    for k in range(9):
        a = math.pi * (0.15 + 0.7 * k / 8)
        for j in range(4): px_, py_ = x + 70 * j * math.cos(a) * 1.6, FL - 50 - 70 * j * math.sin(a) * 1.2; d.ellipse([px_ - 8, py_ - 10, px_ + 8, py_ + 10], fill=LK.WATER, outline=OUTL, width=2)
def leaf_pile(d, x):
    rnd = random.Random(8)
    d.chord([x - 240, FL - 260, x + 240, FL + 40], 180, 360, fill=(220, 130, 40), outline=OUTL, width=6)
    for k in range(40):
        a = rnd.uniform(math.pi, 2 * math.pi); rr = rnd.uniform(0.2, 0.95)
        leaf(d, x + 230 * rr * math.cos(a), FL - 110 + 150 * rr * math.sin(a), 26, LEAFC[k % 4], rnd.uniform(0, 3))
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    wagon_ahead(sc, chase_hx(u), u, t)
    P = LK.runner(sc, "papa", PXC, FL, PS, u); Kd = LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    def at(ev): return gx(ev) - sc.scroll
    evs = [("hop", EV[0][1], hedge, "back", "HOP!", PURP), ("duck", EV[1][1], branch, "back", "DUCK!", RED),
           ("slide", EV[2][1], sprinkler, "under", "SLIDE!", BLUE), ("bump", EV[3][1], leaf_pile, "mid", "FLUMP!", ORANGE)]
    if LK.chase_events(sc, P, Kd, u, PAPA_LAG, PXC, FL, evs, at): sc.leaves = True
    su = EV[3][1] + PAPA_LAG
    if su < u < su + 1.6:
        sc.word("LEAF PAPA!", 1300, 300, 110, ORANGE, u - su - 0.3)
        sc.over.append(lambda img, d: [leaf(d, PXC - 300 + 90 * k + 30 * math.sin(u * 3 + k), FL - 500 + 300 * ((u - su) * 0.8 + k * 0.13) % 1 * 1.0, 26, LEAFC[k % 4], u * 2 + k) for k in range(8)])
    su_at(sc, PXC + 330 + 20 * math.sin(u * 2), FL - abs(math.sin(u * 5 + 2)) * 18, z=3, mirror=True, run=1.0, arm=95, arm_l=-95, tilt=8)
    if 39.4 < u < 41.0: sc.A["sunny"].update(mouth=0.7)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT WAGON!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    wagon_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    LK.runner(sc, "papa", PXC, FL, PS, u); LK.runner(sc, "kid", KXC, FL, KS, u, 1.0); sc.leaves = True
    su_at(sc, PXC + 330, FL, z=3, mirror=True, run=1.0)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0:
            d.rectangle([cx - 12 * s, cy - 10 * s, cx + 12 * s, cy + 70 * s], fill=(150, 100, 60), outline=OUTL, width=3)
            d.ellipse([cx - 60 * s, cy - 80 * s, cx + 60 * s, cy + 10 * s], fill=(80, 175, 80), outline=OUTL, width=4)
            d.chord([cx - 30 * s, cy - 50 * s, cx + 30 * s, cy - 10 * s], 0, 180, fill=(170, 110, 60), outline=OUTL, width=3)
            for k in range(2): d.ellipse([cx - 14 * s + 18 * k * s, cy - 40 * s, cx - 2 * s + 18 * k * s, cy - 26 * s], fill=(150, 210, 255), outline=OUTL, width=2)
        elif i == 1:
            d.polygon([(cx - 20 * s, cy - 60 * s), (cx + 10 * s, cy - 60 * s), (cx + 10 * s, cy + 20 * s), (cx + 50 * s, cy + 40 * s), (cx + 40 * s, cy + 66 * s), (cx - 20 * s, cy + 50 * s)], fill=(120, 170, 240), outline=OUTL)
            d.rectangle([cx - 20 * s, cy - 60 * s, cx + 10 * s, cy - 44 * s], fill=(255, 255, 255), outline=OUTL, width=2)
        else:
            d.chord([cx - 60 * s, cy - 40 * s, cx + 60 * s, cy + 60 * s], 0, 180, fill=(255, 255, 255), outline=OUTL, width=4)
            d.rectangle([cx - 60 * s, cy - 2 * s, cx + 60 * s, cy + 10 * s], fill=ORANGE)
            for k in range(3): d.arc([cx - 30 * s + 30 * k * s, cy - 70 * s, cx - 10 * s + 30 * k * s, cy - 20 * s], 100, 260, fill=(180, 180, 190), width=4)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "Where do birds build their homes?", 78, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "In a tree"), ("B", "In a sock"), ("C", "In soup")], u - 1.0, 0 if u > 11.0 else None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "IN A TREE! A cozy nest!", 100, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + TL.dur["quiz"]) * SPEED + 600
    CXL = 1300
    if u < BUMP_U: vx = -200 + (CXL - 330 + 200) * ease(clamp(u / BUMP_U))
    else: vx = CXL - 330 - 40 * abs(math.sin((u - BUMP_U) * 4)) * max(0.0, 1 - (u - BUMP_U) / 2.0)
    k = pop(u - POOF_U, 0.3) * (1 - clamp((u - BUMP_U - 3.0) / 0.8)) if u > POOF_U else 0.0
    sc.under.append(lambda img, d: LK.splash_back(d, CXL - 120, FL + 10, k, t, 360))
    sc.mid.append(lambda img, d: wagon(d, vx, FL + 40, 0.6, t, u < BUMP_U))
    sc.over.append(lambda img, d: LK.splash_front(d, CXL - 120, FL + 10, k, t, 360))
    if BUMP_U < u < BUMP_U + 2.0:
        q = u - BUMP_U; sc.over.append(lambda img, d: [plank(d, vx + 200 * math.cos(1 + j) * q, FL - 200 - 400 * q + 400 * q * q + 40 * j, q * 4 + j, 200) for j in range(3)])
    if u < HOPF_U: sc.actor("frog", "frog", vx - 20, FL - 150 + 4 * math.sin(t * 9), 0.45, z=0, noshadow=True, arm=150, arm_l=-150)
    else:
        q = u - HOPF_U; fx, fy = arc((vx, FL - 150), (500, B.head_y(PS, FL) - 150), clamp(q / 0.7), 320)
        sc.actor("frog", "frog", fx, fy if q < 0.7 else B.head_y(PS, FL) - 150 - 20 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45, z=8, noshadow=True)
        if 0.6 < q < 1.4: sc.over.append(lambda img, d: K.confetti(d, 500, 300, q - 0.6, 30, seed=5))
        if 0.7 < q < 2.2: sc.word("GOT YOU!", 500, 220, 120, GREEN, q - 0.7)
    su_at(sc, 1720, FL, splash=1.0 if POOF_U < u < BUMP_U + 2 else 0.0, arm=170 if u > POOF_U - 0.3 and u < 10 else 95, arm_l=-170 if u > POOF_U - 0.3 and u < 10 else -60,
          mouth=0.9 if POOF_U < u < POOF_U + 1.2 else None, laugh=u > BUMP_U + 0.4, z=9, mirror=False)
    if sc.A["sunny"].get("mouth") is None: sc.A["sunny"].pop("mouth", None)
    if POOF_U < u < POOF_U + 1.6: sc.word("SPLISH-SPLASH!", 1300, 250, 120, BLUE, u - POOF_U)
    if u < POOF_U: sc.word("HERE IT COMES!", 960, 260, 100, RED, u - 0.4)
    if BUMP_U < u < BUMP_U + 1.2: sc.word("SPLOOSH!", CXL - 200, 420, 130, SUC, u - BUMP_U)
    sc.actor("papa", "papa", 500, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170 if u > HOPF_U else 30, arm_l=-170 if u > HOPF_U else -30, laugh=u > 10.4, look=(30, -20), brows=1 if u < BUMP_U else 0)
    sc.actor("kid", "kid", 180, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=5, mirror=True, arm=150 if u > HOPF_U + 0.5 else 40, arm_l=-150 if u > HOPF_U + 0.5 else -30, laugh=u > 10.4, look=(30, -20))
    sc.leaves = u < 11.0
    sc.actor("star", "star", 900 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 800 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])

# ---------------- FINAL: the treehouse goes up, TA-DA! (Ollie pops out of the tree) ----------------
def house_parts(d, q_w, q_r, q_f, t=0.0):
    x0, x1, y = TX - 200, TX + 200, PLAT
    if q_w > 0:
        h = 200 * q_w
        d.rectangle([x0, y - h, x1, y], fill=(225, 170, 100), outline=OUTL, width=6)
        for k in range(1, 6): d.line([(x0 + 67 * k, y - h), (x0 + 67 * k, y)], fill=(190, 135, 75), width=4)
        if q_w > 0.8:
            d.rectangle([TX - 60, y - 150, TX + 60, y - 50], fill=(200, 235, 255), outline=OUTL, width=5); d.line([(TX, y - 150), (TX, y - 50)], fill=OUTL, width=4)
    if q_r > 0:
        d.polygon([(x0 - 50, y - 200), (TX, y - 200 - 160 * q_r), (x1 + 50, y - 200)], fill=RED, outline=OUTL)
        d.line([(x0 - 50, y - 200), (TX, y - 200 - 160 * q_r), (x1 + 50, y - 200), (x0 - 50, y - 200)], fill=OUTL, width=6)
    if q_f > 0:
        top = y - 360 - 120 * q_f
        d.line([(TX, y - 360), (TX, top)], fill=OUTL, width=8)
        d.polygon([(TX + 2, top), (TX + 110 * q_f, top + 30 + 6 * math.sin(t * 6)), (TX + 2, top + 64)], fill=YEL, outline=OUTL)
        B.star(d, TX + 40, top + 32, 12, RED)
@v
def V_final(sc):
    u, t = sc.u, sc.t; room(sc, lad=True)
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["sunny"]
    Kd.update(x=420); P.update(x=800); C.update(x=1120, mirror=True); sc.A["frog"].update(x=600)
    qs = [pop(u - st, 0.35) if u > st else 0.0 for st, _ in TADA]
    sc.back.append(lambda img, d: house_parts(d, qs[0], qs[1], qs[2], t))
    for k, (st, nm) in enumerate(TADA):
        if st < u < st + 1.6:
            sc.word("TA-DA!", TX, 120, 120, [BLUE, RED, ORANGE][k], u - st)
            sc.over.append(lambda img, d, q=u - st: [B.star(d, TX + 300 * math.cos(j * 1.05 + q * 3), 300 + 160 * math.sin(j * 1.05 + q * 3), 22, RC[j % 6]) for j in range(6)])
            for nm2 in ("kid", "papa", "sunny"): sc.A[nm2].update(arm=170, arm_l=-170, laugh=True)
    if u > OLL_U:
        q = u - OLL_U; oy = 640 - 40 * pop(q, 0.3)
        sc.actor("ollie", "ollie", TX + 36, oy + 360 * OS / 0.36 * 0.0 + 150, OS * 0.7, z=-1, mirror=True, laugh=q > 1.2, arm=170 if q > 0.6 else 30, arm_l=-170 if q > 0.6 else -30, noshadow=True)
        if 0.4 < q < 2.4: sc.word("HOO-HOO!", TX + 300, 560, 100, (150, 95, 55), q - 0.4)
        if q > 3.0: Kd.update(laugh=True, arm=170, arm_l=-170); P.update(laugh=True, arm=150, arm_l=-150)
    if u > 16.0: sc.word("PARTY TIME!", 960, 220, 130, SUC, u - 16.0); C.update(laugh=True, arm=170, arm_l=-170)

def built(sc): sc.back.append(lambda img, d: house_parts(d, 1.0, 1.0, 1.0, sc.t))
@v
def V_dance(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc, owl=True); built(sc)
    for i, (nm, x) in enumerate((("kid", 380), ("papa", 760), ("sunny", 1120))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st])
        sc.A[nm].update(feet=FL - (24 if st % 2 else 0))
    sc.A["sunny"].update(splash=[0.0, 0.4, 0.8, 0.4][int(u * 2) % 4])
    sc.A["ollie"].update(x=1700, feet=FL - (20 if int(u * 2) % 2 else 0), arm=150, arm_l=-150, laugh=True)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=600)
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "HAMMER DANCE!", u + 0.4, SUC, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word(["TAP!", "SAW!", "BUILD!"][j], 960, 520, 120, [ORANGE, BLUE, GREEN][j], u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; room(sc); cast(sc, owl=True); built(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 380), ("papa", 760)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["sunny"].update(x=1120 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 30, arm=150 + 25 * sw, arm_l=-150, laugh=True, splash=0.3 * abs(sw))
    sc.A["ollie"].update(x=1700, feet=FL - abs(math.sin(ph * math.pi / 2)) * 20, arm=150 + 25 * sw, arm_l=-150, laugh=True)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=600)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "TREEHOUSE PARTY!", u + 0.4, PURP, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc, owl=True); built(sc)
    sc.A["papa"].update(x=760); sc.A["kid"].update(x=380); sc.A["frog"].update(x=560)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["sunny"].update(x=1120, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["ollie"].update(x=1700, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.A["star"].update(x=960, feet=600)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Sunny will be back! SPLISH-SPLASH!", 64, SUC, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["sunny"].update(splash=1.0, laugh=False, mouth=0.8)

def frame(t): return LK.frame(sys.modules[__name__], t)

# ---------------- covers ----------------
_stick = TY._stick
def _yard_bg(cx, cy, blur=3):
    img = YARD.copy(); d = ImageDraw.Draw(img); tree(d, 0.3, True); img = img.filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 220, 140), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=130)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """YO-YO PAPA?! - Papa hangs from the pulley rope high in the tree, the bucket of planks below, Sunny splashes."""
    img = _yard_bg(1100, 420); d = ImageDraw.Draw(img)
    d.line([(1240, 0), (1240, 300)], fill=(200, 160, 100), width=12)
    d.ellipse([1180, -60, 1300, 40], fill=(170, 175, 190), outline=OUTL, width=8)
    d.line([(1300, 0), (1300, 700)], fill=(200, 160, 100), width=12); bucket(d, 1330, 900, True)
    _stick(img, B.char_layer("papa", 0.78, mirror=True, arm=170, arm_l=-170, mouth=0.9, brows=1), 1230, 300 + 560, 12, rot=-8); d = ImageDraw.Draw(img)
    for k in range(3): d.arc([1000 - 40 * k, 360 + 80 * k, 1460 + 40 * k, 760 + 80 * k], 200, 250, fill=(255, 255, 255), width=8)
    S.sunny_sticker(img, 0.5, 1700, 1070, 12, t=0.3, laugh=True, arm=170, arm_l=-170, splash=1.0); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=0.9, arm=170, arm_l=-60), 260, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    img.paste(B.frog_img(0.5), (430, 930), B.frog_img(0.5))
    S.thumb_words(d, ["YO-YO", "PAPA?!"], 300, 30, [180, 180], [ORANGE, BLUE])
    B.bubble(d, 1640, 90, "BOING!", PINK, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """PAINT PAPA?! - the paint can lands on Papa's head, green paint drips, Sunny splashes."""
    img = _yard_bg(1000, 520); d = ImageDraw.Draw(img)
    a_ = dict(x=1000, feet=1230, s=0.86)
    _stick(img, B.char_layer("papa", 0.86, mirror=True, mouth=0.9, arm=95, arm_l=-95), 1000, 1230, 12); d = ImageDraw.Draw(img)
    paint_on(d, a_, 0.3, 1.0); bucket_on(d, a_)
    for k in range(6): d.ellipse([700 + 120 * k - 16, 200 + 60 * (k % 2) - 22, 700 + 120 * k + 16, 200 + 60 * (k % 2) + 22], fill=PAINT, outline=OUTL, width=3)
    S.sunny_sticker(img, 0.5, 1700, 1070, 12, t=0.3, laugh=True, arm=170, arm_l=-170, splash=1.0); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    img.paste(B.frog_img(0.5), (420, 930), B.frog_img(0.5))
    S.thumb_words(d, ["PAINT", "PAPA?!"], 300, 30, [180, 180], [GREEN, ORANGE])
    B.bubble(d, 1680, 90, "CLONK!", RED, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """POOL PAPA?! - Papa splashes into the kiddie pool, a rubber duck on his head, Sunny laughs."""
    img = _yard_bg(960, 560); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.86, mirror=True, laugh=True, arm=170, arm_l=-170), 960, 1180, 12); d = ImageDraw.Draw(img)
    LK.kiddie_pool(d, 960, 1120, 1.2); ducky(d, 980, 300, 1.6)
    LK.splash_front(d, 960, 1020, 1.0, 0.3, 480)
    S.sunny_sticker(img, 0.5, 1700, 1070, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["POOL", "PAPA?!"], 300, 30, [180, 180], [BLUE, ORANGE])
    B.bubble(d, 1680, 90, "SPLOOSH!", BLUE, 0.9)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_b(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_treehouse_mix_up", (W, H))
