"""Papa's Bakery Mix-Up! - 16:9 story cartoon, ~8 min (2026-12-28, third long video of the day: Oscar the Otter's
third adventure; PENNY THE PIGLET comes back with her super sniffer).
Setting: TOWN - the little corner BAKERY (mint-striped walls, a big street window, shelves of bread loaves, a white
oven, a long work counter with a stand mixer, a sprinkle jar and a frosting bag, a checkered floor), the scrolling
TOWN STREET for the chase, and the street corner by the park for the landing.
Story: bakery day! PLAN flour / eggs / oven / frosting = A BIG CAKE! -> Oscar and Penny come in, the cupcake tray slides
off the counter - "Squeak-squeak... JUGGLE TIME!" -> SONG 1 "Mix It, Stir It" -> count 5 cupcakes -> TRY 1 the mixer
on super-fast: SPLAT = CHOCOLATE PAPA -> TRY 2 Papa spins the dough, it grows a hole and drops round his neck = DONUT
PAPA -> call & response MIX! BAKE! YUM! -> which muffin cup is Froggy under? -> TRY 3 Papa squeezes the frosting bag
too hard, a giant swirl lands on his head = CUPCAKE PAPA (hook) -> sub BONK -> TRY 4 the sprinkle lid pops off =
SPRINKLE PAPA -> sad -> Oscar & Penny's tips: mix SLOW / squeeze GENTLY / lid on TIGHT / TOGETHER -> SONG 2 "Count the
Cupcakes" -> TWIST Froggy hops on the cake cart and it rolls out of the door -> CHASE down the street (flower pot HOP,
awning DUCK, puddle SLIDE, flower cart = FLOWER PAPA) -> QUIZ "What goes in the oven?" -> Penny sniffs the trail, the
cart bumps the curb, cake + cupcakes + Froggy fly - Oscar juggles them all, the cake lands safe, Froggy lands on Papa's
head -> the proper bake all together + the big cake party -> baker dance -> reprise party -> outro.
Hook (first 5 s): CUPCAKE PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import toys as TY
import long_kit as LK
import postoffice as PO
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE
heart, arc, hop, badge_ui, cheer = TY.heart, TY.arc, TY.hop, TY.badge_ui, TY.cheer
whoa, chimes, bonk = TY.whoa, TY.chimes, TY.bonk
swish, squeak, juggle, binks, sniff, sniffs, oink = LK.swish, LK.squeak, LK.juggle, LK.binks, LK.sniff, LK.sniffs, LK.oink
RED, BLUE, ORANGE, GREEN, PURP, YEL, PINK, TEAL, MAG, GOLD = LK.RED, LK.BLUE, LK.ORANGE, LK.GREEN, LK.PURP, LK.YEL, LK.PINK, LK.TEAL, LK.MAG, LK.GOLD
RC = LK.RC
OSC = LK.OSC; PNC = (220, 40, 80)
CHOC = (120, 70, 40); FROST = (255, 170, 200); CREAM = (255, 248, 235)
CUPC = [(255, 160, 190), (150, 200, 255), (255, 220, 120), (180, 230, 150), (210, 170, 240), (255, 180, 120)]

W, H = 1920, 1080
FL = 950
PX, PS = 860, 0.74
BX, KS = 200, 0.62
FX, FS = 330, 0.5
NX, NS = 470, 0.42                  # Oscar
YX, YS = 1230, 0.42                 # Penny
CTX0, CTX1, CTY = 1320, 1900, FL - 250      # the work counter (top y)
WALL_Y = 770
SHADOW = (150, 140, 130)

mel = S.mel
SONG1 = [
    mel("Mix it, stir it, round and round,", "C5 D5 E5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Bake a cake for all the town!", "D5 E5 F5 A5 G5 F5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Su ~gar, eggs and but ~ter too,", "E5 G5 A5 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Frost ~ing swirls of pink and blue!", "F5 E5 D5 E5 F5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Os ~car jug ~gles, catch and throw,", "G5 G5 C6 C6 D6 C6 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Cup ~cakes fly ~ing, round they go!", "A5 A5 F5 F5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Sprin ~kle, sprin ~kle, here and there,", "E5 G5 E5 G5 C6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Yum ~my treats for all to share!", "G5 A5 B5 C6 D6 B5 C6", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, cup ~cakes in a row,", "C5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, frost ~ing white as snow!", "D5 F5 A5 A5 B5 A5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, cher ~ries on the top,", "E5 G5 C6 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Pen ~ny sniffs, she can ~not stop!", "A5 G5 F5 E5 F5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, the ov ~en's warm,", "G5 G5 E5 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, a cup ~cake storm!", "A5 B5 C6 D6 C6 A5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Count the cup ~cakes, one to ten,", "F5 A5 C6 C6 A5 G5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Let's go bake them all a ~gain!", "G5 A5 B5 D6 C6 B5 C6", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Yum ~my treats, let's bake some more!", "G5 A5 B5 C6 D6 E6 C6", "1 .5 1 .5 .5 .5 4")]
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
SQZ3, SPLOT3 = 1.6, 4.0                                      # try3 (the frosting bag)
HOOK_BEAT, HOOK_U = "try3", 6.0
HOOK_WORD, HOOK_COL, HOOK_CX, HOOK_CY, HOOK_RW = "CUPCAKE PAPA!", PINK, 1150, 430, "Earlier that morning..."
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "We're helping at the bakery!"), ("open", 3.8, "papa", "Chef hats on!"), ("open", 7.0, "kid", "Let's bake, Papa!"),
    ("plan", 0.6, "papa", "Flour, eggs..."), ("plan", 4.4, "kid", "...the oven..."), ("plan", 8.4, "star", "And frosting!"),
    ("meet", 0.4, "kid", "Look! Oscar and Penny!"), ("meet", 3.0, "papa", "Oh no! The cupcakes!"), ("meet", 5.6, "oscar", "Squeak-squeak... JUGGLE TIME!"),
    ("meet", 9.4, "penny", "Sniff, sniff... yummy!"), ("meet", 12.0, "oscar", "Can we help bake?"), ("meet", 14.4, "papa", "Yes, please!"),
    ("count", 0.6, "oscar", "Count my cupcakes!"), ("count", 9.0, "kid", "FIVE cupcakes!"),
    ("try1", 0.2, "papa", "Time to mix!"), ("try1", 3.0, "papa", "Faster... FASTER!"), ("try1", 8.2, "kid", "Papa got splatted!"),
    ("try1", 10.8, "penny", "A CHOCOLATE PAPA!"), ("try1", 13.6, "frog", "Ribbit! Spotty!"), ("try1", 16.6, "papa", "Tasty, though!"),
    ("try2", 0.2, "papa", "Now the dough!"), ("try2", 3.0, "kid", "Spin, spin, spin!"), ("try2", 8.0, "kid", "It has a hole!"),
    ("try2", 10.6, "oscar", "A DONUT PAPA!"), ("try2", 13.4, "frog", "Ribbit! Nice necklace!"), ("try2", 16.6, "papa", "Ha ha! Delicious!"),
    ("callresp", 0.6, "oscar", "Say it with us!"), ("callresp", 4.6, "penny", "Now BAKE!"), ("callresp", 8.6, "kid", "And... YUM!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "penny", "Under a muffin cup!"), ("froggy", 7.0, "oscar", "Which cup?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Peekaboo!"), ("froggy", 14.4, "penny", "Oink-oink!"),
    ("try3", 0.2, "papa", "Now the frosting!"), ("try3", 7.6, "kid", "Papa is a CUPCAKE!"),
    ("try3", 10.0, "oscar", "Squeak! A cherry on top!"), ("try3", 12.6, "frog", "Ribbit! Yum, yum!"), ("try3", 15.4, "papa", "I'm so sweet!"),
    ("try3", 18.4, "penny", "Sniff... strawberry!"),
    ("try4", 0.4, "papa", "Sprinkles last!"), ("try4", 3.6, "kid", "The lid popped off!"), ("try4", 7.6, "kid", "Rainbow Papa!"),
    ("try4", 10.0, "frog", "Ribbit! So pretty!"), ("try4", 12.6, "oscar", "A SPRINKLE PAPA!"), ("try4", 15.6, "papa", "Ta-da!"),
    ("sad", 1.0, "papa", "Baking is tricky..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "oscar", "Four baking tips!"), ("lesson", 3.6, "penny", "Mix slow, squeeze gently..."), ("lesson", 7.2, "oscar", "...lid on tight, together!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "penny", "Let's count cupcakes!"),
    ("twist", 0.6, "kid", "The big cake is ready!"), ("twist", 2.6, "frog", "Ribbit! A ride!"), ("twist", 5.6, "kid", "The cart is rolling!"),
    ("twist", 8.6, "papa", "Froggy, come back!"), ("twist", 11.6, "oscar", "Follow that cake!"), ("twist", 13.8, "oscar", "Squeak... GO!"),
    ("chase", 2.4, "papa", "Wait, Froggy!"), ("chase", 7.0, "oscar", "A flower pot! HOP!"), ("chase", 12.4, "kid", "An awning!"),
    ("chase", 16.6, "penny", "DUCK!"), ("chase", 22.0, "kid", "A puddle!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "oscar", "Flowers! Look out!"), ("chase", 36.6, "papa", "Flower hat!"), ("chase", 40.4, "penny", "Sniff... this way!"),
    ("land", 0.8, "penny", "Sniff, sniff... there!"), ("land", 3.0, "kid", "The curb!"), ("land", 7.4, "kid", "The cake is flying!"),
    ("land", 10.2, "oscar", "JUGGLE TIME!"), ("land", 14.2, "papa", "You saved the cake!"),
    ("final", 0.6, "penny", "Mix slow..."), ("final", 3.6, "kid", "Squeeze gently!"), ("final", 7.0, "papa", "Lid on tight... TOGETHER!"),
    ("final", 11.0, "oscar", "Cake for everyone!"), ("final", 15.4, "kid", "Best bakery day ever!"),
    ("dance", 1.8, "oscar", "Baker dance!"), ("dance", 5.0, "penny", "Oink! Wiggle!"), ("dance", 9.2, "kid", "Stir it up!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def cupcake(d, x, base, s=1.0, col=CUPC[0], cherry=True):
    d.polygon([(x - 46 * s, base - 70 * s), (x + 46 * s, base - 70 * s), (x + 34 * s, base), (x - 34 * s, base)], fill=(240, 200, 120), outline=OUTL)
    d.line([(x - 46 * s, base - 70 * s), (x + 46 * s, base - 70 * s), (x + 34 * s, base), (x - 34 * s, base), (x - 46 * s, base - 70 * s)], fill=OUTL, width=max(2, int(4 * s)))
    for k in range(4): d.line([(x - 30 * s + 20 * k * s, base - 66 * s), (x - 24 * s + 16 * k * s, base - 4 * s)], fill=(215, 170, 90), width=max(2, int(3 * s)))
    for j, (w, h) in enumerate(((56, 30), (44, 26), (28, 22))):
        yy = base - 80 * s - 22 * j * s
        d.ellipse([x - w * s, yy - h * s, x + w * s, yy + h * s], fill=col, outline=OUTL, width=max(2, int(4 * s)))
    if cherry: d.ellipse([x - 12 * s, base - 160 * s, x + 12 * s, base - 136 * s], fill=(230, 40, 50), outline=OUTL, width=max(2, int(3 * s)))
def cake(d, x, base, s=1.0, candles=0, flame=True, t=0.0):
    for j, (w, h, col) in enumerate(((180, 110, (255, 220, 150)), (140, 95, (255, 180, 200)), (100, 80, (250, 245, 255)))):
        y1 = base - sum([110, 95, 80][:j]) * s; y0 = y1 - h * s
        d.rounded_rectangle([x - w * s, y0, x + w * s, y1], radius=int(16 * s), fill=col, outline=OUTL, width=max(3, int(5 * s)))
        for k in range(6):
            dx = -w * s + (2 * w * s) * (k + 0.5) / 6
            d.ellipse([x + dx - 14 * s, y0 - 4 * s, x + dx + 14 * s, y0 + 26 * s + 10 * s * (k % 2)], fill=FROST)
        d.line([(x - w * s + 6, y0 + 2), (x + w * s - 6, y0 + 2)], fill=FROST, width=max(3, int(10 * s)))
    top = base - 285 * s
    if candles:
        for k in range(candles):
            cx_ = x - 60 * s + 120 * s * k / max(1, candles - 1)
            d.rectangle([cx_ - 7 * s, top - 50 * s, cx_ + 7 * s, top], fill=RC[k % 6], outline=OUTL, width=2)
            if flame: d.ellipse([cx_ - 9 * s, top - 82 * s + 3 * math.sin(t * 9 + k), cx_ + 9 * s, top - 52 * s], fill=(255, 200, 60), outline=(240, 120, 30), width=2)
    else: d.ellipse([x - 18 * s, top - 34 * s, x + 18 * s, top + 2 * s], fill=(230, 40, 50), outline=OUTL, width=max(2, int(3 * s)))
def cart(d, x, base, s=1.0, t=0.0, spin=0.0):
    d.rectangle([x - 200 * s, base - 120 * s, x + 200 * s, base - 90 * s], fill=(200, 150, 95), outline=OUTL, width=5)
    d.rectangle([x - 190 * s, base - 90 * s, x + 190 * s, base - 70 * s], fill=(170, 120, 70), outline=OUTL, width=3)
    d.line([(x + 190 * s, base - 110 * s), (x + 260 * s, base - 220 * s)], fill=OUTL, width=max(4, int(10 * s)))
    for wx in (-140, 140):
        cx_, cy_ = x + wx * s, base - 36 * s; r = 36 * s
        d.ellipse([cx_ - r, cy_ - r, cx_ + r, cy_ + r], fill=(60, 60, 70), outline=OUTL, width=4)
        for k in range(3):
            a = spin + k * math.pi / 3; d.line([(cx_ - r * 0.8 * math.cos(a), cy_ - r * 0.8 * math.sin(a)), (cx_ + r * 0.8 * math.cos(a), cy_ + r * 0.8 * math.sin(a))], fill=(200, 200, 210), width=3)
def mixer(d, x, base, spin=0.0, fast=0.0):
    d.rounded_rectangle([x - 110, base - 30, x + 110, base], radius=10, fill=(240, 90, 100), outline=OUTL, width=5)
    d.rounded_rectangle([x + 40, base - 290, x + 100, base - 20], radius=20, fill=(240, 90, 100), outline=OUTL, width=5)
    d.rounded_rectangle([x - 130, base - 330, x + 100, base - 250], radius=36, fill=(240, 90, 100), outline=OUTL, width=5)
    d.chord([x - 110, base - 230, x + 50, base - 30], 0, 180, fill=(220, 225, 235), outline=OUTL, width=5)
    d.line([(x - 110, base - 130), (x + 50, base - 130)], fill=OUTL, width=5)
    d.ellipse([x - 90, base - 150, x + 30, base - 110], fill=CHOC)
    wx = x - 30 + 10 * math.sin(spin) * (1 + fast)
    d.line([(x - 30, base - 250), (wx, base - 140)], fill=(150, 150, 160), width=8)
    d.ellipse([wx - 22, base - 170, wx + 22, base - 120], outline=(150, 150, 160), width=5)
    d.ellipse([x + 60, base - 310, x + 84, base - 286], fill=YEL if fast < 0.5 else RED, outline=OUTL, width=3)
def counter(d):
    d.rectangle([CTX0, CTY, CTX1, CTY + 30], fill=(250, 245, 235), outline=OUTL, width=5)
    d.rectangle([CTX0 + 20, CTY + 30, CTX1 - 20, FL], fill=(150, 200, 190), outline=OUTL, width=5)
    for k in range(4): d.rectangle([CTX0 + 50 + 140 * k, CTY + 70, CTX0 + 160 + 140 * k, FL - 40], outline=(120, 170, 160), width=4)
def splats_on(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); k = s / 0.74
    for (dx, dy, r) in ((-90, -40, 26), (70, -90, 20), (110, 30, 30), (-40, 60, 18), (20, -150, 22), (-130, 120, 16), (60, 200, 28), (-80, 260, 24), (130, 300, 20)):
        cx_, cy_ = x + dx * k, hy + dy * k
        d.ellipse([cx_ - r * k, cy_ - r * k, cx_ + r * k, cy_ + r * k], fill=CHOC)
        for j in range(3):
            a_ = j * 2.1 + dx; d.ellipse([cx_ + 1.4 * r * k * math.cos(a_) - 6 * k, cy_ + 1.4 * r * k * math.sin(a_) - 6 * k, cx_ + 1.4 * r * k * math.cos(a_) + 6 * k, cy_ + 1.4 * r * k * math.sin(a_) + 6 * k], fill=CHOC)
def donut_on(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); k = s / 0.74
    cy = hy + 170 * k
    d.ellipse([x - 230 * k, cy - 70 * k, x + 230 * k, cy + 70 * k], fill=(225, 165, 95), outline=OUTL, width=6)
    d.ellipse([x - 215 * k, cy - 62 * k, x + 215 * k, cy + 40 * k], fill=FROST)
    d.ellipse([x - 120 * k, cy - 30 * k, x + 120 * k, cy + 10 * k], fill=(255, 205, 225))
    rnd = random.Random(7)
    for j in range(22):
        a_ = rnd.uniform(0, 2 * math.pi); rr = rnd.uniform(140, 200) * k
        px_, py_ = x + rr * math.cos(a_), cy - 12 * k + rr * 0.25 * math.sin(a_)
        d.line([(px_ - 7 * k, py_), (px_ + 7 * k, py_ + 3)], fill=RC[j % 6], width=max(3, int(6 * k)))
def frosting_on(d, a, t):
    """a giant pink frosting swirl + cherry on Papa's head (CUPCAKE PAPA)."""
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); k = s / 0.74
    base = hy - 120 * k
    for j, (w, h) in enumerate(((220, 70), (175, 62), (125, 55), (75, 45))):
        yy = base - 70 * j * k + 4 * math.sin(t * 3 + j)
        d.ellipse([x - w * k, yy - h * k, x + w * k, yy + h * k], fill=FROST, outline=OUTL, width=5)
        d.arc([x - w * 0.7 * k, yy - h * 0.6 * k, x + w * 0.7 * k, yy + h * 0.2 * k], 200, 340, fill=(255, 210, 225), width=max(3, int(10 * k)))
    d.ellipse([x - 32 * k, base - 330 * k, x + 32 * k, base - 266 * k], fill=(230, 40, 50), outline=OUTL, width=4)
    d.line([(x, base - 325 * k), (x + 30 * k, base - 380 * k)], fill=(90, 140, 60), width=max(3, int(6 * k)))
    for sx in (-1, 1): d.ellipse([x + sx * 200 * k - 18 * k, base + 40 * k, x + sx * 200 * k + 18 * k, base + 90 * k], fill=FROST, outline=OUTL, width=3)
