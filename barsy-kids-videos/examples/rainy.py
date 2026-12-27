"""Papa's Rainy Day Mix-Up! (Meet Penny the Piglet) - 16:9 story cartoon, ~8 min (2026-12-27, first long video of the
day: debut of PENNY THE PIGLET, Clover the Bunny hops back in at the end).
Setting: OUTDOORS a rainy PARK (soft grey-blue sky, gentle rain, a big tree, a bench, a grassy HILL on the right with a
MUD patch at its foot, a little rain STREAM along the front of the path), a scrolling PARK PATH for the chase, and the
same park in SUNSHINE with a rainbow for the ending.
Story: rainy day! PLAN boots / umbrella / boats / puddle = BOAT RACE! -> "Where is our umbrella?" -> a bush wiggles,
sniff-sniff... it's Penny with the umbrella: "Sniff-sniff... FOUND IT!" -> SONG 1 "Pitter Patter" -> count 5 paper
boats -> TRY 1 the umbrella flips inside out, fills with rain like a bowl (Froggy swims in it!) and tips = SOGGY PAPA ->
TRY 2 Papa's boot gets stuck in the mud, POP, he flies back into a puddle, the boot sinks... Penny sniffs it out
(Froggy inside) = STUCK PAPA -> call & response DRIP! DROP! SPLASH! -> which rain boot is Froggy in? -> TRY 3 Papa slips
on the wet hill and slides down into the mud = MUD PAPA (hook), the rain washes him clean -> sub BONK -> TRY 4 a tiny
grey cloud rains ONLY on Papa and follows him everywhere = CLOUD PAPA -> sad -> Penny: LOOK first / SLOW steps / SHARE
the umbrella / TOGETHER -> SONG 2 "Ten Puddle Jumps" -> TWIST Froggy sails away in Papa's paper boat down the rain stream
-> CHASE along the park path (bench HOP, low branch DUCK, puddle SLIDE, flower bed = FLOWER PAPA) -> QUIZ "What do we
wear in the rain?" -> Penny sniffs a shortcut and catches the boat in her red hat -> the SUN comes out, a rainbow, the
big puddle BOAT RACE, Clover hops in -> puddle stomp dance -> reprise party -> outro.
Hook (first 5 s): MUD PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
swish, sniff, oink, sniffs = LK.swish, LK.sniff, LK.oink, LK.sniffs
RED, BLUE, ORANGE, GREEN, PURP, YEL, PINK, TEAL, MAG, GOLD = LK.RED, LK.BLUE, LK.ORANGE, LK.GREEN, LK.PURP, LK.YEL, LK.PINK, LK.TEAL, LK.MAG, LK.GOLD
PNC = (220, 40, 80)            # Penny's text colour
MUD = (135, 88, 52); MUD_L = (165, 115, 72)
WATER = LK.WATER
UMB = [(70, 150, 235), (255, 205, 60)]

W, H = 1920, 1080
FL = 950
PX, PS = 760, 0.74
BX, KS = 180, 0.62
FX, FS = 330, 0.5
NX, NS = 1300, 0.42            # Penny
CS = 0.5                       # Clover
MUDX = 1150                    # mud patch at the foot of the hill
HILL0 = 1480                   # the hill starts here (feet line rises to the right)
SLOPE = 0.68
STRY = FL + 72                 # the rain stream (centre line, in front of the path)
SHADOW = (90, 125, 90)

def ground(x): return FL if x < HILL0 else FL - (x - HILL0) * SLOPE

mel = S.mel
SONG1 = [
    mel("Pit ~ter pat ~ter on my hat,", "E5 E5 G5 E5 C5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Rain is fall ~ing, fan ~cy that!", "D5 F5 A5 A5 G5 F5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Splish ~y, splash ~y, boots on feet,", "G5 E5 G5 E5 C6 B5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Pud ~dles on the shin ~y street!", "A5 G5 F5 D5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Pen ~ny sniffs, she finds the way,", "E5 G5 C6 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Sniff ~ing out a rain ~y day!", "A5 G5 F5 E5 D5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Um ~brel ~las go round and round,", "C6 B5 A5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Rain ~drops danc ~ing on the ground!", "F5 E5 D5 G5 E5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, jump in pud ~dles, hop!", "D5 B4 G4 B4 D5 G5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, rain goes drip ~py drop!", "C5 A4 C5 E5 D5 C5 A4", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, stomp and splash a ~round,", "B4 G4 B4 D5 G5 F#5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Pen ~ny sniffs the mud ~dy ground!", "C5 D5 E5 D5 C5 B4 A4", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, we jump up high,", "G5 D5 B4 D5 G5 A5 B5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, the drops fly by!", "A5 G5 F#5 E5 D5 E5 F#5", ".5 .5 .5 .5 1 1 4"),
    mel("Ten big jumps, let's count a ~gain,", "G5 F#5 E5 D5 E5 F#5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Jump ~ing in the rain with friends!", "E5 D5 C5 B4 A4 F#4 G4", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Rain ~y fun with Pen ~ny, yay!", "C6 B5 A5 G5 E5 D5 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 112, 108, 120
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
UP3, SLIP3, FOOT3, SPLAT3, WASH3 = 0.4, 2.6, 4.2, 4.8, 13.0          # try3 (mud slide)
HOOK_BEAT, HOOK_U = "try3", 3.1
HOOK_WORD, HOOK_COL, HOOK_CX, HOOK_CY, HOOK_RW = "MUD PAPA!", ORANGE, 1250, 600, "Earlier that morning..."
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Papa, it's raining!"), ("open", 3.6, "papa", "Pitter-patter!"), ("open", 6.4, "kid", "Can we go out?"),
    ("open", 9.0, "papa", "Yes! Rain boots on!"),
    ("plan", 0.6, "papa", "Boots, umbrella..."), ("plan", 4.4, "kid", "...and paper boats!"), ("plan", 8.4, "star", "A boat race!"),
    ("meet", 0.4, "papa", "Where is our umbrella?"), ("meet", 2.4, "kid", "Who's that?"), ("meet", 5.0, "penny", "Sniff-sniff... FOUND IT!"),
    ("meet", 8.0, "penny", "I'm Penny! Oink!"), ("meet", 10.6, "penny", "My nose finds anything!"), ("meet", 13.4, "kid", "Wow! Super sniffer!"),
    ("count", 0.6, "penny", "Let's count boats!"), ("count", 9.0, "kid", "FIVE boats!"),
    ("try1", 0.4, "papa", "Umbrella time!"), ("try1", 3.0, "papa", "Whoa, the wind!"), ("try1", 5.0, "kid", "It's a bowl!"),
    ("try1", 6.8, "frog", "Ribbit! A pool!"), ("try1", 10.4, "penny", "A SOGGY PAPA!"), ("try1", 13.4, "frog", "Ribbit! Again!"),
    ("try1", 16.6, "papa", "I'm all wet!"),
    ("try2", 0.4, "papa", "Now, the mud!"), ("try2", 3.0, "papa", "I'm stuck!"), ("try2", 4.8, "kid", "Pull, Papa, pull!"),
    ("try2", 8.4, "kid", "Papa's boot is gone!"), ("try2", 11.4, "penny", "Sniff-sniff... FOUND IT!"), ("try2", 14.8, "frog", "Ribbit! Hello!"),
    ("try2", 17.4, "papa", "Thank you, Penny!"),
    ("callresp", 0.6, "penny", "Say it with us!"), ("callresp", 4.6, "penny", "Now DROP!"), ("callresp", 8.6, "kid", "And... SPLASH!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "penny", "In a rain boot!"), ("froggy", 7.0, "penny", "Which boot is Froggy in?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Surprise!"), ("froggy", 14.4, "penny", "Sniff-sniff! Ha ha!"),
    ("try3", 0.2, "papa", "Race to the puddle!"), ("try3", 2.8, "papa", "Whoa! Slippery!"), ("try3", 7.2, "kid", "Papa is all brown!"),
    ("try3", 9.6, "penny", "Oink! I love mud!"), ("try3", 12.2, "frog", "Ribbit! Mud hat!"), ("try3", 15.4, "kid", "The rain washes you!"),
    ("try3", 18.6, "papa", "Thank you, rain!"),
    ("try4", 0.4, "papa", "Last, fold the boats!"), ("try4", 3.0, "kid", "A tiny cloud!"), ("try4", 6.4, "kid", "It follows you, Papa!"),
    ("try4", 9.4, "papa", "Go away, cloud!"), ("try4", 12.8, "penny", "A CLOUD PAPA!"), ("try4", 15.6, "kid", "Bye-bye, cloud!"),
    ("sad", 1.0, "papa", "Rainy days are too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "penny", "I know rainy tricks!"), ("lesson", 3.6, "penny", "Look first..."), ("lesson", 7.2, "penny", "...and share the umbrella!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "penny", "Let's count jumps!"),
    ("twist", 0.6, "kid", "Boats in the water!"), ("twist", 2.6, "frog", "Ribbit! All aboard!"), ("twist", 5.6, "kid", "Froggy's sailing away!"),
    ("twist", 8.6, "papa", "Down the stream!"), ("twist", 11.6, "penny", "Follow that boat!"), ("twist", 13.8, "penny", "Oink-oink... GO!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "penny", "A bench! HOP!"), ("chase", 12.4, "kid", "A low branch!"),
    ("chase", 16.6, "penny", "DUCK!"), ("chase", 22.0, "kid", "A big puddle!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "penny", "Flowers! Look out!"), ("chase", 36.6, "papa", "I'm a flower pot!"), ("chase", 40.4, "penny", "Sniff-sniff... this way!"),
    ("land", 0.8, "kid", "Here it comes!"), ("land", 3.0, "penny", "I'll catch it!"), ("land", 7.4, "kid", "In Penny's hat!"),
    ("land", 10.8, "papa", "Hooray for Penny!"), ("land", 14.2, "kid", "The best sniffer!"),
    ("final", 0.6, "kid", "Look! The sun!"), ("final", 3.0, "penny", "Ready, set..."), ("final", 4.6, "kid", "GO, BOATS!"),
    ("final", 9.0, "kid", "Froggy wins!"), ("final", 11.6, "clover", "Hop-hop! A rainbow!"), ("final", 15.4, "penny", "Party time!"),
    ("dance", 1.8, "penny", "Puddle stomp dance!"), ("dance", 5.0, "kid", "Stomp! Stomp!"), ("dance", 9.2, "clover", "Hop-hop!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def umbrella(d, cx, cy, s=1.0, ang=0.0, inv=0.0, cols=UMB, water=0.0, open_=1.0):
    """canopy centre (cx, cy); inv 0 = a normal dome, 1 = flipped inside out (a bowl); ang tilts it (radians);
    water 0..1 fills the bowl; open_ <1 folds it (narrower)."""
    R = 230 * s * (0.25 + 0.75 * open_); h = 120 * s * (1 - 2 * inv); ca, sa = math.cos(ang), math.sin(ang)
    def P(x, y): return (cx + x * ca - y * sa, cy + x * sa + y * ca)
    n = 6
    for i in range(n):
        xs = [-R + 2 * R * (i + j / 8) / n for j in range(9)]
        pts = [P(xs[0], 0)] + [P(x, -h * (1 - (x / R) ** 2)) for x in xs] + [P(xs[-1], 0)]
        d.polygon(pts, fill=cols[i % 2])
    edge = [P(-R + 2 * R * j / 24, -h * (1 - ((-R + 2 * R * j / 24) / R) ** 2)) for j in range(25)]
    d.line(edge, fill=OUTL, width=max(3, int(6 * s)), joint="curve"); d.line([P(-R, 0), P(R, 0)], fill=OUTL, width=max(3, int(5 * s)))
    for i in range(1, n): d.line([P(-R + 2 * R * i / n, 0), P(0, -h)], fill=OUTL, width=max(2, int(3 * s)))
    if water > 0.02 and inv > 0.5:
        lv = -h * (1 - water * 0.9)
        half = R * math.sqrt(max(0.0, 1 - lv / -h)) if h != 0 else R
        pts = [P(x, max(lv, -h * (1 - (x / R) ** 2)) if False else lv) for x in (-half, half)]
        bowl = [P(-half + 2 * half * j / 12, -h * (1 - ((-half + 2 * half * j / 12) / R) ** 2)) for j in range(13)]
        d.polygon([P(-half, lv)] + bowl + [P(half, lv)], fill=WATER)
        d.line([P(-half, lv), P(half, lv)], fill=(220, 240, 255), width=max(2, int(5 * s)))
    d.line([P(0, -h), P(0, -h - 30 * s * (1 if inv < 0.5 else -1))], fill=OUTL, width=max(4, int(9 * s)))
    # shaft + J handle (always below the canopy centre in its own frame)
    d.line([P(0, 0 if inv < 0.5 else -h), P(0, 300 * s)], fill=OUTL, width=max(4, int(10 * s)))
    hx, hy = P(30 * s, 300 * s)
    d.arc([hx - 30 * s, hy - 30 * s, hx + 30 * s, hy + 30 * s], 0, 180, fill=OUTL, width=max(4, int(10 * s)))
def umb_handle(cx, cy, s=1.0, ang=0.0):
    return (cx - 300 * s * math.sin(ang), cy + 300 * s * math.cos(ang))
def paper_boat(d, x, y, s=1.0, col=(255, 255, 255), stripe=RED, bob=0.0):
    y = y + bob
    d.polygon([(x - 120 * s, y - 40 * s), (x + 120 * s, y - 40 * s), (x + 80 * s, y + 10 * s), (x - 80 * s, y + 10 * s)], fill=col, outline=OUTL)
    d.line([(x - 120 * s, y - 40 * s), (x + 120 * s, y - 40 * s), (x + 80 * s, y + 10 * s), (x - 80 * s, y + 10 * s), (x - 120 * s, y - 40 * s)], fill=OUTL, width=max(3, int(5 * s)))
    d.polygon([(x - 70 * s, y - 40 * s), (x, y - 150 * s), (x + 70 * s, y - 40 * s)], fill=col, outline=OUTL)
    d.line([(x - 70 * s, y - 40 * s), (x, y - 150 * s), (x + 70 * s, y - 40 * s)], fill=OUTL, width=max(3, int(5 * s)))
    d.line([(x - 100 * s, y - 22 * s), (x + 100 * s, y - 22 * s)], fill=stripe, width=max(3, int(9 * s)))
    d.line([(x, y - 150 * s), (x, y - 40 * s)], fill=(200, 200, 210), width=max(2, int(3 * s)))
def rain_boot(d, x, base, s=1.0, col=YEL, wob=0.0):
    x = x + wob
    d.rounded_rectangle([x - 60 * s, base - 230 * s, x + 60 * s, base - 30 * s], radius=int(18 * s), fill=col, outline=OUTL, width=max(3, int(6 * s)))
    d.rounded_rectangle([x - 60 * s, base - 60 * s, x + 110 * s, base], radius=int(26 * s), fill=col, outline=OUTL, width=max(3, int(6 * s)))
    d.rectangle([x - 62 * s, base - 16 * s, x + 112 * s, base], fill=(70, 70, 80))
    d.ellipse([x - 60 * s, base - 248 * s, x + 60 * s, base - 212 * s], fill=(60, 55, 50), outline=OUTL, width=max(3, int(5 * s)))
    d.arc([x - 40 * s, base - 200 * s, x - 10 * s, base - 120 * s], 160, 220, fill=(255, 255, 255), width=max(2, int(6 * s)))
def mud_patch(d, x, base, w=210, k=1.0):
    d.ellipse([x - w, base - 34, x + w, base + 40], fill=MUD, outline=OUTL, width=4)
    for (dx, dy, r) in ((-120, 2, 26), (-30, 12, 18), (60, -4, 30), (140, 14, 16)):
        d.ellipse([x + dx * w / 210 - r, base + dy - r * 0.5, x + dx * w / 210 + r, base + dy + r * 0.5], fill=MUD_L)
def mud_splat(d, x, base, k, t):
    """a brown mud splash crown (k 0..1)."""
    if k < 0.03: return
    for j in range(10):
        a = math.pi * (0.06 + 0.88 * j / 9); h = (180 + 90 * math.sin(j * 1.9) ** 2) * k
        x0 = x + 300 * math.cos(a) * (0.6 + 0.4 * k)
        for q in (1.0, 0.75, 0.5):
            y = base - 10 - h * q; r = (34 - 16 * q) * (0.6 + 0.4 * k)
            d.ellipse([x0 + 30 * math.cos(a) * q - r, y - r, x0 + 30 * math.cos(a) * q + r, y + r], fill=MUD if j % 2 else MUD_L, outline=OUTL, width=3)
def tiny_cloud(d, x, y, s=1.0, t=0.0, rain=1.0, grumpy=False, base=FL):
    if rain > 0.02:
        for k in range(9):
            rx = x - 110 * s + 28 * s * k; ph = (t * 2.4 + k * 0.37) % 1.0; ry = y + 40 * s + (base - y - 40 * s) * ph
            d.line([(rx, ry), (rx - 6, ry + 34)], fill=(70, 130, 220), width=6)
    for (dx, dy) in ((-5, 0), (5, 0), (0, -5), (0, 5)): LK.cloud(d, x + dx, y + dy, s, col=OUTL)
    LK.cloud(d, x, y, s, col=(140, 152, 180), face=True, t=t)
    if grumpy:
        for sx in (-1, 1): d.line([(x + sx * 20 * s, y - 26 * s), (x + sx * 50 * s, y - 18 * s)], fill=OUTL, width=max(2, int(5 * s)))
def rain_fx(d, t, amp=1.0, x0=0, x1=W, seed=1):
    if amp <= 0.02: return
    n = int(110 * amp); rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(x0, x1 + 200); sp = rnd.uniform(0.7, 1.2); ph = (t * sp * 1.3 + rnd.random()) % 1.0
        y = -60 + (H + 60) * ph; xx = x - 120 * ph
        d.line([(xx, y), (xx - 9, y + 32)], fill=(240, 248, 255), width=7); d.line([(xx, y), (xx - 9, y + 32)], fill=(110, 165, 235), width=4)
    for k in range(int(10 * amp)):
        rx = rnd.uniform(0, W); ph = (t * 1.6 + rnd.random()) % 1.0; ry = FL - 20 + rnd.uniform(-40, 120)
        r = 10 + 50 * ph; d.ellipse([rx - r, ry - r * 0.3, rx + r, ry + r * 0.3], outline=(235, 245, 255), width=3)
def stream(d, x0=0, x1=W, t=0.0):
    d.rectangle([x0, STRY - 28, x1, STRY + 28], fill=(110, 175, 240))
    d.line([(x0, STRY - 28), (x1, STRY - 28)], fill=OUTL, width=4); d.line([(x0, STRY + 28), (x1, STRY + 28)], fill=OUTL, width=4)
    for k in range(int((x1 - x0) / 160) + 2):
        xx = x0 + ((k * 160 + t * 120) % (x1 - x0 + 160)) - 80
        d.arc([xx - 40, STRY - 14, xx + 40, STRY + 14], 200, 340, fill=(230, 245, 255), width=4)
def flowers_on(d, a, k=1.0):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    d.rounded_rectangle([x - 150 * s, hy - 250 * s, x + 150 * s, hy - 150 * s], radius=int(20 * s), fill=(200, 110, 60), outline=OUTL, width=5)
    for j in range(5):
        fx, fy = x - 120 * s + 60 * s * j, hy - 300 * s - 30 * s * (j % 2)
        d.line([(fx, fy), (fx, hy - 240 * s)], fill=(60, 150, 60), width=6)
        for q in range(5):
            aa = q * 2 * math.pi / 5; d.ellipse([fx + 22 * s * math.cos(aa) - 18 * s, fy + 22 * s * math.sin(aa) - 18 * s, fx + 22 * s * math.cos(aa) + 18 * s, fy + 22 * s * math.sin(aa) + 18 * s], fill=[PINK, YEL, (255, 255, 255), PURP, RED][j], outline=OUTL, width=2)
        d.ellipse([fx - 12 * s, fy - 12 * s, fx + 12 * s, fy + 12 * s], fill=YEL if j != 1 else ORANGE, outline=OUTL, width=2)
def mud_on(d, a, k=1.0):
    """brown mud splats all over a character (k 0..1 = how muddy); the eyes stay clean."""
    if k < 0.03: return
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    spots = [(-120, -150, 44), (100, -170, 50), (0, -215, 40), (-160, 10, 34), (160, 30, 38), (-60, 110, 30), (70, 120, 34),
             (-110, 230, 54), (90, 260, 60), (0, 330, 50), (-140, 390, 46), (130, 420, 52), (-60, 480, 40), (80, 520, 44), (0, 600, 38)]
    n = int(len(spots) * k + 0.5)
    for (dx, dy, r) in spots[:n]:
        cx, cy, rr = x + dx * sc_, hy + dy * sc_, r * sc_
        d.ellipse([cx - rr - 3, cy - rr * 0.85 - 3, cx + rr + 3, cy + rr * 0.85 + 3], fill=OUTL)
        d.ellipse([cx - rr, cy - rr * 0.85, cx + rr, cy + rr * 0.85], fill=MUD)
        d.ellipse([cx - rr * 0.5, cy - rr * 0.6, cx - rr * 0.1, cy - rr * 0.3], fill=MUD_L)
    for j in range(int(5 * k)):
        dx = (-130 + 65 * j) * sc_; ph = (a.get("_t", 0.0) * 1.5 + j * 0.3) % 1.0
        d.ellipse([x + dx - 9, f - 200 * sc_ + 180 * sc_ * ph - 12, x + dx + 9, f - 200 * sc_ + 180 * sc_ * ph + 12], fill=MUD, outline=OUTL, width=2)
def drips_on(d, a, t, k=1.0):
    if k < 0.03: return
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    for j in range(7):
        dx = (-180 + 60 * j) * sc_; ph = (t * 1.8 + j * 0.37) % 1.0; y0 = hy - 120 * sc_ + 40 * (j % 3)
        y = y0 + (f - y0) * ph
        d.ellipse([x + dx - 10, y - 14, x + dx + 10, y + 14], fill=WATER, outline=OUTL, width=3)
    d.ellipse([x - 200 * sc_, f - 18, x + 200 * sc_, f + 22], fill=WATER, outline=OUTL, width=3)

def bush(d, x, base, s=1.0, wig=0.0):
    for (dx, dy, r) in ((-110, -60, 90), (0, -110, 110), (110, -60, 90), (-60, -20, 80), (70, -20, 80)):
        xx = x + (dx + wig * math.sin(dx)) * s
        d.ellipse([xx - r * s - 5, base + dy * s - r * s - 5, xx + r * s + 5, base + dy * s + r * s + 5], fill=OUTL)
    for (dx, dy, r) in ((-110, -60, 90), (0, -110, 110), (110, -60, 90), (-60, -20, 80), (70, -20, 80)):
        xx = x + (dx + wig * math.sin(dx)) * s
        d.ellipse([xx - r * s, base + dy * s - r * s, xx + r * s, base + dy * s + r * s], fill=(70, 165, 75))
    for (dx, dy) in ((-80, -100), (40, -150), (100, -60)): d.ellipse([x + dx * s - 10, base + dy * s - 10, x + dx * s + 10, base + dy * s + 10], fill=(240, 80, 90))

def make_park(sunny=False):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    if sunny:
        LK.sky(d, W, 620); d.ellipse([1560, 60, 1760, 260], fill=(255, 220, 80), outline=(255, 190, 60), width=10)
        for k in range(12):
            a = k * math.pi / 6; d.line([(1660 + 120 * math.cos(a), 160 + 120 * math.sin(a)), (1660 + 160 * math.cos(a), 160 + 160 * math.sin(a))], fill=(255, 200, 60), width=10)
        LK.cloud(d, 300, 120, 0.8); LK.cloud(d, 1050, 90, 0.6)
    else:
        LK.sky(d, W, 620, top=(150, 172, 205), bot=(212, 222, 238))
        for (x, y, s) in ((240, 110, 1.0), (800, 70, 1.2), (1400, 120, 1.0), (1800, 60, 0.9)): LK.cloud(d, x, y, s, col=(225, 230, 240))
    # distant trees + hedge
    for k in range(12):
        x = 80 + 170 * k; d.ellipse([x - 110, 430 - 30 * (k % 3), x + 110, 650], fill=(95, 160, 95) if sunny else (85, 140, 100))
    d.rectangle([0, 600, W, H], fill=(125, 200, 95) if sunny else (110, 180, 95))
    d.line([(0, 600), (W, 600)], fill=OUTL, width=3)
    # big tree on the left
    d.rectangle([40, 250, 130, FL - 70], fill=(140, 95, 60), outline=OUTL, width=6)
    for (dx, dy, r) in ((-60, 160, 130), (80, 130, 140), (10, 60, 130), (160, 220, 100)):
        d.ellipse([85 + dx - r, dy - r, 85 + dx + r, dy + r], fill=(80, 165, 80) if sunny else (70, 150, 80), outline=OUTL, width=5)
    # bench
    d.rectangle([420, FL - 230, 700, FL - 200], fill=(170, 110, 70), outline=OUTL, width=5)
    d.rectangle([420, FL - 180, 700, FL - 150], fill=(170, 110, 70), outline=OUTL, width=5)
    for x in (440, 680): d.rectangle([x - 10, FL - 200, x + 10, FL - 80], fill=(70, 70, 80), outline=OUTL, width=3)
    # path
    d.polygon([(0, FL - 70), (W, FL - 70), (W, FL + 50), (0, FL + 50)], fill=(215, 200, 170) if sunny else (190, 180, 160))
    d.line([(0, FL - 70), (W, FL - 70)], fill=OUTL, width=4)
    # the hill (right) + lamp post on it
    hill = [(HILL0 - 60, FL + 50)] + [(x, ground(x) + 40 - 30 * math.exp(-((x - HILL0) / 60) ** 2)) for x in range(HILL0 - 40, W + 41, 40)] + [(W + 40, H), (HILL0 - 60, H)]
    d.polygon(hill, fill=(120, 195, 90) if sunny else (105, 175, 85))
    d.line([(x, ground(x) + 40) for x in range(HILL0, W + 41, 40)], fill=OUTL, width=5)
    for (fx, fy) in ((1620, 0), (1760, 0), (1880, 0)):
        gy = ground(fx) + 30
        for q in range(5): a = q * 2 * math.pi / 5; d.ellipse([fx + 12 * math.cos(a) - 9, gy - 20 + 12 * math.sin(a) - 9, fx + 12 * math.cos(a) + 9, gy - 20 + 12 * math.sin(a) + 9], fill=(255, 255, 255))
        d.ellipse([fx - 7, gy - 27, fx + 7, gy - 13], fill=YEL)
    lx = 1750; lb = ground(lx)
    d.rectangle([lx - 10, 300, lx + 10, lb - 10], fill=(60, 70, 90), outline=OUTL, width=3)
    d.rounded_rectangle([lx - 36, 250, lx + 36, 320], radius=14, fill=(255, 240, 170) if not sunny else (240, 240, 230), outline=OUTL, width=5)
    mud_patch(d, MUDX, FL + 10)
    stream(d, 0, W, 0.0)
    d.rectangle([0, STRY + 28, W, H], fill=(125, 200, 95) if sunny else (110, 180, 95))
    d.line([(0, STRY + 28), (W, STRY + 28)], fill=OUTL, width=4)
    return img
PARK = make_park(False)
SUNPARK = make_park(True)
def make_path_tile(i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    LK.sky(d, W, 620, top=(150, 172, 205), bot=(212, 222, 238)); LK.cloud(d, 400 + 600 * (i % 2), 110, 0.9, col=(225, 230, 240))
    for k in range(12):
        x = 80 + 170 * k + 40 * (i % 2); d.ellipse([x - 110, 430 - 30 * ((k + i) % 3), x + 110, 650], fill=(85, 140, 100))
    d.rectangle([0, 600, W, H], fill=(110, 180, 95)); d.line([(0, 600), (W, 600)], fill=OUTL, width=3)
    for k in range(3):
        x = 300 + 640 * k + 120 * (i % 2)
        if k % 2 == 0:
            d.rectangle([x - 10, 300, x + 10, FL - 80], fill=(60, 70, 90), outline=OUTL, width=3)
            d.rounded_rectangle([x - 36, 250, x + 36, 320], radius=14, fill=(255, 240, 170), outline=OUTL, width=5)
        else:
            d.rectangle([x - 40, 280, x + 40, FL - 80], fill=(140, 95, 60), outline=OUTL, width=5)
            for (dx, dy, r) in ((-70, 250, 110), (70, 240, 110), (0, 170, 120)): d.ellipse([x + dx - r, dy - r, x + dx + r, dy + r], fill=(70, 150, 80), outline=OUTL, width=5)
    d.polygon([(0, FL - 70), (W, FL - 70), (W, FL + 50), (0, FL + 50)], fill=(190, 180, 160)); d.line([(0, FL - 70), (W, FL - 70)], fill=OUTL, width=4)
    stream(d, 0, W, 0.0)
    d.rectangle([0, STRY + 28, W, H], fill=(110, 180, 95)); d.line([(0, STRY + 28), (W, STRY + 28)], fill=OUTL, width=4)
    return img
_TILES = {}
def strip_bg(scroll):
    i0 = int(scroll // W); off = scroll - i0 * W
    for i in (i0 % 4, (i0 + 1) % 4):
        if i not in _TILES: _TILES[i] = make_path_tile(i)
    img = Image.new("RGB", (W, H)); img.paste(_TILES[i0 % 4], (int(-off), 0)); img.paste(_TILES[(i0 + 1) % 4], (int(W - off), 0))
    return img

# ---------------- audio ----------------
def ding(mix, st, amp=0.1): mix.chime(st, (2093.0, 2637.0), amp)
def drip(mix, st, amp=0.08): mix.add(st, S.whistle_slide(1400, 900, 0.08, amp))
def rain_bed(mix, T, dur, amp=0.025):
    for k in range(int(dur / 0.5)): mix.add(T + 0.5 * k, S.whoosh(0.6, amp, False, seed=60 + k % 9))
def squish(mix, st, amp=0.2): mix.add(st, S.whistle_slide(220, 120, 0.25, amp * 0.5)); mix.thud(st, amp * 0.6)
def splat(mix, st, amp=0.3): mix.thud(st, amp); mix.add(st, S.whoosh(0.5, amp * 0.8, False, seed=33)); mix.add(st + 0.05, S.whistle_slide(500, 150, 0.3, amp * 0.3))
def splash(mix, st, amp=0.25): LK.splash(mix, st, amp)
def build_audio(path): return LK.build_audio(sys.modules[__name__], path)

A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112); chimes(mix, T + 0.3); rain_bed(mix, T, 12)
    for k in range(6): drip(mix, T + 3.6 + 0.25 * k, 0.05)
    mix.add(T + 10.0, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 104)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
MEET_POP = 4.4
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + MEET_POP, "sneaky", 0.3, 104); rain_bed(mix, T, 4, 0.02)
    sniffs(mix, T + 2.6, 0.12, 3); mix.add(T + 1.6, S.whoosh(0.4, 0.08, True, seed=4))
    mix.pop(T + MEET_POP, 0.5); sniff(mix, T + MEET_POP + 0.5, 0.3); chimes(mix, T + MEET_POP + 1.6, 0.12)
    ST.bed(mix, T + MEET_POP + 1.0, T + 17, "happy", 0.34, 112)
    oink(mix, T + 9.2, 0.12); mix.add(T + 14.6, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["penny"] * 2 + ["all"] * 2, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 0: [drip(mix, L["t0"] + 0.27 * k, 0.04) for k in range(4)]
        if L["li"] == 4: sniffs(mix, L["t0"] + 2.0 * 60 / BPM1, 0.08, 2)
        if L["li"] == 7: [ding(mix, L["t0"] + 0.26 * k, 0.06) for k in range(3)]
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 104)
    for k, st in enumerate(COUNT_C): LK.ding(mix, T + st, k, ("C5", "D5", "E5", "G5", "C6")); mix.pop(T + st, 0.2)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
OPEN1, GUST1, FROG1, TIP1, SOAK1 = 1.4, 3.0, 6.4, 9.0, 9.6
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + GUST1, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.2, 0.5); mix.pop(T + OPEN1, 0.4); mix.add(T + OPEN1, S.whoosh(0.3, 0.1, True, seed=8))
    mix.add(T + GUST1, S.whoosh(1.0, 0.3, False, seed=12)); mix.pop(T + GUST1 + 0.3, 0.5); mix.add(T + GUST1 + 0.3, whoa(3), 0.8, mouth="papa")
    ST.bed(mix, T + GUST1 + 0.6, T + TIP1, "sneaky", 0.3, 104)
    for k in range(10): drip(mix, T + 4.4 + 0.4 * k, 0.06)
    splash(mix, T + FROG1 + 0.4, 0.14); mix.add(T + 7.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.add(T + TIP1, S.whistle_slide(900, 300, 0.5, 0.1)); splash(mix, T + SOAK1, 0.34); mix.thud(T + SOAK1, 0.3)
    ST.bed(mix, T + SOAK1 + 1.0, T + 21, "happy", 0.3, 112); mix.add(T + 12.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
STUCK2, POP2, LAND2, SINK2, SNIFF2, FOUND2 = 1.8, 6.2, 7.0, 9.2, 11.4, 13.4
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + STUCK2, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(3): squish(mix, T + 0.8 + 0.4 * k, 0.15)
    for k in range(8): mix.tone(T + STUCK2 + 0.5 * k, 200 + 20 * (k % 2), 0.12, 0.08, "wood"); squish(mix, T + STUCK2 + 0.5 * k + 0.2, 0.1)
    mix.pop(T + POP2, 0.7); mix.add(T + POP2, whoa(4), 0.8, mouth="papa"); mix.add(T + POP2, S.whistle_slide(400, 1400, 0.6, 0.1)); splash(mix, T + LAND2, 0.3)
    ST.bed(mix, T + LAND2, T + 21, "sneaky", 0.3, 104); mix.add(T + 8.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.add(T + SINK2, S.whistle_slide(500, 150, 0.8, 0.1))
    sniff(mix, T + SNIFF2, 0.26); mix.pop(T + FOUND2, 0.6); squish(mix, T + FOUND2, 0.2); mix.boing(T + FOUND2 + 1.0, 0.4)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(4): drip(mix, T + 1.6 + 0.6 * k, 0.08)
    for k in range(3): mix.add(T + 5.6 + 0.8 * k, S.whistle_slide(1200, 500, 0.25, 0.08))
    for k in range(3): splash(mix, T + 9.6 + 0.9 * k, 0.12)
    chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
BOOTX = [950, 1300, 1650]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); mix.thud(T + 2.0, 0.3)
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.12)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12); sniffs(mix, T + 14.0, 0.1, 2)
    mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + SLIP3, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(5): squish(mix, T + UP3 + 0.4 * k, 0.08)
    mix.add(T + SLIP3, whoa(6), 0.8, mouth="papa"); mix.add(T + SLIP3, S.whistle_slide(1500, 400, SPLAT3 - SLIP3, 0.12))
    ST.bed(mix, T + SLIP3, T + SPLAT3, "chase", 0.32)
    for k in range(int((SPLAT3 - SLIP3) / 0.25)): swish(mix, T + SLIP3 + 0.25 * k, 0.08)
    splat(mix, T + SPLAT3, 0.4); mix.add(T + SPLAT3 + 0.3, S.whistle_slide(300, 120, 0.6, 0.08))
    ST.bed(mix, T + SPLAT3 + 0.6, T + 22, "happy", 0.3, 112); mix.add(T + 7.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    oink(mix, T + 9.4, 0.12); squish(mix, T + 10.4, 0.2); mix.boing(T + 11.8, 0.4)
    rain_bed(mix, T + WASH3, 5, 0.04); chimes(mix, T + 17.6, 0.12)
    for k in range(4): mix.clap(T + 19.6 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
CLD4, MOVE4A, MOVE4B, RUN4, DUMP4, AWAY4 = 1.6, 4.0, 6.0, 8.4, 11.4, 15.2
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + CLD4, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5); mix.pop(T + CLD4, 0.4)
    for k in range(int((DUMP4 - CLD4) / 0.3)): drip(mix, T + CLD4 + 0.3 * k, 0.05)
    ST.bed(mix, T + CLD4, T + DUMP4, "sneaky", 0.3, 104)
    for st in (MOVE4A, MOVE4B): mix.add(T + st, S.whoosh(0.4, 0.1, True, seed=int(st * 3)))
    mix.add(T + 7.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(int((DUMP4 - RUN4) / 0.25)): mix.tone(T + RUN4 + 0.25 * k, 300 + 30 * (k % 2), 0.08, 0.06, "wood")
    mix.riser(T + DUMP4 - 0.6, 0.6, 0.1); splash(mix, T + DUMP4, 0.36)
    ST.bed(mix, T + DUMP4 + 0.6, T + 19, "happy", 0.3, 112); mix.add(T + 13.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.add(T + AWAY4, S.whistle_slide(600, 1500, 0.6, 0.08)); chimes(mix, T + AWAY4 + 0.4, 0.1)
    for k in range(4): mix.clap(T + 17.0 + 0.3 * k, 0.2)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80); rain_bed(mix, T, 9, 0.02)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("LOOK first", 1.0, 3.0), ("SLOW steps", 3.6, 5.0), ("SHARE the umbrella", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    LK.steps_audio(mix, T, STEPS); sniffs(mix, T + 1.2, 0.08, 2); oink(mix, T + 18.6, 0.1)
CL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): CL_T += [_L["t0"], _L["t0"] + (0.5 if _L["li"] < 3 else 1.0) * _b]
ROW10 = [(520 + 110 * k, 130) for k in range(10)]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["penny"] * 2 + ["all"] * 6, chords=("G", "D", "C", "G"))
    for k, ht in enumerate(CL_T): mix.pop(ht, 0.2); mix.tone(ht, NOTE[["G5", "A5", "B5", "C6", "D6", "E6", "F#6", "G6", "A5", "B5"][k]], 0.15, 0.07, "glock"); splash(mix, ht, 0.05)
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPIN_U, SAIL_U, AWAY_U = 2.0, 3.6, 7.4
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + SAIL_U, "happy", 0.32, 112); mix.boing(T + HOPIN_U, 0.5); splash(mix, T + HOPIN_U + 0.8, 0.12)
    for k in range(int((AWAY_U - SAIL_U) / 0.4)): swish(mix, T + SAIL_U + 0.4 * k, 0.06)
    ST.bed(mix, T + AWAY_U, T + 17, "chase", 0.34); oink(mix, T + 14.0, 0.12)
EV = [("hop", 8.0), ("duck", 17.0), ("slide", 26.0), ("bump", 32.0)]
HX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36); rain_bed(mix, T, 47, 0.015)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    bu = EV[0][1] + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = EV[1][1] + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = EV[2][1] + PAPA_LAG; splash(mix, T + tu - 0.3, 0.2); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = EV[3][1] + PAPA_LAG; mix.thud(T + su, 0.3); mix.pop(T + su + 0.2, 0.4)
    sniff(mix, T + 40.0, 0.18); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T): LK.quiz_audio(mix, T)
HAT_U, CATCH_U, HOPF_U = 3.0, 6.0, 8.6
@a
def A_land(mix, T):
    ST.bed(mix, T, T + CATCH_U, "chase", 0.3)
    for k in range(int(CATCH_U / 0.4)): swish(mix, T + 0.4 * k, 0.05)
    sniff(mix, T + 0.2, 0.2); mix.pop(T + HAT_U, 0.4); splash(mix, T + CATCH_U, 0.3); mix.thud(T + CATCH_U, 0.2)
    ST.bed(mix, T + CATCH_U, T + 18, "happy", 0.3, 116)
    mix.boing(T + HOPF_U, 0.5); mix.pop(T + HOPF_U + 0.7, 0.5); chimes(mix, T + HOPF_U + 0.8, 0.14)
    mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
SUN_U, GO_U, WIN_U, CLV_U = 0.4, 4.6, 8.4, 10.6
@a
def A_final(mix, T):
    ST.bed(mix, T, T + 19, "happy", 0.34, 108); mix.chime(T + SUN_U, (1318.5, 1568.0, 2093.0, 2637.0), 0.12)
    mix.tone(T + 3.0, 660, 0.2, 0.1, "toy"); mix.tone(T + 3.8, 660, 0.2, 0.1, "toy"); mix.tone(T + GO_U, 1320, 0.4, 0.12, "toy")
    for k in range(int((WIN_U - GO_U) / 0.4)): swish(mix, T + GO_U + 0.4 * k, 0.05)
    mix.riser(T + WIN_U - 0.6, 0.6, 0.1); chimes(mix, T + WIN_U, 0.14); mix.add(T + WIN_U + 0.2, B.word_yay(), 1.0, mouth="kid")
    for k in range(3): mix.boing(T + CLV_U + 0.5 * k, 0.25)
    mix.add(T + 14.4, B.word_yay(), 1.0, mouth="kid"); mix.add(T + 17.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(14): splash(mix, T + 0.5 + k, 0.06)
    mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T): LK.party_audio(mix, T, L3, BPM3, TL.dur["party"])
@a
def A_outro(mix, T): LK.outro_audio(mix, T)

MOUTH = {}

# ---------------- scene helpers ----------------
def pn_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=False); k.update(kw); s = k.pop("s", NS)
    return sc.actor("penny", "penny", x, feet, s, **k)
def room(sc, umb=True):
    pass
def cast(sc, papa=True, kid=True, frog=True, star=True, penny=True, clover=False):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 960 + 30 * math.sin(t * 0.9), 220 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if penny: pn_at(sc, NX, FL, z=3, arm=30 + 8 * br)
    if clover: sc.actor("clover", "clover", 1700, ground(1700), CS, z=2, arm=30 + 8 * br, arm_l=-30, look=(-14, 4), mirror=False)
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def setup(sc):
    sc.mud = 0.0; sc.wet = 0.0; sc.flowers = False; sc.rain = 1.0; sc.sun = False; sc.frog_head = False
def background(sc):
    if sc.bg == "strip": return strip_bg(sc.scroll)
    return (SUNPARK if sc.sun else PARK).copy()
def post_actor(img, d, a, t, sc):
    if a["kind"] != "papa" or abs(a.get("tilt", 0.0)) > 60: return img
    a["_t"] = t
    if sc.mud > 0: mud_on(d, a, sc.mud)
    if sc.wet > 0: drips_on(d, a, t, sc.wet)
    if sc.flowers: flowers_on(d, a)
    return img
def post_fx(img, sc):
    d = ImageDraw.Draw(img); rain_fx(d, sc.t, sc.rain); return img
def bubble_adjust(who, a, hx, hy, sc):
    if who == "papa" and sc.flowers: hy -= 140
    return hx, max(150, hy)

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, penny=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    Kd.update(x=300); sc.A["frog"].update(x=440)
    if u < 3.4: Kd.update(arm=170, arm_l=-60, laugh=u > 0.8, feet=hop(u, 6, 30), look=(30, -50))
    if 3.6 < u < 6.4:
        P.update(arm=150, arm_l=-150, laugh=True, look=(0, -50))
        sc.word("PITTER-PATTER!", 960, 330, 100, BLUE, u - 3.6)
    if 6.4 < u < 9.0: Kd.update(arm=150, arm_l=-40, mouth=0.8 * abs(math.sin(u * 4)))
    if u > 9.2:
        P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
        sc.under.append(lambda img, d: [rain_boot(d, PX - 60 + 120 * j, FL + 20, 0.4, YEL) for j in range(2)])
    if u > 5.0: sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 4)) * 60)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 620, "A Rainy Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc): cast(sc, penny=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_icon(d, k, cx, cy):
    if k == 0: rain_boot(d, cx - 20, cy + 50, 0.38, YEL)
    elif k == 1: umbrella(d, cx, cy - 6, 0.22)
    elif k == 2: paper_boat(d, cx, cy + 30, 0.4)
    elif k == 3: d.ellipse([cx - 50, cy, cx + 50, cy + 34], fill=WATER, outline=OUTL, width=4); [d.line([(cx - 30 + 30 * j, cy - 40), (cx - 34 + 30 * j, cy - 20)], fill=(70, 130, 220), width=5) for j in range(3)]
    else: paper_boat(d, cx - 18, cy + 20, 0.28, stripe=BLUE); paper_boat(d, cx + 22, cy + 34, 0.28, stripe=RED)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, penny=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: LK.plan_card(d, 1240, 330, 1000, 330, step, u, ["BOOTS", "UMBRELLA", "BOATS", "PUDDLE", "BOAT RACE!"], plan_icon))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=260); sc.A["frog"].update(x=420)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1240, 600), "= BOAT RACE!", 80, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

BUSHX = 1350
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, penny=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    Kd.update(x=200, look=(40, 0)); P.update(x=700, look=(40, 0)); sc.A["frog"].update(x=340)
    wig = 10 * math.sin(t * 25) if 1.6 < u < MEET_POP else 0.0
    if u < 2.2: P.update(arm=95, arm_l=-95, brows=1, look=(-30, 0))
    if u < MEET_POP:
        sc.mid.append(lambda img, d: bush(d, BUSHX, FL + 10, 1.0, wig))
        if 2.4 < u: sc.word("SNIFF... SNIFF...", BUSHX, 560, 80, PNC, u - 2.4)
        if u > 2.2: Kd.update(arm=150, arm_l=-40, brows=1)
    else:
        q = u - MEET_POP
        sc.back.append(lambda img, d: bush(d, BUSHX + 160, FL + 10, 1.0, 0.0))
        jump = FL - 260 * math.sin(math.pi * clamp(q / 0.7)) if q < 0.7 else FL
        sx = BUSHX + (1260 - BUSHX) * ease(clamp(q / 0.7))
        hold = q < 8.0
        pn_at(sc, sx, jump, z=7, sniff=1.0 if 0.6 < q < 2.6 else 0.0, arm=170 if q < 3.6 else 95, arm_l=-170 if q < 3.6 else -40,
              laugh=0.6 < q < 3.6 and not (0.6 < q < 2.6), noshadow=q < 0.7)
        if hold:
            ux, uy = sx + 30, jump - 600
            sc.over.append(lambda img, d: umbrella(d, ux, uy, 0.5, 0.15, 0.0, UMB, 0.0, 1.0))
        if 0.6 < q < 2.6: sc.word("FOUND IT!", 860, 220, 120, PNC, q - 0.6); sc.over.append(lambda img, d: LK.found_burst(d, sx - 160, jump - 460, clamp((q - 0.6) / 0.8)))
        if 3.6 < u < 8.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 26))
        if 6.0 < u < 9.0: P.update(arm=150, arm_l=-150, laugh=True)
        if 10.6 < u < 13.0: sc.A["penny"].update(sniff=0.8)
        if u > 13.4: Kd.update(laugh=True, arm=150, arm_l=-40); sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 5)) * 60)
        if u > 8.4: sc.over.append(lambda img, d: umbrella(d, P["x"] + 40, B.head_y(PS, FL) - 430, 0.7, 0.0, 0.0, UMB, 0.0, 0.3) if False else None)

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 300), ("papa", 760)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    C = sc.A["penny"]; C.update(x=1300 + 40 * math.sin(ph * math.pi / 4), laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    sc.A["frog"].update(x=460, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li in (4, 5): C.update(sniff=0.8, laugh=False, mouth=0.6)
    if li in (6, 7):
        px_ = sc.A["papa"]["x"]; ang = 0.3 * math.sin(ph * math.pi / 2)
        sc.over.append(lambda img, d: umbrella(d, px_ + 20, B.head_y(PS, FL) - 520, 0.75, ang))
    if li in (2, 3):
        for nm in ("kid", "papa"): sc.A[nm].update(feet=FL - abs(math.sin(ph * math.pi)) * 50)

@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); C = sc.A["penny"]
    sc.A["kid"].update(look=(30, -10), x=260); sc.A["papa"].update(look=(30, -10), x=560); sc.A["frog"].update(x=420)
    n = sum(1 for st in COUNT_C if u >= st + 0.3)
    xs = [760 + 120 * k for k in range(5)]
    def boats(img, d):
        for k, st in enumerate(COUNT_C):
            if u > st: paper_boat(d, xs[k], STRY - 120 * (1 - clamp((u - st) / 0.4)) + 6 * math.sin(t * 3 + k), 0.4 * (0.6 + 0.4 * pop(u - st, 0.3)), stripe=LK.RC[k])
    sc.over.append(boats)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), xs[k], 640, 90, LK.RC[k], u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=170, arm_l=-40, feet=hop(u - st, 6, 30))
    sc.ui.append(LK.dots_ui(n, 5, draw=lambda d, x, cy: paper_boat(d, x, cy + 22, 0.26)))
    if u > 8.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 470), "5 boats!", 100, BLUE, pop(u - 8.6, 0.3)))
    C.update(x=1560 - 0 * u)
    if 1.4 < u < 8.0: C.update(arm=150, arm_l=-40, look=(-30, 10))
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        C.update(laugh=True, arm=170, arm_l=-170)

# ---------------- TRY 1: the umbrella flips into a rain bowl -> SOGGY PAPA ----------------
U1S = 0.7
def umb1(u, px):
    """(cx, cy, ang, inv, water, open) of Papa's umbrella in try1."""
    hy = B.head_y(PS, FL); cx, cy = px + 10, hy - 170 - 300 * U1S + 40
    if u < OPEN1: return cx, cy, 0.0, 0.0, 0.0, 0.2
    if u < GUST1: return cx, cy, 0.0, 0.0, 0.0, 0.2 + 0.8 * ease(clamp((u - OPEN1) / 0.5))
    if u < GUST1 + 1.4:
        q = u - GUST1; return cx, cy, 0.35 * math.sin(q * 8) * (1 - q / 1.4), clamp(q / 0.35), 0.0, 1.0
    if u < TIP1:
        return cx, cy, 0.06 * math.sin(u * 3), 1.0, clamp((u - GUST1 - 1.4) / (TIP1 - GUST1 - 1.4)) * 0.9, 1.0
    q = clamp((u - TIP1) / 0.6); return cx, cy, -1.9 * ease(q), 1.0, 0.9 * (1 - clamp((u - TIP1 - 0.3) / 0.4)), 1.0
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["penny"]; F = sc.A["frog"]
    Kd.update(x=200); F.update(x=330); C.update(x=1300)
    badge_ui(sc, 1, "THE UMBRELLA!", BLUE, None if u < 19.0 else False)
    px = PX + (60 * math.sin((u - GUST1) * 5) * (1 - (u - GUST1) / 1.4) if GUST1 < u < GUST1 + 1.4 else 0)
    P.update(x=px, mirror=True)
    cx, cy, ang, inv, wat, op = umb1(u, px)
    if u < TIP1 + 0.6:
        P.update(arm=170, arm_l=-170 if u > GUST1 else -30, laugh=OPEN1 < u < GUST1, look=(0, -40), tilt=10 * math.sin((u - GUST1) * 8) if GUST1 < u < GUST1 + 1.4 else 0)
        if GUST1 < u < GUST1 + 1.4: P.update(feet=FL - 30 * abs(math.sin((u - GUST1) * 6)), mouth=0.9, brows=1)
        sc.over.append(lambda img, d: umbrella(d, cx, cy, U1S, ang, inv, UMB, wat, op))
    if GUST1 < u < GUST1 + 1.6:
        sc.over.append(lambda img, d: ST.whoosh_lines(d, 300, 300, 1, 4, 160))
        sc.word("WHOOSH! FLIP!", 960 + 300, 300, 110, BLUE, u - GUST1)
    if GUST1 + 1.6 < u < TIP1:
        sc.word("DRIP... DRIP...", 1300, 330, 90, BLUE, (u - GUST1 - 1.6) % 2.6)
        Kd.update(arm=150, arm_l=-40, laugh=u > 5.6)
        P.update(mouth=0.6 if u > 7.6 else None, brows=1 if u > 7.6 else 0, feet=FL + (8 * abs(math.sin(u * 7)) if u > 7.6 else 0))
        if P.get("mouth") is None: P.pop("mouth", None)
    # Froggy hops into the bowl and swims
    if FROG1 < u < TIP1 + 0.4:
        q = u - FROG1
        if q < 0.7: fx, fy = arc((330, FL + 5), (cx, cy + 40), q / 0.7, 300); F.update(x=fx, feet=fy, z=9, noshadow=True)
        else:
            F.update(x=cx + 40 * math.sin(q * 2), feet=cy + 70 + 6 * math.sin(q * 6), z=9, noshadow=True, arm=150, arm_l=-150, laugh=True)
            if u < TIP1: sc.over.append(lambda img, d: umbrella(d, cx, cy, U1S, ang, inv, UMB, wat, op))
            if q < 1.4: sc.word("SPLASH!", cx, cy - 140, 90, GREEN, q - 0.7)
    if u > TIP1:
        r = u - TIP1
        if r < 1.2:
            hy = B.head_y(PS, FL)
            sc.mid.append(lambda img, d: [d.ellipse([px - 150 + 50 * j - 26, cy + 60 + (hy - cy) * clamp(r / 0.6) - 30 + 30 * (j % 2), px - 150 + 50 * j + 26, cy + 60 + (hy - cy) * clamp(r / 0.6) + 30 + 30 * (j % 2)], fill=WATER, outline=OUTL, width=3) for j in range(7)] if r < 0.8 else None)
        if r > SOAK1 - TIP1:
            sc.wet = 1.0
            rr = r - (SOAK1 - TIP1)
            sc.under.append(lambda img, d: LK.splash_back(d, px, FL + 10, max(0.0, 1 - rr / 1.2), t, 320))
            sc.over.append(lambda img, d: LK.splash_front(d, px, FL + 10, max(0.0, 1 - rr / 1.2), t, 320))
            if rr < 1.2: sc.word("SPLOOSH!", 640, 300, 130, BLUE, rr)
            if 0.8 < rr < 4.4 and not sc.hook: sc.word("SOGGY PAPA!", 1250, 330, 120, BLUE, rr - 0.8)
            P.update(arm=95 if rr > 0.6 else 170, arm_l=-95 if rr > 0.6 else -170, blink=rr < 0.6, mouth=0.7 if 0.6 < rr < 3.0 else None, laugh=rr > 6.0, brows=0)
            if P.get("mouth") is None: P.pop("mouth", None)
            fy = B.head_y(PS, FL) - 240
            F.update(x=px, feet=fy - 10 * abs(math.sin(rr * 5)), z=9, noshadow=True, arm=150, arm_l=-150, laugh=True)
            if rr > 0.8: cheer(sc, "kid", u) if rr < 5 else Kd.update(laugh=True, arm=170, arm_l=-170)
            if rr > 1.0: C.update(laugh=True)
            uu = rr
        elif r < SOAK1 - TIP1:
            sc.over.append(lambda img, d: umbrella(d, cx, cy, U1S, ang, inv, UMB, wat, op))

