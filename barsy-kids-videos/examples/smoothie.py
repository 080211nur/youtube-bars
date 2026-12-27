"""Papa's Smoothie Mix-Up! - 16:9 story cartoon, ~8 min (2026-12-26, second long video of the day: Sunny the Duckling
helps again, Dottie the Ladybug comes back).
Setting: HOME a bright KITCHEN (mint wall, a window, a counter with a fruit bowl, a milk carton and a big blender, a tall
fridge with magnets, a green back door), a scrolling BACKYARD (fences, gardens, sheds) for the chase.
Story: smoothie day! PLAN fruit / milk / blend / pour = SMOOTHIE! -> ding-dong, Sunny brings berries, BZZZ Dottie zooms
in -> SONG 1 "Whirl and Twirl" -> count 5 strawberries -> TRY 1 Papa eats a banana, tosses the peel... and slips on it
= BANANA PAPA (Dottie lifts the peel off) -> TRY 2 the orange squirts = JUICE PAPA (Sunny splashes him clean) -> call &
response SQUEEZE! BLEND! SLURP! -> which cup is Froggy in? -> TRY 3 no lid on the blender = a purple berry fountain =
BERRY PAPA (hook) (Dottie zooms the lid on) -> sub BONK -> TRY 4 the ice tray spills, Papa skates = ICE SKATE PAPA, BONK
into the fridge -> sad -> Dottie & Sunny: WASH the fruit / LID on top / ONE button / TOGETHER -> SONG 2 "Ten Red Berries"
-> TWIST Froggy rides a rolling watermelon out the back door -> CHASE through the backyards (toy blocks HOP, laundry
line DUCK, hose puddle SLIDE, laundry basket = LAUNDRY PAPA) -> QUIZ "Which one is a FRUIT?" -> Sunny's splash stops
the melon -> three smoothies TA-DA + melon slices -> blender dance -> reprise party -> outro.
Hook (first 5 s): BERRY PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
DOC = (215, 40, 50)            # Dottie's text colour
BERRY = (125, 45, 160)
BERRY_L = (170, 90, 200)
JUICE = (255, 150, 30)

W, H = 1920, 1080
FL = 950
PX, PS = 980, 0.74
BX, KS = 180, 0.62
FX, FS = 340, 0.5
UX, US = 1560, 0.42            # Sunny
DOTX, DS = 1240, 0.36          # Dottie (hovering)
CTOP = 640                     # counter top
CX0, CX1 = 360, 1340           # counter span
BLX = 1200                     # blender
BOWLX = 520
FRX0, FRX1, FRTOP = 1390, 1650, 140     # fridge
DRX0, DRX1 = 1700, 1900                 # back door
SHADOW = (150, 140, 130)

mel = S.mel
SONG1 = [
    mel("Drop the fruit in, one, two, three,", "G4 B4 D5 G5 A5 B5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Pour the milk for you and me!", "C5 E5 D5 C5 B4 A4 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Push the but ~ton, whirl, whirl, whirl,", "D5 D5 E5 F#5 G5 G5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Watch the col ~ors swirl and twirl!", "A5 G5 F#5 E5 D5 E5 F#5", ".5 .5 .5 .5 1 1 4"),
    mel("Sun ~ny quacks and Dot ~tie zooms,", "B5 A5 G5 D5 E5 F#5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Fruit ~y smells in all the rooms!", "C6 B5 A5 G5 F#5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Sip, sip, sip, so cold and sweet,", "G5 G5 G5 A5 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Smooth ~ie time is such a treat!", "E5 D5 C5 D5 B4 A4 G4", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, ber ~ries in the bowl,", "C5 C5 E5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, watch them as they roll!", "F5 F5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, shin ~y, round, and red,", "E5 E5 G5 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Dot ~tie counts them on her head!", "A5 G5 F5 E5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, they bounce a ~round,", "C5 E5 G5 C6 B5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, the last ones found!", "F5 E5 D5 C5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Ten red ber ~ries, count with me,", "E5 G5 C6 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Blend them up, so yum ~my, whee!", "F5 A5 G5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Smooth ~ie fun with Sun ~ny, yay!", "E5 D5 C5 D5 B4 A4 G4", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 116, 108, 122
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
POUR3, PRESS3, ERUPT3, LID3 = 1.4, 3.2, 3.6, 9.4           # try3 (blender)
HOOK_BEAT, HOOK_U = "try3", 5.4
HOOK_WORD, HOOK_COL, HOOK_CX, HOOK_CY, HOOK_RW = "BERRY PAPA!", PURP, 1080, 420, "Earlier that morning..."
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Papa, I'm so thirsty!"), ("open", 3.6, "papa", "Let's make smoothies!"), ("open", 6.4, "kid", "Yummy, yummy!"),
    ("open", 9.0, "papa", "Easy! Watch me!"),
    ("plan", 0.6, "papa", "Fruit, milk, blend..."), ("plan", 4.4, "kid", "...and pour it in a cup!"), ("plan", 8.4, "star", "A smoothie!"),
    ("meet", 0.4, "kid", "Ding-dong! The door!"), ("meet", 2.6, "sunny", "Quack-quack! I brought berries!"), ("meet", 5.6, "kid", "Hi, Sunny!"),
    ("meet", 8.6, "kid", "Who's buzzing?"), ("meet", 10.6, "dottie", "Zoom-zoom! It's me, Dottie!"), ("meet", 13.4, "papa", "Dottie is back!"),
    ("meet", 15.4, "dottie", "Smoothies? Yay!"),
    ("count", 0.6, "dottie", "Let's count strawberries!"), ("count", 9.0, "kid", "FIVE strawberries!"),
    ("try1", 0.6, "papa", "First, the fruit!"), ("try1", 2.4, "papa", "Yum! A banana!"), ("try1", 5.6, "kid", "Papa, the peel!"),
    ("try1", 8.4, "sunny", "A BANANA PAPA!"), ("try1", 10.6, "frog", "Ribbit! Peek-a-boo!"), ("try1", 13.0, "dottie", "I'll get it!"),
    ("try1", 17.0, "papa", "Banana-rama!"),
    ("try2", 0.4, "papa", "Now, orange juice!"), ("try2", 2.6, "papa", "Squeeze... squeeze..."), ("try2", 6.6, "kid", "It squirted you!"),
    ("try2", 9.0, "dottie", "A JUICE PAPA!"), ("try2", 11.2, "frog", "Ribbit! Juice bath!"), ("try2", 13.4, "sunny", "I'll wash you!"),
    ("try2", 17.4, "papa", "Fresh and clean!"),
    ("callresp", 0.6, "dottie", "Say it with us!"), ("callresp", 4.6, "sunny", "Now BLEND!"), ("callresp", 8.6, "kid", "And... SLURP!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "sunny", "In a cup!"), ("froggy", 7.0, "dottie", "Which cup is Froggy?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Surprise!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.2, "papa", "Now, the blender!"), ("try3", 2.0, "papa", "Push the button!"), ("try3", 4.4, "kid", "Papa, the lid!"),
    ("try3", 8.4, "dottie", "Zoom! Lid on!"), ("try3", 10.4, "kid", "A BERRY PAPA!"), ("try3", 13.4, "papa", "Mmm! Berry good!"),
    ("try3", 16.6, "sunny", "Purple Papa!"), ("try3", 19.2, "papa", "I'm a grape!"),
    ("try4", 0.4, "papa", "Last, the ice!"), ("try4", 3.0, "kid", "Watch out! Ice!"), ("try4", 5.0, "papa", "Wheee! I'm skating!"),
    ("try4", 9.6, "sunny", "An ICE SKATE PAPA!"), ("try4", 12.0, "frog", "Ribbit! Brrr!"), ("try4", 15.4, "papa", "So cool!"),
    ("sad", 1.0, "papa", "Smoothies are too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "dottie", "I know smoothie tricks!"), ("lesson", 3.6, "sunny", "Wash the fruit..."), ("lesson", 7.2, "dottie", "...and the lid on top!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "dottie", "Let's count berries!"),
    ("twist", 0.6, "kid", "Look! Froggy!"), ("twist", 2.6, "frog", "Ribbit! Wheee!"), ("twist", 5.6, "kid", "The watermelon!"),
    ("twist", 8.6, "papa", "Our melon!"), ("twist", 11.6, "sunny", "Follow that melon!"), ("twist", 13.8, "dottie", "Zoom-zoom! GO!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "sunny", "Toy blocks! HOP!"), ("chase", 12.4, "kid", "A laundry line!"),
    ("chase", 16.6, "dottie", "DUCK!"), ("chase", 22.0, "kid", "A big puddle!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "sunny", "The laundry! Look out!"), ("chase", 36.6, "papa", "A sock on my head!"), ("chase", 40.4, "kid", "It's turning back!"),
    ("land", 0.8, "kid", "Here it comes!"), ("land", 3.0, "sunny", "SPLISH-SPLASH!"), ("land", 7.4, "kid", "It stopped!"),
    ("land", 10.8, "papa", "Hooray for Sunny!"), ("land", 14.2, "dottie", "The best splash!"),
    ("final", 0.6, "dottie", "Now, all together!"), ("final", 3.6, "kid", "A purple one!"), ("final", 7.0, "papa", "An orange one!"),
    ("final", 11.0, "kid", "And melon slices!"), ("final", 13.4, "papa", "Cheers, everyone!"), ("final", 16.0, "sunny", "Party time!"),
    ("dance", 1.8, "dottie", "Blender dance!"), ("dance", 5.0, "kid", "Whirl, whirl!"), ("dance", 9.2, "papa", "Slurp, slurp!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def blender(d, x, base, s=1.0, fill=0.0, col=BERRY, lid=True, shake=0.0, t=0.0):
    x = x + shake * math.sin(t * 60)
    d.rounded_rectangle([x - 95 * s, base - 115 * s, x + 95 * s, base], radius=int(18 * s), fill=RED, outline=OUTL, width=max(3, int(6 * s)))
    d.ellipse([x - 26 * s, base - 80 * s, x + 26 * s, base - 28 * s], fill=(255, 255, 255), outline=OUTL, width=max(2, int(4 * s)))
    jb, jt = base - 115 * s, base - 390 * s
    def wid(y): return 80 * s + (y - jb) / (jt - jb) * 28 * s
    d.polygon([(x - wid(jb), jb), (x + wid(jb), jb), (x + wid(jt), jt), (x - wid(jt), jt)], fill=(220, 238, 250))
    if fill > 0:
        ft = jb + (jt - jb) * fill * 0.9
        d.polygon([(x - wid(jb) + 6, jb - 4), (x + wid(jb) - 6, jb - 4), (x + wid(ft) - 6, ft), (x - wid(ft) + 6, ft)], fill=col)
        d.line([(x - wid(ft) + 6, ft), (x + wid(ft) - 6, ft)], fill=tuple(min(255, c + 50) for c in col), width=max(3, int(6 * s)))
    d.line([(x - wid(jb), jb), (x + wid(jb), jb), (x + wid(jt), jt), (x - wid(jt), jt), (x - wid(jb), jb)], fill=OUTL, width=max(3, int(6 * s)))
    d.line([(x - 50 * s, jb - 70 * s), (x - 60 * s, jt + 40 * s)], fill=(255, 255, 255), width=max(3, int(8 * s)))
    d.arc([x + wid(jb) - 20 * s, jb - 230 * s, x + wid(jb) + 70 * s, jb - 60 * s], 270, 90, fill=OUTL, width=max(4, int(12 * s)))
    if lid:
        d.rounded_rectangle([x - wid(jt) - 10 * s, jt - 28 * s, x + wid(jt) + 10 * s, jt + 4 * s], radius=int(10 * s), fill=(80, 85, 100), outline=OUTL, width=max(3, int(5 * s)))
        d.rounded_rectangle([x - 24 * s, jt - 52 * s, x + 24 * s, jt - 24 * s], radius=int(8 * s), fill=(80, 85, 100), outline=OUTL, width=max(3, int(4 * s)))
def lid_shape(d, x, y, s=1.0):
    d.rounded_rectangle([x - 118 * s, y - 16 * s, x + 118 * s, y + 16 * s], radius=int(10 * s), fill=(80, 85, 100), outline=OUTL, width=max(3, int(5 * s)))
    d.rounded_rectangle([x - 24 * s, y - 40 * s, x + 24 * s, y - 12 * s], radius=int(8 * s), fill=(80, 85, 100), outline=OUTL, width=max(3, int(4 * s)))
def strawberry(d, x, y, r=30):
    d.polygon([(x - r, y - r * 0.5), (x + r, y - r * 0.5), (x + r * 0.7, y + r * 0.5), (x, y + r * 1.1), (x - r * 0.7, y + r * 0.5)], fill=RED, outline=OUTL)
    d.line([(x - r, y - r * 0.5), (x + r, y - r * 0.5), (x + r * 0.7, y + r * 0.5), (x, y + r * 1.1), (x - r * 0.7, y + r * 0.5), (x - r, y - r * 0.5)], fill=OUTL, width=max(2, int(r / 8)))
    for k in range(5): d.ellipse([x - r * 0.5 + r * 0.25 * k - 2, y + r * 0.1 * (k % 2) - 3, x - r * 0.5 + r * 0.25 * k + 2, y + r * 0.1 * (k % 2) + 3], fill=YEL)
    d.polygon([(x - r * 0.7, y - r * 0.5), (x, y - r * 0.95), (x + r * 0.7, y - r * 0.5), (x, y - r * 0.3)], fill=GREEN, outline=OUTL)
def berry(d, x, y, r=16, col=BERRY):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=OUTL, width=max(2, int(r / 6)))
    d.ellipse([x - r * 0.45, y - r * 0.55, x - r * 0.05, y - r * 0.15], fill=tuple(min(255, c + 80) for c in col))
def banana(d, x, y, s=1.0, ang=0.0, peeled=False):
    ca, sa = math.cos(ang), math.sin(ang)
    pts = []
    for k in range(13):
        q = k / 12; a = math.pi * (0.15 + 0.7 * q)
        px_, py_ = -110 * s * math.cos(a), 60 * s * math.sin(a) - 20 * s
        pts.append((px_, py_))
    for k in range(12, -1, -1):
        q = k / 12; a = math.pi * (0.15 + 0.7 * q)
        th = 26 * s * math.sin(math.pi * q) + 4 * s
        pts.append((-110 * s * math.cos(a), 60 * s * math.sin(a) - 20 * s - th))
    P = [(x + px_ * ca - py_ * sa, y + px_ * sa + py_ * ca) for px_, py_ in pts]
    d.polygon(P, fill=(255, 225, 60), outline=OUTL); d.line(P + [P[0]], fill=OUTL, width=max(3, int(5 * s)))
    d.ellipse([P[0][0] - 7 * s, P[0][1] - 7 * s, P[0][0] + 7 * s, P[0][1] + 7 * s], fill=(110, 80, 40))
def peel(d, x, y, s=1.0, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px_, py_): return (x + (px_ * ca - py_ * sa) * s, y + (px_ * sa + py_ * ca) * s)
    for k, a0 in enumerate((-0.9, 0.0, 0.9)):
        tip = (math.sin(a0) * 90, 50 + 20 * abs(math.sin(a0)))
        pts = [R(-16, 0), R(tip[0] - 18, tip[1] - 10), R(tip[0], tip[1] + 6), R(tip[0] + 18, tip[1] - 10), R(16, 0)]
        d.polygon(pts, fill=(255, 225, 60), outline=OUTL); d.line(pts, fill=OUTL, width=max(3, int(5 * s)))
    d.rounded_rectangle([x - 20 * s, y - 40 * s, x + 20 * s, y + 8 * s], radius=int(10 * s), fill=(255, 225, 60), outline=OUTL, width=max(3, int(5 * s)))
    d.rectangle([x - 6 * s, y - 56 * s, x + 6 * s, y - 38 * s], fill=(110, 80, 40))
def orange(d, x, y, r=50, sq=0.0):
    rx, ry = r * (1 + 0.35 * sq), r * (1 - 0.35 * sq)
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=ORANGE, outline=OUTL, width=max(3, int(r / 9)))
    d.ellipse([x - rx * 0.5, y - ry * 0.6, x - rx * 0.15, y - ry * 0.25], fill=(255, 200, 120))
    d.ellipse([x - 6, y - ry - 6, x + 6, y - ry + 6], fill=GREEN, outline=OUTL, width=2)
def melon(d, x, cy, r=110, ang=0.0):
    d.ellipse([x - r, cy - r, x + r, cy + r], fill=(90, 180, 80), outline=OUTL, width=7)
    for k in range(6):
        ph = ang + k * math.pi / 3; xo = r * math.sin(ph)
        if math.cos(ph) > 0:
            w_ = abs(xo)
            d.arc([x - w_, cy - r + 6, x + w_, cy + r - 6], 270 if xo > 0 else 90, 90 if xo > 0 else 270, fill=(40, 120, 50), width=12)
    d.ellipse([x - r * 0.55, cy - r * 0.7, x - r * 0.2, cy - r * 0.4], fill=(160, 220, 140))
def melon_slice(d, x, y, s=1.0):
    d.pieslice([x - 80 * s, y - 80 * s, x + 80 * s, y + 80 * s], 180, 360, fill=(255, 90, 110), outline=OUTL, width=max(3, int(5 * s)))
    d.arc([x - 80 * s, y - 80 * s, x + 80 * s, y + 80 * s], 180, 360, fill=(60, 160, 70), width=max(6, int(12 * s)))
    for k in range(5): d.ellipse([x - 44 * s + 22 * k * s - 4, y - 34 * s - 10 * (k % 2) - 6, x - 44 * s + 22 * k * s + 4, y - 34 * s - 10 * (k % 2) + 6], fill=OUTL)
def cup(d, x, base, s=1.0, col=PINK, straw=True, fill=1.0):
    top = base - 230 * s
    if straw: d.line([(x + 20 * s, top + 40 * s), (x + 70 * s, top - 90 * s)], fill=OUTL, width=max(6, int(18 * s))); d.line([(x + 20 * s, top + 40 * s), (x + 70 * s, top - 90 * s)], fill=(255, 255, 255), width=max(4, int(10 * s)))
    d.polygon([(x - 70 * s, top), (x + 70 * s, top), (x + 52 * s, base), (x - 52 * s, base)], fill=(225, 240, 250))
    if fill > 0:
        ft = base - 200 * s * fill
        d.polygon([(x - 52 * s - 18 * s * (base - ft) / (230 * s), ft), (x + 52 * s + 18 * s * (base - ft) / (230 * s), ft), (x + 52 * s, base - 4), (x - 52 * s, base - 4)], fill=col)
        if fill > 0.9:
            for k in range(3): d.ellipse([x - 66 * s + 44 * k * s, top - 30 * s, x - 66 * s + 44 * k * s + 48 * s, top + 12 * s], fill=(255, 250, 240), outline=OUTL, width=max(2, int(3 * s)))
    d.line([(x - 70 * s, top), (x + 70 * s, top), (x + 52 * s, base), (x - 52 * s, base), (x - 70 * s, top)], fill=OUTL, width=max(3, int(6 * s)))
def ice(d, x, y, s=1.0, ang=0.0):
    r = 28 * s; ca, sa = math.cos(ang), math.sin(ang)
    pts = [(x + (px_ * ca - py_ * sa), y + (px_ * sa + py_ * ca)) for px_, py_ in ((-r, -r), (r, -r), (r, r), (-r, r))]
    d.polygon(pts, fill=(200, 235, 255), outline=OUTL); d.line(pts + [pts[0]], fill=OUTL, width=max(2, int(4 * s)))
    d.line([(x - r * 0.5, y - r * 0.4), (x - r * 0.1, y - r * 0.6)], fill=(255, 255, 255), width=max(2, int(5 * s)))
def milk(d, x, base, s=1.0):
    d.rectangle([x - 50 * s, base - 170 * s, x + 50 * s, base], fill=(255, 255, 255), outline=OUTL, width=max(3, int(5 * s)))
    d.polygon([(x - 50 * s, base - 170 * s), (x, base - 220 * s), (x + 50 * s, base - 170 * s)], fill=(200, 225, 255), outline=OUTL)
    d.rectangle([x - 50 * s, base - 120 * s, x + 50 * s, base - 70 * s], fill=BLUE)
    d.ellipse([x - 20 * s, base - 110 * s, x + 20 * s, base - 80 * s], fill=(255, 255, 255))
def fruit_bowl(d, x, base, s=1.0):
    banana(d, x - 20 * s, base - 70 * s, 0.6 * s, 0.1); orange(d, x + 50 * s, base - 70 * s, 34 * s)
    strawberry(d, x - 50 * s, base - 70 * s, 22 * s); berry(d, x + 10 * s, base - 80 * s, 14 * s, (70, 90, 200))
    d.chord([x - 110 * s, base - 110 * s, x + 110 * s, base + 10 * s], 0, 180, fill=(120, 200, 230), outline=OUTL, width=max(3, int(6 * s)))
def fridge(d, freezer_open=0.0, items=True):
    d.rounded_rectangle([FRX0, FRTOP, FRX1, FL - 110], radius=26, fill=(235, 245, 250), outline=OUTL, width=7)
    d.line([(FRX0, FRTOP + 240), (FRX1, FRTOP + 240)], fill=OUTL, width=6)
    d.rounded_rectangle([FRX0 + 22, FRTOP + 150, FRX0 + 38, FRTOP + 220], radius=6, fill=(170, 175, 190), outline=OUTL, width=3)
    d.rounded_rectangle([FRX0 + 22, FRTOP + 270, FRX0 + 38, FRTOP + 400], radius=6, fill=(170, 175, 190), outline=OUTL, width=3)
    if items:
        for k, (mx, my, c) in enumerate(((FRX0 + 90, FRTOP + 320, RED), (FRX0 + 200, FRTOP + 300, BLUE), (FRX0 + 140, FRTOP + 470, YEL), (FRX0 + 210, FRTOP + 560, GREEN))):
            d.ellipse([mx - 18, my - 18, mx + 18, my + 18], fill=c, outline=OUTL, width=3)
        d.rectangle([FRX0 + 110, FRTOP + 340, FRX0 + 220, FRTOP + 450], fill=(255, 255, 255), outline=OUTL, width=4)
        B.star(d, FRX0 + 140, FRTOP + 380, 18, YEL); d.ellipse([FRX0 + 170, FRTOP + 395, FRX0 + 205, FRTOP + 430], fill=PINK)
    if freezer_open > 0:
        q = freezer_open
        d.rectangle([FRX0 + 10, FRTOP + 10, FRX1 - 10, FRTOP + 234], fill=(190, 225, 245), outline=OUTL, width=5)
        d.line([(FRX0 + 10, FRTOP + 120), (FRX1 - 10, FRTOP + 120)], fill=(150, 190, 220), width=5)
        dw = (FRX1 - FRX0) * (1 - 0.8 * q)
        d.polygon([(FRX0 - 10, FRTOP), (FRX0 - 10 - dw * 0.3 * q, FRTOP - 30 * q), (FRX0 - 10 - dw * 0.3 * q, FRTOP + 270 * 1.0), (FRX0 - 10, FRTOP + 240)], fill=(225, 238, 245), outline=OUTL)
def make_kitchen():
    img = Image.new("RGB", (W, H), (205, 240, 225)); d = ImageDraw.Draw(img)
    for x in range(0, W, 120): d.rectangle([x, 0, x + 60, FL - 120], fill=(195, 233, 216))
    d.rectangle([CX0 - 20, 360, CX1 + 20, CTOP - 20], fill=(255, 255, 255))
    for y in range(360, CTOP - 20, 46):
        for x in range(CX0 - 20 + (23 if (y // 46) % 2 else 0), CX1 + 20, 46): d.rectangle([x, y, x + 44, y + 44], outline=(215, 225, 235), width=2)
    # window
    d.rectangle([560, 110, 980, 340], fill=(150, 205, 255), outline=OUTL, width=10); d.line([(770, 110), (770, 340)], fill=OUTL, width=8)
    LK.cloud(d, 680, 190, 0.3); d.rectangle([560, 290, 980, 340], fill=(110, 190, 100)); d.rectangle([560, 110, 980, 340], outline=OUTL, width=10)
    for k in range(6): d.pieslice([540 + 76 * k, 70, 616 + 76 * k, 150], 0, 180, fill=[RED, (255, 255, 255)][k % 2], outline=OUTL, width=3)
    d.rectangle([530, 60, 1010, 80], fill=(200, 140, 90), outline=OUTL, width=4)
    # upper cabinets on the left
    for k in range(2):
        d.rectangle([60 + 220 * k, 80, 260 + 220 * k, 300], fill=(255, 225, 170), outline=OUTL, width=6); d.ellipse([150 + 220 * k, 270, 170 + 220 * k, 290], fill=OUTL)
    d.ellipse([1080, 110, 1260, 290], fill=(255, 255, 255), outline=OUTL, width=8)
    d.line([(1170, 200), (1170, 140)], fill=OUTL, width=6); d.line([(1170, 200), (1215, 215)], fill=OUTL, width=6)
    # counter
    d.rectangle([CX0, CTOP, CX1, FL - 120], fill=(255, 225, 170), outline=OUTL, width=6)
    for x in range(CX0, CX1, 196):
        d.rectangle([x + 12, CTOP + 40, x + 184, FL - 140], outline=OUTL, width=4); d.ellipse([x + 88, CTOP + 70, x + 108, CTOP + 90], fill=OUTL)
    d.rectangle([CX0 - 20, CTOP - 24, CX1 + 20, CTOP + 6], fill=(250, 140, 120), outline=OUTL, width=6)
    # back door
    d.rectangle([DRX0, 220, DRX1, FL - 120], fill=(110, 190, 120), outline=OUTL, width=8)
    d.ellipse([DRX0 + 50, 280, DRX1 - 50, 380], fill=(200, 235, 255), outline=OUTL, width=5); d.ellipse([DRX0 + 20, 560, DRX0 + 50, 590], fill=YEL, outline=OUTL, width=3)
    # floor
    d.rectangle([0, FL - 120, W, H], fill=(250, 250, 250))
    for y in range(FL - 120, H, 60):
        for x in range(((y - FL + 120) // 60) % 2 * 60, W, 120): d.rectangle([x, y, x + 60, y + 60], fill=(185, 215, 245))
    d.line([(0, FL - 120), (W, FL - 120)], fill=OUTL, width=4)
    return img
KITCHEN = make_kitchen()
def drips(d, a, k, col, cap=True):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    for j in range(7):
        dx = (-150 + 50 * j) * s; ln = (60 + 50 * ((j * 7) % 3)) * s * k
        d.rounded_rectangle([x + dx - 18 * s, hy - 160 * s, x + dx + 18 * s, hy - 160 * s + ln + 40 * s], radius=int(16 * s), fill=col)
        d.ellipse([x + dx - 22 * s, hy - 160 * s + ln + 10 * s, x + dx + 22 * s, hy - 160 * s + ln + 50 * s], fill=col)
    if cap: d.chord([x - 200 * s, hy - 300 * s, x + 200 * s, hy - 60 * s], 180, 360, fill=col)
def berry_on(d, a, k):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    drips(d, a, k, BERRY)
    for j, (dx, dy, r) in enumerate(((-200, 120, 40), (180, 200, 36), (-120, 330, 30), (150, 420, 34), (-30, 520, 28))):
        if k > 0.2 * j: d.ellipse([x + dx * s - r * s, hy + dy * s - r * s, x + dx * s + r * s, hy + dy * s + r * s], fill=BERRY_L if j % 2 else BERRY)
    for j, (dx, dy) in enumerate(((-90, -250), (-20, -290), (60, -260), (130, -220), (-150, -200), (20, -230))):
        if k > 0.9: berry(d, x + dx * s, hy + dy * s, 26 * s, [(70, 90, 200), RED, BERRY][j % 3])
def peel_on(d, a):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    peel(d, x + 10 * s, hy - 250 * s, 1.5 * s, math.pi)
def laundry_on(d, a, t):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    pts = [(x - 160 * s, hy - 200 * s), (x + 60 * s, hy - 300 * s), (x + 120 * s, hy - 250 * s), (x + 200 * s, hy - 60 * s + 10 * math.sin(t * 5)), (x + 120 * s, hy - 40 * s), (x + 30 * s, hy - 190 * s), (x - 140 * s, hy - 130 * s)]
    d.polygon(pts, fill=(255, 255, 255), outline=OUTL); d.line(pts + [pts[0]], fill=OUTL, width=5)
    for k in range(4): d.line([(x - 120 * s + 60 * k * s, hy - 220 * s - 25 * k * s), (x - 100 * s + 60 * k * s, hy - 160 * s - 20 * k * s)], fill=RED, width=max(4, int(12 * s)))
    d.ellipse([x + 120 * s, hy - 90 * s, x + 220 * s, hy - 20 * s + 10 * math.sin(t * 5)], fill=(255, 255, 255), outline=OUTL, width=4)

# ---------------- backyard strip (chase) ----------------
FENCE = [(255, 255, 255), (200, 140, 90), (150, 205, 240), (255, 210, 200)]
def make_yard_tile(i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img); rnd = random.Random(70 + i)
    LK.sky(d, W, FL - 250); LK.cloud(d, 300 + 500 * (i % 3), 140, 0.8)
    if i % 2 == 0:
        d.rectangle([1200, 300, 1700, FL - 250], fill=(230, 120, 90), outline=OUTL, width=6)
        d.polygon([(1160, 300), (1450, 150), (1740, 300)], fill=(150, 80, 60), outline=OUTL); d.line([(1160, 300), (1450, 150), (1740, 300), (1160, 300)], fill=OUTL, width=6)
        d.rectangle([1390, 420, 1510, FL - 250], fill=(255, 235, 200), outline=OUTL, width=5)
    else:
        d.rectangle([300, 420, 330, FL - 250], fill=(150, 100, 60), outline=OUTL, width=4)
        for (bx, by, r) in ((240, 360, 110), (390, 330, 120), (310, 260, 110)): d.ellipse([bx - r, by - r, bx + r, by + r], fill=(80, 175, 80), outline=OUTL, width=5)
    col = FENCE[i % 4]
    for x in range(-20, W, 90):
        d.rectangle([x, FL - 420, x + 70, FL - 250], fill=col, outline=OUTL, width=4)
    d.rectangle([0, FL - 380, W, FL - 360], fill=col, outline=OUTL, width=3)
    d.rectangle([0, FL - 250, W, H], fill=(110, 200, 95))
    for k in range(10):
        x0 = rnd.uniform(0, W); d.ellipse([x0 - 70, FL - 300, x0 + 70, FL - 220], fill=(70, 160, 75), outline=OUTL, width=4)
        for j in range(3): d.ellipse([x0 - 40 + 40 * j - 12, FL - 290 - 12, x0 - 40 + 40 * j + 12, FL - 290 + 12], fill=RC[(k + j) % 6], outline=OUTL, width=2)
    d.rectangle([0, FL - 120, W, H], fill=(225, 205, 170)); d.line([(0, FL - 120), (W, FL - 120)], fill=OUTL, width=4)
    for x in range(0, W, 160): d.ellipse([x + 20, FL - 100 + 40 * ((x // 160) % 2), x + 130, FL - 50 + 40 * ((x // 160) % 2)], fill=(200, 180, 150), outline=(170, 150, 120), width=3)
    return img
_TILES = {}
def strip_bg(scroll):
    i0 = int(scroll // W); off = scroll - i0 * W
    for i in (i0 % 4, (i0 + 1) % 4):
        if i not in _TILES: _TILES[i] = make_yard_tile(i)
    img = Image.new("RGB", (W, H)); img.paste(_TILES[i0 % 4], (int(-off), 0)); img.paste(_TILES[(i0 + 1) % 4], (int(W - off), 0))
    return img

# ---------------- audio ----------------
def whirr(mix, st, dur, amp=0.06):
    for k in range(int(dur / 0.05)): mix.tone(st + 0.05 * k, 180 + 40 * (k % 3), 0.06, amp, "wood")
def zoom(mix, st, amp=0.25): S.dottie_zoom_sfx(mix, st, amp)
def slurp(mix, st, amp=0.08): mix.add(st, S.whistle_slide(400, 900, 0.35, amp)); mix.add(st + 0.35, S.whistle_slide(900, 500, 0.2, amp))
def build_audio(path): return LK.build_audio(sys.modules[__name__], path)

A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 116); chimes(mix, T + 0.3)
    slurp(mix, T + 6.8); mix.add(T + 10.0, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 104)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
DOOR_U, DOT_U = 1.0, 8.0
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 17, "happy", 0.3, 112)
    mix.chime(T + 0.2, (1318.5, 1046.5), 0.14); mix.thud(T + DOOR_U, 0.2); quack(mix, T + 2.0, 0.1)
    mix.add(T + 5.8, B.word_yay(), 0.9, mouth="kid"); zoom(mix, T + DOT_U, 0.3); chimes(mix, T + DOT_U + 1.4, 0.12)
    mix.add(T + 13.6, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["sunny"] * 2 + ["all"] * 2, chords=("G", "D", "C", "G"))
    for L in L1:
        if L["li"] == 2: whirr(mix, L["t0"] + 2.0 * 60 / BPM1, 1.2, 0.05)
        if L["li"] == 4: [quack(mix, L["t0"] + 0.27 * k, 0.04, 1) for k in range(2)]; zoom(mix, L["t0"] + 1.0, 0.15)
        if L["li"] == 6: [slurp(mix, L["t0"] + 0.27 * k, 0.04) for k in range(3)]
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 104)
    for k, st in enumerate(COUNT_C): LK.ding(mix, T + st, k, ("C5", "D5", "E5", "G5", "C6")); mix.pop(T + st, 0.2)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
GRAB1, EAT1, TOSS1, SLIP1, LAND1, PEEK1, LIFT1 = 1.4, 2.4, 3.6, 5.4, 6.6, 10.4, 13.2
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + SLIP1, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(3): mix.tone(T + EAT1 + 0.3 * k, 300, 0.08, 0.1, "wood")
    mix.add(T + TOSS1, S.whoosh(0.3, 0.12)); mix.thud(T + TOSS1 + 0.7, 0.1)
    mix.add(T + SLIP1, S.whistle_slide(400, 1600, 0.6, 0.12)); mix.add(T + SLIP1 + 0.2, whoa(4), 0.8, mouth="papa")
    mix.add(T + SLIP1 + 0.6, S.whistle_slide(1600, 400, 0.6, 0.1)); mix.thud(T + LAND1, 0.5); S.hit(mix, T + LAND1, 0.3); mix.boing(T + LAND1 + 0.2, 0.4)
    ST.bed(mix, T + LAND1 + 0.4, T + 21, "sneaky", 0.3, 104); mix.add(T + 7.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.boing(T + PEEK1, 0.4); mix.pop(T + PEEK1 + 0.4, 0.4); zoom(mix, T + LIFT1, 0.25)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
SQZ2, SQUIRT2, FROG2, WASH2 = 2.0, 5.6, 10.6, 14.0
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + SQUIRT2, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(6): mix.add(T + SQZ2 + 0.55 * k, S.whistle_slide(500 + 40 * k, 700 + 40 * k, 0.2, 0.05))
    mix.add(T + SQUIRT2, S.whistle_slide(1800, 600, 0.35, 0.14)); mix.add(T + SQUIRT2, S.whoosh(0.3, 0.18, False, seed=5))
    mix.add(T + SQUIRT2 + 0.4, whoa(2), 0.8, mouth="papa")
    ST.bed(mix, T + SQUIRT2 + 0.4, T + WASH2, "sneaky", 0.3, 104); mix.add(T + 7.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.boing(T + FROG2, 0.4); splash(mix, T + FROG2 + 0.6, 0.15)
    splash(mix, T + WASH2, 0.3); ST.bed(mix, T + WASH2 + 1.2, T + 21, "happy", 0.3, 112)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(4): mix.add(T + 1.6 + 0.7 * k, S.whistle_slide(500, 800, 0.2, 0.05))
    whirr(mix, T + 5.6, 2.4, 0.05); [slurp(mix, T + 9.6 + 0.9 * k, 0.07) for k in range(4)]
    chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
CUPX = [950, 1300, 1650]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); mix.thud(T + 2.0, 0.3)
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.12)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12)
    mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + PRESS3, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(6): mix.pop(T + POUR3 + 0.25 * k, 0.15)
    mix.tone(T + PRESS3, 700, 0.06, 0.12, "glock"); whirr(mix, T + PRESS3 + 0.1, LID3 - PRESS3 + 0.6, 0.07)
    mix.add(T + ERUPT3, S.whistle_slide(300, 1500, 0.7, 0.12)); mix.add(T + ERUPT3 + 0.2, S.whoosh(0.8, 0.2, False, seed=8))
    for k in range(10): mix.pop(T + ERUPT3 + 0.6 + 0.3 * k, 0.15)
    mix.add(T + ERUPT3 + 0.8, whoa(6), 0.8, mouth="papa")
    ST.bed(mix, T + ERUPT3, T + LID3, "chase", 0.3)
    zoom(mix, T + LID3 - 1.0, 0.3); mix.thud(T + LID3, 0.3); mix.tone(T + LID3 + 0.6, 500, 0.08, 0.1, "glock")
    ST.bed(mix, T + LID3 + 0.4, T + 22, "happy", 0.3, 116); mix.add(T + 11.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(3): mix.tone(T + 14.0 + 0.25 * k, 400, 0.06, 0.08, "wood")
    for k in range(4): mix.clap(T + 19.8 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
OPEN4, SPILL4, SKATE4, BONK4, PEEK4 = 1.4, 2.4, 3.6, 8.2, 11.6
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + SKATE4, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5)
    mix.tone(T + OPEN4, 300, 0.1, 0.1, "wood")
    for k in range(10): mix.tone(T + SPILL4 + 0.08 * k, 1800 + 200 * (k % 3), 0.05, 0.06, "glock")
    ST.bed(mix, T + SKATE4, T + BONK4, "chase", 0.3); mix.add(T + SKATE4 + 0.2, whoa(5), 0.7, mouth="papa")
    for k in range(4): mix.add(T + SKATE4 + 1.1 * k, S.whistle_slide(800, 1400 - 200 * (k % 2), 0.6, 0.06))
    bonk(mix, T + BONK4, 0.5); mix.thud(T + BONK4, 0.4)
    for k in range(5): mix.tone(T + BONK4 + 0.3 + 0.18 * k, 600 - 60 * k, 0.08, 0.08, "toy")
    ST.bed(mix, T + BONK4 + 0.4, T + 19, "sneaky", 0.3, 104); mix.add(T + 9.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.boing(T + PEEK4, 0.4); [mix.tone(T + PEEK4 + 0.5 + 0.12 * k, 300 + 30 * (k % 2), 0.08, 0.05, "wood") for k in range(8)]
    for k in range(4): mix.clap(T + 16.0 + 0.3 * k, 0.2)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("WASH the fruit", 1.0, 3.0), ("LID on top", 3.6, 5.0), ("ONE button", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    LK.steps_audio(mix, T, STEPS); zoom(mix, T + 0.4, 0.15); quack(mix, T + 18.6, 0.08)
CL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): CL_T += [_L["t0"], _L["t0"] + (0.5 if _L["li"] < 3 else 1.0) * _b]
ROW10 = [(520 + 110 * k, 120) for k in range(10)]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["dottie"] * 2 + ["all"] * 6, chords=("C", "F", "G", "C"))
    for k, ht in enumerate(CL_T): mix.pop(ht, 0.2); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.07, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPIN_U, ROLL_U, AWAY_U = 2.0, 3.6, 7.0
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + ROLL_U, "happy", 0.32, 112); mix.boing(T + HOPIN_U, 0.5); mix.thud(T + HOPIN_U + 0.8, 0.2)
    for k in range(int((AWAY_U - ROLL_U) / 0.12)): mix.tone(T + ROLL_U + 0.12 * k, 120 + 5 * k, 0.1, 0.05, "wood")
    mix.thud(T + 5.2, 0.2); ST.bed(mix, T + AWAY_U, T + 17, "chase", 0.34); zoom(mix, T + 14.0, 0.2)
EV = [("hop", 8.0), ("duck", 17.0), ("slide", 26.0), ("bump", 32.0)]
HX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 220 + 40 * (k % 2), 0.04, 0.02, "wood")
    bu = EV[0][1] + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = EV[1][1] + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = EV[2][1] + PAPA_LAG; splash(mix, T + tu - 0.3, 0.2); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = EV[3][1] + PAPA_LAG; mix.thud(T + su, 0.3); mix.add(T + su, S.whoosh(0.8, 0.3, False, seed=21))
    zoom(mix, T + 39.6, 0.15); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T): LK.quiz_audio(mix, T)
POOF_U, BUMP_U, HOPF_U = 3.0, 5.0, 8.6
@a
def A_land(mix, T):
    ST.bed(mix, T, T + POOF_U, "chase", 0.3)
    for k in range(int(BUMP_U / 0.12)): mix.tone(T + 0.12 * k, 140, 0.1, 0.04, "wood")
    splash(mix, T + POOF_U, 0.34); mix.thud(T + BUMP_U, 0.4)
    for k in range(4): mix.pop(T + BUMP_U + 0.2 + 0.2 * k, 0.2)
    ST.bed(mix, T + BUMP_U, T + 18, "happy", 0.3, 116)
    mix.boing(T + HOPF_U, 0.5); mix.pop(T + HOPF_U + 0.7, 0.5); chimes(mix, T + HOPF_U + 0.8, 0.14)
    mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
TADA = [(1.4, PINK), (4.6, BERRY), (7.8, JUICE)]
MEL_U = 10.4
@a
def A_final(mix, T):
    ST.bed(mix, T, T + 19, "happy", 0.34, 108)
    for k, (st, _) in enumerate(TADA): mix.riser(T + st - 0.6, 0.6, 0.08); mix.pop(T + st, 0.4); chimes(mix, T + st + 0.1, 0.1)
    for k in range(3): mix.pop(T + MEL_U + 0.3 * k, 0.3)
    for k in range(4): mix.chime(T + 13.6 + 0.12 * k, (2093.0, 2637.0), 0.06)
    mix.add(T + 14.4, B.word_yay(), 1.0, mouth="kid"); mix.add(T + 17.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    whirr(mix, T + 4.6, 1.4, 0.04); [slurp(mix, T + 9.0 + 0.8 * k, 0.06) for k in range(3)]
    mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T): LK.party_audio(mix, T, L3, BPM3, TL.dur["party"])
@a
def A_outro(mix, T): LK.outro_audio(mix, T)

MOUTH = {}

# ---------------- scene helpers ----------------
def dot_hover(t): return FL - 300 + 18 * math.sin(t * 2.6)
def su_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=False); k.update(kw); s = k.pop("s", US)
    return sc.actor("sunny", "sunny", x, feet, s, **k)
def dot_at(sc, x, feet, **kw):
    k = dict(z=5, fly=1.0, arm=30, arm_l=-30, look=(-12, 4)); k.update(kw); s = k.pop("s", DS)
    return sc.actor("dottie", "dottie", x, feet, s, **k)
def room(sc, blend=True, bowl=True, cartons=True, fr=True, bfill=0.0, bcol=BERRY, lid=True, cups=None):
    t = sc.t
    if fr: sc.back.append(lambda img, d: fridge(d))
    if bowl: sc.back.append(lambda img, d: fruit_bowl(d, BOWLX, CTOP - 10, 1.0))
    if cartons: sc.back.append(lambda img, d: milk(d, 760, CTOP - 10, 0.9))
    if blend: sc.back.append(lambda img, d: blender(d, BLX, CTOP - 10, 0.8, bfill, bcol, lid))
    if cups: sc.back.append(lambda img, d: [cup(d, x, CTOP - 10, 0.7, c) for x, c in cups])
def cast(sc, papa=True, kid=True, frog=True, star=True, sunny=True, dot=True):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 700 + 30 * math.sin(t * 0.9), 200 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if sunny: su_at(sc, UX, FL, z=3, arm=30 + 8 * br)
    if dot: dot_at(sc, DOTX + 30 * math.sin(t * 0.8), dot_hover(t), arm=30 + 10 * br)
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def setup(sc):
    sc.peel = False; sc.juice = 0.0; sc.berry = 0.0; sc.laundry = False
def background(sc):
    if sc.bg == "strip": return strip_bg(sc.scroll)
    return KITCHEN.copy()
def post_actor(img, d, a, t, sc):
    if a["kind"] != "papa" or abs(a.get("tilt", 0.0)) > 60: return img
    if sc.juice: drips(d, a, sc.juice, JUICE, cap=False)
    if sc.berry: berry_on(d, a, sc.berry)
    if sc.peel: peel_on(d, a)
    if sc.laundry: laundry_on(d, a, t)
    return img
def bubble_adjust(who, a, hx, hy, sc):
    if who == "papa" and (sc.peel or sc.laundry or sc.berry > 0.9): hy -= 120
    return hx, max(150, hy)

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc, sunny=False, dot=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    Kd.update(x=420); sc.A["frog"].update(x=300)
    if u < 3.4: Kd.update(arm=170, arm_l=-60, mouth=0.6 if u > 0.8 else 0.0, feet=hop(u, 4, 16), look=(40, -20), tilt=-6)
    if 3.6 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True, look=(30, -40))
    if 6.0 < u < 9.0:
        Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 26))
        sc.over.append(lambda img, d: cup(d, 700, 640 + 20 * math.sin(u * 4), 0.9, PINK)); sc.word("SLURP!", 760, 300, 100, PINK, u - 6.4)
    if u > 9.2: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 620, "Smoothie Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc): room(sc); cast(sc, sunny=False, dot=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_icon(d, k, cx, cy):
    if k == 0: banana(d, cx - 10, cy + 20, 0.5, 0.2); strawberry(d, cx + 30, cy + 10, 22)
    elif k == 1: milk(d, cx, cy + 50, 0.5)
    elif k == 2: blender(d, cx, cy + 60, 0.32, 0.6, PINK)
    elif k == 3: cup(d, cx, cy + 50, 0.42, (240, 240, 250), False, 0.0)
    else: cup(d, cx, cy + 50, 0.42, PINK)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc, sunny=False, dot=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: LK.plan_card(d, 1240, 330, 1000, 330, step, u, ["FRUIT", "MILK", "BLEND", "POUR", "SMOOTHIE!"], plan_icon))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=260); sc.A["frog"].update(x=420)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1240, 600), "= SMOOTHIE!", 80, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

def door_open(d, q):
    if q <= 0: return
    d.rectangle([DRX0 + 6, 226, DRX1 - 6, FL - 126], fill=(150, 205, 255))
    d.rectangle([DRX0 + 6, FL - 300, DRX1 - 6, FL - 126], fill=(110, 200, 95)); LK.cloud(d, DRX0 + 100, 330, 0.25)
    w_ = (DRX1 - DRX0) * (1 - 0.85 * q)
    d.polygon([(DRX0, 220), (DRX0 + w_, 220 - 30 * q), (DRX0 + w_, FL - 120 + 30 * q), (DRX0, FL - 120)], fill=(110, 190, 120), outline=OUTL)
    d.line([(DRX0, 220), (DRX0 + w_, 220 - 30 * q), (DRX0 + w_, FL - 120 + 30 * q), (DRX0, FL - 120), (DRX0, 220)], fill=OUTL, width=6)
def basket(d, x, base, s=1.0, full=True):
    if full:
        for k in range(6): berry(d, x - 60 * s + 24 * k * s, base - 100 * s - 10 * (k % 2), 20 * s, [RED, (70, 90, 200), BERRY][k % 3])
    d.polygon([(x - 90 * s, base - 100 * s), (x + 90 * s, base - 100 * s), (x + 70 * s, base), (x - 70 * s, base)], fill=(210, 160, 90), outline=OUTL)
    d.line([(x - 90 * s, base - 100 * s), (x + 90 * s, base - 100 * s), (x + 70 * s, base), (x - 70 * s, base), (x - 90 * s, base - 100 * s)], fill=OUTL, width=5)
    for k in range(3): d.line([(x - 80 * s, base - 75 * s + 28 * k * s), (x + 80 * s, base - 75 * s + 28 * k * s)], fill=(170, 120, 60), width=4)
    d.arc([x - 70 * s, base - 200 * s, x + 70 * s, base - 30 * s], 180, 360, fill=OUTL, width=max(4, int(8 * s)))
@v
def V_meet(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc, sunny=False, dot=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    Kd.update(x=200, look=(40, 0)); P.update(x=860, look=(40, 0)); sc.A["frog"].update(x=340)
    dq = clamp((u - DOOR_U) / 0.5) * (1 - clamp((u - 6.0) / 0.5))
    sc.back.append(lambda img, d: door_open(d, dq))
    if u < DOOR_U: sc.word("DING-DONG!", 1500, 300, 110, BLUE, u - 0.1)
    if u > DOOR_U + 0.2:
        q = u - DOOR_U - 0.2; sx = 1840 - 340 * ease(clamp(q / 1.4))
        su_at(sc, sx, FL - abs(math.sin(q * 6)) * 14 if q < 1.4 else FL, z=6, run=0.6 if q < 1.4 else 0.0, arm=170 if 1.4 < q < 4.0 else 95, arm_l=-60, laugh=1.4 < q < 5.0)
        sc.over.append(lambda img, d: basket(d, sx - 130, FL - 150, 0.8))
        if 1.2 < q < 3.6: sc.word("QUACK-QUACK!", 1300, 260, 110, SUC, q - 1.2)
    if 5.6 < u < 8.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 26))
    if u > DOT_U:
        q = u - DOT_U
        if q < 1.2: dx, dy = arc((300, 160), (1180, dot_hover(t)), q / 1.2, -200)
        else: dx, dy = 1180 + 30 * math.sin(t * 0.8), dot_hover(t)
        dot_at(sc, dx, dy, z=7, arm=170 if 1.2 < q < 5 else 30, arm_l=-170 if 1.2 < q < 5 else -30, laugh=1.2 < q, mirror=q < 1.2)
        if q < 1.4: sc.over.append(lambda img, d: ST.whoosh_lines(d, dx - 200, dy - 120, 1, 3, 100))
        if q < 1.0: sc.word("BZZZ!", 600, 220, 110, RED, q)
        if 1.4 < q < 4.4: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Dottie is back!", 110, DOC, pop(q - 1.4, 0.3)))
        if 5.0 < q: P.update(arm=170, arm_l=-40, laugh=True); Kd.update(laugh=True, arm=150, arm_l=-40)

@v
def V_song1(sc):
    t = sc.t; room(sc); cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 300), ("papa", 900)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    C = sc.A["sunny"]; C.update(x=1560 + 40 * math.sin(ph * math.pi / 4), laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    sc.A["dottie"].update(laugh=True, arm=150 + 20 * sw, arm_l=-150)
    sc.A["frog"].update(x=460, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li in (2, 3): sc.back.append(lambda img, d: blender(d, BLX, CTOP - 10, 0.8, 0.7, [PINK, BERRY, JUICE][int(ph) % 3], True, 4, t))
    if li == 4: C.update(splash=0.5 + 0.5 * abs(math.sin(ph * math.pi)), laugh=False, mouth=0.6)

@v
def V_count(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); C = sc.A["sunny"]; Dt = sc.A["dottie"]
    sc.A["kid"].update(look=(30, -40), x=260); sc.A["papa"].update(look=(30, -40), x=860); sc.A["frog"].update(x=420)
    n = sum(1 for st in COUNT_C if u >= st + 0.3)
    def berries(img, d):
        for k, st in enumerate(COUNT_C):
            if u > st:
                q = clamp((u - st) / 0.5); x, y = arc((1560, FL - 160), (1120 + 110 * k, 440), q, 260)
                strawberry(d, x, y, 46 * (0.5 + 0.5 * pop(u - st, 0.3)))
    sc.over.append(berries)
    sc.over.append(lambda img, d: basket(d, 1560, FL - 20, 0.9, True))
    for k, st in enumerate(COUNT_C):
        if st + 0.4 < u < st + 1.6: sc.word(str(k + 1), 1120 + 110 * k, 330, 100, RED, u - st - 0.4)
        if st < u < st + 0.5: sc.A["kid"].update(arm=170, arm_l=-40, feet=hop(u - st, 6, 30))
    sc.ui.append(LK.dots_ui(n, 5, draw=lambda d, x, cy: strawberry(d, x, cy, 20)))
    if u > 8.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 620), "5 strawberries!", 100, RED, pop(u - 8.6, 0.3)))
    C.update(x=1760)
    Dt.update(x=700 + 40 * math.sin(t), feet=dot_hover(t) - 220, arm=150, arm_l=-40)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        C.update(laugh=True, arm=170, arm_l=-170); Dt.update(laugh=True, arm=170, arm_l=-170)

# ---------------- TRY 1: the banana peel -> BANANA PAPA ----------------
PEELX = 820
@v
def V_try1(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["sunny"]; F = sc.A["frog"]; Dt = sc.A["dottie"]
    Kd.update(x=200); F.update(x=330); C.update(x=1600)
    badge_ui(sc, 1, "THE FRUIT!", ORANGE, None if u < 19.0 else False)
    hy0 = B.head_y(PS, FL)
    if u < GRAB1: P.update(x=PX + (620 - PX) * ease(clamp(u / 1.2)), run=0.6 if u < 1.2 else 0.0, mirror=False, look=(-30, -20))
    elif u < TOSS1:
        P.update(x=620, mirror=False, laugh=u < EAT1, mouth=0.7 * abs(math.sin(u * 9)) if u > EAT1 else None, arm=150, arm_l=-40)
        if P.get("mouth") is None: P.pop("mouth", None)
        q = clamp((u - EAT1) / 1.0)
        sc.over.append(lambda img, d: banana(d, 540, hy0 + 120 - 40 * q, 0.7 * (1 - 0.6 * q), -0.8) if q < 0.95 else peel(d, 540, hy0 + 110, 0.6, math.pi))
        if u > EAT1: sc.word("MUNCH! MUNCH!", 960, 330, 100, ORANGE, u - EAT1)
    elif u < SLIP1:
        q = clamp((u - TOSS1) / 0.7)
        if q < 1: px_, py_ = arc((560, hy0 + 110), (PEELX, FL - 30), q, 300); sc.over.append(lambda img, d: peel(d, px_, py_, 0.6, q * 8))
        else: sc.under.append(lambda img, d: peel(d, PEELX, FL - 10, 0.6, math.pi / 2))
        wx = 620 + (PEELX - 620) * ease(clamp((u - TOSS1 - 0.6) / (SLIP1 - TOSS1 - 0.6)))
        P.update(x=wx, mirror=True, run=0.5, laugh=True, arm=150, arm_l=-40, look=(30, -10))
        if 4.2 < u: Kd.update(arm=170, arm_l=-60, mouth=0.9, brows=1)
    elif u < LAND1:
        q = (u - SLIP1) / (LAND1 - SLIP1)
        P.update(x=PEELX + 120 * q, feet=FL - 220 * math.sin(math.pi * q), tilt=-75 * math.sin(math.pi * q), noshadow=True, arm=170, arm_l=-170, mouth=0.9, brows=1)
        sc.over.append(lambda img, d: peel(d, PEELX + 80 * q, FL - 120 - 420 * math.sin(math.pi * q), 0.8, q * 10))
        sc.word("SLIIIP!", PEELX, 260, 130, YEL, u - SLIP1)
    elif u < LIFT1 + 1.2:
        r = u - LAND1; sc.peel = u < LIFT1
        P.update(x=PEELX + 120, feet=FL + 20, arm=95, arm_l=-95, blink=r < 0.8, mouth=0.6 if 0.8 < r < 2 else None, tilt=4 * math.sin(r * 3))
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 1.0: sc.word("BUMP!", PEELX + 120, 200, 140, RED, r); sc.shake = 6 * (1 - r)
        if 0.8 < r < 4.0: sc.word("BANANA PAPA!", 1250, 520, 120, ORANGE, r - 0.8)
        if r > 1.0: cheer(sc, "kid", u) if r < 5 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 1.4: C.update(laugh=True)
        if PEEK1 < u < LIFT1:
            q = u - PEEK1; F.update(x=BOWLX, feet=CTOP - 30 - 80 * pop(q, 0.3) - 10 * abs(math.sin(q * 5)), z=0, noshadow=True)
            sc.back.append(lambda img, d: fruit_bowl(d, BOWLX, CTOP - 10, 1.0)) if False else None
        if u > LIFT1 - 1.4:
            q = u - LIFT1 + 1.4; hx = PEELX + 120; hy = hy0 - 100
            if q < 1.4: dx, dy = arc((DOTX, dot_hover(t)), (hx, hy), q / 1.4, -150)
            else: dx, dy = hx + 500 * ease(clamp((q - 1.4) / 1.4)), hy - 60 * ease(clamp((q - 1.4) / 1.4))
            Dt.update(x=dx, feet=dy, arm=170, arm_l=-170, mouth=0.7 if q < 2 else None, laugh=q > 2)
            if Dt.get("mouth") is None: Dt.pop("mouth", None)
            if q > 1.4: sc.over.append(lambda img, d: peel(d, dx, dy + 40, 0.9, math.pi))
            if 1.4 < q < 3: sc.word("ZOOM!", hx, 220, 110, DOC, q - 1.4)
    else:
        r = u - LIFT1 - 1.2
        P.update(x=PEELX + 120, feet=hop(r, 4, 20) if r < 1.4 else FL, laugh=True, arm=170, arm_l=-170)
        Dt.update(x=PEELX + 620 + 30 * math.sin(t), feet=B.head_y(PS, FL) - 160, laugh=True)
        sc.over.append(lambda img, d: peel(d, PEELX + 620 + 30 * math.sin(t), B.head_y(PS, FL) - 120, 0.9, math.pi))
        Kd.update(laugh=True, arm=170, arm_l=-170)

# ---------------- TRY 2: the orange squirts -> JUICE PAPA ----------------
GLX = 620
@v
def V_try2(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["sunny"]; F = sc.A["frog"]; Dt = sc.A["dottie"]
    Kd.update(x=200); F.update(x=330); C.update(x=1600)
    badge_ui(sc, 2, "THE ORANGE!", JUICE, None if u < 19.0 else False)
    hy0 = B.head_y(PS, FL); ox, oy = PX + 150, hy0 + 160
    sc.under.append(lambda img, d: cup(d, GLX, FL - 10, 1.0, JUICE, False, 0.3 + 0.5 * clamp((u - SQUIRT2) / 1.0)))
    if u < SQUIRT2:
        sq = 0.0 if u < SQZ2 else 0.4 + 0.3 * abs(math.sin((u - SQZ2) * 6))
        P.update(arm=110, arm_l=-110, look=(20, 20), mouth=0.5 if u > SQZ2 else None, laugh=u < SQZ2, tilt=3 * math.sin(u * 12) if u > SQZ2 else 0)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.over.append(lambda img, d: orange(d, ox, oy, 60, sq))
        if SQZ2 < u: sc.word("SQUEEZE... SQUEEZE...", 1250, 170, 90, ORANGE, (u - SQZ2) % 1.8)
    else:
        r = u - SQUIRT2; sc.juice = clamp(r / 0.6) if u < WASH2 + 0.6 else max(0.0, 1 - (u - WASH2 - 0.6) / 0.6)
        sc.over.append(lambda img, d: orange(d, ox, oy, 60, 0.8 if r < 0.4 else 0.2))
        if r < 0.6:
            def stream(img, d, r=r):
                for j in range(10):
                    q = j / 9; x_ = ox + (PX - ox) * q; y_ = oy - 30 + (hy0 - 40 - oy + 30) * q - 80 * math.sin(math.pi * q)
                    d.ellipse([x_ - 18, y_ - 18, x_ + 18, y_ + 18], fill=JUICE, outline=OUTL, width=2)
            sc.over.append(stream)
        P.update(arm=95 + 60 * abs(math.sin(r * 3)) if r < 4 else 95, arm_l=-95, blink=r < 1.2 or u < WASH2 and r > 4, mouth=0.9 if r < 1.4 else None,
                 tilt=6 * math.sin(r * 4) if r < 3 else 0)
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 1.0: sc.word("SQUIRT!", ox + 60, 200, 140, ORANGE, r); sc.shake = 5 * (1 - r)
        if 1.0 < r < 4.4: sc.word("JUICE PAPA!", 1300, 600, 120, JUICE, r - 1.0)
        if r > 1.0: cheer(sc, "kid", u) if r < 5 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 1.6: Dt.update(laugh=True, arm=170, arm_l=-170)
        if FROG2 < u:
            q = u - FROG2; fx, fy = arc((330, FL + 5), (GLX, FL - 200), clamp(q / 0.6), 300)
            F.update(x=fx, feet=fy if q < 0.6 else FL - 200 + 10 * math.sin(q * 4), z=0 if q > 0.6 else 6, noshadow=True, laugh=q > 0.8, arm=150 if q > 0.8 else 30, arm_l=-150 if q > 0.8 else -30)
            if 0.6 < q < 1.6: sc.over.append(lambda img, d: [d.ellipse([GLX - 90 + 45 * k - 12, FL - 260 - 60 * math.sin(math.pi * (q - 0.6)) - 12 * (k % 2) - 12, GLX - 90 + 45 * k + 12, FL - 260 - 60 * math.sin(math.pi * (q - 0.6)) - 12 * (k % 2) + 12], fill=JUICE, outline=OUTL, width=2) for k in range(5)])
        if u > WASH2 - 1.2:
            w_ = u - WASH2; C.update(x=1600, splash=clamp(w_ / 0.3) * (1 - clamp((w_ - 1.4) / 0.6)) if w_ > 0 else 0.0, arm=170, arm_l=-170, mouth=0.8 if 0 < w_ < 1 else None)
            if C.get("mouth") is None: C.pop("mouth", None)
            if 0 < w_ < 1.8: sc.under.append(lambda img, d: LK.splash_back(d, PX, FL + 10, clamp(w_ / 0.3) * (1 - clamp((w_ - 1.2) / 0.6)), t, 300))
            if 0 < w_ < 1.4: sc.word("SPLISH-SPLASH!", 960, 200, 110, BLUE, w_)
            if w_ > 2.0: P.update(laugh=True, arm=170, arm_l=-170, blink=False); sc.over.append(lambda img, d: [B.star(d, PX - 220 + 110 * k, hy0 - 260 + 30 * math.sin(t * 4 + k), 18, YEL) for k in range(5)])

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "SQUEEZE!", 170, ORANGE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "BLEND!", 170, PURP, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "SLURP!", 180, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, DOC, y=300))
    for nm in ("kid", "papa", "sunny", "dottie"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: op = (u * 1.5) % 1 < 0.5; a_.update(arm=170 if op else 110, arm_l=-170 if op else -110, mouth=0.8 if op else 0.0)
        if 5.4 < u < 8.4: a_.update(arm=95 + 60 * math.sin(u * 10), arm_l=-95 - 60 * math.sin(u * 10), laugh=True, tilt=14 * math.sin(u * 8))
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, laugh=True)
        if 9.4 < u < 13.4 and nm != "dottie": a_.update(feet=hop(u, 6, 40))

@v
def V_froggy(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); F = sc.A["frog"]; C = sc.A["sunny"]
    sc.A["papa"].update(x=560, look=(40, -20)); C.update(x=760, look=(30, 10), mirror=True); sc.A["kid"].update(x=200, look=(40, -20)); sc.A["dottie"].update(x=1820, feet=dot_hover(t) - 100)
    wig = 10.4 < u < 11.0; lift = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0; sh = 4.0 < u < 7.0
    def cups(img, d):
        for i, x in enumerate(CUPX):
            xx = x + (90 * math.sin(u * 5 + i * 2.1) if sh else 0); yy = FL + 10 - (12 * abs(math.sin(t * 20)) if (wig and i == 0) else 0) - (300 * lift if i == 1 else 0)
            cup(d, xx, yy, 1.3, [PINK, BERRY, JUICE][i], True, 0.0 if (i == 1 and lift > 0) else 0.0)
            d.rectangle([xx - 66 * 1.3, yy - 230 * 1.3, xx + 66 * 1.3, yy - 4], fill=[PINK, BERRY, JUICE][i], outline=OUTL, width=6)
            for k in range(3): B.star(d, xx - 40 + 40 * k, yy - 130, 12, (255, 255, 255))
    sc.over.append(cups)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (CUPX[1], FL + 5), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=CUPX[1], feet=FL + 5 - 60 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=0, noshadow=True)
        sc.word("SURPRISE!", CUPX[1], 380, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, CUPX[1], 600, u - 11.6, 26, seed=4))
    if sh: sc.word("SHUFFLE, SHUFFLE!", 1250, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (820, 140), "Which cup is Froggy?", 96, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, CUPX[i], 560, 90, [PINK, PURP, ORANGE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", CUPX[0], 500, 90, PINK, u - 10.4)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: no lid! the berry fountain -> BERRY PAPA (hook) ----------------
JT = CTOP - 10 - 390 * 0.8                 # blender jar top
def fountain(d, x, top, h, t, k=1.0):
    n = 14
    for j in range(n):
        q = j / (n - 1); y = top - h * q; r = (46 + 16 * math.sin(t * 9 + j)) * (1 - 0.4 * q) * k
        d.ellipse([x - r + 10 * math.sin(t * 7 + j) - 4, y - r - 4, x + r + 10 * math.sin(t * 7 + j) + 4, y + r + 4], fill=OUTL)
    for j in range(n):
        q = j / (n - 1); y = top - h * q; r = (46 + 16 * math.sin(t * 9 + j)) * (1 - 0.4 * q) * k
        d.ellipse([x - r + 10 * math.sin(t * 7 + j), y - r, x + r + 10 * math.sin(t * 7 + j), y + r], fill=BERRY if j % 3 else BERRY_L)
    for j in range(10):
        ph = (t * 0.9 + j * 0.1) % 1.0; side = 1 if j % 2 else -1
        bx = x + side * (80 + 60 * (j % 5)) * ph * 3; by = top - h + 260 * ph * ph * 4 - 200 * ph
        berry(d, bx, by, 18 * k, [RED, (70, 90, 200), BERRY][j % 3])
def splats(d, n):
    rnd = random.Random(12)
    for j in range(n):
        x = rnd.uniform(300, 1700); y = rnd.uniform(120, 620); r = rnd.uniform(26, 60)
        d.ellipse([x - r, y - r * 0.8, x + r, y + r * 0.8], fill=BERRY_L if j % 2 else BERRY)
        for k in range(4): a_ = k * 1.6 + j; d.ellipse([x + r * 1.2 * math.cos(a_) - 9, y + r * 1.1 * math.sin(a_) - 9, x + r * 1.2 * math.cos(a_) + 9, y + r * 1.1 * math.sin(a_) + 9], fill=BERRY)
@v
def V_try3(sc):
    u, t = sc.u, sc.t
    fill = 0.0 if u < POUR3 else (0.7 * clamp((u - POUR3) / 1.4) if u < ERUPT3 else (0.7 - 0.4 * clamp((u - ERUPT3) / 1.0)))
    lid_on = u > LID3
    room(sc, blend=False); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["sunny"]; F = sc.A["frog"]; Dt = sc.A["dottie"]
    Kd.update(x=200); F.update(x=330); C.update(x=1640)
    badge_ui(sc, 3, "THE BLENDER!", PURP, None if u < 20.0 else False)
    on = PRESS3 < u < LID3 + 0.8
    sc.back.append(lambda img, d: blender(d, BLX, CTOP - 10, 0.8, fill, BERRY, lid_on, 4 if on else 0, t))
    ns = int(14 * clamp((u - ERUPT3 - 0.4) / 3.0)) if u > ERUPT3 else 0
    if ns: sc.back.insert(0, lambda img, d: splats(d, ns))
    P.update(x=1000)
    hy0 = B.head_y(PS, FL)
    if u < ERUPT3:
        P.update(arm=150, arm_l=-40, laugh=True, look=(40, -10))
        if POUR3 < u < PRESS3: sc.over.append(lambda img, d: [berry(d, BLX - 40 + 30 * k, JT - 160 + 260 * ((u - POUR3) * 1.4 + k * 0.17) % 1 * 0.8, 18, [RED, (70, 90, 200), BERRY][k % 3]) for k in range(4)])
        if POUR3 < u < PRESS3: sc.word("PLIP! PLOP!", 600, 420, 90, PURP, u - POUR3)
        if PRESS3 < u: sc.word("CLICK!", BLX, JT - 120, 90, RED, u - PRESS3)
        if u > 4.0: Kd.update(arm=170, arm_l=-60, mouth=0.9, brows=1)
    else:
        r = u - ERUPT3; sc.berry = clamp((r - 0.4) / 1.4)
        if u < LID3 + 0.3:
            h = 520 * ease(clamp(r / 0.6)) * (1 - 0.15 * math.sin(t * 6))
            sc.over.append(lambda img, d: fountain(d, BLX, JT, h, t))
            if r < 1.4 and not sc.hook: sc.word("WHIRRR!", BLX + 260, 600, 100, PURP, r)
        P.update(arm=170 if u < LID3 + 1 else 95, arm_l=-170 if u < LID3 + 1 else -95, mouth=0.9 if u < LID3 + 1 else None, brows=1 if u < LID3 else 0,
                 tilt=8 * math.sin(r * 5) if u < LID3 else 0, look=(30, -30))
        if P.get("mouth") is None: P.pop("mouth", None)
        Kd.update(arm=170, arm_l=-60, mouth=0.9, brows=1) if u < LID3 else (cheer(sc, "kid", u) if u < LID3 + 5 else Kd.update(laugh=True, arm=170, arm_l=-170))
        if u > LID3 - 1.2 and u < LID3 + 2.6:
            q = u - LID3 + 1.2
            if q < 1.2: dx, dy = arc((DOTX, dot_hover(t)), (BLX, JT - 120), q / 1.2, -200)
            else: dx, dy = BLX + 160 * ease(clamp((q - 1.2) / 1.0)), JT - 120 - 120 * ease(clamp((q - 1.2) / 1.0))
            Dt.update(x=dx, feet=dy + 160, arm=170, arm_l=-170, mouth=0.8 if q < 1.4 else None, laugh=q > 1.4)
            if Dt.get("mouth") is None: Dt.pop("mouth", None)
            if q < 1.2: sc.over.append(lambda img, d: lid_shape(d, dx, dy + 110, 0.8))
            if 1.0 < q < 2.4 and not sc.hook: sc.word("LID ON!", 1450, 330, 110, DOC, q - 1.0)
        if u > LID3 + 2.6: Dt.update(x=BLX + 160, feet=JT + 40 + 18 * math.sin(t * 2.6), laugh=True)
        if 1.8 < r and u < LID3 + 2 and not sc.hook: sc.word("BERRY PAPA!", 620, 300, 120, PURP, r - 1.8)
        if u > LID3 + 2.0:
            q = u - LID3 - 2.0
            P.update(laugh=True, arm=150, arm_l=-40)
            if 3.2 < q < 5.4: P.update(mouth=0.7 * abs(math.sin(q * 8)), laugh=False); sc.word("YUM!", 1000, 220, 110, PURP, q - 3.2)
            if q > 6.6: C.update(laugh=True, arm=170, arm_l=-170)
            if q > 10.4: P.update(arm=170, arm_l=-170, laugh=True, feet=hop(q, 5, 20))

@v
def V_bonk(sc):
    room(sc); cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 180))

# ---------------- TRY 4: the ice tray spills -> ICE SKATE PAPA -> BONK the fridge ----------------
CUBES = [(1440 - 70 * k, FL - 40 + 18 * (k % 3)) for k in range(12)]
def skate_x(u):
    if u < SKATE4: return 1330
    q = u - SKATE4
    if u < BONK4 - 0.8: return 1000 - 330 * math.sin(q * 1.4)
    q2 = clamp((u - (BONK4 - 0.8)) / 0.8)
    x0 = 1000 - 330 * math.sin((BONK4 - 0.8 - SKATE4) * 1.4)
    return x0 + (FRX0 - 40 - x0) * q2 * q2
@v
def V_try4(sc):
    u, t = sc.u, sc.t; fo = clamp((u - OPEN4) / 0.4) if u > OPEN4 else 0.0
    room(sc, fr=False); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["sunny"]; F = sc.A["frog"]; Dt = sc.A["dottie"]
    Kd.update(x=200); F.update(x=330); C.update(x=480, mirror=True); Dt.update(x=560, feet=dot_hover(t) - 220)
    sc.back.append(lambda img, d: fridge(d, fo * (1 if u < BONK4 + 1 else 1), items=u < BONK4))
    badge_ui(sc, 4, "THE ICE!", BLUE, None if u < 17.0 else False)
    def cubes(img, d):
        for k, (cx_, cy_) in enumerate(CUBES):
            if u < SPILL4: continue
            q = clamp((u - SPILL4 - 0.04 * k) / 0.6)
            sx, sy = arc((FRX0 + 60, FRTOP + 200), (cx_, cy_), q, 120)
            ice(d, sx, sy, 0.9, q * 3 + k)
    sc.under.append(cubes)
    x = skate_x(u); P.update(x=x)
    if u < SKATE4:
        P.update(x=1330, mirror=True, laugh=u < SPILL4, look=(30, -30), arm=150, arm_l=-40)
        if SPILL4 < u: sc.word("CLATTER!", 1500, 600, 110, BLUE, u - SPILL4); P.update(laugh=False, mouth=0.8, brows=1, shock=True)
        if u > 3.0: Kd.update(arm=170, arm_l=-60, mouth=0.9, brows=1)
    elif u < BONK4:
        q = u - SKATE4; dirn = math.cos(q * 1.4)
        P.update(mirror=dirn > 0 if u < BONK4 - 0.8 else True, arm=170 + 0 * q, arm_l=-170, tilt=16 * math.sin(q * 3), mouth=0.9, laugh=False, feet=FL - 10, noshadow=False)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 260 * (1 if dirn > 0 else -1), FL - 200, 1 if dirn > 0 else -1, 3, 90))
        if 0.6 < q < 3.6: sc.word("WHEEE!", 900, 240, 120, BLUE, q - 0.6)
        if 1.8 < q < 4.4: sc.word("ICE SKATE PAPA!", 960, 600, 110, TEAL, q - 1.8)
        Kd.update(laugh=True, arm=170, arm_l=-170) if q > 1.0 else None
    else:
        r = u - BONK4; P.update(x=FRX0 - 40, feet=FL + 10, mirror=True, arm=95, arm_l=-95, blink=r < 1.2, mouth=0.6 if 1.2 < r < 3 else None, tilt=-6)
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 1.0: sc.word("BONK!", FRX0, 200, 150, RED, r); sc.shake = 8 * (1 - r)
        if r < 6.0: sc.over.append(lambda img, d: ST.dizzy(d, FRX0 - 40, B.head_y(PS, FL) - 250, t, 120, 5))
        def falling(img, d):
            for k, (mx, c) in enumerate(((FRX0 - 120, RED), (FRX0 - 40, BLUE), (FRX0 + 40, YEL), (FRX0 - 80, GREEN))):
                q = clamp((r - 0.15 * k) / 0.7); y = FRTOP + 320 + (B.head_y(PS, FL) - 220 - FRTOP - 320) * q * q
                d.ellipse([mx - 18, y - 18, mx + 18, y + 18], fill=c, outline=OUTL, width=3)
            q = clamp((r - 0.4) / 0.9); y = FRTOP + 400 + (B.head_y(PS, FL) - 260 - FRTOP - 400) * q * q
            d.rectangle([FRX0 - 110, y - 50, FRX0 + 10, y + 50], fill=(255, 255, 255), outline=OUTL, width=4); B.star(d, FRX0 - 70, y - 10, 18, YEL)
            ice(d, FRX0 - 20, min(B.head_y(PS, FL) - 240, FRTOP + 240 + 600 * clamp(r / 0.6) ** 2), 1.1, 0.3)
        sc.over.append(falling)
        if r > 0.8: cheer(sc, "kid", u) if r < 5 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 1.2: C.update(laugh=True)
        if PEEK4 < u:
            q = u - PEEK4; F.update(x=FRX0 + 130, feet=FRTOP + 220 - 40 * pop(q, 0.3) + 6 * math.sin(t * 30) * (1 if q < 3 else 0), z=0, noshadow=True, rot=4 * math.sin(t * 30))
        if r > 6.6: P.update(laugh=True, arm=170, arm_l=-170)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=940, feet=FL)
    sc.A["sunny"].update(x=1680, look=(-10, 20), brows=2, mirror=False)
    sc.A["dottie"].update(brows=2, look=(-10, 20))
    sc.A["kid"].update(brows=2, look=(20, 10), x=600, arm=120, arm_l=-30); sc.A["frog"].update(x=420)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); C = sc.A["sunny"]; P = sc.A["papa"]; Kd = sc.A["kid"]; Dt = sc.A["dottie"]
    C.update(x=1640, arm=150, arm_l=-40, look=(-10, 10)); P.update(look=(30, 10), x=860); Dt.update(x=520, feet=dot_hover(t), arm=150, arm_l=-40)
    sc.ui.append(LK.steps_ui(u, STEPS))
    if 1.0 < u < 3.6:
        sc.word("WASH!", 1160, 240, 90, BLUE, u - 1.0); C.update(arm=170, arm_l=-170, splash=0.5)
        sc.over.append(lambda img, d: strawberry(d, 1160, 380, 50))
    elif 3.6 <= u < 5.4: sc.word("LID ON!", 1160, 240, 90, PURP, u - 3.6); sc.over.append(lambda img, d: lid_shape(d, 1160, 390, 1.0)); Dt.update(arm=170, arm_l=-30)
    elif 5.4 <= u < 7.4: sc.word("ONE CLICK!", 1160, 240, 90, RED, u - 5.4); sc.over.append(lambda img, d: d.ellipse([1110, 330, 1210, 430], fill=RED, outline=OUTL, width=6))
    elif 7.4 <= u < 10.6: C.update(laugh=True, arm=170, arm_l=-170); Dt.update(laugh=True, arm=170, arm_l=-170)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: Dt.update(laugh=True)

@v
def V_song2(sc):
    t = sc.t; u = sc.u; room(sc); cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in CL_T if t >= x)
    def row(img, d):
        d.rounded_rectangle([440, 50, 1560, 190], radius=40, fill=(255, 255, 255), outline=OUTL, width=6)
        for k in range(10):
            x, y = ROW10[k]
            if k < n:
                q = clamp((t - CL_T[k]) / 0.5); strawberry(d, x, y - 200 * (1 - q) * (1 - q) + 30 * math.sin(math.pi * q) * 0, 34 * (0.6 + 0.4 * pop(t - CL_T[k], 0.3)))
            else: d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(240, 215, 215))
    sc.ui.append(row)
    for nm, x in (("kid", 300), ("papa", 900)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["sunny"].update(x=1640, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20)
    sc.A["dottie"].update(laugh=True, arm=150 + 20 * math.sin(ph * math.pi / 2), arm_l=-150)
    sc.A["frog"].update(x=460, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(CL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), ROW10[k][0], 260, 90, [RED, BLUE, ORANGE, GREEN, PURP][k % 5], t - ht)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy rides a watermelon out the back door ----------------
MX0, MR = 1240, 100
def mel_x(u):
    if u < ROLL_U: return MX0
    return MX0 + 90 * (u - ROLL_U) + 140 * (u - ROLL_U) ** 2
@v
def V_twist(sc):
    u, t = sc.u, sc.t; mx = mel_x(u)
    room(sc); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; C = sc.A["sunny"]; Dt = sc.A["dottie"]
    P.update(x=860); Kd.update(x=560); C.update(x=270, mirror=True); F.update(x=1060); Dt.update(x=700, feet=dot_hover(t) - 200)
    dq = clamp((u - 4.6) / 0.4)
    sc.back.append(lambda img, d: door_open(d, dq))
    ang = (mx - MX0) / MR
    if mx < DRX1 + 60: sc.mid.append(lambda img, d: melon(d, mx, FL - MR + 10, MR, ang))
    if u < HOPIN_U: cheer(sc, "kid", u)
    elif u < HOPIN_U + 0.8: fx, fy = arc((1060, FL + 5), (MX0, FL - 2 * MR + 20), (u - HOPIN_U) / 0.8, 320); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif mx < DRX1 + 40: F.update(x=mx, feet=FL - 2 * MR + 20 + 6 * math.sin(t * 9), z=7, noshadow=True, arm=150, arm_l=-150, laugh=True)
    else: F.update(nodraw=True)
    if ROLL_U < u < AWAY_U: sc.word("ROLL, ROLL!", 1100, 300, 110, GREEN, u - ROLL_U); sc.over.append(lambda img, d: ST.whoosh_lines(d, mx - 200, FL - 120, 1, 3, 100))
    if 4.6 < u < 5.8: sc.word("BUMP! DOOR!", 1800, 180, 90, RED, u - 4.6)
    if AWAY_U - 1.0 < u < AWAY_U + 1.0: sc.word("WHEEE!", 1500, 400, 110, GREEN, u - AWAY_U + 1.0)
    if u > ROLL_U: P.update(arm=170, arm_l=-60, look=(40, 0), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, 0), laugh=False)
    if 11.6 < u < 14.0: C.update(laugh=True)
    if 13.8 < u < 14.8: Dt.update(mouth=0.8, arm=170, arm_l=-170)
    if u > 14.0:
        P.update(x=860 + 1300 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=560 + 1600 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=700 + 1300 * ease(clamp((u - 15.4) / 2.0)))
        C.update(x=270 + 2000 * ease(clamp((u - 14.6) / 2.2)), run=1.0, mirror=True)
        Dt.update(x=700 + 1600 * ease(clamp((u - 14.4) / 1.8)), mirror=True)

# ---------------- chase through the backyards ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def melon_ahead(sc, x, u, t):
    sc.mid.append(lambda img, d: melon(d, x, FL - MR + 10, MR, x / MR + u * 5))
    sc.actor("frog", "frog", x, FL - 2 * MR + 20 + 6 * math.sin(t * 9), 0.45, z=0, noshadow=True, arm=150, arm_l=-150, laugh=True)
def blocks(d, x):
    for k, (bx, by, c, ch) in enumerate(((x - 130, FL, RED, "A"), (x, FL, BLUE, "B"), (x + 130, FL, GREEN, "C"), (x - 65, FL - 130, YEL, "D"), (x + 65, FL - 130, ORANGE, "E"))):
        d.rectangle([bx - 62, by - 128, bx + 62, by - 4], fill=c, outline=OUTL, width=6)
        B.big_text(d, (bx, by - 66), ch, 60, (255, 255, 255), 1.0)
def laundry_line(d, x):
    for px_ in (x - 420, x + 260): d.rectangle([px_ - 12, FL - 640, px_ + 12, FL + 10], fill=(150, 100, 60), outline=OUTL, width=4)
    d.line([(x - 420, FL - 610), (x + 260, FL - 610)], fill=OUTL, width=4)
    for k, (c, w_) in enumerate(((PINK, 150), (BLUE, 120), (YEL, 160))):
        x0 = x - 380 + 210 * k
        d.polygon([(x0, FL - 610), (x0 + w_, FL - 610), (x0 + w_ - 10, FL - 430), (x0 + 10, FL - 440)], fill=c, outline=OUTL)
        d.line([(x0, FL - 610), (x0 + w_, FL - 610), (x0 + w_ - 10, FL - 430), (x0 + 10, FL - 440), (x0, FL - 610)], fill=OUTL, width=5)
        for j in range(2): d.rectangle([x0 + 20 + (w_ - 50) * j, FL - 626, x0 + 30 + (w_ - 50) * j, FL - 596], fill=(200, 160, 100), outline=OUTL, width=2)
def puddle(d, x):
    d.ellipse([x - 330, FL - 18, x + 330, FL + 34], fill=LK.WATER, outline=OUTL, width=4)
    d.ellipse([x - 200, FL - 6, x - 40, FL + 10], fill=(200, 235, 255))
    d.line([(x + 330, FL + 10), (x + 520, FL + 30)], fill=(60, 160, 80), width=18); d.ellipse([x + 300, FL - 4, x + 350, FL + 26], fill=(60, 160, 80), outline=OUTL, width=3)
def laundry_basket(d, x):
    d.polygon([(x - 220, FL - 220), (x + 220, FL - 220), (x + 180, FL + 10), (x - 180, FL + 10)], fill=(240, 240, 245), outline=OUTL)
    d.line([(x - 220, FL - 220), (x + 220, FL - 220), (x + 180, FL + 10), (x - 180, FL + 10), (x - 220, FL - 220)], fill=OUTL, width=6)
    for k in range(4): d.line([(x - 200, FL - 170 + 50 * k), (x + 200, FL - 170 + 50 * k)], fill=(200, 200, 210), width=6)
    for k, c in enumerate((PINK, BLUE, YEL, GREEN, (255, 255, 255))): d.ellipse([x - 200 + 80 * k, FL - 290 - 20 * (k % 2), x - 100 + 80 * k, FL - 200], fill=c, outline=OUTL, width=4)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    melon_ahead(sc, chase_hx(u), u, t)
    P = LK.runner(sc, "papa", PXC, FL, PS, u); Kd = LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    def at(ev): return gx(ev) - sc.scroll
    evs = [("hop", EV[0][1], blocks, "back", "HOP!", PURP), ("duck", EV[1][1], laundry_line, "over", "DUCK!", RED),
           ("slide", EV[2][1], puddle, "under", "SLIDE!", BLUE), ("bump", EV[3][1], laundry_basket, "mid", "FLUMP!", ORANGE)]
    if LK.chase_events(sc, P, Kd, u, PAPA_LAG, PXC, FL, evs, at): sc.laundry = True
    su = EV[3][1] + PAPA_LAG
    if su < u < su + 1.6: sc.word("LAUNDRY PAPA!", 1300, 300, 110, ORANGE, u - su - 0.3)
    su_at(sc, PXC + 330 + 20 * math.sin(u * 2), FL - abs(math.sin(u * 5 + 2)) * 18, z=3, mirror=True, run=1.0, arm=95, arm_l=-95, tilt=8)
    dot_at(sc, PXC - 200 + 40 * math.sin(u * 1.5), FL - 520 + 20 * math.sin(u * 2.6), z=6, mirror=True, laugh=True)
    if 39.4 < u < 41.0: sc.A["dottie"].update(mouth=0.7)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT MELON!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    melon_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    LK.runner(sc, "papa", PXC, FL, PS, u); LK.runner(sc, "kid", KXC, FL, KS, u, 1.0); sc.laundry = True
    su_at(sc, PXC + 330, FL, z=3, mirror=True, run=1.0)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0:
            d.ellipse([cx - 55 * s, cy - 45 * s, cx + 55 * s, cy + 60 * s], fill=RED, outline=OUTL, width=4)
            d.line([(cx, cy - 45 * s), (cx + 6 * s, cy - 75 * s)], fill=(110, 80, 40), width=6)
            d.ellipse([cx + 8 * s, cy - 80 * s, cx + 46 * s, cy - 56 * s], fill=GREEN, outline=OUTL, width=3)
            d.ellipse([cx - 32 * s, cy - 24 * s, cx - 12 * s, cy - 4 * s], fill=(255, 160, 160))
        elif i == 1:
            d.polygon([(cx - 70 * s, cy + 40 * s), (cx - 60 * s, cy - 10 * s), (cx - 10 * s, cy - 10 * s), (cx + 10 * s, cy + 10 * s), (cx + 70 * s, cy + 20 * s), (cx + 70 * s, cy + 40 * s)], fill=BLUE, outline=OUTL)
            d.line([(cx - 70 * s, cy + 40 * s), (cx + 70 * s, cy + 40 * s)], fill=OUTL, width=8)
            for k in range(3): d.line([(cx - 40 * s + 14 * k * s, cy - 4 * s), (cx - 30 * s + 14 * k * s, cy + 6 * s)], fill=(255, 255, 255), width=4)
        else:
            d.ellipse([cx - 28 * s, cy - 70 * s, cx + 28 * s, cy - 10 * s], fill=(200, 205, 215), outline=OUTL, width=4)
            d.rounded_rectangle([cx - 9 * s, cy - 14 * s, cx + 9 * s, cy + 70 * s], radius=int(8 * s), fill=(200, 205, 215), outline=OUTL, width=4)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "Which one is a FRUIT?", 90, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Apple"), ("B", "Shoe"), ("C", "Spoon")], u - 1.0, 0 if u > 11.0 else None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "The APPLE! Crunch, crunch!", 100, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + TL.dur["quiz"]) * SPEED + 600
    CXL = 1300
    if u < BUMP_U: vx = -200 + (CXL - 300 + 200) * ease(clamp(u / BUMP_U))
    else: vx = CXL - 300 - 40 * abs(math.sin((u - BUMP_U) * 4)) * max(0.0, 1 - (u - BUMP_U) / 2.0)
    k = pop(u - POOF_U, 0.3) * (1 - clamp((u - BUMP_U - 3.0) / 0.8)) if u > POOF_U else 0.0
    sc.under.append(lambda img, d: LK.splash_back(d, CXL - 100, FL + 10, k, t, 360))
    sc.mid.append(lambda img, d: melon(d, vx, FL - MR + 10, MR, vx / MR))
    sc.over.append(lambda img, d: LK.splash_front(d, CXL - 100, FL + 10, k, t, 360))
    if u < HOPF_U: sc.actor("frog", "frog", vx, FL - 2 * MR + 20 + 6 * math.sin(t * 9), 0.45, z=0, noshadow=True, arm=150, arm_l=-150)
    else:
        q = u - HOPF_U; fx, fy = arc((vx, FL - 2 * MR + 20), (500, B.head_y(PS, FL) - 150), clamp(q / 0.7), 320)
        sc.actor("frog", "frog", fx, fy if q < 0.7 else B.head_y(PS, FL) - 150 - 20 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45, z=8, noshadow=True)
        if 0.6 < q < 1.4: sc.over.append(lambda img, d: K.confetti(d, 500, 300, q - 0.6, 30, seed=5))
        if 0.7 < q < 2.2: sc.word("GOT YOU!", 500, 220, 120, GREEN, q - 0.7)
    su_at(sc, 1720, FL, splash=1.0 if POOF_U < u < BUMP_U + 2 else 0.0, arm=170 if u > POOF_U - 0.3 and u < 10 else 95, arm_l=-170 if u > POOF_U - 0.3 and u < 10 else -60,
          mouth=0.9 if POOF_U < u < POOF_U + 1.2 else None, laugh=u > BUMP_U + 0.4, z=9, mirror=False)
    if sc.A["sunny"].get("mouth") is None: sc.A["sunny"].pop("mouth", None)
    dot_at(sc, 1400 + 30 * math.sin(t), FL - 560 + 18 * math.sin(t * 2.6), z=6, laugh=u > BUMP_U, arm=170 if u > BUMP_U else 30, arm_l=-170 if u > BUMP_U else -30)
    if POOF_U < u < POOF_U + 1.6: sc.word("SPLISH-SPLASH!", 1300, 250, 120, BLUE, u - POOF_U)
    if u < POOF_U: sc.word("HERE IT COMES!", 960, 260, 100, RED, u - 0.4)
    if BUMP_U < u < BUMP_U + 1.2: sc.word("SPLOOSH!", CXL - 200, 420, 130, SUC, u - BUMP_U)
    sc.actor("papa", "papa", 500, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170 if u > HOPF_U else 30, arm_l=-170 if u > HOPF_U else -30, laugh=u > 10.4, look=(30, -20), brows=1 if u < BUMP_U else 0)
    sc.actor("kid", "kid", 180, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=5, mirror=True, arm=150 if u > HOPF_U + 0.5 else 40, arm_l=-150 if u > HOPF_U + 0.5 else -30, laugh=u > 10.4, look=(30, -20))
    sc.laundry = u < 11.0
    sc.actor("star", "star", 900 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 800 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])

# ---------------- FINAL: three smoothies TA-DA + melon slices ----------------
TCX = [560, 760, 960]
@v
def V_final(sc):
    u, t = sc.u, sc.t; room(sc, bowl=False, cartons=False)
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["sunny"]; Dt = sc.A["dottie"]
    Kd.update(x=200); P.update(x=1180, mirror=False, look=(-30, 0)); C.update(x=1640); Dt.update(x=1420, feet=dot_hover(t) - 220); sc.A["frog"].update(x=330)
    qs = [pop(u - st, 0.35) if u > st else 0.0 for st, _ in TADA]
    sc.back.append(lambda img, d: [cup(d, TCX[k], CTOP - 10, 0.75 * qs[k], TADA[k][1]) for k in range(3) if qs[k] > 0.05])
    for k, (st, c) in enumerate(TADA):
        if st < u < st + 1.6:
            sc.word("TA-DA!", TCX[k], 240, 110, [PINK, PURP, ORANGE][k], u - st)
            sc.over.append(lambda img, d, q=u - st, x=TCX[k]: [B.star(d, x + 180 * math.cos(j * 1.05 + q * 3), 460 + 120 * math.sin(j * 1.05 + q * 3), 18, RC[j % 6]) for j in range(6)])
            for nm2 in ("kid", "papa", "sunny", "dottie"): sc.A[nm2].update(arm=170, arm_l=-170, laugh=True)
    if u > MEL_U:
        q = u - MEL_U
        sc.over.append(lambda img, d: [melon_slice(d, 560 + 200 * k, 820 - 30 * pop(q - 0.3 * k, 0.3), 0.9 * pop(q - 0.3 * k, 0.3)) for k in range(3) if q > 0.3 * k])
        if 0.4 < q < 2.4: sc.word("MELON SLICES!", 760, 300, 100, (230, 70, 100), q - 0.4)
        if q > 3.0: Kd.update(laugh=True, arm=170, arm_l=-170); P.update(laugh=True, arm=150, arm_l=-150)
        if 3.0 < q < 5.4: sc.word("CHEERS!", 960, 200, 130, GOLD, q - 3.0)
    if u > 16.0: sc.word("PARTY TIME!", 960, 380, 120, SUC, u - 16.0); C.update(laugh=True, arm=170, arm_l=-170)

def served(sc): sc.back.append(lambda img, d: [cup(d, TCX[k], CTOP - 10, 0.75, TADA[k][1]) for k in range(3)])
@v
def V_dance(sc):
    u, t = sc.u, sc.t; room(sc, bowl=False, cartons=False); cast(sc); served(sc)
    for i, (nm, x) in enumerate((("kid", 380), ("papa", 860), ("sunny", 1400))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st])
        sc.A[nm].update(feet=FL - (24 if st % 2 else 0))
    sc.A["dottie"].update(x=1150 + 200 * math.sin(u * 2), feet=dot_hover(t) - 60 * abs(math.sin(u * 3)), laugh=True, arm=170, arm_l=-170)
    sc.A["sunny"].update(splash=[0.0, 0.4, 0.8, 0.4][int(u * 2) % 4])
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=600)
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "BLENDER DANCE!", u + 0.4, DOC, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word(["WHIRL!", "TWIRL!", "SLURP!"][j], 960, 520, 120, [PURP, PINK, ORANGE][j], u - st)
    if 4.6 < u < 6.0:
        for nm in ("kid", "papa", "sunny"): sc.A[nm].update(tilt=30 * math.sin(u * 14))

@v
def V_party(sc):
    t, u = sc.t, sc.u; room(sc, bowl=False, cartons=False); cast(sc); served(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 380), ("papa", 860)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["sunny"].update(x=1400 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 30, arm=150 + 25 * sw, arm_l=-150, laugh=True, splash=0.3 * abs(sw))
    sc.A["dottie"].update(x=1150 + 150 * math.sin(ph * math.pi / 4), laugh=True, arm=150 + 25 * sw, arm_l=-150)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=600)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "SMOOTHIE PARTY!", u + 0.4, PURP, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; room(sc, bowl=False, cartons=False); cast(sc); served(sc)
    sc.A["papa"].update(x=860); sc.A["kid"].update(x=380); sc.A["frog"].update(x=560)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["sunny"].update(x=1400, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["dottie"].update(x=1150, laugh=True, arm=150 + 25 * math.sin(t * 6), arm_l=-150)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.A["star"].update(x=960, feet=600)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Sunny will be back! SPLISH-SPLASH!", 64, SUC, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["sunny"].update(splash=1.0, laugh=False, mouth=0.8)

def frame(t): return LK.frame(sys.modules[__name__], t)

# ---------------- covers ----------------
_stick = TY._stick
def _kit_bg(cx, cy, blur=3, n=0):
    img = KITCHEN.copy(); d = ImageDraw.Draw(img); fridge(d)
    if n: splats(d, n)
    img = img.filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 220, 140), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=130)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """BERRY PAPA?! - the lid-less blender shoots a purple berry fountain, Papa is purple with berries on his head."""
    img = _kit_bg(1000, 500, n=10); d = ImageDraw.Draw(img)
    blender(d, 1380, 900, 1.2, 0.4, BERRY, False); fountain(d, 1380, 900 - 470, 460, 0.6, 1.3)
    a_ = dict(x=900, feet=1230, s=0.86)
    _stick(img, B.char_layer("papa", 0.86, mirror=True, mouth=0.9, arm=170, arm_l=-170, brows=1), 900, 1230, 12, rot=-4); d = ImageDraw.Draw(img)
    berry_on(d, a_, 1.0)
    S.sunny_sticker(img, 0.46, 1760, 1070, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BERRY", "PAPA?!"], 300, 30, [180, 180], [PURP, ORANGE])
    B.bubble(d, 1640, 90, "WHIRRR!", PURP, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """BANANA PAPA?! - Papa flies up off a banana peel, upside-down-ish, a peel on his head."""
    img = _kit_bg(1000, 520); d = ImageDraw.Draw(img)
    a_ = dict(x=1000, feet=1150, s=0.8)
    _stick(img, B.char_layer("papa", 0.8, mirror=True, mouth=0.9, arm=170, arm_l=-170, brows=1), 1000, 1150, 12, rot=-28); d = ImageDraw.Draw(img)
    peel(d, 1060, 330, 2.0, math.pi - 0.4)
    peel(d, 760, 1000, 1.6, math.pi / 2)
    for k in range(3): d.arc([620 - 40 * k, 700 - 40 * k, 980 + 40 * k, 1060 + 40 * k], 200, 250, fill=(255, 255, 255), width=8)
    _dot = S.dottie_sticker(img, 0.5, 1700, 900, 12, t=0.3, fly=1.0, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=0.9, arm=170, arm_l=-60), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BANANA", "PAPA?!"], 300, 30, [170, 180], [YEL, ORANGE])
    B.bubble(d, 1660, 90, "SLIIIP!", RED, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """ICE SKATE PAPA?! - Papa skates across ice cubes, arms out, whoosh lines."""
    img = _kit_bg(960, 560); d = ImageDraw.Draw(img)
    for k in range(10): ice(d, 300 + 150 * k, 1010 + 20 * (k % 3), 1.5, k)
    _stick(img, B.char_layer("papa", 0.84, mirror=True, laugh=True, arm=170, arm_l=-170), 1000, 1180, 12, rot=12); d = ImageDraw.Draw(img)
    ST.whoosh_lines(d, 560, 700, 1, 4, 160)
    S.sunny_sticker(img, 0.46, 1760, 1070, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["ICE SKATE", "PAPA?!"], 300, 30, [150, 180], [TEAL, ORANGE])
    B.bubble(d, 1680, 90, "WHEEE!", BLUE, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_smoothie_mix_up", (W, H))