def sprinkles_on(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); k = s / 0.74
    rnd = random.Random(11)
    for j in range(80):
        px_ = x + rnd.uniform(-230, 230) * k; py_ = rnd.uniform(hy - 220 * k, f - 40)
        if abs(px_ - x) > 230 * k * (0.6 if py_ > hy + 200 * k else 1.0): continue
        a_ = rnd.uniform(0, math.pi)
        d.line([(px_ - 9 * k * math.cos(a_), py_ - 9 * k * math.sin(a_)), (px_ + 9 * k * math.cos(a_), py_ + 9 * k * math.sin(a_))], fill=RC[j % 6], width=max(3, int(7 * k)))
def flowers_on(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); k = s / 0.74
    for j, (dx, dy) in enumerate(((-120, -180), (-40, -220), (50, -215), (130, -175), (180, -100), (-180, -100))):
        cx_, cy_ = x + dx * k, hy + dy * k + 4 * math.sin(t * 5 + j)
        for p in range(5):
            a_ = p * 2 * math.pi / 5; d.ellipse([cx_ + 22 * k * math.cos(a_) - 16 * k, cy_ + 22 * k * math.sin(a_) - 16 * k, cx_ + 22 * k * math.cos(a_) + 16 * k, cy_ + 22 * k * math.sin(a_) + 16 * k], fill=[PINK, YEL, (255, 255, 255), (190, 140, 240)][j % 4], outline=OUTL, width=2)
        d.ellipse([cx_ - 12 * k, cy_ - 12 * k, cx_ + 12 * k, cy_ + 12 * k], fill=ORANGE, outline=OUTL, width=2)
def chef_hat(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f)
    k = (s / 0.74 if a["kind"] == "papa" else s / 0.74 * 0.92) * 0.8
    by = hy - 175 * k / 0.8
    for (dx, dy, r) in ((-90, -110, 75), (0, -150, 85), (90, -110, 75), (-45, -70, 70), (45, -70, 70)):
        d.ellipse([x + dx * k - r * k, by + dy * k - r * k, x + dx * k + r * k, by + dy * k + r * k], fill=(255, 255, 255), outline=OUTL, width=max(3, int(5 * k)))
    for (dx, dy, r) in ((-90, -110, 75), (0, -150, 85), (90, -110, 75), (-45, -70, 70), (45, -70, 70)):
        d.ellipse([x + dx * k - r * k + 6, by + dy * k - r * k + 6, x + dx * k + r * k - 6, by + dy * k + r * k - 6], fill=(255, 255, 255))
    d.rounded_rectangle([x - 135 * k, by - 40 * k, x + 135 * k, by + 25 * k], radius=int(14 * k), fill=(255, 255, 255), outline=OUTL, width=max(3, int(5 * k)))