# ---------------- TRY 2: the boot stuck in the mud -> STUCK PAPA, Penny sniffs the boot out ----------------
def boot2(u):
    """(x, base, visible-height 0..1) of Papa's yellow rain boot."""
    if u < POP2: return MUDX - 40, FL + 10, 1.0
    if u < SINK2: return MUDX - 40, FL + 10, 1.0
    if u < FOUND2: return MUDX - 40, FL + 10, max(0.0, 1 - (u - SINK2) / 0.8)
    q = u - FOUND2
    if q < 0.8:
        x, y = arc((MUDX - 40, FL + 10), (1180, FL - 300), q / 0.8, 200); return x, y, 1.0
    return 1180, FL - 300 + 8 * math.sin(q * 4), 1.0
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["penny"]; F = sc.A["frog"]
    Kd.update(x=200); F.update(x=330); C.update(x=1560, mirror=False)
    badge_ui(sc, 2, "THE MUD!", ORANGE, None if u < 19.0 else False)
    bx, bb, bv = boot2(u)
    if bv > 0.02:
        def bt(img, d):
            if u < FOUND2:
                L = Image.new("RGBA", (400, 400), (0, 0, 0, 0)); dl = ImageDraw.Draw(L)
                rain_boot(dl, 180, 360, 0.75, YEL, 6 * math.sin(u * 20) if STUCK2 < u < POP2 else 0.0)
                cut = int(360 - 220 * bv * 0.75 - 8)
                L = L.crop((0, max(0, cut), 400, 400)); img.paste(L, (int(bx - 180), int(bb - 360 + max(0, cut))), L)
                mud_patch(d, MUDX, FL + 10, 210) if False else None
            else: rain_boot(d, bx, bb, 0.75, YEL)
        sc.mid.append(bt)
    if u < STUCK2:
        P.update(x=PX + (MUDX - 20 - PX) * ease(clamp(u / 1.4)), run=0.6 if u < 1.4 else 0.0, laugh=True)
        if u > 0.8: sc.word("SQUISH!", MUDX, 560, 90, ORANGE, u - 0.8)
    elif u < POP2:
        r = u - STUCK2; lean = -12 - 10 * abs(math.sin(r * 3))
        P.update(x=MUDX - 20 - 30 * abs(math.sin(r * 3)), tilt=lean, arm=120, arm_l=-120, mouth=0.9, brows=1, look=(0, 30))
        sc.word("PULL! PULL!", 1560, 250, 110, ORANGE, r % 1.4)
        if r > 1.0 and not sc.hook: sc.word("STUCK PAPA!", 1450, 440, 100, RED, r - 1.0) if r < 3.6 else None
        if r > 1.6: Kd.update(arm=150, arm_l=-150, mouth=0.8 * abs(math.sin(u * 4)))
        C.update(look=(-30, 10))
    else:
        r = u - POP2
        if r < LAND2 - POP2: x_, y_ = arc((MUDX - 20, FL), (520, FL), r / (LAND2 - POP2), 360); P.update(x=x_, feet=y_, tilt=-30 * math.sin(math.pi * r / 0.8), noshadow=True, arm=170, arm_l=-170, mouth=0.9)
        else:
            rr = u - LAND2; P.update(x=520, feet=FL, arm=95 if rr > 1 else 170, arm_l=-95 if rr > 1 else -170, laugh=rr > 7.4, mouth=0.6 if 1.0 < rr < 3.0 else None, look=(30, 10))
            if P.get("mouth") is None: P.pop("mouth", None)
            sc.wet = 1.0 if rr < 6 else max(0.0, 1 - (rr - 6) / 2)
            sc.under.append(lambda img, d: LK.splash_back(d, 520, FL + 10, max(0.0, 1 - rr / 1.0), t, 300))
            sc.over.append(lambda img, d: LK.splash_front(d, 520, FL + 10, max(0.0, 1 - rr / 1.0), t, 300))
            if rr < 1.2: sc.word("SPLASH!", 520, 300, 120, BLUE, rr)
        if r < 1.0: sc.word("POP!", MUDX, 400, 150, GREEN, r)
        if u > LAND2 + 0.6: cheer(sc, "kid", u) if u < LAND2 + 3 else Kd.update(laugh=u > 14.6, arm=150 if u > 14.6 else 40, arm_l=-150 if u > 14.6 else -30)
        if SINK2 < u < SINK2 + 1.6: sc.word("GLUG... GLUG...", MUDX, 560, 90, ORANGE, u - SINK2)
        if SINK2 + 0.8 < u < SNIFF2: P.update(brows=2, look=(40, 20))
        if SNIFF2 - 0.6 < u:
            q = u - SNIFF2
            C.update(x=1560 - (1560 - 1460) * ease(clamp((q + 0.6) / 0.6)), mirror=False, sniff=1.0 if q < FOUND2 - SNIFF2 else 0.0, laugh=q > FOUND2 - SNIFF2 + 0.4,
                     arm=170 if q > FOUND2 - SNIFF2 else 30, arm_l=-170 if q > FOUND2 - SNIFF2 else -30)
            if 0 < q < FOUND2 - SNIFF2:
                nx_, ny_ = S.penny_nose(C["x"], C["feet"], NS)
                sc.over.append(lambda img, d: LK.scent_trail(d, MUDX - 20, FL - 20, nx_ - 60, ny_, clamp(q / 1.0), t))
                sc.word("SNIFF! SNIFF!", 900, 300, 100, PNC, q)
            if FOUND2 < u < FOUND2 + 1.8: sc.word("FOUND IT!", 1250, 260, 120, PNC, u - FOUND2); sc.over.append(lambda img, d: LK.found_burst(d, MUDX - 40, FL - 120, clamp((u - FOUND2) / 0.8)))
        if u > FOUND2 + 1.0:
            q = u - FOUND2 - 1.0
            F.update(x=bx + 20, feet=bb - 160 - 40 * pop(q, 0.3) - 8 * abs(math.sin(q * 5)), z=9, noshadow=True, arm=150, arm_l=-150, laugh=True)
            if q < 1.4: sc.word("BOING!", bx + 200, bb - 400, 100, GREEN, q)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "DRIP!", 170, BLUE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "DROP!", 170, PURP, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "SPLASH!", 180, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, PNC, y=300))
    for nm in ("kid", "papa", "penny"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: op = (u * 1.25) % 1 < 0.5; a_.update(arm=170 if op else 95, arm_l=-170 if op else -95, mouth=0.8)
        if 5.4 < u < 8.4: a_.update(arm=40, arm_l=-40, feet=FL + 20 * abs(math.sin(u * 4)), laugh=True)
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, feet=hop(u, 6, 40), laugh=True)
    if 9.4 < u < 13.4:
        for x in (BX, PX, NX): sc.over.append(lambda img, d, x=x: LK.splash_front(d, x, FL + 10, 0.4 + 0.2 * abs(math.sin(u * 6)), t, 200))