def bread(d, x, y, s=1.0):
    d.ellipse([x - 70 * s, y - 40 * s, x + 70 * s, y + 30 * s], fill=(215, 150, 80), outline=OUTL, width=4)
    for k in range(3): d.arc([x - 50 * s + 35 * k * s, y - 34 * s, x - 20 * s + 35 * k * s, y + 4 * s], 220, 320, fill=(250, 220, 170), width=4)
def make_shop():
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    for k in range(0, W, 80): d.rectangle([k, 0, k + 40, WALL_Y], fill=(205, 240, 225)); d.rectangle([k + 40, 0, k + 80, WALL_Y], fill=(225, 248, 236))
    # big street window
    d.rectangle([180, 170, 820, 600], fill=(255, 255, 255), outline=OUTL, width=6)
    sky = B.gradient(600, 400, (120, 195, 255), (215, 240, 255)).convert("RGB"); img.paste(sky, (200, 190)); d = ImageDraw.Draw(img)
    LK.cloud(d, 360, 260, 0.5)
    for k, (bx, bh, col) in enumerate(((260, 220, (240, 180, 140)), (420, 280, (180, 200, 240)), (600, 200, (250, 220, 150)), (740, 250, (200, 230, 180)))):
        d.rectangle([bx - 60, 590 - bh, bx + 60, 590], fill=col, outline=OUTL, width=3)
        for j in range(3): d.rectangle([bx - 40, 590 - bh + 30 + 60 * j, bx - 10, 590 - bh + 60 + 60 * j], fill=(255, 255, 255))
    d.line([(500, 190), (500, 590)], fill=(255, 255, 255), width=12)
    d.rectangle([200, 190, 800, 590], outline=OUTL, width=4)
    # awning stripes over the window
    for q in range(8): d.polygon([(160 + 85 * q, 110), (245 + 85 * q, 110), (245 + 85 * q, 170), (160 + 85 * q, 170)], fill=(240, 110, 130) if q % 2 == 0 else (255, 255, 255), outline=OUTL)
    # BAKERY sign
    d.rounded_rectangle([1060, 40, 1460, 130], radius=24, fill=(255, 255, 255), outline=OUTL, width=5)
    B.big_text(d, (1260, 85), "BAKERY", 66, (230, 100, 130), 1.0)
    # bread shelves
    for row, y in enumerate((260, 420)):
        d.rectangle([1000, y, 1540, y + 18], fill=(190, 140, 90), outline=OUTL, width=4)
        for k in range(4): bread(d, 1070 + 130 * k + 30 * row, y - 30, 0.8)
    # oven
    d.rounded_rectangle([1620, 200, 1900, WALL_Y + 40], radius=20, fill=(245, 245, 250), outline=OUTL, width=6)
    d.rounded_rectangle([1650, 330, 1870, 560], radius=16, fill=(60, 50, 50), outline=OUTL, width=5)
    d.rounded_rectangle([1665, 345, 1855, 545], radius=12, fill=(255, 170, 80))
    for k in range(3): d.ellipse([1660 + 70 * k, 230, 1700 + 70 * k, 270], fill=(200, 200, 210), outline=OUTL, width=3)
    d.rectangle([1650, 300, 1870, 314], fill=(180, 180, 190), outline=OUTL, width=3)
    # checkered floor
    d.rectangle([0, WALL_Y, W, H], fill=(250, 250, 250)); d.line([(0, WALL_Y), (W, WALL_Y)], fill=OUTL, width=5)
    for r in range(6):
        for c in range(0, 24):
            if (r + c) % 2 == 0: d.rectangle([c * 90 - (r * 20), WALL_Y + r * 52, c * 90 + 90 - (r * 20), WALL_Y + (r + 1) * 52], fill=(240, 150, 160))
    return img
SHOP = make_shop()

# ---------------- audio ----------------
def build_audio(path): return LK.build_audio(sys.modules[__name__], path)
def splat(mix, st, amp=0.18): mix.thud(st, amp * 0.6); mix.add(st, S.whoosh(0.18, amp * 0.5, False, seed=int(st * 7) % 40 + 2)); mix.pop(st + 0.03, amp * 0.6)
def whirr(mix, st, dur, amp=0.06, f0=180, f1=420):
    n = int(dur / 0.08)
    for k in range(n): mix.tone(st + 0.08 * k, f0 + (f1 - f0) * k / max(1, n - 1), 0.08, amp, "wood")
def bell(mix, st): mix.tone(st, NOTE["A6"], 0.5, 0.1, "glock"); mix.tone(st + 0.12, NOTE["E6"], 0.6, 0.08, "glock")
def shake_sfx(mix, st, n=8, amp=0.06):
    for k in range(n): mix.add(st + 0.15 * k, S.whoosh(0.1, amp, k % 2 == 0, seed=k + 21))
A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 116); chimes(mix, T + 0.3); bell(mix, T + 0.4)
    mix.add(T + 9.6, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 104)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
BELL_M, SLIDE_M, CATCH_M = 0.2, 3.0, 5.6
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 17, "happy", 0.34, 116); bell(mix, T + BELL_M)
    mix.add(T + SLIDE_M - 0.2, whoa(2), 0.7, mouth="papa"); mix.add(T + SLIDE_M, S.whistle_slide(900, 400, 0.6, 0.08))
    juggle(mix, T + CATCH_M, 0.2); binks(mix, T + CATCH_M + 1.5, 0.08, 6, 0.3); sniffs(mix, T + 9.2, 0.12, 3); oink(mix, T + 10.6, 0.1)
    mix.add(T + 14.8, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["oscar"] * 2 + ["penny"] * 2, chords=("C", "Am", "F", "G"))
    for L in L1:
        if L["li"] == 0: whirr(mix, L["t0"], 1.6, 0.03)
        if L["li"] == 4: binks(mix, L["t0"] + 4.0 * 60 / BPM1, 0.08, 3, 0.26)
        if L["li"] == 6: shake_sfx(mix, L["t0"], 8, 0.04)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 104)
    for k, st in enumerate(COUNT_C): LK.ding(mix, T + st, k, ("C5", "D5", "E5", "G5", "C6")); binks(mix, T + st + 0.2, 0.06, 1)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
MIX1, FAST1, SPLAT1 = 1.2, 3.4, 6.4
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + MIX1, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5)
    whirr(mix, T + MIX1, FAST1 - MIX1, 0.05, 180, 260); ST.bed(mix, T + FAST1, T + SPLAT1, "sneaky", 0.3, 112); whirr(mix, T + FAST1, SPLAT1 - FAST1, 0.07, 300, 900)
    mix.add(T + SPLAT1 - 0.3, whoa(3), 0.8, mouth="papa")
    for k in range(9): splat(mix, T + SPLAT1 + 0.09 * k, 0.16)
    ST.bed(mix, T + SPLAT1 + 1.0, T + 21, "happy", 0.3, 112); mix.add(T + 8.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.boing(T + 12.8 + 0.4 * k, 0.12)
    for k in range(4): mix.clap(T + 18.0 + 0.3 * k, 0.2)
SPIN2, DROP2 = 1.6, 6.6
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + SPIN2, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5)
    ST.bed(mix, T + SPIN2, T + DROP2, "sneaky", 0.3, 112)
    for k in range(int((DROP2 - SPIN2) / 0.4)): mix.add(T + SPIN2 + 0.4 * k, S.whoosh(0.3, 0.08 + 0.01 * k, k % 2 == 0, seed=k + 31))
    mix.add(T + DROP2 - 0.4, S.whistle_slide(1400, 400, 0.5, 0.1)); mix.add(T + DROP2, B.load_clip("ha_ha_ha"), 0.0) if False else None
    mix.thud(T + DROP2, 0.3); mix.boing(T + DROP2 + 0.05, 0.4); mix.add(T + DROP2 + 0.2, whoa(4), 0.7, mouth="papa")
    ST.bed(mix, T + DROP2 + 1.0, T + 21, "happy", 0.3, 112); mix.add(T + 9.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.clap(T + 17.8 + 0.3 * k, 0.2)
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    whirr(mix, T + 1.6, 2.4, 0.05, 200, 400)
    for k in range(3): bell(mix, T + 5.6 + 0.9 * k)
    for k in range(3): mix.tone(T + 9.6 + 0.9 * k, NOTE[["C6", "E6", "G6"][k]], 0.2, 0.1, "toy")
    chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
CUPX = [700, 960, 1220]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); mix.thud(T + 2.0, 0.2)
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.12)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12); oink(mix, T + 14.4, 0.1)
    mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + SQZ3, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    ST.bed(mix, T + SQZ3, T + SPLOT3, "sneaky", 0.3, 104)
    for k in range(4): mix.add(T + SQZ3 + 0.5 * k, S.whistle_slide(300 + 80 * k, 500 + 80 * k, 0.3, 0.06))
    mix.add(T + SPLOT3 - 0.5, S.whistle_slide(500, 1600, 0.5, 0.1)); mix.add(T + SPLOT3 - 0.4, whoa(6), 0.8, mouth="papa")
    splat(mix, T + SPLOT3, 0.3); mix.boing(T + SPLOT3 + 0.1, 0.3); mix.chime(T + SPLOT3 + 0.8, (1568.0, 2093.0), 0.08)
    ST.bed(mix, T + SPLOT3 + 1.0, T + 22, "happy", 0.3, 112); mix.add(T + 7.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    squeak(mix, T + 10.0, 0.1); sniffs(mix, T + 18.2, 0.12, 3)
    for k in range(4): mix.clap(T + 19.6 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
SHAKE4, POP4 = 1.6, 3.4
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + SHAKE4, "happy", 0.3, 108); S.banner_sfx(mix, T + 0.1, 0.5)
    shake_sfx(mix, T + SHAKE4, 12, 0.06); mix.pop(T + POP4, 0.5); mix.add(T + POP4 + 0.05, whoa(5), 0.7, mouth="papa")
    for k in range(20): mix.tone(T + POP4 + 0.05 * k, 1800 + 200 * (k % 5), 0.04, 0.03, "glock")
    ST.bed(mix, T + POP4 + 0.8, T + 19, "happy", 0.3, 112); mix.chime(T + POP4 + 1.0, (1318.5, 1568.0, 2093.0, 2637.0), 0.08)
    mix.add(T + 8.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.clap(T + 17.0 + 0.3 * k, 0.2)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("Mix SLOW", 1.0, 3.0), ("Squeeze GENTLY", 3.6, 5.0), ("Lid on TIGHT", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T): LK.steps_audio(mix, T, STEPS); sniffs(mix, T + 1.2, 0.06, 2); binks(mix, T + 18.4, 0.08, 3)
CL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): CL_T += [_L["t0"], _L["t0"] + (0.5 if _L["li"] < 3 else 1.0) * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["oscar"] * 2 + ["all"] + ["penny"] + ["all"] * 4, chords=("F", "C", "G", "C"))
    for k, ht in enumerate(CL_T): mix.pop(ht, 0.1); mix.tone(ht, NOTE[["C6", "D6", "E6", "F6", "G6", "A6", "B5", "C6", "D6", "E6"][k]], 0.15, 0.07, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPIN_U, ROLL_U = 2.2, 4.6
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + ROLL_U, "happy", 0.32, 112); mix.boing(T + HOPIN_U, 0.5)
    ST.bed(mix, T + ROLL_U, T + 8.0, "sneaky", 0.3, 104); bell(mix, T + 6.4)
    for k in range(12): mix.tone(T + ROLL_U + 0.3 * k, 260 + 30 * (k % 2), 0.05, 0.05, "wood")
    ST.bed(mix, T + 8.0, T + 17, "chase", 0.34); squeak(mix, T + 13.8, 0.12)
EV = [("hop", 8.0), ("duck", 17.0), ("slide", 26.0), ("bump", 32.0)]
HX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    bu = EV[0][1] + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = EV[1][1] + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = EV[2][1] + PAPA_LAG; mix.add(T + tu - 0.3, S.whistle_slide(600, 1400, 0.8, 0.1)); LK.splash(mix, T + tu, 0.2); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = EV[3][1] + PAPA_LAG; mix.thud(T + su, 0.3); mix.add(T + su + 0.1, S.whoosh(0.5, 0.15, False, seed=17))
    sniffs(mix, T + 40.2, 0.14, 3); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T): LK.quiz_audio(mix, T)
SNIFFL_U, BUMP_U, CATCH_U, HEAD_U = 0.6, 4.0, 6.2, 12.0
@a
def A_land(mix, T):
    ST.bed(mix, T, T + BUMP_U, "sneaky", 0.3, 104); sniffs(mix, T + SNIFFL_U, 0.16, 3)
    mix.thud(T + BUMP_U, 0.4); mix.boing(T + BUMP_U + 0.05, 0.4); mix.add(T + BUMP_U + 0.1, S.whistle_slide(600, 1600, 1.2, 0.1))
    juggle(mix, T + CATCH_U, 0.22); binks(mix, T + CATCH_U + 1.4, 0.1, 8, 0.3); ST.bed(mix, T + CATCH_U, T + 18, "happy", 0.3, 116)
    mix.boing(T + HEAD_U, 0.4); chimes(mix, T + HEAD_U + 0.2, 0.14); mix.add(T + HEAD_U + 1.0, B.word_yay(), 1.0, mouth="kid")
@a
def A_final(mix, T):
    ST.bed(mix, T, T + 19, "happy", 0.34, 108)
    whirr(mix, T + 0.8, 2.0, 0.03, 180, 220)
    for k in range(4): mix.tone(T + 3.8 + 0.4 * k, 500 + 50 * k, 0.1, 0.05, "pluck")
    bell(mix, T + 7.4); mix.chime(T + 10.0, (1318.5, 1568.0, 2093.0, 2637.0), 0.12); juggle(mix, T + 11.4, 0.14)
    mix.add(T + 15.8, B.word_yay(), 1.0, mouth="kid"); [mix.clap(T + 16.4 + 0.3 * k, 0.2) for k in range(6)]
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(14): mix.pop(T + 0.5 + k, 0.08)
    mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T): LK.party_audio(mix, T, L3, BPM3, TL.dur["party"], chords=("C", "Am", "F", "G"))
@a
def A_outro(mix, T): LK.outro_audio(mix, T)

MOUTH = {}

# ---------------- scene helpers ----------------
def os_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(12, 4), mirror=False); k.update(kw); s = k.pop("s", NS)
    return sc.actor("oscar", "oscar", x, feet, s, **k)
def pn_at(sc, x, feet, **kw):
    k = dict(z=3, arm=30, arm_l=-30, look=(-12, 4), mirror=False); k.update(kw); s = k.pop("s", YS)
    return sc.actor("penny", "penny", x, feet, s, **k)
def cast(sc, papa=True, kid=True, frog=True, star=True, oscar=True, penny=True):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 960 + 30 * math.sin(t * 0.9), 220 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if oscar: os_at(sc, NX, FL, z=3, arm=30 + 8 * br)
    if penny: pn_at(sc, YX, FL, z=2)
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def setup(sc):
    sc.hats = True; sc.choc = False; sc.donut = False; sc.frost = False; sc.sprinkles = False; sc.flowers = False
    sc.counter = True; sc.osjug = False
def background(sc):
    if sc.bg == "strip": return PO.strip_bg(sc.scroll)
    img = SHOP.copy()
    if sc.counter: counter(ImageDraw.Draw(img))
    return img
def post_actor(img, d, a, t, sc):
    if a["kind"] not in ("papa", "kid") or abs(a.get("tilt", 0.0)) > 60: return img
    if a["kind"] == "papa":
        if sc.choc: splats_on(d, a, t)
        if sc.donut: donut_on(d, a, t)
        if sc.sprinkles: sprinkles_on(d, a, t)
        if sc.frost: frosting_on(d, a, t); return img
        if sc.flowers: flowers_on(d, a, t); return img
    if sc.hats: chef_hat(d, a, t)
    return img
def bubble_adjust(who, a, hx, hy, sc):
    if who == "oscar" and (sc.osjug or a.get("juggle", 0) > 0.05):
        hx = hx - 420 if hx > 700 else hx + 420; hy = max(hy, 330)
    if who in ("papa", "kid") and sc.hats: hy -= 110
    if who == "papa" and (sc.frost or sc.flowers): hy -= 150
    return hx, max(150, hy)
def jl(sc, x, t, items, draw, w=300, h=250):
    sc.osjug = True
    sc.over.append(lambda img, d: LK.juggle_loop(d, x, FL - (S._OS_FT - 150) * NS, t, items, w, h, draw))
def cup_draw(d, ix, iy, it, k): cupcake(d, ix, iy + 60, 0.75, CUPC[it % 6])

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, oscar=False, penny=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    sc.under.append(lambda img, d: mixer(d, 1460, CTY))
    sc.under.append(lambda img, d: [cupcake(d, 1640 + 70 * k, CTY, 0.7, CUPC[k]) for k in range(3)])
    if u < 3.4: Kd.update(arm=170, arm_l=-60, laugh=u > 0.8, feet=hop(u, 6, 30), look=(30, -30))
    if 0.8 < u < 3.4: sc.word("BAKERY DAY!", 1000, 330, 110, PINK, u - 0.8)
    if 3.8 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True, look=(40, -10))
    if u > 7.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 30)); P.update(arm=150, arm_l=-150, laugh=True)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 620, "Let's Bake!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc): cast(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_icon(d, k, cx, cy):
    if k == 0:
        d.rounded_rectangle([cx - 45, cy - 40, cx + 45, cy + 55], radius=14, fill=(250, 245, 235), outline=OUTL, width=4)
        B.big_text(d, (cx, cy + 10), "F", 50, (200, 150, 90), 1.0)
    elif k == 1:
        for dx in (-25, 25): d.ellipse([cx + dx - 26, cy - 34, cx + dx + 26, cy + 34], fill=(255, 250, 240), outline=OUTL, width=4)
    elif k == 2:
        d.rounded_rectangle([cx - 55, cy - 50, cx + 55, cy + 55], radius=10, fill=(245, 245, 250), outline=OUTL, width=4)
        d.rounded_rectangle([cx - 40, cy - 15, cx + 40, cy + 40], radius=8, fill=(255, 170, 80), outline=OUTL, width=3)
    elif k == 3: cupcake(d, cx, cy + 50, 0.6)
    else: cake(d, cx, cy + 60, 0.38)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, oscar=False, penny=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: LK.plan_card(d, 1240, 330, 1000, 330, step, u, ["FLOUR", "EGGS", "OVEN", "FROSTING", "A BIG CAKE!"], plan_icon))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=240); sc.A["frog"].update(x=400)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1240, 600), "= A BIG CAKE!", 80, PINK, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, oscar=False, penny=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    Kd.update(x=240, look=(40, 0)); sc.A["frog"].update(x=380)
    if u < BELL_M + 1.4: sc.word("DING-A-LING!", 700, 330, 100, GOLD, u - BELL_M)
    ox = -200 + (800 + 200) * ease(clamp((u - 0.6) / 2.0)); yx = -400 + (480 + 400) * ease(clamp((u - 0.8) / 2.0))
    # the cupcake tray slides off the counter -> Oscar juggles the cupcakes
    tray_x = 1640 if u < SLIDE_M else 1640 - 300 * clamp((u - SLIDE_M) / 0.4)
    if u < SLIDE_M + 0.4:
        sc.under.append(lambda img, d: (d.rectangle([tray_x - 140, CTY - 12, tray_x + 140, CTY], fill=(200, 200, 210), outline=OUTL, width=3),
                                        [cupcake(d, tray_x - 90 + 90 * k, CTY - 12, 0.7, CUPC[k]) for k in range(3)]))
        P.update(x=1180, mirror=False, look=(40, 0))
        if u > SLIDE_M - 0.6: P.update(arm=170, arm_l=-170, mouth=0.9, brows=1)
    elif u < CATCH_M:
        r = (u - SLIDE_M - 0.4) / (CATCH_M - SLIDE_M - 0.4)
        for k in range(3):
            cx_, cy_ = arc((1340 - 90 + 90 * k, CTY), (ox - 120 + 120 * k, 420), r, 300)
            sc.over.append(lambda img, d, cx_=cx_, cy_=cy_, k=k: cupcake(d, cx_, cy_, 0.7, CUPC[k]))
        sc.word("WHOOPS!", 1300, 280, 110, RED, u - SLIDE_M)
        P.update(x=1180, mirror=False, arm=170, arm_l=-170, mouth=0.9, brows=1); Kd.update(arm=170, arm_l=-170, mouth=0.9, brows=1)
    else: P.update(x=1180, mirror=True, laugh=u > 9.0, arm=150 if u > 9 else 60, arm_l=-150 if u > 9 else -60, look=(-40, -10))
    jg = CATCH_M - 0.2 < u < 11.0
    os_at(sc, ox, FL, z=5, mirror=False, run=1.0 if u < 2.6 else 0.0, laugh=CATCH_M + 0.4 < u < 9.0, arm=170 if jg else 30, arm_l=-170 if jg else -30, look=(20, -10))
    if jg:
        jl(sc, ox, t, [0, 1, 2], cup_draw)
        if u < CATCH_M + 2.4: sc.word("JUGGLE TIME!", 1250, 200, 110, OSC, u - CATCH_M)
    elif u > 11.0: sc.under.append(lambda img, d: [cupcake(d, 1640 + 70 * k, CTY, 0.7, CUPC[k]) for k in range(3)])
    pn_at(sc, yx, FL, z=4, run=1.0 if u < 2.8 else 0.0, laugh=u > 10.4, sniff=clamp((u - 9.0) / 0.4) if 9.0 < u < 11.0 else 0.0)
    if 9.0 < u < 11.0: sc.over.append(lambda img, d: LK.scent_trail(d, ox, 420, yx + 40, FL - 230, clamp((u - 9.0) / 0.8), t))
    if u > 14.4: Kd.update(laugh=True, arm=150, arm_l=-150); sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 5)) * 60)
    if 9.0 < u < 12.0: sc.ui.append(lambda img, d: B.big_text(d, (900, 140), "OSCAR & PENNY!", 80, OSC, pop(u - 9.0, 0.3)))

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 200), ("papa", 860)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    O = sc.A["oscar"]; O.update(x=480, laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    Y = sc.A["penny"]; Y.update(x=1230, laugh=True, arm=140 - 20 * sw, arm_l=-140 + 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 2)) * 20)
    sc.A["frog"].update(x=340, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    sc.under.append(lambda img, d: mixer(d, 1460, CTY, t * (20 if li in (0, 1) else 3), 1.0 if li in (0, 1) else 0.0))
    if L is not None: sc.karaoke = L
    if li in (4, 5): O.update(laugh=False, mouth=0.6); jl(sc, 480, t, [0, 1, 2], cup_draw)
    if li in (6, 7): sc.over.append(lambda img, d: [d.line([(1600 + 60 * math.sin(j * 1.7), 300 + ((t * 300 + j * 47) % 400)), (1608 + 60 * math.sin(j * 1.7), 306 + ((t * 300 + j * 47) % 400))], fill=RC[j % 6], width=6) for j in range(24)])
    if li in (2, 3): Y.update(sniff=0.8, laugh=False)

@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); O = sc.A["oscar"]
    sc.A["kid"].update(look=(30, -10), x=240); sc.A["papa"].update(look=(30, -10), x=900); sc.A["frog"].update(x=380)
    n = sum(1 for st in COUNT_C if u >= st)
    O.update(x=560, arm=170 if n else 30, arm_l=-170 if n else -30, laugh=n == 5)
    sc.A["penny"].update(x=1230)
    if n: jl(sc, 560, t, list(range(n)), cup_draw)
    for k, st in enumerate(COUNT_C):
        if st - 0.5 < u < st:
            q = clamp((u - st + 0.5) / 0.5); ex, ey = arc((1230, 640), (560, 560), q, 200)
            sc.over.append(lambda img, d, ex=ex, ey=ey, k=k: cupcake(d, ex, ey + 60, 0.75, CUPC[k]))
            sc.A["penny"].update(arm=150, arm_l=-30)
        if st < u < st + 1.4: sc.word(str(k + 1), 560, 200, 110, RC[k], u - st)
    sc.ui.append(LK.dots_ui(n, 5))
    if u > 8.6: sc.ui.append(lambda img, d: B.big_text(d, (1450, 260), "5 cupcakes!", 100, PINK, pop(u - 8.6, 0.3)))
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)