@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; C = sc.A["penny"]
    sc.A["papa"].update(x=560, look=(40, -20)); C.update(x=760, look=(30, 10), mirror=True); sc.A["kid"].update(x=200, look=(40, -20))
    wig = 10.4 < u < 11.0; lift = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0; sh = 4.0 < u < 7.0
    def boots_(img, d):
        for i, x in enumerate(BOOTX):
            xx = x + (90 * math.sin(u * 5 + i * 2.1) if sh else 0); yy = FL + 10 - (12 * abs(math.sin(t * 20)) if (wig and i == 0) else 0) - (260 * lift if i == 1 else 0)
            rain_boot(d, xx, yy, 1.05, [YEL, RED, (70, 150, 235)][i])
    sc.over.append(boots_)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (BOOTX[1], FL - 200), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=BOOTX[1] + 20, feet=FL - 20 - 60 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=0, noshadow=True)
        sc.word("SURPRISE!", BOOTX[1], 380, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, BOOTX[1], 600, u - 11.6, 26, seed=4))
    if sh: sc.word("SHUFFLE, SHUFFLE!", 1250, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (820, 140), "Which boot is Froggy in?", 90, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, BOOTX[i], 640, 90, [ORANGE, RED, BLUE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", BOOTX[0], 560, 90, PINK, u - 10.4)
    if u > 13.6: C.update(sniff=0.8 if u < 15.0 else 0.0, laugh=u > 15.0)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: slip down the wet hill into the mud -> MUD PAPA (hook) ----------------
TOPX = 1700
def papa3(u):
    """(x, feet, tilt) of Papa in try3."""
    if u < UP3: return 900, FL, 0.0
    if u < SLIP3 - 0.4:
        q = ease(clamp((u - UP3) / (SLIP3 - 0.4 - UP3))); x = 900 + (TOPX - 900) * q; return x, ground(x), 0.0
    if u < SLIP3: return TOPX, ground(TOPX), 0.0
    if u < FOOT3:
        q = clamp((u - SLIP3) / (FOOT3 - SLIP3)) ** 1.4; x = TOPX + (HILL0 - TOPX) * q; return x, ground(x), -22 * min(1, (u - SLIP3) / 0.3)
    if u < SPLAT3:
        q = clamp((u - FOOT3) / (SPLAT3 - FOOT3)); x = HILL0 + (MUDX - HILL0) * ease(q); return x, FL, -22 * (1 - q)
    return MUDX, FL + 20, 0.0
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["penny"]; F = sc.A["frog"]
    F.update(x=330); Kd.update(x=200); C.update(x=760, mirror=True)
    badge_ui(sc, 3, "THE HILL!", GREEN, None if u < 20.0 else False)
    x, f, tl = papa3(u)
    sliding = SLIP3 < u < SPLAT3
    P.update(x=x, feet=f, tilt=tl, mirror=u < SLIP3 - 0.4 and u > UP3, noshadow=sliding, z=5)
    if u < SLIP3: P.update(laugh=True, run=0.7 if UP3 < u < SLIP3 - 0.4 else 0.0, arm=150 if u > SLIP3 - 0.4 else 40, arm_l=-150 if u > SLIP3 - 0.4 else -40)
    elif u < SPLAT3:
        P.update(arm=170, arm_l=-170, mouth=0.9, brows=1)
        sc.under.append(lambda img, d: [d.ellipse([x + 120 + 60 * j + 20 * math.sin(t * 9 + j) - 16, f - 40 - 70 * ((t * 3 + j * 0.3) % 1) - 14, x + 120 + 60 * j + 20 * math.sin(t * 9 + j) + 16, f - 40 - 70 * ((t * 3 + j * 0.3) % 1) + 14], fill=MUD, outline=OUTL, width=3) for j in range(5)])
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x + 260, f - 200, 1, 3, 120))
        if not sc.hook: sc.word("WHEEE!", 1500, 330, 120, GREEN, u - SLIP3)
        sc.mud = clamp((u - FOOT3) / (SPLAT3 - FOOT3)) * 0.4
    else:
        r = u - SPLAT3
        sc.mud = 1.0 if u < WASH3 else max(0.0, 1 - (u - WASH3) / 4.0)
        k = max(0.0, 1 - r / 1.2)
        sc.over.append(lambda img, d: mud_splat(d, MUDX, FL + 10, k, t))
        P.update(blink=r < 0.5, mouth=0.8 if 0.5 < r < 2.4 else None, laugh=r > 2.4, arm=95 if r < 2.4 else 150, arm_l=-95 if r < 2.4 else -150)
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 1.2: sc.word("SPLAT!", MUDX, 300, 150, ORANGE, r); sc.shake = 6 * max(0.0, 1 - r)
        if 1.0 < r < 4.4 and not sc.hook: sc.word("MUD PAPA!", 640, 330, 120, ORANGE, r - 1.0)
        if r > 1.4: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if 4.4 < u < 11.0:
            q = u - 9.0
            if u < 9.0: C.update(laugh=True)
            else:
                cx_ = 760 + (MUDX + 230 - 760) * ease(clamp(q / 0.8)); jy = FL - 220 * math.sin(math.pi * clamp(q / 0.8)) if q < 0.8 else FL
                C.update(x=cx_, feet=jy, laugh=q > 0.8, arm=170, arm_l=-170, noshadow=q < 0.8)
                if 0.8 < q < 2.0: sc.word("OINK! SPLAT!", 1640, 430, 90, PNC, q - 0.8); sc.over.append(lambda img, d: mud_splat(d, MUDX + 230, FL + 10, max(0.0, 1 - (q - 0.8) / 0.8) * 0.6, t))
        elif u >= 11.0: C.update(x=MUDX + 230, laugh=True, arm=150 + 20 * math.sin(u * 6), arm_l=-150)
        if u > 11.6:
            q = u - 11.6
            F.update(x=MUDX + (330 - MUDX) * 0 , feet=B.head_y(PS, FL + 20) - 240 - 10 * abs(math.sin(q * 5)), z=9, noshadow=True, arm=150, arm_l=-150, laugh=True) if q > 0.7 else None
            if q <= 0.7: fx, fy = arc((330, FL + 5), (MUDX, B.head_y(PS, FL + 20) - 240), q / 0.7, 300); F.update(x=fx, feet=fy, z=9, noshadow=True)
            else: F.update(x=MUDX)
        if u > WASH3:
            sc.rain = 1.8
            if u < WASH3 + 4.0: sc.word("WASH, WASH!", 1300, 300, 100, BLUE, u - WASH3)
        if u > 17.6: P.update(laugh=True, arm=170, arm_l=-170)
        if u > 17.6 and u < 19.4: sc.word("CLEAN PAPA!", 1350, 330, 110, GREEN, u - 17.6)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 180))