# ---------------- TRY 1: the mixer on super-fast -> CHOCOLATE PAPA ----------------
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["oscar"]; F = sc.A["frog"]; Y = sc.A["penny"]
    Kd.update(x=220); F.update(x=360); O.update(x=520); Y.update(x=760)
    badge_ui(sc, 1, "THE MIXER!", ORANGE, None if u < 19.0 else False)
    P.update(x=1150, mirror=False, look=(40, 10))
    fast = 0.0 if u < FAST1 else clamp((u - FAST1) / 2.0)
    spin = t * (6 + 40 * fast) if MIX1 < u < SPLAT1 + 0.5 else 0.0
    sc.under.append(lambda img, d: mixer(d, 1460, CTY, spin, fast))
    if u < MIX1: P.update(arm=120, arm_l=-30)
    elif u < SPLAT1:
        P.update(arm=95, arm_l=-60, brows=1 if fast > 0.3 else 0, laugh=fast < 0.3, mouth=0.8 if fast > 0.6 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        if fast > 0: sc.word("WHIRRR!", 1460, 300, 100, ORANGE, u - FAST1); sc.shake = 3 * fast
    else:
        r = u - SPLAT1; sc.choc = r > 0.25
        if r < 0.8:
            for j in range(14):
                q = clamp(r / 0.4); a_ = -math.pi * (0.1 + 0.8 * j / 13)
                bx_, by_ = 1430 + 380 * q * math.cos(a_ - 0.4), CTY - 160 + 300 * q * math.sin(a_)
                sc.over.append(lambda img, d, bx_=bx_, by_=by_: d.ellipse([bx_ - 16, by_ - 16, bx_ + 16, by_ + 16], fill=CHOC))
            sc.shake = 6
        if r < 1.4: sc.word("SPLAT!", 1450, 260, 140, CHOC, r)
        P.update(arm=170, arm_l=-170, mouth=0.9 if r < 1.6 else None, laugh=r > 2.0, blink=0.3 < r < 0.8)
        if P.get("mouth") is None: P.pop("mouth", None)
        if 2.0 < r < 6.0 and not sc.hook: sc.word("CHOCOLATE PAPA!", 700, 300, 100, CHOC, r - 2.0)
        if r > 1.4: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 3.0: O.update(laugh=True, arm=170, arm_l=-170)
        if u > 12.8:
            q = u - 12.8; hy = B.head_y(PS, FL)
            fx, fy = arc((360, FL + 5), (1150 + 60, hy - 200), clamp(q / 0.8), 300)
            F.update(x=fx, feet=fy if q < 0.8 else hy - 200 - 20 * abs(math.sin(q * 5)), z=9, noshadow=True, laugh=q > 0.8)
        if u > 10.6: Y.update(laugh=True, arm=150, arm_l=-150)

# ---------------- TRY 2: spinning the dough -> DONUT PAPA ----------------
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["oscar"]; F = sc.A["frog"]; Y = sc.A["penny"]
    Kd.update(x=220); F.update(x=360); O.update(x=560); Y.update(x=1560, mirror=True)
    badge_ui(sc, 2, "THE DOUGH!", YEL, None if u < 19.0 else False)
    P.update(x=1100, mirror=False, look=(0, -40))
    hy = B.head_y(PS, FL)
    if u < SPIN2: P.update(arm=120, arm_l=-120)
    if u < DROP2:
        r = max(0.0, u - SPIN2); grow = 1 + 0.25 * r; hole = clamp((r - 2.0) / 1.5)
        dx_, dy_ = 1100, hy - 330 - 20 * math.sin(t * 8)
        def dough(img, d, grow=grow, hole=hole, dy_=dy_):
            w = 130 * grow; h = 40 * grow
            d.ellipse([dx_ - w, dy_ - h, dx_ + w, dy_ + h], fill=(245, 220, 170), outline=OUTL, width=5)
            if hole > 0: d.ellipse([dx_ - w * 0.55 * hole, dy_ - h * 0.45 * hole, dx_ + w * 0.55 * hole, dy_ + h * 0.45 * hole], fill=None, outline=OUTL, width=4) if hole < 0.2 else d.ellipse([dx_ - w * 0.55 * hole, dy_ - h * 0.45 * hole, dx_ + w * 0.55 * hole, dy_ + h * 0.45 * hole], fill=(200, 235, 225), outline=OUTL, width=4)
            d.arc([dx_ - w * 0.8, dy_ - h * 0.6, dx_ + w * 0.8, dy_ + h * 0.6], 200 + (t * 300) % 360, 260 + (t * 300) % 360, fill=(255, 240, 210), width=6)
        sc.over.append(dough)
        if u > SPIN2:
            P.update(arm=170, arm_l=-170, laugh=r < 3.0, mouth=0.8 if r > 3.5 else None, tilt=4 * math.sin(t * 8))
            if P.get("mouth") is None: P.pop("mouth", None)
            sc.word("SPIN!", 1450, 330, 100, YEL, (r * 1.2) % 1.0) if r < 3.0 else (sc.word("BIGGER...", 1450, 330, 100, ORANGE, r - 3.0) if r < 4.6 else None)
    else:
        r = u - DROP2; sc.donut = r > 0.25
        if r < 0.3:
            sc.over.append(lambda img, d: d.ellipse([1100 - 230, hy - 330 + 600 * r - 70, 1100 + 230, hy - 330 + 600 * r + 70], fill=(225, 165, 95), outline=OUTL, width=6))
        if r < 1.4: sc.word("FLOP!", 1450, 280, 130, ORANGE, r); sc.shake = 4 * max(0, 1 - r)
        P.update(arm=150, arm_l=-150, mouth=0.9 if r < 1.4 else None, laugh=r > 2.0, blink=0.2 < r < 0.6, look=(0, 0))
        if P.get("mouth") is None: P.pop("mouth", None)
        if 2.0 < r < 6.0 and not sc.hook: sc.word("DONUT PAPA!", 640, 300, 110, PINK, r - 2.0)
        if r > 1.4: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 3.0: O.update(laugh=True, arm=170, arm_l=-170)
        if u > 12.8:
            q = u - 12.8; fx, fy = arc((360, FL + 5), (1100 + 150, hy + 140), clamp(q / 0.8), 300)
            F.update(x=fx, feet=fy if q < 0.8 else hy + 140 - 10 * abs(math.sin(q * 5)), z=9, noshadow=True, laugh=q > 0.8)
        if u > 15.0: Y.update(laugh=True, arm=150, arm_l=-150)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "MIX!", 180, ORANGE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "BAKE!", 180, RED, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "YUM!", 190, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, OSC, y=300))
    for nm in ("kid", "papa", "oscar", "penny"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: sw = math.sin(u * 8); a_.update(arm=95 + 50 * sw, arm_l=-95 - 50 * sw, mouth=0.8)
        if 5.4 < u < 8.4: a_.update(arm=170, arm_l=-170, feet=FL - 40 * abs(math.sin(u * 5)), laugh=True)
        if 9.4 < u < 13.4: a_.update(laugh=True, arm=60, arm_l=-60, tilt=8 * math.sin(u * 6))
    if 9.4 < u < 13.4: sc.over.append(lambda img, d: [cupcake(d, 300 + 330 * j, 520 + 30 * math.sin(u * 4 + j), 0.8, CUPC[j]) for j in range(5)])

@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; O = sc.A["oscar"]
    sc.A["papa"].update(x=470, look=(40, -20)); O.update(x=1500, look=(-30, 10), mirror=True); sc.A["kid"].update(x=150, look=(40, -20))
    sc.A["penny"].update(x=1760, mirror=True)
    wig = 10.4 < u < 11.0; lift = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0; sh = 4.0 < u < 7.0
    def cups(img, d):
        for i, x in enumerate(CUPX):
            xx = x + (90 * math.sin(u * 5 + i * 2.1) if sh else 0) + (10 * math.sin(t * 25) if (wig and i == 2) else 0)
            y = FL - 10 - (230 * lift if i == 2 else 0)
            col = [(255, 160, 190), (150, 200, 255), (255, 220, 120)][i]
            d.polygon([(xx - 110, y), (xx + 110, y), (xx + 80, y - 170), (xx - 80, y - 170)], fill=col, outline=OUTL)
            d.line([(xx - 110, y), (xx + 110, y), (xx + 80, y - 170), (xx - 80, y - 170), (xx - 110, y)], fill=OUTL, width=6)
            for k in range(5): d.line([(xx - 80 + 40 * k, y - 165), (xx - 100 + 50 * k, y - 5)], fill=tuple(int(v * 0.85) for v in col), width=4)
    sc.over.append(cups)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (CUPX[2], FL - 60), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=CUPX[2], feet=FL - 10 - 120 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
        sc.word("PEEKABOO!", CUPX[2], 380, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, CUPX[2], 600, u - 11.6, 26, seed=4))
    if sh: sc.word("SHUFFLE, SHUFFLE!", 960, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (900, 140), "Which cup is Froggy under?", 84, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, CUPX[i], 620, 90, [PINK, BLUE, ORANGE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", CUPX[2], 560, 90, PINK, u - 10.4)
    if u > 13.6: O.update(laugh=True, juggle=1.0 if u < 16 else 0.0)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the frosting bag -> CUPCAKE PAPA (hook) ----------------
def frosting_bag(d, x, y, rot=0.0, sq=0.0):
    ca, sa = math.cos(rot), math.sin(rot)
    def P(px, py): return (x + px * ca - py * sa, y + px * sa + py * ca)
    w = 70 * (1 - 0.3 * sq)
    pts = [P(-w, -110), P(w, -110), P(10, 90), P(-10, 90)]
    d.polygon(pts, fill=(250, 250, 255), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=5)
    d.polygon([P(-w * 0.8, -40), P(w * 0.8, -40), P(10, 85), P(-10, 85)], fill=FROST)
    d.polygon([P(-14, 88), P(14, 88), P(0, 120)], fill=(200, 200, 210), outline=OUTL)
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["oscar"]; F = sc.A["frog"]; Y = sc.A["penny"]
    Kd.update(x=220); F.update(x=360); O.update(x=560); Y.update(x=1650, mirror=True)
    badge_ui(sc, 3, "THE FROSTING!", RED, None if u < 20.0 else False)
    hy = B.head_y(PS, FL)
    P.update(x=1150, mirror=False)
    sc.under.append(lambda img, d: cupcake(d, 1450, CTY, 1.0, CREAM, False))
    if u < SPLOT3:
        sq = 0.0 if u < SQZ3 else clamp((u - SQZ3) / (SPLOT3 - SQZ3))
        rot = -2.6 + 1.2 * clamp((u - SQZ3 - 1.4) / 0.6) if u > SQZ3 else -2.2     # the tip slowly turns toward his head
        bx_, by_ = 1260, hy + 80
        sc.over.append(lambda img, d: frosting_bag(d, bx_, by_, rot, sq))
        P.update(arm=120, arm_l=-120, look=(40, -10), brows=1 if sq > 0.5 else 0, mouth=0.7 if sq > 0.7 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        if u > SQZ3: sc.word("SQUEEZE...", 1450, 300, 100, PINK, u - SQZ3)
        if sq > 0.8: sc.word("HARDER!", 1450, 420, 80, RED, u - SQZ3 - 1.9)
    else:
        r = u - SPLOT3; sc.frost = True; sc.hats = r < 0.2
        if r < 0.5: sc.over.append(lambda img, d: [d.ellipse([1150 + 260 * math.cos(j) - 30, hy - 200 + 160 * math.sin(j) - 30, 1150 + 260 * math.cos(j) + 30, hy - 200 + 160 * math.sin(j) + 30], fill=FROST, outline=OUTL, width=3) for j in range(8)])
        if r < 1.4: sc.word("SPLOOSH!", 1500, 300, 130, PINK, r); sc.shake = 5 * max(0.0, 1 - r)
        P.update(arm=150 + 15 * math.sin(r * 5), arm_l=-150 - 15 * math.sin(r * 5), mouth=0.8 if r < 1.6 else None, laugh=r > 6.0, blink=r < 0.4,
                 feet=FL - (abs(math.sin(r * 4)) * 30 if 2 < r < 6 else 0))
        if P.get("mouth") is None: P.pop("mouth", None)
        if 0.6 < r < 4.2 and not sc.hook: sc.word("CUPCAKE PAPA!", 640, 300, 110, PINK, r - 0.6)
        if r > 1.2: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if 10.0 < u < 13: O.update(laugh=True, arm=170, arm_l=-170)
        if u > 12.2:
            q = u - 12.2; fx, fy = arc((360, FL + 5), (1150 - 230, hy - 70), clamp(q / 0.8), 300)
            F.update(x=fx, feet=fy if q < 0.8 else hy - 70 - 8 * abs(math.sin(q * 5)), z=9, noshadow=True, laugh=q > 0.8, mouth=0.8 if q > 0.8 and (q * 3) % 1 < 0.5 else None)
            if F.get("mouth") is None: F.pop("mouth", None)
            if 0.8 < q < 2.6: sc.word("NOM NOM!", 760, 420, 80, GREEN, q - 0.8)
        if u > 15.4: P.update(laugh=True)
        if u > 18.0:
            q = u - 18.0; Y.update(x=1650 - 300 * ease(clamp(q / 0.8)), sniff=1.0 if q < 2.2 else 0.0, laugh=q > 2.2)
            if q < 2.0: sc.over.append(lambda img, d: LK.scent_trail(d, 1150, hy - 300, 1650 - 300 * ease(clamp(q / 0.8)) - 40, FL - 230, clamp(q / 0.6), t))

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 180))

# ---------------- TRY 4: the sprinkle jar -> SPRINKLE PAPA ----------------
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["oscar"]; F = sc.A["frog"]; Y = sc.A["penny"]
    Kd.update(x=220); F.update(x=360); O.update(x=520); Y.update(x=760)
    badge_ui(sc, 4, "THE SPRINKLES!", PURP, None if u < 17.0 else False)
    P.update(x=1150, mirror=False, look=(30, -20))
    hy = B.head_y(PS, FL)
    sc.under.append(lambda img, d: cake(d, 1560, CTY, 0.55))
    if u < POP4:
        jx, jy = 1280 + (25 * math.sin(t * 25) if u > SHAKE4 else 0), hy + 20
        def jar(img, d, jx=jx, jy=jy):
            d.rounded_rectangle([jx - 55, jy - 90, jx + 55, jy + 60], radius=20, fill=(235, 245, 255), outline=OUTL, width=5)
            rnd = random.Random(2)
            for j in range(30): px_, py_ = jx + rnd.uniform(-40, 40), jy + rnd.uniform(-60, 50); d.line([(px_ - 6, py_), (px_ + 6, py_ + 2)], fill=RC[j % 6], width=5)
            d.rounded_rectangle([jx - 60, jy - 115, jx + 60, jy - 85], radius=10, fill=PINK, outline=OUTL, width=4)
        sc.over.append(jar)
        P.update(arm=120 + (25 * math.sin(t * 25) if u > SHAKE4 else 0), arm_l=-60, laugh=u < SHAKE4 + 1.0, brows=1 if u > SHAKE4 + 1.0 else 0)
        if u > SHAKE4: sc.word("SHAKE, SHAKE!", 1500, 300, 100, PURP, u - SHAKE4)
    else:
        r = u - POP4; sc.sprinkles = r > 0.3
        if r < 1.0:
            rnd = random.Random(int(r * 10))
            sc.over.append(lambda img, d: [d.line([(1150 + rnd.uniform(-300, 300) * min(1, r * 2), hy - 200 + rnd.uniform(-100, 400) * min(1, r * 2)), (1160 + rnd.uniform(-300, 300) * min(1, r * 2), hy - 200 + rnd.uniform(-100, 400) * min(1, r * 2))], fill=RC[j % 6], width=7) for j in range(60)])
            sc.over.append(lambda img, d: d.rounded_rectangle([1280 - 60, hy - 95 - 500 * r, 1280 + 60, hy - 65 - 500 * r], radius=10, fill=PINK, outline=OUTL, width=4))
        if r < 1.4: sc.word("POP!", 1450, 260, 140, PURP, r)
        P.update(arm=170, arm_l=-170, mouth=0.9 if r < 1.4 else None, laugh=r > 2.0, blink=0.2 < r < 0.7)
        if P.get("mouth") is None: P.pop("mouth", None)
        if 3.4 < r < 7.4 and not sc.hook: sc.word("SPRINKLE PAPA!", 1450, 300, 100, PURP, r - 3.4)
        if r > 1.4: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if u > 12.0: O.update(laugh=True, arm=170, arm_l=-170)
        if u > 9.6:
            q = u - 9.6; fx, fy = arc((360, FL + 5), (1150 + 60, hy - 200), clamp(q / 0.8), 300)
            F.update(x=fx, feet=fy if q < 0.8 else hy - 200 - 10 * abs(math.sin(q * 4)), z=9, noshadow=True, laugh=q > 0.8)
        if u > 15.6: P.update(arm=170, arm_l=-60, laugh=True); Y.update(laugh=True, arm=150, arm_l=-150)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=860, feet=FL)
    sc.A["oscar"].update(x=1150, look=(-10, 20), brows=2, mirror=True)
    sc.A["penny"].update(x=1420, brows=2, mirror=True)
    sc.A["kid"].update(brows=2, look=(20, 10), x=560, arm=120, arm_l=-30); sc.A["frog"].update(x=680)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); O = sc.A["oscar"]; P = sc.A["papa"]; Kd = sc.A["kid"]; Y = sc.A["penny"]
    O.update(x=1100, arm=150, arm_l=-40, look=(-10, 10), mirror=True); Y.update(x=1300, mirror=True); P.update(look=(30, 10), x=820); Kd.update(x=500); sc.A["frog"].update(x=640)
    sc.ui.append(LK.steps_ui(u, STEPS))
    sc.under.append(lambda img, d: mixer(d, 1560, CTY, t * (3 if 1.0 < u < 3.6 else 0)))
    if 1.0 < u < 3.6: sc.word("MIX SLOW!", 1600, 330, 80, ORANGE, u - 1.0)
    elif 3.6 <= u < 5.4: sc.word("SQUEEZE GENTLY!", 1550, 330, 80, PINK, u - 3.6)
    elif 5.4 <= u < 7.4: sc.word("LID ON TIGHT!", 1600, 330, 80, PURP, u - 5.4)
    elif 7.4 <= u < 10.6: O.update(laugh=True, arm=170, arm_l=-170); Y.update(laugh=True); sc.word("TOGETHER!", 1100, 300, 90, GREEN, u - 7.4)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: Y.update(laugh=True, sniff=0.6)

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in CL_T if t >= x)
    def row(img, d):
        d.rounded_rectangle([440, 40, 1560, 200], radius=40, fill=(255, 255, 255), outline=OUTL, width=6)
        for k in range(10):
            x, y = 520 + 110 * k, 120
            if k < n: q = pop(t - CL_T[k], 0.3); cupcake(d, x, y + 50, 0.55 * (0.6 + 0.4 * q), CUPC[k % 6])
            else: d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(215, 225, 240))
    sc.ui.append(row)
    sc.under.append(lambda img, d: [cupcake(d, 1360 + 100 * (j % 5), CTY - (0 if j < 5 else 0), 0.6, CUPC[j % 6]) for j in range(min(n, 5))])
    jump = any(ht < t < ht + 0.45 for ht in CL_T)
    for nm, x in (("kid", 180), ("papa", 560)):
        sc.A[nm].update(x=x, laugh=True, arm=95 + 60 * math.sin(ph * math.pi), arm_l=-95 + 60 * math.sin(ph * math.pi), tilt=8 * math.sin(ph * math.pi), feet=FL - (20 if jump else 0))
    sc.A["oscar"].update(x=900, laugh=True, arm=170, arm_l=-170, feet=FL - (30 if jump else 0))
    if n > 5: jl(sc, 900, t, list(range(min(4, n - 5))), cup_draw, 280, 230)
    sc.A["penny"].update(x=1200, sniff=0.5 + 0.5 * math.sin(ph * math.pi), laugh=True)
    sc.A["frog"].update(x=360, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(CL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), 520 + 110 * k, 290, 90, RC[k % 6], t - ht)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy hops on the cake cart and it rolls out of the door ----------------