# ---------------- TRY 4: a tiny cloud rains only on Papa -> CLOUD PAPA ----------------
def papa4x(u):
    if u < MOVE4A: return PX
    if u < MOVE4B: return PX + (480 - PX) * ease(clamp((u - MOVE4A) / 1.0))
    if u < RUN4: return 480 + (1080 - 480) * ease(clamp((u - MOVE4B) / 1.2))
    if u < DUMP4: return 780 + 300 * math.sin((u - RUN4) * 2.4)
    return 780 + 300 * math.sin((DUMP4 - RUN4) * 2.4)
def cloud4x(u):
    lag = 0.7 if u < RUN4 else 0.35
    return papa4x(max(0.0, u - lag))
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["penny"]; F = sc.A["frog"]
    Kd.update(x=200); F.update(x=330); C.update(x=1400)
    sc.rain = 0.25
    badge_ui(sc, 4, "THE BOATS!", PURP, None if u < 17.0 else False)
    px = papa4x(u); P.update(x=px, mirror=px >= cloud4x(u) - 5 if u > MOVE4A else True, run=0.8 if MOVE4A < u < DUMP4 else 0.0)
    hy = B.head_y(PS, FL)
    if CLD4 < u < AWAY4 + 2.0:
        cx_ = cloud4x(u); cy_ = hy - 260 - 30 * (1 - pop(u - CLD4, 0.4))
        if u > AWAY4: cx_ += 300 * (u - AWAY4); cy_ -= 260 * (u - AWAY4)
        big = DUMP4 < u < DUMP4 + 1.0
        rn = 0.0 if u > AWAY4 else 1.0
        sc.over.append(lambda img, d: tiny_cloud(d, cx_, cy_, 1.2 * pop(u - CLD4, 0.4) * (1.25 if big else 1.0), t, rn, grumpy=u < DUMP4 + 1.0 and u > RUN4, base=FL))
        if u < AWAY4: sc.wet = clamp((u - CLD4) / 2.0)
        else: sc.wet = max(0.0, 1 - (u - AWAY4) / 2.0)
    if u < CLD4: P.update(arm=95, arm_l=-60, laugh=True)
    sc.over.append(lambda img, d: paper_boat(d, px + 150, hy + 330, 0.35, stripe=BLUE) if u < MOVE4A else None)
    if CLD4 < u < MOVE4A:
        P.update(look=(0, -50), brows=1, mouth=0.5)
        sc.word("DRIP... DRIP...", 1250, 330, 90, BLUE, u - CLD4)
    if MOVE4A < u < DUMP4:
        P.update(brows=1, mouth=0.8, arm=150, arm_l=-150)
        sc.word("IT FOLLOWS PAPA!", 1250, 330 if u < RUN4 else 220, 100, PURP, u - MOVE4A) if u < RUN4 + 1.0 else None
        if u > 5.0: cheer(sc, "kid", u)
    if DUMP4 < u < AWAY4:
        r = u - DUMP4
        sc.under.append(lambda img, d: LK.splash_back(d, px, FL + 10, max(0.0, 1 - r / 1.4), t, 300))
        sc.over.append(lambda img, d: LK.splash_front(d, px, FL + 10, max(0.0, 1 - r / 1.4), t, 300))
        if r < 1.2: sc.word("SPLOOSH!", 960, 260, 130, BLUE, r)
        if 1.0 < r < 3.6: sc.word("CLOUD PAPA!", 1300, 420, 110, PURP, r - 1.0)
        P.update(blink=r < 0.6, arm=95, arm_l=-95, mouth=0.7 if r > 0.6 else None, run=0.0)
        if P.get("mouth") is None: P.pop("mouth", None)
        C.update(laugh=True)
        if r > 2.2:
            q = r - 2.2; kx = 200 + (px - 260 - 200) * ease(clamp(q / 0.8))
            Kd.update(x=kx, run=0.8 if q < 0.8 else 0.0, arm=170, arm_l=-60)
            sc.over.append(lambda img, d: umbrella(d, kx + 120, hy - 300, 0.62, 0.35))
    if u > AWAY4:
        r = u - AWAY4; kx = px - 260
        Kd.update(x=kx, arm=170 if r < 1.6 else 150, arm_l=-60 if r < 1.6 else -150, laugh=True)
        if r < 1.6: sc.over.append(lambda img, d: umbrella(d, kx + 120, hy - 300, 0.62, 0.35))
        if r < 2.0: sc.word("BYE-BYE, CLOUD!", 1250, 200, 100, BLUE, r)
        P.update(laugh=True, arm=150, arm_l=-150)
        C.update(laugh=True, arm=170, arm_l=-170)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); sc.rain = 1.3
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760, feet=FL)
    sc.A["penny"].update(x=1300, look=(-10, 20), brows=2, mirror=False)
    sc.A["kid"].update(brows=2, look=(20, 10), x=420, arm=120, arm_l=-30); sc.A["frog"].update(x=260)
    sc.wet = 0.6

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); C = sc.A["penny"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    C.update(x=1300, arm=150, arm_l=-40, look=(-10, 10)); P.update(look=(30, 10), x=700)
    sc.rain = 0.7
    sc.ui.append(LK.steps_ui(u, STEPS))
    if 1.0 < u < 3.6: sc.word("LOOK!", 1000, 330, 90, BLUE, u - 1.0); C.update(look=(-40, -10), sniff=0.6)
    elif 3.6 <= u < 5.4: sc.word("SLOW!", 1000, 330, 90, ORANGE, u - 3.6); C.update(feet=FL - 20 * abs(math.sin(u * 2)))
    elif 5.4 <= u < 7.4:
        sc.word("SHARE!", 1000, 330, 90, GREEN, u - 5.4)
        sc.over.append(lambda img, d: umbrella(d, 1000, 470, 0.7))
    elif 7.4 <= u < 10.6: C.update(laugh=True, arm=170, arm_l=-170)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: C.update(laugh=True, feet=FL - 40 * abs(math.sin(u * 5)))

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    sc.rain = 0.6
    L = K.line_at(L2, t); n = sum(1 for x in CL_T if t >= x)
    def row(img, d):
        d.rounded_rectangle([440, 40, 1560, 200], radius=40, fill=(255, 255, 255), outline=OUTL, width=6)
        for k in range(10):
            x, y = ROW10[k]
            if k < n:
                q = pop(t - CL_T[k], 0.3); r = 30 * (0.6 + 0.4 * q)
                d.polygon([(x, y - 1.6 * r), (x + r, y), (x - r, y)], fill=WATER, outline=OUTL); d.ellipse([x - r, y - r, x + r, y + r], fill=WATER, outline=OUTL, width=4)
                d.polygon([(x - r + 5, y - 2), (x, y - 1.6 * r + 6), (x + r - 5, y - 2)], fill=WATER)
                d.ellipse([x - r * 0.5, y - r * 0.5, x - r * 0.1, y - r * 0.1], fill=(230, 245, 255))
            else: d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(215, 225, 240))
    sc.ui.append(row)
    jump = any(ht < t < ht + 0.45 for ht in CL_T)
    for nm, x in (("kid", 300), ("papa", 760)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * (60 if jump else 16))
    sc.A["penny"].update(x=1300, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi + 1)) * (60 if jump else 20))
    sc.A["frog"].update(x=460, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(CL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), ROW10[k][0], 280, 90, [RED, BLUE, ORANGE, GREEN, PURP][k % 5], t - ht)
        if ht < t < ht + 0.6:
            for x in (300, 760, 1300): sc.over.append(lambda img, d, x=x, q=t - ht: LK.splash_front(d, x, FL + 10, 0.35 * (1 - q / 0.6), t, 180))
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy sails away in Papa's paper boat ----------------
BOATX0 = 1000
def boat_x(u):
    if u < SAIL_U: return BOATX0
    return BOATX0 + 120 * (u - SAIL_U) + 110 * (u - SAIL_U) ** 2
@v
def V_twist(sc):
    u, t = sc.u, sc.t; bxx = boat_x(u)
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; C = sc.A["penny"]
    sc.rain = 0.6
    P.update(x=760); Kd.update(x=420); C.update(x=1560, mirror=False); F.update(x=900)
    if bxx < W + 300: sc.over.append(lambda img, d: paper_boat(d, bxx, STRY + 4, 0.8, stripe=RED, bob=6 * math.sin(t * 4)))
    if u < 1.6:
        Kd.update(arm=95, arm_l=-40, look=(30, 30), x=760 + 180 * 0)
        Kd.update(x=420)
    top = STRY - 30
    if u < HOPIN_U: cheer(sc, "kid", u)
    elif u < HOPIN_U + 0.8: fx, fy = arc((900, FL + 5), (BOATX0, top), (u - HOPIN_U) / 0.8, 320); F.update(x=fx, feet=fy, z=9, noshadow=True)
    elif bxx < W + 200: F.update(x=bxx, feet=top + 6 * math.sin(t * 4), z=9, noshadow=True, arm=150, arm_l=-150, laugh=True, s=0.42)
    else: F.update(nodraw=True)
    if SAIL_U < u < AWAY_U: sc.word("SAIL AWAY!", 1100, 330, 110, BLUE, u - SAIL_U)
    if AWAY_U - 1.4 < u < AWAY_U + 0.8: sc.word("WHEEE!", 1500, 450, 110, GREEN, u - AWAY_U + 1.4)
    if u > SAIL_U: P.update(arm=170, arm_l=-60, look=(40, 0), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, 0), laugh=False)
    if 11.6 < u < 14.0: C.update(laugh=True, sniff=0.6)
    if 13.8 < u < 14.8: C.update(mouth=0.8)
    if u > 14.0:
        P.update(x=760 + 1400 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=420 + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=960 + 1000 * ease(clamp((u - 15.4) / 2.0)))
        C.update(x=1560 + 700 * ease(clamp((u - 14.6) / 1.4)), run=1.0, mirror=True)