def cart_x(u): return 1450 if u < ROLL_U else 1450 + 60 * (u - ROLL_U) + 45 * (u - ROLL_U) ** 2
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cxx = cart_x(u); sc.counter = False
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; O = sc.A["oscar"]; Y = sc.A["penny"]
    P.update(x=820); Kd.update(x=520); O.update(x=1060, mirror=False); Y.update(x=260, mirror=False); F.update(x=660)
    spin = (cxx - 1450) / 36
    if cxx < W + 400:
        sc.under.append(lambda img, d: (cart(d, cxx, FL, 1.0, t, spin), cake(d, cxx - 20, FL - 120, 0.75)))
    top = FL - 120 - 285 * 0.75
    if u < HOPIN_U: cheer(sc, "kid", u)
    elif u < HOPIN_U + 0.8: fx, fy = arc((660, FL + 5), (1450 + 120, FL - 120), (u - HOPIN_U) / 0.8, 380); F.update(x=fx, feet=fy, z=9, noshadow=True)
    elif cxx < W + 300: F.update(x=cxx + 120, feet=FL - 120 + 2 * math.sin(t * 9), z=9, noshadow=True, arm=150, arm_l=-150, laugh=True)
    else: F.update(nodraw=True)
    if ROLL_U < u < ROLL_U + 1.6: sc.word("UH-OH! ROLLING!", 1150, 300, 100, RED, u - ROLL_U)
    if 6.4 < u < 8.4: sc.word("DING-A-LING!", 1700, 340, 90, GOLD, u - 6.4)
    if u > ROLL_U: P.update(arm=170, arm_l=-60, look=(40, 0), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, 0), laugh=False)
    if 11.6 < u < 14.0: O.update(laugh=True, arm=170, arm_l=-60)
    if u > 14.0:
        P.update(x=820 + 1400 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8, mirror=False)
        Kd.update(x=520 + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8, mirror=False)
        sc.A["star"].update(x=960 + 1000 * ease(clamp((u - 15.4) / 2.0)))
        O.update(x=1060 + 1200 * ease(clamp((u - 14.6) / 1.6)), run=1.0, mirror=False)
        Y.update(x=260 + 2000 * ease(clamp((u - 14.2) / 2.2)), run=1.0, mirror=False)

# ---------------- chase down the town street ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def cart_ahead(sc, x, u, t):
    sc.back.append(lambda img, d: (cart(d, x, FL, 0.8, t, u * 8), cake(d, x - 16, FL - 96, 0.6)))
    sc.actor("frog", "frog", x + 100, FL - 96 + 2 * math.sin(t * 9), 0.4, z=0, noshadow=True, arm=150, arm_l=-150, laugh=True)
def flower_pot(d, x):
    d.polygon([(x - 90, FL - 150), (x + 90, FL - 150), (x + 65, FL), (x - 65, FL)], fill=(215, 120, 70), outline=OUTL)
    d.line([(x - 90, FL - 150), (x + 90, FL - 150), (x + 65, FL), (x - 65, FL), (x - 90, FL - 150)], fill=OUTL, width=5)
    for j in range(5):
        fx_, fy_ = x - 70 + 35 * j, FL - 200 - 30 * (j % 2)
        d.line([(fx_, fy_), (fx_, FL - 150)], fill=(80, 150, 60), width=5)
        d.ellipse([fx_ - 18, fy_ - 18, fx_ + 18, fy_ + 18], fill=[PINK, YEL, (190, 140, 240)][j % 3], outline=OUTL, width=3)
def awning(d, x):
    for q in range(8):
        c = (90, 160, 240) if q % 2 == 0 else (255, 255, 255)
        d.polygon([(x - 400 + 100 * q, FL - 560), (x - 300 + 100 * q, FL - 560), (x - 300 + 100 * q, FL - 470), (x - 400 + 100 * q, FL - 470)], fill=c, outline=OUTL)
    for q in range(8): d.chord([x - 400 + 100 * q, FL - 500, x - 300 + 100 * q, FL - 440], 0, 180, fill=(90, 160, 240) if q % 2 == 0 else (255, 255, 255), outline=OUTL, width=3)
    for sx in (-1, 1): d.rectangle([x + sx * 400 - 8, FL - 560, x + sx * 400 + 8, FL], fill=(120, 120, 130), outline=OUTL, width=3)
def puddle(d, x):
    d.ellipse([x - 250, FL - 25, x + 250, FL + 40], fill=(120, 190, 240), outline=OUTL, width=5)
    d.arc([x - 150, FL - 10, x + 60, FL + 20], 200, 340, fill=(220, 240, 255), width=5)
def flower_cart(d, x):
    cart(d, x, FL, 0.9)
    for j in range(14):
        fx_, fy_ = x - 160 + 25 * j, FL - 150 - 40 * abs(math.sin(j * 1.3))
        d.ellipse([fx_ - 22, fy_ - 22, fx_ + 22, fy_ + 22], fill=[PINK, YEL, (255, 255, 255), (190, 140, 240), RED][j % 5], outline=OUTL, width=3)
        d.ellipse([fx_ - 7, fy_ - 7, fx_ + 7, fy_ + 7], fill=ORANGE)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    cart_ahead(sc, chase_hx(u), u, t)
    P = LK.runner(sc, "papa", PXC, FL, PS, u); Kd = LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    def at(ev): return gx(ev) - sc.scroll
    evs = [("hop", EV[0][1], flower_pot, "back", "HOP!", PURP), ("duck", EV[1][1], awning, "over", "DUCK!", GREEN),
           ("slide", EV[2][1], puddle, "under", "SPLASH!", BLUE), ("bump", EV[3][1], flower_cart, "mid", "BUMP!", PINK)]
    if LK.chase_events(sc, P, Kd, u, PAPA_LAG, PXC, FL, evs, at): sc.flowers = True
    su = EV[3][1] + PAPA_LAG
    if su < u < su + 1.6: sc.word("FLOWER PAPA!", 1450, 430, 100, PINK, u - su - 0.3)
    os_at(sc, PXC + 330 + 20 * math.sin(u * 2), FL - abs(math.sin(u * 5 + 2)) * 18, z=3, mirror=False, run=1.0, arm=95, arm_l=-95, tilt=8)
    pn_at(sc, KXC - 300 + 20 * math.sin(u * 1.7), FL - abs(math.sin(u * 5 + 1)) * 14, z=0, mirror=False, run=1.0, arm=95, arm_l=-95, sniff=0.8 if u > 40 else 0.0)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT CAKE!", u + 0.3, RED, y=300))

def quiz_icon(d, i, cx, cy, s):
    if i == 0: bread(d, cx, cy, 1.2 * s)
    elif i == 1:
        for (dx, dy, r) in ((-38, -45, 22), (38, -45, 22), (0, 0, 55)): d.ellipse([cx + dx * s - r * s, cy + dy * s - r * s, cx + dx * s + r * s, cy + dy * s + r * s], fill=(190, 130, 80), outline=OUTL, width=4)
        for sx in (-1, 1): d.ellipse([cx + sx * 18 * s - 6 * s, cy - 12 * s, cx + sx * 18 * s + 6 * s, cy, ], fill=OUTL)
    else:
        d.polygon([(cx - 70 * s, cy + 30 * s), (cx + 70 * s, cy + 30 * s), (cx + 70 * s, cy + 5 * s), (cx + 10 * s, cy - 10 * s), (cx - 10 * s, cy - 50 * s), (cx - 70 * s, cy - 50 * s)], fill=(90, 150, 230), outline=OUTL)
        d.rectangle([cx - 70 * s, cy + 22 * s, cx + 70 * s, cy + 38 * s], fill=(255, 255, 255), outline=OUTL, width=3)