# ---------------- chase along the park path ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def boat_ahead(sc, x, u, t):
    sc.over.append(lambda img, d: paper_boat(d, x, STRY + 4, 0.8, stripe=RED, bob=6 * math.sin(t * 4)))
    sc.actor("frog", "frog", x, STRY - 30 + 6 * math.sin(t * 4), 0.42, z=9, noshadow=True, arm=150, arm_l=-150, laugh=True)
def bench_obs(d, x):
    d.rectangle([x - 200, FL - 200, x + 200, FL - 160], fill=(170, 110, 70), outline=OUTL, width=6)
    d.rectangle([x - 200, FL - 290, x + 200, FL - 250], fill=(170, 110, 70), outline=OUTL, width=6)
    for xx in (x - 170, x + 170): d.rectangle([xx - 12, FL - 290, xx + 12, FL], fill=(70, 70, 80), outline=OUTL, width=4)
def branch(d, x):
    d.rectangle([x + 200, 0, x + 290, FL - 70], fill=(140, 95, 60), outline=OUTL, width=6)
    d.polygon([(x + 220, FL - 640), (x - 420, FL - 470), (x - 430, FL - 430), (x + 220, FL - 580)], fill=(140, 95, 60), outline=OUTL)
    for k in range(6):
        lx = x - 380 + 110 * k; d.ellipse([lx - 70, FL - 560 - 30 * (k % 2), lx + 70, FL - 440 - 30 * (k % 2)], fill=(70, 150, 80), outline=OUTL, width=4)