@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED; sc.flowers = True
    cart_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    LK.runner(sc, "papa", PXC, FL, PS, u); LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    sc.veil = 0.55; sc.bubbles = False
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What goes in the oven?", 90, ORANGE, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Bread"), ("B", "A teddy bear"), ("C", "A shoe")], u - 1.0, 0 if u > 11.0 else None, quiz_icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "BREAD! Yum, yum!", 100, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = 21 * W + 300; sc.flowers = u < HEAD_U
    hy = B.head_y(PS, FL); ox = 1150; CX_ = 1600
    # Penny sniffs the way, the cart rolls in and bumps the curb
    cxx = CX_ + 500 * (1 - ease(clamp(u / BUMP_U))) if u < BUMP_U else CX_
    sc.under.append(lambda img, d: d.rectangle([CX_ + 230, FL - 40, W, FL + 10], fill=(170, 170, 178), outline=OUTL, width=4))
    if u < BUMP_U:
        sc.back.append(lambda img, d: (cart(d, cxx, FL, 0.9, t, u * 6), cake(d, cxx - 16, FL - 108, 0.68)))
        sc.actor("frog", "frog", cxx + 110, FL - 108, 0.42, z=0, noshadow=True, laugh=True, arm=150, arm_l=-150)
        if SNIFFL_U < u < BUMP_U: sc.under.append(lambda img, d: LK.scent_trail(d, 380, FL - 230, cxx - 40, FL - 300, clamp((u - SNIFFL_U) / 1.0), t))
    else:
        sc.back.append(lambda img, d: cart(d, CX_, FL, 0.9, t, 0))
        if u < BUMP_U + 0.6: sc.word("BUMP!", CX_, 300, 130, RED, u - BUMP_U); sc.shake = 6
    if BUMP_U < u < CATCH_U:
        q = (u - BUMP_U) / (CATCH_U - BUMP_U)
        cx2, cy2 = arc((CX_ - 16, FL - 108), (ox, FL - 330), q, 380)
        sc.over.append(lambda img, d: cake(d, cx2, cy2, 0.6 * (1 - 0.2 * q)))
        for k in range(2):
            ix, iy = arc((CX_ + 60 * k, FL - 200), (ox - 120 + 240 * k, FL - 560), q, 300)
            sc.over.append(lambda img, d, ix=ix, iy=iy, k=k: cupcake(d, ix, iy, 0.7, CUPC[k]))
        fx, fy = arc((CX_ + 110, FL - 108), (ox, FL - 560), q, 420)
        sc.actor("frog", "frog", fx, fy, 0.42, z=9, noshadow=True, rot=q * 360, mouth=0.9)
        sc.word("WHOOSH!", 1300, 260, 120, RED, u - BUMP_U)
    elif u >= CATCH_U:
        # Oscar holds the cake up on one paw and juggles the cupcakes + Froggy with the other
        sc.over.append(lambda img, d: cake(d, ox + 110, FL - (S._OS_FT - 330) * NS + 30, 0.42))
        if u < HEAD_U:
            q = u - CATCH_U; jx, jy = ox - 60, FL - (S._OS_FT - 150) * NS
            jl(sc, jx, t, [0, "frog", 1], lambda d, ix, iy, it, k: None if it == "frog" else cupcake(d, ix, iy + 60, 0.7, CUPC[it]), 260, 260)
            ph = (t * 1.6 + 1 / 3) % 1.0
            if ph < 0.5: qq = ph / 0.5; fxx = jx - 130 + 260 * qq; fyy = jy - 4 * 260 * qq * (1 - qq)
            else: qq = (ph - 0.5) / 0.5; fxx = jx + 130 - 260 * qq; fyy = jy + 30 * math.sin(math.pi * qq)
            sc.actor("frog", "frog", fxx, fyy + 50, 0.4, z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
            if q < 2.4: sc.word("JUGGLE TIME!", 1250, 200, 110, OSC, q)
        else:
            q = u - HEAD_U; fx, fy = arc((ox - 60, FL - 560), (PX - 120, hy - 250), clamp(q / 0.8), 300)
            sc.actor("frog", "frog", fx, fy if q < 0.8 else hy - 250 - 20 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.5, z=8, noshadow=True, laugh=True)
            sc.over.append(lambda img, d: [cupcake(d, ox - 160 + 70 * k, FL, 0.6, CUPC[k]) for k in range(2)])
    jg = CATCH_U - 0.3 < u
    os_at(sc, ox, FL, z=5, mirror=False, arm=170 if jg else 60, arm_l=-170 if jg and u < HEAD_U else -60, laugh=u > CATCH_U + 0.4, look=(20, -30))
    pn_at(sc, 380, FL, z=6, mirror=False, sniff=1.0 if SNIFFL_U < u < BUMP_U + 0.5 else 0.0, laugh=u > HEAD_U, arm=150 if u > CATCH_U else 30, arm_l=-150 if u > CATCH_U else -30)
    if SNIFFL_U < u < SNIFFL_U + 2.0: sc.word("SNIFF, SNIFF!", 380, 330, 90, PNC, u - SNIFFL_U)
    sc.actor("papa", "papa", PX - 120, hop(u, 6, 30) if HEAD_U + 0.8 < u < HEAD_U + 3 else FL, PS, z=4, mirror=False, arm=170 if u > BUMP_U else 30, arm_l=-170 if u > BUMP_U else -30,
             laugh=u > HEAD_U + 0.6, look=(40, -20), brows=1 if BUMP_U < u < HEAD_U else 0)
    sc.actor("kid", "kid", 150, hop(u, 7, 40) if HEAD_U + 0.8 < u < HEAD_U + 4 else FL, KS, z=5, mirror=False, arm=150 if u > BUMP_U else 40, arm_l=-150 if u > BUMP_U else -30, laugh=u > HEAD_U + 0.6, look=(30, -20))
    sc.actor("star", "star", 420 + 40 * math.sin(t), 200 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > HEAD_U + 1.4: sc.over.append(lambda img, d: [heart(d, 420 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])

# ---------------- FINAL: the proper bake all together + the big cake party ----------------
@v
def V_final(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["oscar"]; Y = sc.A["penny"]; F = sc.A["frog"]
    if u < 10.0:
        P.update(x=1150, mirror=False, arm=95 + 20 * math.sin(u * 3), arm_l=-60, laugh=True); Kd.update(x=760, mirror=False, laugh=True, arm=150, arm_l=-40)
        O.update(x=500); Y.update(x=300, mirror=False, sniff=0.5 if u < 3 else 0.0)
        sc.under.append(lambda img, d: mixer(d, 1460, CTY, t * 3))
        if 3.6 < u: sc.under.append(lambda img, d: cupcake(d, 1700, CTY, 0.9, FROST))
        if 0.6 < u < 3.4: sc.word("MIX SLOW!", 1500, 300, 90, ORANGE, u - 0.6)
        if 3.6 < u < 6.4: sc.word("SQUEEZE GENTLY!", 1500, 300, 90, PINK, u - 3.6)
        if 7.0 < u < 9.6: sc.word("TOGETHER!", 1100, 260, 120, GREEN, u - 7.0); cheer(sc, "kid", u)
    else:
        r = u - 10.0
        sc.under.append(lambda img, d: cake(d, 1560, CTY, 0.95, 5, True, t))
        P.update(x=1100, mirror=False, laugh=True, arm=150, arm_l=-60); Kd.update(x=760, mirror=False, laugh=True)
        O.update(x=500, laugh=True); Y.update(x=300, laugh=True, sniff=0.6 if r < 2 else 0.0)
        jl(sc, 500, t, [0, 1, 2, 3], cup_draw)
        F.update(x=1560, feet=CTY - 300 - abs(math.sin(u * 4)) * 30, z=9, noshadow=True, laugh=True)
        if r < 2.4: sc.word("CAKE FOR EVERYONE!", 1000, 200, 90, PINK, r)
        if r > 4.0: cheer(sc, "kid", u)
        if u > 15.4: sc.word("BEST BAKERY DAY!", 900, 600, 90, OSC, u - 15.4)

@v
def V_dance(sc):
    u, t = sc.u, sc.t; cast(sc); sc.under.append(lambda img, d: cake(d, 1600, CTY, 0.8, 5, True, t))
    for i, (nm, x) in enumerate((("kid", 200), ("papa", 600), ("oscar", 960), ("penny", 1200))):
        sw = math.sin(u * math.pi * 1.0 + i)
        sc.A[nm].update(x=x, arm=95 + 60 * sw, arm_l=-95 + 60 * sw, laugh=True, tilt=14 * sw, feet=FL - (30 if int(u * 2 + i) % 2 else 0))
    sc.A["frog"].update(x=360, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=600)
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "BAKER DANCE!", u + 0.4, PINK, y=300))
    if 9 < u < 13: sc.A["penny"].update(sniff=0.6)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc); sc.under.append(lambda img, d: cake(d, 1600, CTY, 0.8, 5, True, t))
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 200), ("papa", 600)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["oscar"].update(x=960 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 30, juggle=1.0, balls=[CUPC[0], CUPC[1], CUPC[2]], laugh=True)
    sc.A["penny"].update(x=1200, laugh=True, feet=FL - abs(math.sin(ph * math.pi / 2 + 1)) * 20)
    sc.A["frog"].update(x=360, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=600)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "BAKERY PARTY!", u + 0.4, PINK, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); sc.under.append(lambda img, d: cake(d, 1600, CTY, 0.8, 5, True, t))
    sc.A["papa"].update(x=600); sc.A["kid"].update(x=200); sc.A["frog"].update(x=360)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["oscar"].update(x=960, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["penny"].update(x=1200, arm=150, arm_l=-150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.A["star"].update(x=960, feet=600)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Mix slow, squeeze gently... see you soon!", 60, PINK, pop(u - 9.0, 0.3)))

def frame(t): return LK.frame(sys.modules[__name__], t)

# ---------------- covers ----------------
_stick = TY._stick
def _shop_bg(cx, cy, blur=3):
    img = SHOP.filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 235), (255, 205, 225), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=110)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def _papa_cover(img, x, feet, s, **kw):
    _stick(img, B.char_layer("papa", s, mirror=True, **kw), x, feet, 12)
    return dict(x=x, s=s, feet=feet, kind="papa", mirror=True)
def thumb_a(path):
    """CUPCAKE PAPA?! - a giant pink frosting swirl and a cherry on Papa's head."""
    img = _shop_bg(1000, 420); d = ImageDraw.Draw(img)
    a_ = _papa_cover(img, 1000, 1250, 0.8, mouth=0.9, arm=165, arm_l=-165, brows=1); d = ImageDraw.Draw(img)
    frosting_on(d, a_, 0.3)
    S.oscar_sticker(img, 0.5, 1740, 1070, 12, t=0.9, juggle=1.0, laugh=True, balls=[CUPC[0], CUPC[1], CUPC[2]]); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-60), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["CUPCAKE", "PAPA?!"], 360, 30, [160, 180], [PINK, (230, 60, 110)])
    B.bubble(d, 1640, 90, "SPLOOSH!", PINK, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """DONUT PAPA?! - a giant frosted donut round Papa's neck."""
    img = _shop_bg(1000, 420); d = ImageDraw.Draw(img)
    a_ = _papa_cover(img, 1000, 1180, 0.85, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    donut_on(d, a_, 0.3); chef_hat(d, a_, 0.3)
    S.oscar_sticker(img, 0.5, 1740, 1070, 12, t=0.9, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    S.penny_sticker(img, 0.45, 240, 1090, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["DONUT", "PAPA?!"], 360, 30, [170, 180], [ORANGE, PINK])
    B.bubble(d, 1640, 90, "FLOP!", ORANGE, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """SPRINKLE PAPA?! - rainbow sprinkles all over Papa."""
    img = _shop_bg(1000, 420); d = ImageDraw.Draw(img)
    a_ = _papa_cover(img, 1000, 1180, 0.85, mouth=0.9, arm=170, arm_l=-170, brows=1); d = ImageDraw.Draw(img)
    sprinkles_on(d, a_, 0.3); chef_hat(d, a_, 0.3)
    rnd = random.Random(4)
    for j in range(120):
        px_, py_ = rnd.uniform(500, 1500), rnd.uniform(150, 1000); d.line([(px_ - 10, py_), (px_ + 10, py_ + 4)], fill=RC[j % 6], width=8)
    S.oscar_sticker(img, 0.5, 1740, 1070, 12, t=0.9, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SPRINKLE", "PAPA?!"], 360, 30, [150, 180], [PURP, PINK])
    B.bubble(d, 1640, 90, "POP!", PURP, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_bakery_mix_up", (W, H))