def puddle(d, x):
    d.ellipse([x - 330, FL - 18, x + 330, FL + 34], fill=WATER, outline=OUTL, width=4)
    d.ellipse([x - 200, FL - 6, x - 40, FL + 10], fill=(200, 235, 255))
def flower_bed(d, x):
    d.rounded_rectangle([x - 240, FL - 120, x + 240, FL], radius=20, fill=(200, 110, 60), outline=OUTL, width=6)
    for k in range(8):
        fx, fy = x - 210 + 60 * k, FL - 170 - 30 * (k % 2)
        d.line([(fx, fy), (fx, FL - 110)], fill=(60, 150, 60), width=6)
        d.ellipse([fx - 26, fy - 26, fx + 26, fy + 26], fill=[PINK, YEL, (255, 255, 255), PURP, RED][k % 5], outline=OUTL, width=3)
        d.ellipse([fx - 10, fy - 10, fx + 10, fy + 10], fill=YEL, outline=OUTL, width=2)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED; sc.rain = 0.6
    boat_ahead(sc, chase_hx(u), u, t)
    P = LK.runner(sc, "papa", PXC, FL, PS, u); Kd = LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    def at(ev): return gx(ev) - sc.scroll
    evs = [("hop", EV[0][1], bench_obs, "back", "HOP!", PURP), ("duck", EV[1][1], branch, "over", "DUCK!", RED),
           ("slide", EV[2][1], puddle, "under", "SLIDE!", BLUE), ("bump", EV[3][1], flower_bed, "mid", "FLUMP!", ORANGE)]
    if LK.chase_events(sc, P, Kd, u, PAPA_LAG, PXC, FL, evs, at): sc.flowers = True
    su = EV[3][1] + PAPA_LAG
    if su < u < su + 1.6: sc.word("FLOWER PAPA!", 1450, 430, 110, PINK, u - su - 0.3)
    pn_at(sc, PXC + 330 + 20 * math.sin(u * 2), FL - abs(math.sin(u * 5 + 2)) * 18, z=3, mirror=True, run=1.0, arm=95, arm_l=-95, tilt=8,
          sniff=0.9 if 39.6 < u < 42.0 else 0.0)
    if 39.4 < u < 41.0: sc.A["penny"].update(mouth=0.7)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT BOAT!", u + 0.3, BLUE, y=300))

def quiz_icon(d, i, cx, cy, s):
    if i == 0: rain_boot(d, cx - 20 * s, cy + 70 * s, 0.5 * s, YEL)
    elif i == 1:
        for sx in (-1, 1): d.ellipse([cx + sx * 45 * s - 38 * s, cy - 28 * s, cx + sx * 45 * s + 38 * s, cy + 28 * s], fill=(40, 40, 60), outline=OUTL, width=4)
        d.line([(cx - 8 * s, cy - 6 * s), (cx + 8 * s, cy - 6 * s)], fill=OUTL, width=6)
    else:
        d.polygon([(cx, cy - 80 * s), (cx + 60 * s, cy + 50 * s), (cx - 60 * s, cy + 50 * s)], fill=PINK, outline=OUTL)
        d.line([(cx, cy - 80 * s), (cx + 60 * s, cy + 50 * s), (cx - 60 * s, cy + 50 * s), (cx, cy - 80 * s)], fill=OUTL, width=4)
        for k in range(3): d.ellipse([cx - 30 * s + 25 * k * s - 8 * s, cy - 10 * s + 20 * (k % 2) * s - 8 * s, cx - 30 * s + 25 * k * s + 8 * s, cy - 10 * s + 20 * (k % 2) * s + 8 * s], fill=YEL)
        d.ellipse([cx - 14 * s, cy - 100 * s, cx + 14 * s, cy - 72 * s], fill=YEL, outline=OUTL, width=3)
@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    boat_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    LK.runner(sc, "papa", PXC, FL, PS, u); LK.runner(sc, "kid", KXC, FL, KS, u, 1.0); sc.flowers = True
    pn_at(sc, PXC + 330, FL, z=3, mirror=True, run=1.0)
    sc.veil = 0.55; sc.bubbles = False; sc.rain = 0.3
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What do we wear in the rain?", 84, BLUE, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Rain boots"), ("B", "Sunglasses"), ("C", "Party hat")], u - 1.0, 0 if u > 11.0 else None, quiz_icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "RAIN BOOTS! Stomp, stomp!", 100, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + TL.dur["quiz"]) * SPEED + 600; sc.rain = 0.4
    CXL = 1400
    if u < CATCH_U: vx = -200 + (CXL - 60 + 200) * ease(clamp(u / CATCH_U))
    else: vx = CXL - 60
    caught = u > CATCH_U
    if not caught: sc.over.append(lambda img, d: paper_boat(d, vx, STRY + 4, 0.8, stripe=RED, bob=6 * math.sin(t * 4)))
    top = STRY - 30
    hat_y = STRY - 10 if u < CATCH_U + 0.6 else STRY - 10 - 300 * ease(clamp((u - CATCH_U - 0.6) / 0.8))
    if u > HAT_U:
        def hat(img, d):
            hx = CXL - 60; hy = hat_y
            d.chord([hx - 150, hy - 20, hx + 150, hy + 200], 0, 180, fill=(225, 35, 60), outline=OUTL, width=6)
            d.ellipse([hx - 250, hy - 30, hx + 250, hy + 30], fill=(225, 35, 60), outline=OUTL, width=6)
            if caught: paper_boat(d, hx, hy - 10, 0.7, stripe=RED)
        sc.over.append(hat)
    if u < HOPF_U:
        fy = top + 6 * math.sin(t * 4) if not caught else hat_y - 40
        sc.actor("frog", "frog", vx, fy, 0.42, z=9, noshadow=True, arm=150, arm_l=-150, laugh=caught)
    else:
        q = u - HOPF_U; fx, fy = arc((vx, hat_y - 40), (500, B.head_y(PS, FL) - 150), clamp(q / 0.7), 320)
        sc.actor("frog", "frog", fx, fy if q < 0.7 else B.head_y(PS, FL) - 150 - 20 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45, z=8, noshadow=True)
        if 0.6 < q < 1.4: sc.over.append(lambda img, d: K.confetti(d, 500, 300, q - 0.6, 30, seed=5))
        if 0.7 < q < 2.2: sc.word("GOT YOU!", 500, 220, 120, GREEN, q - 0.7)
    pn_at(sc, CXL + 160, FL, z=5, mirror=True, hat=u < HAT_U, sniff=1.0 if u < 1.6 else 0.0, arm=170 if HAT_U - 0.3 < u < 10 else 95, arm_l=-170 if HAT_U - 0.3 < u < 10 else -60,
          mouth=0.9 if CATCH_U < u < CATCH_U + 1.2 else None, laugh=u > CATCH_U + 0.4)
    if sc.A["penny"].get("mouth") is None: sc.A["penny"].pop("mouth", None)
    if u < 1.6: sc.word("SNIFF-SNIFF!", 1450, 330, 100, PNC, u)
    if 1.6 < u < CATCH_U: sc.word("HERE IT COMES!", 900, 300, 100, BLUE, u - 1.6)
    if CATCH_U < u < CATCH_U + 1.6: sc.word("GOT IT!", 1300, 330, 130, PNC, u - CATCH_U); sc.over.append(lambda img, d: LK.found_burst(d, CXL - 60, STRY - 120, clamp((u - CATCH_U) / 0.8)))
    sc.actor("papa", "papa", 500, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170 if u > HOPF_U else 30, arm_l=-170 if u > HOPF_U else -30, laugh=u > 10.4, look=(30, -20), brows=1 if u < CATCH_U else 0)
    sc.actor("kid", "kid", 180, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=5, mirror=True, arm=150 if u > HOPF_U + 0.5 else 40, arm_l=-150 if u > HOPF_U + 0.5 else -30, laugh=u > 10.4, look=(30, -20))
    sc.flowers = u < 11.0
    sc.actor("star", "star", 900 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 800 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])

# ---------------- FINAL: the sun, a rainbow, the big puddle boat race, Clover hops in ----------------
PUDX = 1000
def rainbow(d, q):
    cx, cy, r0 = 1000, 700, 560
    for k, c in enumerate(((235, 60, 60), (250, 150, 40), (250, 220, 60), (80, 190, 90), (70, 140, 230), (140, 90, 200))):
        r = r0 - 34 * k
        d.arc([cx - r, cy - r, cx + r, cy + r], 180, 180 + 180 * q, fill=c, width=32)
def big_puddle(d):
    d.ellipse([PUDX - 420, FL - 40, PUDX + 420, FL + 70], fill=WATER, outline=OUTL, width=5)
    d.ellipse([PUDX - 300, FL - 20, PUDX - 60, FL + 6], fill=(210, 238, 255))
def race_boats(sc, u, t):
    def f(img, d):
        for k, (col, sp) in enumerate(((BLUE, 0.85), (RED, 1.0), (YEL, 0.9))):
            q = clamp((u - GO_U) / (WIN_U - GO_U) * sp) if u > GO_U else 0.0
            x = PUDX - 330 + 640 * ease(q); y = FL - 6 + 26 * k + 4 * math.sin(t * 4 + k)
            paper_boat(d, x, y, 0.6, stripe=col)
    sc.over.append(f)
    q = clamp((u - GO_U) / (WIN_U - GO_U)) if u > GO_U else 0.0
    return PUDX - 330 + 640 * ease(q), FL - 6 + 26 + 4 * math.sin(t * 4 + 1)
@v
def V_final(sc):
    u, t = sc.u, sc.t; sc.sun = u > SUN_U + 0.3; sc.rain = max(0.0, 1 - u / SUN_U) * 0.5
    if sc.sun: sc.back.append(lambda img, d: rainbow(d, clamp((u - SUN_U) / 1.6)))
    sc.back.append(lambda img, d: big_puddle(d))
    cast(sc, clover=u > CLV_U); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["penny"]; F = sc.A["frog"]
    Kd.update(x=220); P.update(x=470); C.update(x=1400, mirror=False)
    fx, fy = race_boats(sc, u, t)
    if u < GO_U - 1.0: F.update(x=PUDX - 330, feet=FL + 30 - 20 * (1 - clamp(u / 1.0)))
    F.update(x=fx, feet=fy - 50, z=9, noshadow=True, s=0.36, laugh=u > WIN_U, arm=150 if u > WIN_U else 30, arm_l=-150 if u > WIN_U else -30)
    if u < SUN_U + 2.0: sc.word("THE SUN!", 960, 300, 120, ORANGE, u - SUN_U)
    if 3.0 < u < GO_U: sc.word("READY, SET...", 960, 300, 110, BLUE, u - 3.0)
    if GO_U < u < GO_U + 1.6: sc.word("GO, BOATS!", 960, 300, 130, GREEN, u - GO_U)
    if GO_U < u < WIN_U:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=170, arm_l=-60, mouth=0.8 * abs(math.sin(u * 5)), feet=hop(u, 5, 20))
        C.update(arm=170, arm_l=-170, laugh=True)
    if WIN_U < u < WIN_U + 2.2:
        sc.word("FROGGY WINS!", 960, 260, 130, GREEN, u - WIN_U)
        sc.over.append(lambda img, d: K.confetti(d, fx, 600, u - WIN_U, 30, seed=7))
        for nm in ("kid", "papa"): sc.A[nm].update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 30))
    if u > CLV_U:
        q = u - CLV_U; E = sc.A["clover"]
        ex = 2100 - 400 * ease(clamp(q / 1.6)); E.update(x=ex, feet=ground(ex) - abs(math.sin(q * 6)) * 60 * (1 if q < 3.0 else 0.3), laugh=q > 1.6, arm=150, arm_l=-150)
        if 0.6 < q < 2.6: sc.word("HOP-HOP!", 1650, 300, 110, (110, 85, 210), q - 0.6)
        if q > 2.0: Kd.update(laugh=True, arm=170, arm_l=-170); P.update(laugh=True, arm=150, arm_l=-150)
    if u > 15.4: sc.word("PARTY TIME!", 960, 220, 120, PNC, u - 15.4); C.update(laugh=True, arm=170, arm_l=-170)

def done(sc):
    sc.sun = True; sc.rain = 0.0; sc.back.append(lambda img, d: rainbow(d, 1.0)); sc.back.append(lambda img, d: big_puddle(d))
@v
def V_dance(sc):
    u, t = sc.u, sc.t; done(sc); cast(sc, clover=True)
    for i, (nm, x) in enumerate((("kid", 380), ("papa", 760), ("penny", 1180))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st])
        sc.A[nm].update(feet=FL - (40 if st % 2 else 0))
        if st % 2 == 0: sc.over.append(lambda img, d, x=x: LK.splash_front(d, x, FL + 10, 0.35, t, 180))
    sc.A["clover"].update(x=1640, feet=ground(1640) - (40 if int(u * 2) % 2 else 0), laugh=True, arm=150, arm_l=-150)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=600)
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "PUDDLE STOMP DANCE!", u + 0.4, BLUE, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word(["STOMP!", "SPLASH!", "HOP-HOP!"][j], 960, 190, 120, [ORANGE, BLUE, PURP][j], u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; done(sc); cast(sc, clover=True)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 380), ("papa", 760)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["penny"].update(x=1180 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 30, arm=150 + 25 * sw, arm_l=-150, laugh=True)
    sc.A["clover"].update(x=1640, feet=ground(1640) - abs(math.sin(ph * math.pi / 2)) * 40, arm=150 + 25 * sw, arm_l=-150, laugh=True)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=600)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "RAINBOW PARTY!", u + 0.4, PURP, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; done(sc); cast(sc, clover=True)
    sc.A["papa"].update(x=760); sc.A["kid"].update(x=380); sc.A["frog"].update(x=560)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["penny"].update(x=1180, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["clover"].update(x=1640, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.A["star"].update(x=960, feet=600)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Penny will be back! Sniff-sniff!", 64, PNC, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["penny"].update(sniff=1.0, laugh=False, mouth=0.8)

def frame(t): return LK.frame(sys.modules[__name__], t)

# ---------------- covers ----------------
_stick = TY._stick
def _pk_bg(cx, cy, blur=3, sunny=False):
    img = (SUNPARK if sunny else PARK).copy(); img = img.filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 220, 140), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=130)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """MUD PAPA?! - Papa slides down the hill into a giant mud splash, Penny cheers."""
    img = _pk_bg(1100, 520); d = ImageDraw.Draw(img); rain_fx(d, 0.3, 0.6)
    L = B.char_layer("papa", 0.8, mirror=False, mouth=0.9, arm=170, arm_l=-170, brows=1)
    img2 = Image.new("RGBA", img.size, (0, 0, 0, 0)); d2 = ImageDraw.Draw(img2)
    _stick(img, L, 1040, 1130, 12, rot=-28); d = ImageDraw.Draw(img)
    fake = dict(x=1060, s=0.8, feet=1130); mud_on(d, fake, 0.8)
    mud_splat(d, 1060, 1110, 1.0, 0.3)
    for j in range(7): d.ellipse([1300 + 70 * j - 22, 520 - 40 * (j % 3) - 22, 1300 + 70 * j + 22, 520 - 40 * (j % 3) + 22], fill=MUD, outline=OUTL, width=4)
    S.penny_sticker(img, 0.5, 1740, 1070, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=0.9, arm=170, arm_l=-60), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["MUD", "PAPA?!"], 360, 30, [180, 180], [ORANGE, BLUE])
    B.bubble(d, 1650, 90, "SPLAT!", ORANGE, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """SOGGY PAPA?! - the inside-out umbrella pours a waterfall on Papa, Froggy rides the wave."""
    img = _pk_bg(1000, 420); d = ImageDraw.Draw(img); rain_fx(d, 0.6, 0.6)
    _stick(img, B.char_layer("papa", 0.8, mirror=True, blink=True, arm=95, arm_l=-95), 1000, 1150, 12); d = ImageDraw.Draw(img)
    umbrella(d, 1080, 210, 0.95, -1.2, 1.0, UMB, 0.6, 1.0)
    for j in range(9): d.ellipse([880 + 40 * j - 34, 280 + 40 * (j % 3) - 40, 880 + 40 * j + 34, 280 + 40 * (j % 3) + 40], fill=WATER, outline=OUTL, width=4)
    LK.splash_front(d, 1000, 1080, 0.8, 0.3, 380)
    img.paste(B.frog_img(0.55), (760, 300), B.frog_img(0.55))
    S.penny_sticker(img, 0.5, 1740, 1070, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SOGGY", "PAPA?!"], 360, 30, [170, 180], [BLUE, ORANGE])
    B.bubble(d, 1640, 90, "SPLOOSH!", BLUE, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """CLOUD PAPA?! - a grumpy little cloud rains only on Papa, everyone else is dry."""
    img = _pk_bg(1000, 420, sunny=True); d = ImageDraw.Draw(img)
    tiny_cloud(d, 1000, 300, 1.5, 0.3, 1.0, grumpy=True, base=900)
    _stick(img, B.char_layer("papa", 0.8, mirror=True, mouth=0.9, arm=150, arm_l=-150, brows=1), 1000, 1170, 12); d = ImageDraw.Draw(img)
    drips_on(d, dict(x=1000, s=0.8, feet=1170), 0.3, 1.0)
    S.penny_sticker(img, 0.5, 1740, 1070, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["CLOUD", "PAPA?!"], 360, 30, [170, 180], [PURP, ORANGE])
    B.bubble(d, 1640, 90, "DRIP! DRIP!", BLUE, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_rainy_day_mix_up", (W, H))
