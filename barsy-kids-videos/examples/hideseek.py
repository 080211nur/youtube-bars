"""Papa's Hide-and-Seek Mix-Up! - 16:9 story cartoon, ~8 min (2026-12-27, second long video of the day: PENNY THE PIGLET
is the super seeker with her sniffing nose).
Setting: HOME, a cosy LIVING ROOM (couch, window with long curtains, a floor lamp, a tall COAT CLOSET, a big round rug),
a scrolling HALLWAY of the house for the chase, and the PLAYROOM with the toy box at the end of the hall.
Story: Penny comes over to play -> PLAN count / hide / seek / find = HIDE-AND-SEEK! -> SONG 1 "Hide and Seek" -> count 5
hiding spots -> TRY 1 Papa hides behind the curtain, his feet stick out, Penny tugs and he spins out wrapped up =
BURRITO PAPA -> TRY 2 Papa puts the lampshade on his head and stands still, Froggy pulls the lamp cord, his head lights
up, ACHOO! = LAMP PAPA -> call & response READY OR NOT / HERE I COME / FOUND YOU -> which cushion is Froggy under? ->
TRY 3 Papa squeezes into the coat closet, BUMP THUMP, the doors burst and hats rain down into a tower on his head =
HAT PAPA (hook) -> sub BONK -> TRY 4 Papa hides under the rug and the lump crawls around the room = RUG PAPA -> sad ->
Penny's tips: SAFE spots / QUIET as a mouse / TAKE turns / HAVE FUN -> SONG 2 "Count to Ten" -> TWIST Froggy hides on
the toy train and it chugs out of the room -> CHASE down the hall (laundry basket HOP, blanket fort DUCK, sock SLIDE,
yarn basket = YARN PAPA) -> QUIZ "What do we say when we find a friend?" -> Penny sniffs out Froggy in the toy box ->
Froggy is the CHAMP, then everyone hides behind the skinny lamp ("I see you ALL!") -> peekaboo dance -> party -> outro.
Hook (first 5 s): HAT PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
whoa, chimes, bonk, achoo = TY.whoa, TY.chimes, TY.bonk, TY.achoo
swish, sniff, oink, sniffs = LK.swish, LK.sniff, LK.oink, LK.sniffs
RED, BLUE, ORANGE, GREEN, PURP, YEL, PINK, TEAL, MAG, GOLD = LK.RED, LK.BLUE, LK.ORANGE, LK.GREEN, LK.PURP, LK.YEL, LK.PINK, LK.TEAL, LK.MAG, LK.GOLD
RC = LK.RC
PNC = (220, 40, 80)
CURT = (120, 190, 160); CURT_D = (90, 155, 130)
RUG = (240, 130, 110); RUG2 = (255, 205, 90)

W, H = 1920, 1080
FL = 950
PX, PS = 760, 0.74
BX, KS = 200, 0.62
FX, FS = 330, 0.5
NX, NS = 1150, 0.42
WALL_Y = 770
COUCHX = 820
WINX = 1270; WIN = (1130, 190, 1410, 500)
LAMPX = 1580
CLOSX = 1800; CLOS = (1690, 260, 1910, FL - 20)
RUGX, RUGY = 960, FL + 50
SHADOW = (175, 125, 85)

mel = S.mel
SONG1 = [
    mel("Hide and seek, come play with me,", "G5 G5 B5 G5 D5 E5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Count to ten, then you will see!", "A5 A5 C6 A5 G5 F#5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Un ~der beds and be ~hind chairs,", "B5 B5 A5 G5 E5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Peek ~ing out from up the stairs!", "C6 B5 A5 G5 A5 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Pen ~ny's nose goes sniff, sniff, sniff,", "D6 B5 G5 A5 B5 B5 B5", ".5 .5 .5 .5 1 1 4"),
    mel("Find ~ing friends in just a jiff!", "A5 B5 C6 B5 A5 G5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Read ~y, set, I'm com ~ing near,", "B5 C6 D6 B5 G5 A5 B5", ".5 .5 .5 .5 1 1 4"),
    mel("Found you! Found you! Now you're here!", "C6 B5 A5 G5 D5 F#5 G5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, where are you, my friend?", "C5 G4 A4 C5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, round the cor ~ner bend!", "D5 A4 B4 D5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, look be ~hind the door,", "E5 C5 E5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Pen ~ny sniffs a ~long the floor!", "F5 E5 D5 C5 D5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, I'm al ~most done,", "G5 G5 E5 C5 E5 G5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, here comes the fun!", "A5 G5 F5 E5 D5 E5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Read ~y or not, here I come,", "G5 A5 G5 E5 C5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Clap your hands and beat the drum!", "F5 E5 D5 G4 B4 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Hide and seek with Pen ~ny, cheer!", "C6 B5 A5 G5 D5 F#5 G5", "1 .5 1 .5 .5 .5 4")]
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
RUN3, IN3, BURST3, LAND3, FROGT3, TOPPLE3 = 0.4, 1.4, 4.0, 4.6, 10.0, 12.0     # try3 (coat closet)
HOOK_BEAT, HOOK_U = "try3", 3.7
HOOK_WORD, HOOK_COL, HOOK_CX, HOOK_CY, HOOK_RW = "HAT PAPA!", PURP, 1300, 480, "Earlier that morning..."
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Papa, let's play a game!"), ("open", 3.8, "papa", "What game?"), ("open", 6.4, "kid", "Knock-knock! Who's that?"),
    ("plan", 0.6, "papa", "First we count..."), ("plan", 4.4, "kid", "...then we hide!"), ("plan", 8.4, "star", "Hide-and-seek!"),
    ("meet", 0.4, "penny", "Sniff-sniff... I smell a GAME!"), ("meet", 3.6, "kid", "Penny! Hi!"), ("meet", 6.0, "penny", "Hide-and-seek? Oink!"),
    ("meet", 9.0, "penny", "I'm a super seeker!"), ("meet", 12.0, "papa", "I'm a super HIDER!"), ("meet", 14.6, "kid", "Let's play!"),
    ("count", 0.6, "penny", "Count the hiding spots!"), ("count", 9.0, "kid", "FIVE spots!"),
    ("try1", 0.2, "papa", "My turn to hide!"), ("try1", 3.9, "kid", "Ready or not!"), ("try1", 5.6, "kid", "I see FEET!"),
    ("try1", 7.2, "penny", "Sniff-sniff..."), ("try1", 10.6, "penny", "A BURRITO PAPA!"), ("try1", 13.4, "frog", "Ribbit! Yum!"),
    ("try1", 16.6, "papa", "Ta-da!"),
    ("try2", 0.2, "papa", "Now, the lamp!"), ("try2", 4.4, "kid", "Two lamps?"), ("try2", 6.4, "penny", "Sniff... that lamp smells like Papa!"),
    ("try2", 9.0, "papa", "Ah... ah..."), ("try2", 12.0, "kid", "Froggy has a hat!"), ("try2", 14.4, "penny", "FOUND YOU, Papa!"),
    ("try2", 17.2, "papa", "Oops! Ha ha!"),
    ("callresp", 0.6, "penny", "Say it with us!"), ("callresp", 4.6, "penny", "And now..."), ("callresp", 8.6, "kid", "And... FOUND YOU!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "penny", "Under a cushion!"), ("froggy", 7.0, "penny", "Which cushion?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Peekaboo!"), ("froggy", 14.4, "penny", "Sniff-sniff! Ha ha!"),
    ("try3", 0.2, "papa", "The closet! Shh!"), ("try3", 7.2, "kid", "Papa's a hat tower!"),
    ("try3", 9.4, "penny", "Oink! So many hats!"), ("try3", 12.6, "frog", "Ribbit! Uh-oh!"), ("try3", 15.4, "penny", "Closets are NOT for hiding!"),
    ("try3", 18.6, "papa", "You're right, Penny!"),
    ("try4", 0.4, "papa", "Last try! The rug!"), ("try4", 5.2, "kid", "The rug is MOVING!"), ("try4", 8.4, "frog", "Ribbit! Wheee!"),
    ("try4", 10.4, "penny", "Sniff-sniff..."), ("try4", 13.4, "penny", "A RUG PAPA!"), ("try4", 16.0, "kid", "Found you again!"),
    ("sad", 1.0, "papa", "I'm a bad hider..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "penny", "I know hiding tips!"), ("lesson", 3.6, "penny", "Hide in SAFE spots..."), ("lesson", 7.2, "penny", "...and take turns!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "penny", "Let's count to ten!"),
    ("twist", 0.6, "kid", "Froggy, your turn!"), ("twist", 2.6, "frog", "Ribbit! Shh!"), ("twist", 5.6, "kid", "Froggy's on the train!"),
    ("twist", 8.6, "papa", "It's going out!"), ("twist", 11.6, "penny", "Follow that train!"), ("twist", 13.8, "penny", "Oink-oink... GO!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "penny", "A basket! HOP!"), ("chase", 12.4, "kid", "A blanket fort!"),
    ("chase", 16.6, "penny", "DUCK!"), ("chase", 22.0, "kid", "Slippery socks!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "penny", "Yarn! Look out!"), ("chase", 36.6, "papa", "I'm all tangled!"), ("chase", 40.4, "penny", "Sniff-sniff... this way!"),
    ("land", 0.8, "kid", "The train stopped!"), ("land", 3.0, "kid", "Where's Froggy?"), ("land", 5.0, "penny", "Sniff-sniff..."),
    ("land", 10.8, "papa", "Hooray for Penny!"), ("land", 14.2, "kid", "The best seeker!"),
    ("final", 0.6, "star", "Froggy is the champ!"), ("final", 4.6, "kid", "Yay, Froggy!"), ("final", 7.4, "papa", "Now I count! One, two..."),
    ("final", 12.4, "papa", "I see you ALL!"), ("final", 15.4, "penny", "Party time!"),
    ("dance", 1.8, "penny", "Peekaboo dance!"), ("dance", 5.0, "kid", "Peekaboo!"), ("dance", 9.2, "papa", "I see you!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def lamp(d, x, base, shade=True, lit=False):
    d.ellipse([x - 70, base - 22, x + 70, base + 8], fill=(120, 90, 70), outline=OUTL, width=4)
    d.line([(x, base - 10), (x, base - 480)], fill=OUTL, width=12); d.line([(x, base - 10), (x, base - 480)], fill=(200, 170, 120), width=5)
    d.line([(x + 40, base - 470), (x + 40, base - 380)], fill=OUTL, width=3); d.ellipse([x + 32, base - 388, x + 48, base - 372], fill=GOLD, outline=OUTL, width=2)
    if lit:
        d.ellipse([x - 60, base - 520, x + 60, base - 430], fill=(255, 245, 190))
    if shade: lampshade(d, x, base - 600, 1.0, lit)
    else:
        d.ellipse([x - 24, base - 520, x + 24, base - 470], fill=(255, 250, 220) if lit else (240, 240, 235), outline=OUTL, width=4)
def lampshade(d, x, top, s=1.0, lit=False, rot=0.0):
    ca, sa = math.cos(rot), math.sin(rot)
    def P(px, py): return (x + px * ca - py * sa, top + px * sa + py * ca)
    if lit:
        for k in range(10):
            a = math.pi * (0.1 + 0.8 * k / 9); r0, r1 = 150 * s, 240 * s
            d.line([P(r0 * math.cos(a), 130 * s + r0 * math.sin(a) * 0.6), P(r1 * math.cos(a), 130 * s + r1 * math.sin(a) * 0.6)], fill=(255, 230, 120), width=max(3, int(8 * s)))
    pts = [P(-80 * s, 0), P(80 * s, 0), P(130 * s, 140 * s), P(-130 * s, 140 * s)]
    d.polygon(pts, fill=(255, 240, 150) if lit else (250, 215, 140), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=max(3, int(6 * s)))
    d.line([P(-120 * s, 122 * s), P(120 * s, 122 * s)], fill=(230, 120, 140), width=max(3, int(10 * s)))
    for k in range(5): xx = -60 + 30 * k; d.line([P(xx * s, 14 * s), P(xx * 1.55 * s, 118 * s)], fill=(235, 190, 110), width=max(2, int(3 * s)))
def closet(d, k=0.0, shake=0.0, bulge=0.0):
    """the coat closet; k 0 doors shut .. 1 wide open."""
    x0, y0, x1, y1 = CLOS; x0 += shake; x1 += shake
    d.rectangle([x0 - 16, y0 - 30, x1 + 16, y1], fill=(190, 140, 90), outline=OUTL, width=6)
    d.rectangle([x0, y0, x1, y1], fill=(90, 70, 60))
    for j in range(4): d.line([(x0 + 30 + 50 * j, y0 + 40), (x0 + 30 + 50 * j, y0 + 180)], fill=[RED, BLUE, YEL, GREEN][j], width=26)
    cx = (x0 + x1) / 2; hw = (x1 - x0) / 2
    for sx in (-1, 1):
        w = hw * (1 - 0.85 * k); xa = x0 if sx < 0 else x1 - w
        if sx > 0: xa = x1 - w
        bx = bulge * 20 * sx
        d.rectangle([xa + bx, y0, xa + w + bx, y1], fill=(245, 225, 190), outline=OUTL, width=5)
        if w > 40:
            d.rectangle([xa + 20 + bx, y0 + 30, xa + w - 20 + bx, y0 + 260], outline=(210, 180, 140), width=4)
            d.rectangle([xa + 20 + bx, y0 + 300, xa + w - 20 + bx, y1 - 40], outline=(210, 180, 140), width=4)
            kx = xa + w - 16 + bx if sx < 0 else xa + 16 + bx
            d.ellipse([kx - 10, (y0 + y1) / 2 - 10, kx + 10, (y0 + y1) / 2 + 10], fill=GOLD, outline=OUTL, width=3)
HATS = [(RED, "beanie"), (BLUE, "cap"), (YEL, "sun"), (GREEN, "top"), (PINK, "beanie"), (ORANGE, "cap"), (PURP, "top")]
def hat(d, x, y, col, kind, s=1.0, rot=0.0):
    """a hat whose brim sits at (x, y)."""
    ca, sa = math.cos(rot), math.sin(rot)
    def P(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    lw = max(3, int(5 * s))
    if kind == "beanie":
        pts = [P(-80 + 160 * j / 16, -70 * math.sin(math.pi * j / 16) ** 0.6 - 4) for j in range(17)]
        d.polygon(pts, fill=col, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=lw)
        bnd = [P(-84, -18), P(84, -18), P(84, 4), P(-84, 4)]; d.polygon(bnd, fill=tuple(min(255, v + 50) for v in col), outline=OUTL); d.line(bnd + bnd[:1], fill=OUTL, width=lw)
        bx, by = P(0, -86); r = 22 * s; d.ellipse([bx - r, by - r, bx + r, by + r], fill=(255, 255, 255), outline=OUTL, width=lw)
    elif kind == "cap":
        pts = [P(-70 + 140 * j / 16, -62 * math.sin(math.pi * j / 16) ** 0.7) for j in range(17)]
        d.polygon(pts, fill=col, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=lw)
        bp = [P(60, -6), P(150, 0), P(140, 12), P(60, 6)]; d.polygon(bp, fill=col, outline=OUTL); d.line(bp + bp[:1], fill=OUTL, width=lw)
        bx, by = P(0, -62); d.ellipse([bx - 10 * s, by - 10 * s, bx + 10 * s, by + 10 * s], fill=(255, 255, 255), outline=OUTL, width=2)
    elif kind == "sun":
        br = [P(-130 + 260 * j / 20, 12 * math.sin(math.pi * j / 20) - 4) for j in range(21)] + [P(130 - 260 * j / 20, 12 * math.sin(math.pi * j / 20) + 12) for j in range(21)]
        d.polygon(br, fill=col, outline=OUTL); d.line(br + br[:1], fill=OUTL, width=lw)
        pts = [P(-62 + 124 * j / 16, -60 * math.sin(math.pi * j / 16) ** 0.5) for j in range(17)]
        d.polygon(pts, fill=col, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=lw)
        d.line([P(-60, -12), P(60, -12)], fill=RED, width=max(3, int(10 * s)))
    else:
        bp = [P(-100, -6), P(100, -6), P(100, 10), P(-100, 10)]; d.polygon(bp, fill=(50, 50, 60), outline=OUTL)
        cp = [P(-58, -4), P(58, -4), P(54, -120), P(-54, -120)]; d.polygon(cp, fill=(50, 50, 60), outline=OUTL); d.line(cp + cp[:1], fill=OUTL, width=lw)
        d.line([P(-57, -28), P(57, -28)], fill=col, width=max(3, int(14 * s)))
HAT_H = {"beanie": 66, "cap": 56, "sun": 52, "top": 112}
def hat_tower(d, x, base, n, wob=0.0, s=0.8, flying=None):
    """n hats stacked from base (y of the lowest brim) upwards; wob tilts the stack."""
    y = base; xx = x
    for k in range(min(n, len(HATS))):
        col, kind = HATS[k]
        hat(d, xx, y, col, kind, s, wob * 0.12 * (k + 1))
        y -= HAT_H[kind] * s * 0.82; xx += wob * 16 * (k + 1)
    return xx, y
def scarf_on(d, a, k=1.0):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    y = hy + 190 * sc_
    d.rounded_rectangle([x - 190 * sc_, y - 34 * sc_, x + 190 * sc_, y + 34 * sc_], radius=int(30 * sc_), fill=RED, outline=OUTL, width=5)
    for j in range(5): d.line([(x - 150 * sc_ + 70 * j * sc_, y - 30 * sc_), (x - 150 * sc_ + 70 * j * sc_, y + 30 * sc_)], fill=(255, 255, 255), width=int(10 * sc_))
    d.polygon([(x + 90 * sc_, y + 20 * sc_), (x + 150 * sc_, y + 20 * sc_), (x + 170 * sc_, y + 200 * sc_), (x + 110 * sc_, y + 200 * sc_)], fill=RED, outline=OUTL)
def burrito_on(d, a, k=1.0, t=0.0):
    """Papa wrapped up in the green curtain from the neck to the knees."""
    if k < 0.03: return
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    y0 = hy + 175 * sc_; y1 = f - 70 * sc_ - (1 - k) * 300 * sc_
    if y1 <= y0 + 10: return
    w = 210 * sc_
    d.rounded_rectangle([x - w, y0, x + w, y1], radius=int(70 * sc_), fill=CURT, outline=OUTL, width=6)
    for j in range(5):
        yy = y0 + 30 + (y1 - y0 - 60) * j / 4
        d.arc([x - w + 10, yy - 40, x + w - 10, yy + 40], 200, 340, fill=CURT_D, width=8)
    d.polygon([(x + w - 30, y0 + 40), (x + w + 60, y0 + 90), (x + w - 10, y0 + 150)], fill=CURT, outline=OUTL)
def curtain_closed(d, wig=0.0, t=0.0, bottom=FL - 120):
    """both curtain panels drawn shut in front of the window (and whoever hides there)."""
    x0, x1 = WIN[0] - 70, WIN[2] + 70; top = 150
    for side in (0, 1):
        xa = x0 if side == 0 else (x0 + x1) / 2; xb = (x0 + x1) / 2 if side == 0 else x1
        pts = [(xa, top)] + [(xb, top)] + [(xb + wig * math.sin(t * 20 + side) * 0.5, bottom)] + [(xa + wig * math.sin(t * 20 + side), bottom)]
        d.polygon(pts, fill=CURT, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=5)
        for j in range(1, 4):
            xx = xa + (xb - xa) * j / 4; d.line([(xx, top + 10), (xx + wig * math.sin(t * 20 + j), bottom - 6)], fill=CURT_D, width=6)
    d.rectangle([x0 - 30, top - 22, x1 + 30, top], fill=(190, 140, 90), outline=OUTL, width=4)
def rug(d, lump=0.0, lx=RUGX, t=0.0, flat=True):
    """the round rug; lump 0..1 = a Papa-sized bump at lx."""
    rx, ry = 520, 70
    d.ellipse([RUGX - rx, RUGY - ry, RUGX + rx, RUGY + ry], fill=RUG, outline=OUTL, width=5)
    d.ellipse([RUGX - rx + 50, RUGY - ry + 14, RUGX + rx - 50, RUGY + ry - 14], outline=RUG2, width=12)
    d.ellipse([RUGX - 200, RUGY - 26, RUGX + 200, RUGY + 26], outline=(255, 255, 255), width=8)
    if lump > 0.02:
        h = 230 * lump; w = 300
        pts = [(lx - w + 2 * w * j / 24, RUGY - h * math.sin(math.pi * j / 24) ** 0.8 + 6 * math.sin(t * 9 + j) * lump) for j in range(25)]
        d.polygon(pts + [(lx + w, RUGY + 30), (lx - w, RUGY + 30)], fill=RUG, outline=OUTL)
        d.line(pts, fill=OUTL, width=6)
        d.arc([lx - w + 40, RUGY - h * 0.9, lx + w - 40, RUGY - h * 0.9 + 2 * h * 0.8], 200, 340, fill=RUG2, width=12)
        for sx in (-1, 1): d.ellipse([lx + sx * (w + 6) - 24, RUGY - 4, lx + sx * (w + 6) + 24, RUGY + 30], fill=(255, 255, 255), outline=OUTL, width=3)
def rug_cape(d, a, t=0.0):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    top = hy - 260 * sc_
    d.chord([x - 250 * sc_, top, x + 250 * sc_, top + 200 * sc_], 180, 360, fill=RUG, outline=OUTL, width=6)
    d.arc([x - 200 * sc_, top + 30 * sc_, x + 200 * sc_, top + 170 * sc_], 190, 350, fill=RUG2, width=12)
    for sx in (-1, 1):
        pts = [(x + sx * 250 * sc_, top + 100 * sc_), (x + sx * 190 * sc_, top + 100 * sc_), (x + sx * 230 * sc_, f - 200 * sc_), (x + sx * 300 * sc_ + 10 * math.sin(t * 4), f - 160 * sc_)]
        d.polygon(pts, fill=RUG, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=5)
        d.line([(x + sx * 222 * sc_, top + 120 * sc_), (x + sx * 262 * sc_, f - 190 * sc_)], fill=RUG2, width=10)
def yarn_on(d, a, t=0.0):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    for j, col in enumerate((PINK, BLUE, YEL)):
        pts = [(x + 230 * sc_ * math.sin(q * 0.9 + j * 2), hy + 120 * sc_ + (f - hy - 160 * sc_) * (q / 12)) for q in range(13)]
        d.line(pts, fill=OUTL, width=12, joint="curve"); d.line(pts, fill=col, width=7, joint="curve")
    for j, (dx, col) in enumerate(((-70, PINK), (60, BLUE))):
        cx, cy = x + dx * sc_, hy - 230 * sc_ - 40 * j; r = 50 * sc_
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=OUTL, width=5)
        for q in range(3): d.arc([cx - r + 8, cy - r + 8 + 10 * q, cx + r - 8, cy + r - 8 - 10 * q], 200 + 20 * q, 340, fill=tuple(int(v * 0.8) for v in col), width=4)
def cushion(d, x, base, col, s=1.0, lift=0.0, wob=0.0):
    x += wob; y = base - 60 * s - lift
    pts = []
    for q in range(40):
        a = 2 * math.pi * q / 40; c, s_ = math.cos(a), math.sin(a)
        pts.append((x + 140 * s * math.copysign(abs(c) ** 0.6, c), y + 64 * s * math.copysign(abs(s_) ** 0.6, s_)))
    d.polygon(pts, fill=col, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=5)
    d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=tuple(int(v * 0.75) for v in col), outline=OUTL, width=2)
def toy_train(d, x, base, s=1.0, t=0.0, puff=True):
    """engine on the right (front) + one open car on the left."""
    j = 3 * math.sin(t * 18)
    d.rounded_rectangle([x - 300 * s, base - 130 * s + j, x - 60 * s, base - 40 * s + j], radius=int(16 * s), fill=BLUE, outline=OUTL, width=5)
    d.rounded_rectangle([x - 40 * s, base - 150 * s + j, x + 200 * s, base - 40 * s + j], radius=int(16 * s), fill=RED, outline=OUTL, width=5)
    d.rounded_rectangle([x - 30 * s, base - 260 * s + j, x + 80 * s, base - 140 * s + j], radius=int(12 * s), fill=RED, outline=OUTL, width=5)
    d.rectangle([x - 6 * s, base - 236 * s + j, x + 56 * s, base - 180 * s + j], fill=(200, 230, 255), outline=OUTL, width=3)
    d.rectangle([x + 130 * s, base - 230 * s + j, x + 170 * s, base - 150 * s + j], fill=(60, 60, 70), outline=OUTL, width=4)
    d.line([(x - 60 * s, base - 80 * s + j), (x - 40 * s, base - 80 * s + j)], fill=OUTL, width=8)
    for wx in (-250, -110, 10, 150):
        cx, cy = x + wx * s, base - 30 * s; r = 34 * s
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=YEL, outline=OUTL, width=5)
        a = t * 8; d.line([(cx, cy), (cx + r * 0.7 * math.cos(a), cy + r * 0.7 * math.sin(a))], fill=OUTL, width=4)
    if puff:
        for k in range(3):
            ph = (t * 1.3 + k / 3) % 1.0; r = (20 + 40 * ph) * s
            px, py = x + 150 * s - 120 * ph * s, base - 260 * s - 160 * ph * s
            d.ellipse([px - r, py - r, px + r, py + r], fill=(245, 245, 250), outline=(190, 190, 200), width=3)
def frame_pic(d, x, y, kind=0, w=150, h=120):
    d.rectangle([x - w / 2 - 12, y - h / 2 - 12, x + w / 2 + 12, y + h / 2 + 12], fill=(200, 150, 90), outline=OUTL, width=4)
    d.rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], fill=(255, 250, 235))
    if kind == 0: B.star(d, x, y, 40, YEL)
    elif kind == 1: heart(d, x, y + 4, 34)
    else:
        d.polygon([(x - 60, y + 50), (x - 10, y - 20), (x + 30, y + 50)], fill=(120, 190, 120)); d.ellipse([x + 20, y - 40, x + 55, y - 5], fill=(255, 205, 60))
def sofa(d, x, base, s=1.0, col=(110, 140, 230)):
    w = 620 * s; c2 = tuple(int(v * 0.82) for v in col)
    d.rounded_rectangle([x - w / 2, base - 340 * s, x + w / 2, base - 120 * s], radius=int(50 * s), fill=c2, outline=OUTL, width=6)
    for k in range(3): d.rounded_rectangle([x - w / 2 + 70 * s + k * 165 * s, base - 310 * s, x - w / 2 + 220 * s + k * 165 * s, base - 150 * s], radius=int(30 * s), fill=col, outline=OUTL, width=4)
    d.rounded_rectangle([x - w / 2 + 30 * s, base - 170 * s, x + w / 2 - 30 * s, base - 50 * s], radius=int(30 * s), fill=col, outline=OUTL, width=6)
    for sx in (-1, 1):
        d.rounded_rectangle([x + sx * w / 2 - 60 * s, base - 230 * s, x + sx * w / 2 + 60 * s, base - 40 * s], radius=int(40 * s), fill=c2, outline=OUTL, width=6)
        d.rectangle([x + sx * (w / 2 - 40 * s) - 14 * s, base - 40 * s, x + sx * (w / 2 - 40 * s) + 14 * s, base], fill=(140, 95, 60), outline=OUTL, width=3)
def floor_(d, y=WALL_Y):
    d.rectangle([0, y - 22, W, y + 4], fill=(255, 255, 255), outline=OUTL, width=3)
    col = (215, 165, 115); d.rectangle([0, y + 4, W, H], fill=col); d.line([(0, y + 4), (W, y + 4)], fill=OUTL, width=4)
    for k in range(6): d.line([(0, y + 40 + 52 * k), (W, y + 40 + 52 * k)], fill=tuple(int(v * 0.88) for v in col), width=3)
    for k in range(14): d.line([(k * 150 + 75 * (k % 2), y + 40), (k * 150 + 75 * (k % 2), H)], fill=tuple(int(v * 0.9) for v in col), width=2)
def wallpaper(d, c0=(255, 236, 205), c1=(255, 226, 190), y1=WALL_Y):
    for k in range(0, W, 80): d.rectangle([k, 0, k + 40, y1], fill=c0); d.rectangle([k + 40, 0, k + 80, y1], fill=c1)
def make_room():
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    wallpaper(d)
    x0, y0, x1, y1 = WIN
    d.rectangle([x0 - 16, y0 - 16, x1 + 16, y1 + 16], fill=(255, 255, 255), outline=OUTL, width=5)
    sky = B.gradient(int(x1 - x0), int(y1 - y0), (120, 195, 255), (210, 240, 255)).convert("RGB"); img.paste(sky, (x0, y0)); d = ImageDraw.Draw(img)
    d.ellipse([x1 - 110, y0 + 30, x1 - 40, y0 + 100], fill=(255, 225, 110)); LK.cloud(d, x0 + 100, y0 + 90, 0.45)
    d.rectangle([x0, y1 - 70, x1, y1], fill=(120, 200, 95))
    d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(255, 255, 255), width=12); d.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], fill=(255, 255, 255), width=12)
    d.rectangle([x0, y0, x1, y1], outline=OUTL, width=4)
    for k, (x, y) in enumerate(((300, 240), (520, 200), (740, 260))): frame_pic(d, x, y, k)
    floor_(d)
    sofa(d, COUCHX, WALL_Y + 60, 1.0)
    rug(d)
    return img
ROOM = make_room()
def curtains_open(d):
    x0, y0, x1, y1 = WIN; top = 150
    for sx, xx in ((1, x0 - 70), (-1, x1 + 70)):
        pts = [(xx, top), (xx + sx * 100, top), (xx + sx * 60, (top + FL - 120) / 2), (xx + sx * 90, FL - 120), (xx, FL - 120)]
        d.polygon(pts, fill=CURT, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=4)
        d.line([(xx + sx * 40, top + 10), (xx + sx * 36, FL - 130)], fill=CURT_D, width=6)
    d.rectangle([x0 - 100, top - 22, x1 + 100, top], fill=(190, 140, 90), outline=OUTL, width=4)

# hallway strip for the chase / quiz / land
TILE_KIND = ["hall", "kitchen", "hall", "play"]
def make_tile(kind, i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    if kind == "hall":
        wallpaper(d, (215, 235, 255), (200, 225, 250))
        for k, x in enumerate((300, 960, 1620)): frame_pic(d, x, 300, (i + k) % 3)
        d.rectangle([560, 300, 760, WALL_Y], fill=(240, 110, 80), outline=OUTL, width=5); d.ellipse([720, 520, 744, 544], fill=GOLD, outline=OUTL, width=3)
        d.rectangle([1200, 300, 1400, WALL_Y], fill=(120, 170, 230), outline=OUTL, width=5); d.ellipse([1360, 520, 1384, 544], fill=GOLD, outline=OUTL, width=3)
    elif kind == "kitchen":
        wallpaper(d, (225, 250, 215), (210, 242, 198))
        d.rectangle([0, 560, W, WALL_Y], fill=(255, 255, 255)); d.line([(0, 560), (W, 560)], fill=OUTL, width=5)
        for x in range(0, W, 240): d.rectangle([x + 20, 590, x + 220, WALL_Y - 20], outline=(200, 205, 215), width=4)
        d.rectangle([0, 520, W, 560], fill=(190, 140, 90), outline=OUTL, width=4)
        for x in range(60, W, 300): d.rounded_rectangle([x, 150, x + 220, 330], radius=10, fill=(255, 250, 240), outline=OUTL, width=4)
    else:
        wallpaper(d, (255, 225, 240), (250, 210, 232))
        for k in range(10): B.star(d, 100 + k * 190, 120 + 60 * (k % 2), 22, (255, 255, 255))
        d.rectangle([150, 420, 750, 440], fill=(190, 140, 90), outline=OUTL, width=4); d.rectangle([1150, 420, 1750, 440], fill=(190, 140, 90), outline=OUTL, width=4)
        for k, x in enumerate(range(200, 700, 120)): TY.ball(d, x + 40, 380, 38, RC[k % 6])
        for k, x in enumerate(range(1200, 1700, 120)): TY.block(d, x + 35, 385, 0.7, RC[(k + 2) % 6], "ABCDE"[k])
    floor_(d)
    return img
_TILES = {}
def strip_bg(scroll):
    i0 = int(scroll // W); off = scroll - i0 * W
    for i in (i0 % 4, (i0 + 1) % 4):
        if i not in _TILES: _TILES[i] = make_tile(TILE_KIND[i], i)
    img = Image.new("RGB", (W, H)); img.paste(_TILES[i0 % 4], (int(-off), 0)); img.paste(_TILES[(i0 + 1) % 4], (int(W - off), 0))
    return img

# ---------------- audio ----------------
def build_audio(path): return LK.build_audio(sys.modules[__name__], path)
def tiptoe(mix, st, n=6, gap=0.3):
    for k in range(n): mix.tone(st + gap * k, [660, 784][k % 2], 0.08, 0.05, "pluck")
def count_cues(mix, st, n=5, gap=0.6, notes=("C5", "D5", "E5", "F5", "G5")):
    for k in range(n): mix.tone(st + gap * k, NOTE[notes[k % len(notes)]], 0.2, 0.09, "glock")
def knock(mix, st, n=3):
    for k in range(n): mix.tone(st + 0.22 * k, 180, 0.08, 0.2, "wood"); mix.thud(st + 0.22 * k, 0.12)
def click(mix, st, amp=0.15): mix.tone(st, 2200, 0.03, amp, "wood"); mix.tone(st + 0.04, 1600, 0.03, amp * 0.7, "wood")
def choo(mix, st, amp=0.1): mix.add(st, S.whistle_slide(900, 1100, 0.3, amp)); mix.add(st + 0.35, S.whistle_slide(900, 1100, 0.45, amp))
A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112); chimes(mix, T + 0.3); knock(mix, T + 6.0); knock(mix, T + 8.0)
    mix.add(T + 10.4, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 104)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 17, "happy", 0.34, 112); sniffs(mix, T + 0.3, 0.14, 3); mix.pop(T + 1.2, 0.5); chimes(mix, T + 1.6, 0.12)
    oink(mix, T + 6.8, 0.12); mix.boing(T + 9.4, 0.3); mix.add(T + 14.8, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["penny"] * 2 + ["all"] * 2, chords=("G", "C", "D", "G"))
    for L in L1:
        if L["li"] == 4: sniffs(mix, L["t0"] + 4.0 * 60 / BPM1, 0.08, 3)
        if L["li"] == 7: [chimes(mix, L["t0"] + 0.9 * k, 0.06) for k in range(2)]
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
SPOTS = [(WINX, 430, "CURTAIN"), (LAMPX, 300, "LAMP"), (CLOSX, 220, "CLOSET"), (RUGX + 330, 990, "RUG"), (COUCHX - 200, 560, "COUCH")]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 104)
    for k, st in enumerate(COUNT_C): LK.ding(mix, T + st, k, ("C5", "D5", "E5", "G5", "C6")); mix.pop(T + st, 0.2)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
HIDE1, PEEK1, SNIFF1, TUG1, ROLL1, UNWRAP1 = 2.4, 5.6, 7.0, 9.0, 9.4, 15.8
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + 4.0, "sneaky", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5); count_cues(mix, T + 0.6); tiptoe(mix, T + 0.6, 6)
    mix.add(T + HIDE1, S.whoosh(0.3, 0.1, True, seed=5))
    ST.bed(mix, T + 4.0, T + TUG1, "sneaky", 0.3, 104); mix.boing(T + PEEK1, 0.3); sniffs(mix, T + SNIFF1 + 0.2, 0.12, 3)
    mix.add(T + TUG1, S.whistle_slide(400, 1200, 0.4, 0.1)); mix.pop(T + TUG1 + 0.2, 0.5)
    for k in range(6): swish(mix, T + ROLL1 + 0.2 * k, 0.1)
    mix.add(T + ROLL1 + 0.4, whoa(3), 0.8, mouth="papa"); mix.thud(T + ROLL1 + 1.3, 0.25)
    ST.bed(mix, T + ROLL1 + 1.0, T + 21, "happy", 0.3, 112); mix.add(T + 11.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.boing(T + 12.0 + 0.5 * k, 0.15)
    mix.add(T + UNWRAP1, S.whoosh(0.5, 0.12, True, seed=9)); chimes(mix, T + UNWRAP1 + 0.6, 0.1)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
SHADE2, STILL2, CORD2, LIT2, SNEEZE2, LANDF2 = 1.6, 2.4, 7.6, 8.0, 10.4, 11.6
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + 4.0, "sneaky", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5); count_cues(mix, T + 0.6); tiptoe(mix, T + 0.6, 4)
    mix.pop(T + SHADE2, 0.3)
    ST.bed(mix, T + 4.0, T + SNEEZE2, "sneaky", 0.3, 104); sniffs(mix, T + 6.0, 0.1, 2)
    mix.boing(T + CORD2 - 0.6, 0.4); click(mix, T + LIT2); mix.chime(T + LIT2 + 0.05, (1568.0, 2093.0), 0.08)
    mix.add(T + 9.0, achoo(5), 0.9, mouth="papa"); mix.pop(T + SNEEZE2, 0.7); mix.add(T + SNEEZE2, S.whistle_slide(500, 1500, 0.5, 0.1))
    mix.boing(T + LANDF2, 0.4); ST.bed(mix, T + SNEEZE2 + 0.4, T + 21, "happy", 0.3, 112)
    mix.add(T + 12.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); chimes(mix, T + 14.6, 0.12)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    tiptoe(mix, T + 1.4, 8, 0.35); mix.riser(T + 5.0, 0.4, 0.1)
    for k in range(3): mix.clap(T + 5.6 + 0.8 * k, 0.2)
    sniffs(mix, T + 9.0, 0.1, 2); mix.pop(T + 9.8, 0.4); chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
CUSHX = [950, 1300, 1650]; CUSHC = [(255, 150, 170), (120, 190, 240), (255, 205, 90)]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); mix.pop(T + 2.0, 0.3)
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.12)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12); sniffs(mix, T + 14.0, 0.1, 2)
    mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + IN3, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.1, 0.5); tiptoe(mix, T + RUN3, 4, 0.25)
    mix.add(T + IN3, S.whoosh(0.3, 0.1, True, seed=6)); mix.pop(T + IN3 + 0.5, 0.3)
    ST.bed(mix, T + IN3, T + BURST3, "sneaky", 0.3, 104)
    for k in range(6): mix.thud(T + 2.0 + 0.32 * k, 0.18); mix.tone(T + 2.0 + 0.32 * k, 160, 0.1, 0.1, "wood")
    mix.riser(T + BURST3 - 0.6, 0.6, 0.1); mix.pop(T + BURST3, 0.8); mix.thud(T + BURST3, 0.35); mix.add(T + BURST3, whoa(6), 0.8, mouth="papa")
    for k in range(6): mix.pop(T + LAND3 + 0.28 * k, 0.2); mix.tone(T + LAND3 + 0.28 * k, NOTE[["C6", "D6", "E6", "F6", "G6", "A6"][k]], 0.1, 0.06, "glock")
    ST.bed(mix, T + BURST3 + 0.4, T + 22, "happy", 0.3, 112); mix.add(T + 7.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    oink(mix, T + 9.6, 0.12); mix.boing(T + FROGT3, 0.4)
    for k in range(4): mix.tone(T + FROGT3 + 0.6 + 0.3 * k, 300 + 40 * (k % 2), 0.12, 0.08, "wood")
    mix.add(T + TOPPLE3, S.whistle_slide(1200, 300, 0.7, 0.1)); [mix.pop(T + TOPPLE3 + 0.6 + 0.15 * k, 0.2) for k in range(6)]
    chimes(mix, T + 17.6, 0.12)
    for k in range(4): mix.clap(T + 19.6 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
UNDER4, MOVE4, FROG4, SNIFF4, LIFT4, UP4 = 1.0, 5.0, 7.0, 10.4, 11.4, 12.4
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 4.0, "sneaky", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5); count_cues(mix, T + 0.6)
    mix.add(T + UNDER4 + 0.4, S.whoosh(0.4, 0.1, True, seed=7))
    ST.bed(mix, T + 4.0, T + LIFT4, "sneaky", 0.3, 104)
    for k in range(int((SNIFF4 - MOVE4) / 0.35)): mix.tone(T + MOVE4 + 0.35 * k, 220 + 30 * (k % 2), 0.1, 0.07, "wood")
    mix.boing(T + FROG4, 0.4); sniffs(mix, T + SNIFF4, 0.12, 3)
    mix.pop(T + LIFT4, 0.5); mix.riser(T + UP4 - 0.5, 0.5, 0.1); mix.pop(T + UP4, 0.6); chimes(mix, T + UP4 + 0.2, 0.12)
    ST.bed(mix, T + UP4, T + 19, "happy", 0.3, 112); mix.add(T + 13.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.clap(T + 17.0 + 0.3 * k, 0.2)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("SAFE spots only", 1.0, 3.0), ("QUIET as a mouse", 3.6, 5.0), ("TAKE turns", 5.4, 7.0), ("HAVE FUN!", 7.4, 9.6)]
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
    ST.song_audio(mix, L2, BPM2, voice=["penny"] * 2 + ["all"] * 6, chords=("C", "Am", "F", "G"))
    for k, ht in enumerate(CL_T): mix.pop(ht, 0.2); mix.tone(ht, NOTE[["C6", "D6", "E6", "F6", "G6", "A6", "B5", "C6", "D6", "E6"][k]], 0.15, 0.07, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPIN_U, CHUG_U, AWAY_U = 2.0, 3.6, 7.4
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + CHUG_U, "sneaky", 0.32, 104); mix.boing(T + HOPIN_U, 0.5)
    choo(mix, T + CHUG_U); [mix.tone(T + CHUG_U + 0.3 * k, 200, 0.08, 0.06, "wood") for k in range(int((AWAY_U - CHUG_U) / 0.3))]
    ST.bed(mix, T + AWAY_U, T + 17, "chase", 0.34); oink(mix, T + 14.0, 0.12)
EV = [("hop", 8.0), ("duck", 17.0), ("slide", 26.0), ("bump", 32.0)]
HX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    for k in range(5): choo(mix, T + 4.0 + 9.0 * k, 0.06)
    bu = EV[0][1] + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = EV[1][1] + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = EV[2][1] + PAPA_LAG; mix.add(T + tu - 0.3, S.whistle_slide(800, 1600, 0.8, 0.1)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = EV[3][1] + PAPA_LAG; mix.thud(T + su, 0.3); mix.pop(T + su + 0.2, 0.4)
    sniff(mix, T + 40.0, 0.18); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T): LK.quiz_audio(mix, T)
STOP_U, INBOX_U, SNIFFL_U, FOUND_U, HOPF_U = 2.0, 3.4, 5.0, 7.4, 9.0
@a
def A_land(mix, T):
    ST.bed(mix, T, T + STOP_U, "chase", 0.3); choo(mix, T + 0.2, 0.08); mix.add(T + STOP_U, S.whistle_slide(900, 400, 0.4, 0.08))
    ST.bed(mix, T + STOP_U, T + FOUND_U, "sneaky", 0.3, 104); mix.boing(T + INBOX_U, 0.4); mix.thud(T + INBOX_U + 0.6, 0.2)
    sniffs(mix, T + SNIFFL_U, 0.14, 4); mix.pop(T + FOUND_U, 0.7); mix.boing(T + FOUND_U + 0.1, 0.5)
    ST.bed(mix, T + FOUND_U, T + 18, "happy", 0.3, 116)
    mix.boing(T + HOPF_U, 0.5); mix.pop(T + HOPF_U + 0.7, 0.5); chimes(mix, T + HOPF_U + 0.8, 0.14)
    mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
MEDAL_U, COUNTF_U, HIDEF_U, SEEF_U = 1.0, 7.0, 9.0, 12.2
@a
def A_final(mix, T):
    ST.bed(mix, T, T + 19, "happy", 0.34, 108); mix.chime(T + MEDAL_U, (1318.5, 1568.0, 2093.0, 2637.0), 0.12)
    mix.add(T + MEDAL_U + 0.4, B.word_yay(), 1.0, mouth="kid"); [mix.clap(T + 2.0 + 0.3 * k, 0.2) for k in range(5)]
    count_cues(mix, T + COUNTF_U + 0.4, 4); tiptoe(mix, T + HIDEF_U, 6, 0.3)
    mix.pop(T + SEEF_U, 0.6); mix.boing(T + SEEF_U + 0.1, 0.4); mix.add(T + 13.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.add(T + 15.6, B.word_yay(), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(7): mix.pop(T + 1.0 + 2 * k, 0.3); mix.tone(T + 1.0 + 2 * k, 1046.5, 0.1, 0.06, "glock")
    mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T): LK.party_audio(mix, T, L3, BPM3, TL.dur["party"], chords=("G", "C", "D", "G"))
@a
def A_outro(mix, T): LK.outro_audio(mix, T)

MOUTH = {}

# ---------------- scene helpers ----------------
def pn_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=False); k.update(kw); s = k.pop("s", NS)
    return sc.actor("penny", "penny", x, feet, s, **k)
def cast(sc, papa=True, kid=True, frog=True, star=True, penny=True):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 960 + 30 * math.sin(t * 0.9), 220 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if penny: pn_at(sc, NX, FL, z=3, arm=30 + 8 * br)
def seekers(sc, u, count_end=3.8, kx=170, nx=430):
    """kid + Penny count with closed eyes at the left wall, then turn round and look."""
    Kd = sc.A["kid"]; C = sc.A["penny"]; F = sc.A["frog"]
    Kd.update(x=kx); C.update(x=nx, mirror=True); F.update(x=300)
    if 0.6 < u < count_end:
        Kd.update(mirror=False, arm=170, arm_l=-170, blink=True, look=(-20, 0))
        C.update(mirror=False, arm=150, arm_l=-150, blink=True, look=(-20, 0))
        n = min(5, int((u - 0.6) / 0.6) + 1)
        sc.word(str(n), kx + 20, 380, 100, RC[n - 1], (u - 0.6) % 0.6)
    return Kd, C, F
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def setup(sc):
    sc.burrito = 0.0; sc.shade_on = False; sc.lit = False; sc.lamp_shade = True; sc.closet = 0.0; sc.cshake = 0.0
    sc.hats = 0; sc.hatwob = 0.0; sc.scarf = False; sc.rugcape = False; sc.lump = 0.0; sc.lumpx = RUGX; sc.yarn = False
    sc.curtain = False; sc.cwig = 0.0; sc.flat_rug = True
def background(sc):
    if sc.bg == "strip": return strip_bg(sc.scroll)
    img = ROOM.copy(); d = ImageDraw.Draw(img)
    if not sc.curtain: curtains_open(d)
    lamp(d, LAMPX, FL - 40, sc.lamp_shade, sc.lit)
    closet(d, sc.closet, sc.cshake)
    return img
def post_actor(img, d, a, t, sc):
    if a["kind"] != "papa" or abs(a.get("tilt", 0.0)) > 60: return img
    if sc.burrito > 0: burrito_on(d, a, sc.burrito, t)
    if sc.scarf: scarf_on(d, a)
    if sc.rugcape: rug_cape(d, a, t)
    if sc.yarn: yarn_on(d, a, t)
    hy = B.head_y(a["s"], a["feet"]); sc_ = a["s"] / 0.74
    if sc.shade_on: lampshade(d, a["x"] + 6, hy - 330 * sc_, 1.25 * sc_, sc.lit, 0.0)
    if sc.hats > 0: hat_tower(d, a["x"] + 8, hy - 170 * sc_, sc.hats, sc.hatwob, 0.85 * sc_)
    return img
def bubble_adjust(who, a, hx, hy, sc):
    if who == "papa" and (sc.hats > 0 or sc.shade_on): hy -= 160
    return hx, max(150, hy)

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, penny=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    Kd.update(x=300); sc.A["frog"].update(x=440)
    if u < 3.4: Kd.update(arm=170, arm_l=-60, laugh=u > 0.8, feet=hop(u, 6, 30), look=(30, -30))
    if 3.8 < u < 6.0: P.update(arm=95, arm_l=-60, look=(-30, 0), brows=1)
    if 6.0 < u < 10.0:
        sc.word("KNOCK! KNOCK!", 1500, 330 if u < 8.0 else 260, 110, ORANGE, (u - 6.0) % 2.0)
        for nm in ("kid", "papa"): sc.A[nm].update(look=(40, 0))
        Kd.update(arm=150, arm_l=-40, brows=1)
    if u > 10.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 30))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 620, "Game Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc): cast(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_icon(d, k, cx, cy):
    if k == 0: B.big_text(d, (cx, cy + 10), "123", 54, BLUE, 1.0)
    elif k == 1:
        d.rectangle([cx - 46, cy - 40, cx + 46, cy + 50], fill=CURT, outline=OUTL, width=4); d.line([(cx, cy - 40), (cx, cy + 50)], fill=OUTL, width=4)
        d.ellipse([cx - 24, cy + 42, cx - 4, cy + 56], fill=(250, 250, 250), outline=OUTL, width=2); d.ellipse([cx + 4, cy + 42, cx + 24, cy + 56], fill=(250, 250, 250), outline=OUTL, width=2)
    elif k == 2:
        d.ellipse([cx - 36, cy - 30, cx + 26, cy + 32], fill=(200, 235, 255), outline=OUTL, width=6); d.line([(cx + 18, cy + 24), (cx + 46, cy + 52)], fill=OUTL, width=12)
    elif k == 3: LK.found_burst(d, cx, cy + 10, 1.0, 60)
    else:
        for j in range(3): d.ellipse([cx - 50 + 36 * j, cy - 6, cx - 22 + 36 * j, cy + 22], fill=[PINK, BLUE, YEL][j], outline=OUTL, width=3)
        B.star(d, cx, cy - 30, 22, YEL)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: LK.plan_card(d, 1240, 330, 1000, 330, step, u, ["COUNT", "HIDE", "SEEK", "FIND", "HIDE-AND-SEEK!"], plan_icon))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=260); sc.A["frog"].update(x=420); sc.A["penny"].update(x=1650)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1240, 600), "= HIDE-AND-SEEK!", 80, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, penny=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    Kd.update(x=260, look=(40, 0)); P.update(x=620, look=(40, 0)); sc.A["frog"].update(x=400)
    sx = 2150 - (2150 - 1250) * ease(clamp(u / 1.2))
    pn_at(sc, sx, FL - (abs(math.sin(u * 8)) * 30 if u < 1.2 else 0), z=5, run=1.0 if u < 1.2 else 0.0, sniff=1.0 if u < 2.8 else 0.0,
          arm=170 if 1.2 < u < 4 else 95, arm_l=-170 if 1.2 < u < 4 else -40, laugh=2.8 < u)
    C = sc.A["penny"]
    if u < 2.8:
        nx_, ny_ = S.penny_nose(sx, FL, NS)
        sc.over.append(lambda img, d: LK.scent_trail(d, 500, 760, nx_ - 60, ny_, clamp(u / 1.6), t))
        sc.word("SNIFF! SNIFF!", 1300, 330, 100, PNC, u)
    if 3.6 < u < 8.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 26))
    if 6.0 < u < 8.6: sc.word("HIDE-AND-SEEK!", 1000, 300, 100, PURP, u - 6.0)
    if 9.0 < u < 11.6: C.update(sniff=0.9, laugh=False, mouth=0.7); sc.word("SUPER SEEKER!", 1250, 280, 100, PNC, u - 9.0)
    if 12.0 < u < 14.4: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20)); sc.word("SUPER HIDER!", 640, 260, 100, BLUE, u - 12.0)
    if u > 14.4: Kd.update(laugh=True, arm=150, arm_l=-150); sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 5)) * 60); C.update(laugh=True, arm=170, arm_l=-170)

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 300), ("papa", 760)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    C = sc.A["penny"]; C.update(x=1180 + 40 * math.sin(ph * math.pi / 4), laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    sc.A["frog"].update(x=460, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li in (4, 5): C.update(sniff=0.8, laugh=False, mouth=0.6)
    if li in (0, 1, 6):   # peekaboo: paws over eyes on the first half of the line
        if (ph % 4) < 2:
            for nm in ("kid", "papa"): sc.A[nm].update(arm=170, arm_l=-170, blink=True, laugh=False)
    if li in (2, 3):
        sc.curtain = True
        sc.A["papa"].update(x=WINX, z=0, nodraw=(ph % 4) < 2.6)
        if (ph % 4) >= 2.6: sc.word("PEEKABOO!", WINX, 300, 90, PURP, (ph % 4 - 2.6) * b)
        sc.mid.append(lambda img, d: curtain_closed(d, 0.0, t))
    if li == 7 and sc.A["papa"].get("nodraw"): sc.A["papa"].pop("nodraw")

@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); C = sc.A["penny"]
    sc.A["kid"].update(look=(30, -10), x=170); sc.A["papa"].update(look=(30, -10), x=430); sc.A["frog"].update(x=300)
    C.update(x=640, mirror=True, look=(30, -10))
    n = sum(1 for st in COUNT_C if u >= st + 0.3)
    for k, st in enumerate(COUNT_C):
        x, y, lab = SPOTS[k]
        if u > st:
            q = pop(u - st, 0.3)
            sc.over.append(lambda img, d, x=x, y=y, q=q, k=k: (B.star(d, x, y, 80 * q, RC[k]), B.big_text(d, (x, y + 6), str(k + 1), int(80 * q), (255, 255, 255), 1.0)))
            if u < st + 1.6: sc.word(lab, x, y - 120 if y > 300 else y + 130, 90, RC[k], u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=170, arm_l=-40, feet=hop(u - st, 6, 30))
    sc.ui.append(LK.dots_ui(n, 5))
    if u > 8.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 470), "5 hiding spots!", 100, BLUE, pop(u - 8.6, 0.3)))
    if 1.4 < u < 8.0: C.update(arm=150, arm_l=-40)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        C.update(laugh=True, arm=170, arm_l=-170)

# ---------------- TRY 1: behind the curtain -> BURRITO PAPA ----------------
ROLLX = 640
def papa1(u):
    if u < 0.6: return PX, FL, 0.0
    if u < HIDE1: q = ease(clamp((u - 0.6) / (HIDE1 - 0.6))); return PX + (WINX - PX) * q, FL - 14 * abs(math.sin(u * 9)) * (1 - q), 0.0
    if u < ROLL1: return WINX, FL, 0.0
    if u < ROLL1 + 1.6:
        q = ease(clamp((u - ROLL1) / 1.6)); return WINX + (ROLLX - WINX) * q, FL, 360 * q
    return ROLLX, FL - (abs(math.sin((u - ROLL1 - 1.6) * 5)) * 40 if u < UNWRAP1 else 0), 0.0
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]
    Kd, C, F = seekers(sc, u)
    badge_ui(sc, 1, "THE CURTAIN!", GREEN, None if u < 19.0 else False)
    x, f, spin = papa1(u)
    P.update(x=x, feet=f, mirror=True, run=0.5 if 0.6 < u < HIDE1 else 0.0, z=0 if HIDE1 <= u < TUG1 + 0.2 else 2)
    if u < HIDE1: P.update(arm=95, arm_l=-95, laugh=True, look=(30, 0))
    hidden = HIDE1 <= u < TUG1 + 0.2
    if HIDE1 - 0.2 < u < ROLL1:
        sc.curtain = True
        wig = 8 if SNIFF1 < u < TUG1 else 0
        sc.mid.append(lambda img, d: curtain_closed(d, wig, t))
    if hidden: P.update(arm=30, arm_l=-30, blink=True, laugh=True)
    if PEEK1 < u < TUG1:
        sc.word("FEET?!", WINX, 640, 100, ORANGE, u - PEEK1)
        Kd.update(arm=150, arm_l=-40, look=(40, 20), brows=1)
    if 3.9 < u < PEEK1: sc.word("READY OR NOT!", 760, 300, 100, BLUE, u - 3.9)
    if SNIFF1 < u < TUG1:
        q = u - SNIFF1; cx_ = 430 + (WINX - 300 - 430) * ease(clamp(q / 1.2))
        C.update(x=cx_, mirror=True, sniff=1.0, run=0.4 if q < 1.2 else 0.0)
        nx_, ny_ = S.penny_nose(cx_, FL, NS, True)
        sc.over.append(lambda img, d: LK.scent_trail(d, WINX - 120, 700, nx_ + 40, ny_, clamp(q / 1.0), t))
        sc.word("SNIFF! SNIFF!", 820, 300, 100, PNC, q)
    if u >= TUG1:
        C.update(x=WINX - 300 + 300 * ease(clamp((u - ROLL1) / 1.2)), mirror=u < ROLL1 + 0.6, laugh=u > TUG1 + 0.6, arm=170, arm_l=-170 if u > TUG1 + 0.6 else -30)
        if u < TUG1 + 1.4: sc.word("FOUND YOU!", 1300, 260, 120, PNC, u - TUG1); sc.over.append(lambda img, d: LK.found_burst(d, WINX, 520, clamp((u - TUG1) / 0.8)))
    if ROLL1 <= u:
        sc.burrito = 1.0 if u < UNWRAP1 else max(0.0, 1 - (u - UNWRAP1) / 0.6)
        P.update(tilt=-25 * math.sin(math.radians(spin)) if u < ROLL1 + 1.6 else 6 * math.sin(u * 10) * (u < UNWRAP1),
                 arm=30, arm_l=-30, mouth=0.8 if u < ROLL1 + 2.4 else None, laugh=u > ROLL1 + 2.4, look=(-10, 0))
        if P.get("mouth") is None: P.pop("mouth", None)
        if u < ROLL1 + 1.6: sc.over.append(lambda img, d: ST.whoosh_lines(d, x + 260, 600, 1, 3, 120))
        if ROLL1 + 1.0 < u < ROLL1 + 4.6 and not sc.hook: sc.word("BURRITO PAPA!", 960, 260, 120, GREEN, u - ROLL1 - 1.0)
        if ROLL1 + 2.4 < u < UNWRAP1:
            sc.word("HOP! HOP!", 1000, 420, 90, ORANGE, (u - ROLL1 - 2.4) % 2.0)
            q = u - 12.4
            if q > 0:
                if q < 0.6: fx, fy = arc((300, FL + 5), (ROLLX, B.head_y(PS, FL) - 240), q / 0.6, 260); F.update(x=fx, feet=fy, z=9, noshadow=True)
                else: F.update(x=x, feet=B.head_y(PS, f) - 240, z=9, noshadow=True, arm=150, arm_l=-150, laugh=True)
        if u > ROLL1 + 1.2: cheer(sc, "kid", u) if u < 15 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if u > UNWRAP1: P.update(arm=170, arm_l=-170, laugh=True); sc.word("TA-DA!", ROLLX, 200, 110, PURP, u - UNWRAP1) if u < UNWRAP1 + 1.6 else None

# ---------------- TRY 2: the lampshade hat -> LAMP PAPA ----------------
PX2 = 1350

@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]
    Kd, C, F = seekers(sc, u)
    badge_ui(sc, 2, "THE LAMP!", YEL, None if u < 19.0 else False)
    px = PX + (PX2 - PX) * ease(clamp((u - 0.4) / 1.2))
    P.update(x=px, mirror=False, run=0.5 if 0.4 < u < 1.6 else 0.0)
    sc.lamp_shade = u < SHADE2 - 0.2
    if SHADE2 - 0.2 < u < SNEEZE2:
        sc.shade_on = True
        sc.lit = u > LIT2
        P.update(arm=10, arm_l=-10, blink=u < LIT2, mouth=0.0, look=(0, 0))
        if u > LIT2: sc.lit = True; sc.over.append(lambda img, d: None)
    if STILL2 < u < LIT2 and (u % 2) < 1.4: sc.word("SHH... I'M A LAMP!", 960, 200, 80, ORANGE, u % 2)
    if 4.0 < u < 6.0: sc.word("READY OR NOT!", 760, 300, 100, BLUE, u - 4.0)
    if 4.2 < u < 7.0: Kd.update(arm=150, arm_l=-40, look=(40, -20), brows=1)
    if 6.0 < u < 8.0:
        nx_, ny_ = S.penny_nose(C["x"], FL, NS, True); C.update(sniff=1.0)
        sc.over.append(lambda img, d: LK.scent_trail(d, px - 150, 500, nx_ + 40, ny_, clamp((u - 6.0) / 1.0), t))
    # Froggy hops up to the lamp cord
    cx_, cy_ = LAMPX + 40, FL - 40 - 372
    if CORD2 - 1.4 < u < SNEEZE2 + 1.2:
        q = u - (CORD2 - 1.4)
        if q < 0.8: fx, fy = arc((300, FL + 5), (cx_ + 30, cy_ + 120), q / 0.8, 380); F.update(x=fx, feet=fy, z=9, noshadow=True)
        else: F.update(x=cx_ + 30, feet=cy_ + 120 + (30 if u > LIT2 - 0.2 else 0), z=9, noshadow=True, arm=170, arm_l=-60)
        if LIT2 < u < LIT2 + 1.2: sc.word("CLICK!", LAMPX + 140, 300, 90, GOLD, u - LIT2)
    if LIT2 < u < SNEEZE2:
        P.update(blink=False, look=(0, -40), brows=1)
        if u > 9.0: P.update(mouth=0.4 + 0.4 * (u - 9.0) / 1.4, eyes="half")
        sc.word("AH... AH...", 1040, 300, 90, ORANGE, u - 9.0) if u > 9.0 else None
    if u > SNEEZE2:
        r = u - SNEEZE2
        hy = B.head_y(PS, FL)
        if r < 1.2:
            sx, sy = arc((px, hy - 330), (cx_ + 30, cy_ + 20), clamp(r / 1.2), 300)
            sc.over.append(lambda img, d: lampshade(d, sx, sy, 0.9, False, r * 6))
            sc.word("ACHOO!", px - 260, 320, 140, ORANGE, r); sc.shake = 6 * max(0.0, 1 - r)
            F.update(x=cx_ + 30, feet=cy_ + 150)
        else:
            q = r - 1.2; fx, fy = cx_ + 30 - 600 * ease(clamp(q / 0.8)), cy_ + 150 + (FL + 5 - cy_ - 150) * ease(clamp(q / 0.8)) - 200 * math.sin(math.pi * clamp(q / 0.8))
            F.update(x=fx, feet=fy, z=9, noshadow=q < 0.8, laugh=True, arm=150, arm_l=-150)
            sc.over.append(lambda img, d: lampshade(d, fx, fy - 190, 0.55, False, 0.0))
        P.update(blink=r < 0.4, mouth=0.9 if r < 0.8 else None, laugh=r > 0.8, arm=95 if r < 2 else 150, arm_l=-95 if r < 2 else -150)
        if P.get("mouth") is None: P.pop("mouth", None)
        if 1.2 < r < 4.6 and not sc.hook: sc.word("LAMP PAPA!", 960, 260, 120, GOLD, r - 1.2)
        if r > 1.0: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if 3.8 < r < 5.4: sc.word("FOUND YOU!", 760, 420, 100, PNC, r - 3.8); C.update(laugh=True, arm=170, arm_l=-170)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "READY OR NOT!", 150, BLUE, pop(u - 1.4, 0.3))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "HERE I COME!", 150, PURP, pop(u - 5.4, 0.3) * (1 + 0.05 * abs(math.sin(u * 6.3))))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "FOUND YOU!", 170, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, PNC, y=300))
    for nm in ("kid", "papa", "penny"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: a_.update(arm=170, arm_l=-170, blink=True, mouth=0.8)
        if 5.4 < u < 8.4: a_.update(arm=95, arm_l=-95, feet=FL - 20 * abs(math.sin(u * 4)), laugh=True)
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, feet=hop(u, 6, 40), laugh=True)
    if 9.4 < u < 13.4: sc.A["penny"].update(sniff=0.7)

@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; C = sc.A["penny"]
    sc.A["papa"].update(x=560, look=(40, -20)); C.update(x=760, look=(30, 10), mirror=True); sc.A["kid"].update(x=200, look=(40, -20))
    wig = 10.4 < u < 11.0; lift = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0; sh = 4.0 < u < 7.0
    def cush(img, d):
        for i, x in enumerate(CUSHX):
            xx = x + (90 * math.sin(u * 5 + i * 2.1) if sh else 0)
            cushion(d, xx, FL + 10, CUSHC[i], 1.0, 220 * lift if i == 1 else 0, 10 * math.sin(t * 25) if (wig and i == 2) else 0)
    sc.over.append(cush)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (CUSHX[1], FL - 40), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=CUSHX[1], feet=FL + 5 - 40 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=0, noshadow=True, laugh=True, arm=150, arm_l=-150)
        sc.word("PEEKABOO!", CUSHX[1], 380, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, CUSHX[1], 600, u - 11.6, 26, seed=4))
    if sh: sc.word("SHUFFLE, SHUFFLE!", 1250, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (820, 140), "Which cushion is Froggy under?", 84, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, CUSHX[i], 700, 90, [ORANGE, BLUE, RED][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", CUSHX[2], 640, 90, PINK, u - 10.4)
    if u > 13.6: C.update(sniff=0.8 if u < 15.0 else 0.0, laugh=u > 15.0)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the coat closet -> hats rain down -> HAT PAPA (hook) ----------------
PX3 = 1430
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]
    Kd, C, F = seekers(sc, u, count_end=4.0)
    badge_ui(sc, 3, "THE CLOSET!", PURP, None if u < 20.0 else False)
    if u < IN3:
        P.update(x=PX + (CLOSX - PX) * ease(clamp((u - RUN3) / (IN3 - RUN3))), run=0.6 if u > RUN3 else 0, mirror=True, laugh=True, arm=95, arm_l=-95)
        sc.closet = clamp((u - 1.0) / 0.4)
    elif u < BURST3:
        P.update(nodraw=True, x=CLOSX)
        sc.closet = max(0.0, 1 - (u - IN3) / 0.5)
        if u > 2.0:
            sc.cshake = 10 * math.sin(u * 30)
            sc.word("BUMP! THUMP!", 1500, 260 if u < 3.0 else 200, 100, ORANGE, (u - 2.0) % 1.0)
    else:
        r = u - BURST3
        sc.closet = 1.0
        if r < LAND3 - BURST3:
            x_, y_ = arc((CLOSX, FL), (PX3, FL), r / (LAND3 - BURST3), 200)
            P.update(x=x_, feet=y_, tilt=-30 * math.sin(math.pi * r / (LAND3 - BURST3)), noshadow=True, arm=170, arm_l=-170, mouth=0.9)
        else:
            P.update(x=PX3, feet=FL, mirror=False, look=(0, -40) if u < 7.0 else (-20, 0))
        if r < 1.4:
            def burst(img, d, r=r):
                rnd = random.Random(3)
                for j in range(12):
                    a_ = math.pi * (0.55 + 0.9 * rnd.random()); v = 500 + 300 * rnd.random()
                    hx_ = CLOSX + v * math.cos(a_) * r; hy_ = 500 - (v * math.sin(a_) * r - 700 * r * r)
                    col, kind = HATS[j % len(HATS)]; hat(d, hx_, hy_, col, kind, 0.6, r * 5 + j)
            sc.over.append(burst)
            sc.word("POP!", CLOSX - 100, 260, 140, PURP, r); sc.shake = 6 * max(0.0, 1 - r)
        sc.scarf = r > 0.4
        sc.hats = min(7, int(max(0.0, u - LAND3) / 0.28) + (1 if u > LAND3 else 0))
        if LAND3 < u < LAND3 + 2.2:
            n = sc.hats
            hx, hy = PX3, B.head_y(PS, FL) - 170 - 70 * n - 260 * (1 - ((u - LAND3) % 0.28) / 0.28)
            if n < 7: sc.over.append(lambda img, d: hat(d, hx, hy, HATS[n][0], HATS[n][1], 0.62))
        sc.hatwob = 0.4 * math.sin(u * 3) if u < FROGT3 else (math.sin(u * 7) * min(1.6, (u - FROGT3) * 0.8))
        if u < LAND3 + 1.6: P.update(blink=u < LAND3 + 0.4, mouth=0.8)
        elif u < 15.0: P.update(laugh=True, arm=95 + 40 * math.sin(u * 3), arm_l=-95)
        if 5.4 < u < 9.0 and not sc.hook: sc.word("HAT PAPA!", 760, 330, 120, PURP, u - 5.4)
        if u > 6.0: cheer(sc, "kid", u) if u < 11 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if 7.6 < u: C.update(laugh=True, arm=150, arm_l=-60)
        # Froggy climbs the hat tower, it wobbles and topples
        if u > FROGT3 - 0.8 and u < TOPPLE3:
            q = u - (FROGT3 - 0.8); tx, ty = hat_tower(ImageDraw.Draw(Image.new("RGB", (1, 1))), PX3 + 8, B.head_y(PS, FL) - 170, 7, sc.hatwob, 0.85)
            if q < 0.8: fx, fy = arc((300, FL + 5), (tx, ty + 10), q / 0.8, 300); F.update(x=fx, feet=fy, z=9, noshadow=True)
            else: F.update(x=tx, feet=ty + 10, z=9, noshadow=True, arm=170, arm_l=-170, mouth=0.7)
            if q > 1.0: sc.word("WOBBLE!", 1000, 260, 100, ORANGE, q - 1.0)
        if u >= TOPPLE3:
            r2 = u - TOPPLE3; sc.hats = 1; sc.hatwob = 0.0
            def fall(img, d, r2=r2):
                for j in range(1, 7):
                    col, kind = HATS[j]; q = clamp(r2 / (0.6 + 0.08 * j))
                    x0_, y0_ = PX3 + 30 * j, B.head_y(PS, FL) - 170 - 70 * j
                    x1_, y1_ = PX3 - 620 + 130 * j, FL + 20
                    hat(d, x0_ + (x1_ - x0_) * q, y0_ + (y1_ - y0_) * q - 160 * math.sin(math.pi * q), col, kind, 0.62, (1 - q) * 3 * j)
            sc.under.append(fall)
            if r2 < 1.4: sc.word("TUMBLE!", 1000, 260, 120, ORANGE, r2)
            fx = PX3 - 620 + 130 * 6
            F.update(x=fx, feet=FL + 5 - 40 * abs(math.sin(r2 * 5)) * max(0.0, 1 - r2 / 3), z=9, laugh=True, arm=150, arm_l=-150)
            if r2 > 0.6: sc.over.append(lambda img, d: hat(d, fx, FL - 150, HATS[6][0], HATS[6][1], 0.62))
        if 15.0 < u < 19.0:
            C.update(x=760, mirror=True, arm=150, arm_l=-40, laugh=False, mouth=0.6)
            sc.word("SAFE SPOTS ONLY!", 760, 280, 90, PNC, u - 15.0)
            P.update(arm=95, arm_l=-30, look=(-30, 0))
        if u > 18.6: P.update(laugh=True, arm=150, arm_l=-150)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 180))

# ---------------- TRY 4: under the rug -> the rug crawls -> RUG PAPA ----------------
def lump_x(u):
    if u < MOVE4: return RUGX + 120
    q = u - MOVE4
    return RUGX + 120 + 380 * math.sin(q * 1.1) * min(1.0, q / 1.0)
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]
    Kd, C, F = seekers(sc, u)
    badge_ui(sc, 4, "THE RUG!", RED, None if u < 17.0 else False)
    lx = lump_x(min(u, SNIFF4))
    if u < UNDER4 + 0.8:
        P.update(x=PX + (RUGX + 120 - PX) * ease(clamp((u - 0.4) / 0.6)), run=0.5 if u > 0.4 else 0, laugh=True)
        if u > UNDER4: P.update(feet=FL + 120 * ease(clamp((u - UNDER4) / 0.8)), tilt=-60 * clamp((u - UNDER4) / 0.8) * 0)
        sc.lump = clamp((u - UNDER4) / 0.8) * 0.6
    elif u < UP4:
        P.update(nodraw=True, x=lx); sc.lump = 1.0
    sc.lumpx = lx
    if sc.lump > 0.02 and u < UP4:
        k_ = sc.lump; sc.mid.append(lambda img, d: rug(d, k_, lx, t))
    if MOVE4 < u < SNIFF4:
        sc.word("SNEAKY RUG!", 1400, 300, 100, RED, u - MOVE4) if u < 7.0 else None
        Kd.update(x=170 + 60 * math.sin(u * 2), arm=150, arm_l=-150, brows=1, look=(40, 10))
    if FROG4 < u < UP4:
        q = u - FROG4; top = RUGY - 230
        if q < 0.7: fx, fy = arc((300, FL + 5), (lx, top + 10), q / 0.7, 300); F.update(x=fx, feet=fy, z=9, noshadow=True)
        else: F.update(x=lx, feet=top + 10 + 6 * math.sin(t * 9), z=9, noshadow=True, arm=150, arm_l=-150, laugh=True)
        if 1.0 < q < 3.0: sc.word("WHEEE!", lx, 300, 100, GREEN, q - 1.0)
    if SNIFF4 - 0.8 < u < UP4:
        q = u - (SNIFF4 - 0.8); cx_ = 430 + (lx - 420 - 430) * ease(clamp(q / 0.8))
        C.update(x=cx_, mirror=True, sniff=1.0 if u < LIFT4 else 0.0, run=0.4 if q < 0.8 else 0.0)
        if u > SNIFF4:
            nx_, ny_ = S.penny_nose(cx_, FL, NS, True)
            sc.over.append(lambda img, d: LK.scent_trail(d, lx - 200, RUGY - 80, nx_ + 40, ny_, clamp((u - SNIFF4) / 0.8), t))
        if u > LIFT4: sc.word("FOUND YOU!", 1350, 260, 120, PNC, u - LIFT4); sc.over.append(lambda img, d: LK.found_burst(d, lx - 240, RUGY - 160, clamp((u - LIFT4) / 0.8)))
    if u >= UP4:
        r = u - UP4; sc.rugcape = True; sc.flat_rug = False
        sc.back.append(lambda img, d: d.ellipse([RUGX - 520, RUGY - 70, RUGX + 520, RUGY + 70], fill=(215, 165, 115)))
        P.update(x=lx, feet=FL - 120 * math.sin(math.pi * clamp(r / 0.5)) if r < 0.5 else FL, arm=170, arm_l=-170, laugh=r > 0.6, mouth=0.8 if r < 0.6 else None, mirror=False)
        if P.get("mouth") is None: P.pop("mouth", None)
        C.update(x=lx - 420, mirror=True, laugh=True, arm=170, arm_l=-170)
        if 0.8 < r < 4.4 and not sc.hook: sc.word("RUG PAPA!", 640, 300, 120, RED, r - 0.8)
        if r > 0.8: cheer(sc, "kid", u) if r < 4 else Kd.update(laugh=True, arm=170, arm_l=-170)
        F.update(x=lx + 20, feet=B.head_y(PS, FL) - 260 - 10 * abs(math.sin(r * 5)), z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760, feet=FL)
    sc.A["penny"].update(x=1200, look=(-10, 20), brows=2, mirror=False)
    sc.A["kid"].update(brows=2, look=(20, 10), x=420, arm=120, arm_l=-30); sc.A["frog"].update(x=260)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); C = sc.A["penny"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    C.update(x=1250, arm=150, arm_l=-40, look=(-10, 10)); P.update(look=(30, 10), x=700)
    sc.ui.append(LK.steps_ui(u, STEPS))
    if 1.0 < u < 3.6: sc.word("SAFE!", 1000, 330, 90, GREEN, u - 1.0); C.update(sniff=0.6)
    elif 3.6 <= u < 5.4: sc.word("SHHH!", 1000, 330, 90, BLUE, u - 3.6); C.update(arm=95, arm_l=-170, mouth=0.2)
    elif 5.4 <= u < 7.4: sc.word("YOUR TURN, MY TURN!", 1000, 330, 80, ORANGE, u - 5.4)
    elif 7.4 <= u < 10.6: C.update(laugh=True, arm=170, arm_l=-170); sc.word("FUN!", 1000, 330, 100, PINK, u - 7.4)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: C.update(laugh=True, feet=FL - 40 * abs(math.sin(u * 5)))

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in CL_T if t >= x)
    def row(img, d):
        d.rounded_rectangle([440, 40, 1560, 200], radius=40, fill=(255, 255, 255), outline=OUTL, width=6)
        for k in range(10):
            x, y = ROW10[k]
            if k < n:
                q = pop(t - CL_T[k], 0.3); B.star(d, x, y, 36 * (0.6 + 0.4 * q), RC[k % 6])
            else: d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(215, 225, 240))
    sc.ui.append(row)
    clap = any(ht < t < ht + 0.35 for ht in CL_T)
    for nm, x in (("kid", 300), ("papa", 760)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["penny"].update(x=1200, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20)
    if clap:
        for nm in ("kid", "papa", "penny"): sc.A[nm].update(arm=150, arm_l=-150)
    sc.A["frog"].update(x=460, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(CL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), ROW10[k][0], 280, 90, RC[k % 6], t - ht)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy hides on the toy train and it chugs away ----------------
TRX0 = 1150
def train_x(u):
    if u < CHUG_U: return TRX0
    return TRX0 + 60 * (u - CHUG_U) + 40 * (u - CHUG_U) ** 2
@v
def V_twist(sc):
    u, t = sc.u, sc.t; txx = train_x(u)
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; C = sc.A["penny"]
    P.update(x=560); Kd.update(x=250); C.update(x=1600, mirror=False); F.update(x=900)
    if txx < W + 400: sc.over.append(lambda img, d: toy_train(d, txx, FL + 70, 0.9, t if u > CHUG_U else 0.0, u > CHUG_U))
    top = FL + 70 - 120
    if u < HOPIN_U: cheer(sc, "kid", u)
    elif u < HOPIN_U + 0.8: fx, fy = arc((900, FL + 5), (TRX0 - 160, top), (u - HOPIN_U) / 0.8, 320); F.update(x=fx, feet=fy, z=9, noshadow=True)
    elif txx < W + 300: F.update(x=txx - 160, feet=top + 3 * math.sin(t * 18), z=9, noshadow=True, arm=150, arm_l=-150, laugh=True, s=0.42)
    else: F.update(nodraw=True)
    if CHUG_U < u < AWAY_U: sc.word("CHOO-CHOO!", 1200, 330, 110, RED, u - CHUG_U)
    if u > CHUG_U: P.update(arm=170, arm_l=-60, look=(40, 0), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, 0), laugh=False)
    if 11.6 < u < 14.0: C.update(laugh=True, sniff=0.6)
    if u > 14.0:
        P.update(x=560 + 1600 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=250 + 1900 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=960 + 1000 * ease(clamp((u - 15.4) / 2.0)))
        C.update(x=1600 + 700 * ease(clamp((u - 14.6) / 1.4)), run=1.0, mirror=True)

# ---------------- chase down the hall ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def train_ahead(sc, x, u, t):
    sc.over.append(lambda img, d: toy_train(d, x, FL + 70, 0.9, t))
    sc.actor("frog", "frog", x - 160, FL + 70 - 120 + 3 * math.sin(t * 18), 0.42, z=9, noshadow=True, arm=150, arm_l=-150, laugh=True)
def basket_obs(d, x): TY.basket(d, x, FL, 1.5)
def blanket(d, x):
    for xx in (x - 260, x + 260): d.rectangle([xx - 14, FL - 560, xx + 14, FL], fill=(190, 140, 90), outline=OUTL, width=4)
    pts = [(x - 300, FL - 580)] + [(x - 300 + 600 * j / 12, FL - 560 + 40 * math.sin(math.pi * j / 12)) for j in range(13)] + [(x + 300, FL - 580)]
    d.polygon(pts + [(x + 290, FL - 430), (x - 290, FL - 430)], fill=(255, 170, 190), outline=OUTL)
    for j in range(6): d.line([(x - 260 + 100 * j, FL - 560), (x - 260 + 100 * j, FL - 440)], fill=(255, 255, 255), width=8)
    d.line([(x - 290, FL - 430), (x + 290, FL - 430)], fill=OUTL, width=5)
def socks_floor(d, x):
    d.ellipse([x - 330, FL - 16, x + 330, FL + 34], fill=(235, 240, 250), outline=(170, 180, 200), width=4)
    for j in range(4): TY.sock(d, x - 220 + 150 * j, FL + 4, 0.8, [PINK, BLUE, YEL, GREEN][j], 0.3 * (j - 1.5))
def yarn_basket(d, x):
    TY.basket(d, x, FL, 1.3, towels=False)
    for j, col in enumerate((PINK, BLUE, YEL, GREEN)):
        cx, cy = x - 120 + 80 * j, FL - 210 - 20 * (j % 2); d.ellipse([cx - 44, cy - 44, cx + 44, cy + 44], fill=col, outline=OUTL, width=4)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    train_ahead(sc, chase_hx(u), u, t)
    P = LK.runner(sc, "papa", PXC, FL, PS, u); Kd = LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    def at(ev): return gx(ev) - sc.scroll
    evs = [("hop", EV[0][1], basket_obs, "back", "HOP!", PURP), ("duck", EV[1][1], blanket, "over", "DUCK!", RED),
           ("slide", EV[2][1], socks_floor, "under", "SLIDE!", BLUE), ("bump", EV[3][1], yarn_basket, "mid", "FLUMP!", ORANGE)]
    if LK.chase_events(sc, P, Kd, u, PAPA_LAG, PXC, FL, evs, at): sc.yarn = True
    su = EV[3][1] + PAPA_LAG
    if su < u < su + 1.6: sc.word("YARN PAPA!", 1450, 430, 110, PINK, u - su - 0.3)
    pn_at(sc, PXC + 330 + 20 * math.sin(u * 2), FL - abs(math.sin(u * 5 + 2)) * 18, z=3, mirror=True, run=1.0, arm=95, arm_l=-95, tilt=8,
          sniff=0.9 if 39.6 < u < 42.0 else 0.0)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT TRAIN!", u + 0.3, RED, y=300))

def quiz_icon(d, i, cx, cy, s):
    if i == 0: LK.found_burst(d, cx, cy, 1.0, 60 * s); B.big_text(d, (cx, cy), "!", int(70 * s), RED, 1.0)
    elif i == 1:
        d.ellipse([cx - 60 * s, cy - 60 * s, cx + 60 * s, cy + 60 * s], fill=YEL, outline=OUTL, width=4)
        d.ellipse([cx - 20 * s, cy - 76 * s, cx + 90 * s, cy + 40 * s], fill=(255, 255, 255))
        B.star(d, cx + 50 * s, cy - 40 * s, 14 * s, YEL)
    else:
        d.ellipse([cx - 70 * s, cy - 50 * s, cx + 70 * s, cy + 60 * s], fill=(255, 255, 255), outline=OUTL, width=4)
        d.ellipse([cx - 40 * s, cy - 20 * s, cx - 4 * s, cy + 14 * s], fill=OUTL)
        d.ellipse([cx - 50 * s, cy + 20 * s, cx + 50 * s, cy + 66 * s], fill=(255, 190, 200), outline=OUTL, width=4)
        for sx in (-1, 1): d.polygon([(cx + sx * 50 * s, cy - 40 * s), (cx + sx * 80 * s, cy - 80 * s), (cx + sx * 66 * s, cy - 30 * s)], fill=(240, 230, 200), outline=OUTL)
@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    train_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    LK.runner(sc, "papa", PXC, FL, PS, u); LK.runner(sc, "kid", KXC, FL, KS, u, 1.0); sc.yarn = True
    pn_at(sc, PXC + 330, FL, z=3, mirror=True, run=1.0)
    sc.veil = 0.55; sc.bubbles = False
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What do we say when we find a friend?", 76, BLUE, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Found you!"), ("B", "Good night!"), ("C", "Moo!")], u - 1.0, 0 if u > 11.0 else None, quiz_icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "FOUND YOU!", 100, GREEN, pop((u - 8.0) % 1, 0.25)))

BOXX = 1660
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = 3 * W + 0.0
    txx = -300 + (1220 + 300) * ease(clamp(u / STOP_U))
    sc.over.append(lambda img, d: toy_train(d, txx, FL + 70, 0.9, t if u < STOP_U else 0.0, u < STOP_U))
    lid = 0.0 if u < INBOX_U - 0.6 else (1.0 if u < INBOX_U + 0.5 else (0.0 if u < FOUND_U else 1.0))
    shake = 6 * math.sin(t * 30) if SNIFFL_U < u < FOUND_U else 0.0
    sc.under.append(lambda img, d: TY.toy_box(d, BOXX, FL + 10, 1.2, lid, shake))
    top = FL + 70 - 120
    if u < INBOX_U: sc.actor("frog", "frog", txx - 160, top + 3 * math.sin(t * 18), 0.42, z=9, noshadow=True, arm=150, arm_l=-150, laugh=True)
    elif u < INBOX_U + 0.6:
        fx, fy = arc((txx - 160, top), (BOXX, FL - 200), (u - INBOX_U) / 0.6, 300); sc.actor("frog", "frog", fx, fy, 0.42, z=9, noshadow=True)
    elif FOUND_U <= u < HOPF_U:
        q = u - FOUND_U; sc.actor("frog", "frog", BOXX, FL - 240 - 160 * math.sin(math.pi * clamp(q / 0.6)) + 10 * math.sin(q * 6), 0.45, z=9, noshadow=True, laugh=True, arm=170, arm_l=-170)
        if q < 1.4: sc.word("BOING!", BOXX - 330, 420, 110, GREEN, q)
    elif u >= HOPF_U:
        q = u - HOPF_U; hy = B.head_y(PS, FL); fx, fy = arc((BOXX, FL - 240), (460, hy - 240), clamp(q / 0.7), 320)
        sc.actor("frog", "frog", fx, fy if q < 0.7 else hy - 240 - 20 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.5, z=8, noshadow=True, laugh=True)
        if 0.6 < q < 1.4: sc.over.append(lambda img, d: K.confetti(d, 500, 300, q - 0.6, 30, seed=5))
        if 0.7 < q < 2.2: sc.word("GOT YOU!", 500, 200, 120, GREEN, q - 0.7)
    pcx = 800
    pn_at(sc, pcx, FL, z=5, mirror=True, sniff=1.0 if SNIFFL_U < u < FOUND_U else 0.0, laugh=u > FOUND_U + 0.4,
          arm=170 if u > FOUND_U else 95, arm_l=-170 if u > FOUND_U else -60)
    if SNIFFL_U < u < FOUND_U:
        nx_, ny_ = S.penny_nose(pcx, FL, NS, True)
        sc.over.append(lambda img, d: LK.scent_trail(d, BOXX - 120, FL - 160, nx_ + 40, ny_, clamp((u - SNIFFL_U) / 1.0), t))
        sc.word("SNIFF! SNIFF!", 1200, 300, 100, PNC, u - SNIFFL_U)
    if FOUND_U < u < FOUND_U + 1.6: sc.word("FOUND YOU!", 1300, 220, 130, PNC, u - FOUND_U); sc.over.append(lambda img, d: LK.found_burst(d, BOXX, FL - 260, clamp((u - FOUND_U) / 0.8)))
    sc.actor("papa", "papa", 460, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170 if u > HOPF_U else 30, arm_l=-170 if u > HOPF_U else -30, laugh=u > 10.4, look=(30, -20), brows=1 if u < FOUND_U else 0)
    sc.actor("kid", "kid", 150, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=5, mirror=True, arm=150 if u > HOPF_U + 0.5 else 40, arm_l=-150 if u > HOPF_U + 0.5 else -30, laugh=u > 10.4, look=(30, -20))
    sc.yarn = u < 11.0
    sc.actor("star", "star", 900 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 800 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])

# ---------------- FINAL: Froggy the champ, then everyone hides behind the skinny lamp ----------------
def medal(d, x, y, s=1.0):
    d.polygon([(x - 30 * s, y - 120 * s), (x - 6 * s, y - 120 * s), (x + 10 * s, y - 20 * s), (x - 14 * s, y - 20 * s)], fill=BLUE, outline=OUTL)
    d.polygon([(x + 30 * s, y - 120 * s), (x + 6 * s, y - 120 * s), (x - 10 * s, y - 20 * s), (x + 14 * s, y - 20 * s)], fill=RED, outline=OUTL)
    d.ellipse([x - 46 * s, y - 46 * s, x + 46 * s, y + 46 * s], fill=GOLD, outline=OUTL, width=5); B.star(d, x, y, 26 * s, (255, 245, 180))
@v
def V_final(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["penny"]; F = sc.A["frog"]
    Kd.update(x=300); C.update(x=1180, mirror=False); F.update(x=760)
    if u < COUNTF_U:
        P.update(x=560)
        F.update(x=860, feet=FL + 5 - abs(math.sin(u * 4)) * 50, laugh=True, arm=150, arm_l=-150)
        if u > MEDAL_U:
            fy = F["feet"]; sc.over.append(lambda img, d: medal(d, 860, fy - 40, 1.1 * pop(u - MEDAL_U, 0.4)))
            if u < MEDAL_U + 3.0: sc.word("HIDE-AND-SEEK CHAMP!", 1100, 360, 90, GOLD, u - MEDAL_U)
            if u > 2.0: cheer(sc, "kid", u); C.update(laugh=True, arm=170, arm_l=-170); P.update(arm=150, arm_l=-150, laugh=True)
            if u < MEDAL_U + 2.0: sc.over.append(lambda img, d: K.confetti(d, 860, 400, u - MEDAL_U, 30, seed=9))
    else:
        # Papa counts at the left wall; everybody "hides" behind the skinny lamp
        P.update(x=260, mirror=False if u < SEEF_U else True, arm=170 if u < SEEF_U else 150, arm_l=-170 if u < SEEF_U else -150, blink=u < SEEF_U, laugh=u > SEEF_U)
        q = clamp((u - HIDEF_U) / 1.4)
        Kd.update(x=600 + (LAMPX - 130 - 600) * ease(q), run=0.6 if 0 < q < 1 else 0.0, mirror=True, arm=170 if q >= 1 else 40, arm_l=-170 if q >= 1 else -30, blink=q >= 1 and u < SEEF_U)
        C.update(x=1180 + (LAMPX + 150 - 1180) * ease(q), mirror=False, arm=170 if q >= 1 else 40, arm_l=-170 if q >= 1 else -30, blink=q >= 1 and u < SEEF_U)
        F.update(x=760 + (LAMPX - 10 - 760) * ease(q), feet=FL + 5 - (abs(math.sin(u * 6)) * 40 if 0 < q < 1 else 0), z=9)
        if COUNTF_U < u < HIDEF_U + 1.6:
            n = min(4, int((u - COUNTF_U - 0.4) / 0.6) + 1)
            if u > COUNTF_U + 0.4: sc.word(str(n), 280, 360, 100, RC[n - 1], (u - COUNTF_U - 0.4) % 0.6)
        if u > SEEF_U:
            if u < SEEF_U + 2.4: sc.word("I SEE YOU ALL!", 960, 260, 110, BLUE, u - SEEF_U)
            for a_ in (Kd, C): a_.update(laugh=True, blink=False, arm=150, arm_l=-150)
            F.update(laugh=True, arm=150, arm_l=-150)
    if u > 15.4: sc.word("PARTY TIME!", 960, 200, 120, PNC, u - 15.4); C.update(laugh=True, arm=170, arm_l=-170)

@v
def V_dance(sc):
    u, t = sc.u, sc.t; cast(sc)
    peek = (u % 2.0) > 1.0
    for i, (nm, x) in enumerate((("kid", 380), ("papa", 760), ("penny", 1180))):
        if not peek: sc.A[nm].update(x=x, arm=170, arm_l=-170, blink=True, laugh=False, tilt=0)
        else: sc.A[nm].update(x=x, arm=150, arm_l=-150, laugh=True, tilt=[-10, 0, 10][i], feet=FL - 30)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=600)
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "PEEKABOO DANCE!", u + 0.4, PURP, y=300))
    elif peek and (u % 2.0) < 1.8: sc.word("PEEKABOO!", 960, 220, 120, [ORANGE, BLUE, PINK, GREEN][int(u / 2) % 4], (u % 2.0) - 1.0)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 380), ("papa", 760)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["penny"].update(x=1180 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 30, arm=150 + 25 * sw, arm_l=-150, laugh=True)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=600)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "HIDE-AND-SEEK PARTY!", u + 0.4, PURP, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(x=760); sc.A["kid"].update(x=380); sc.A["frog"].update(x=560)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["penny"].update(x=1180, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.A["star"].update(x=960, feet=600)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Ready or not, see you soon!", 64, PNC, pop(u - 9.0, 0.3)))

def frame(t): return LK.frame(sys.modules[__name__], t)

# ---------------- covers ----------------
_stick = TY._stick
def _rm_bg(cx, cy, blur=3):
    img = ROOM.copy(); d = ImageDraw.Draw(img); curtains_open(d); lamp(d, LAMPX, FL - 40); closet(d, 1.0)
    img = img.filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 220, 140), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=130)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """HAT PAPA?! - a giant wobbly hat tower on Papa's head, hats flying out of the closet."""
    img = _rm_bg(1050, 560); d = ImageDraw.Draw(img)
    L = B.char_layer("papa", 0.8, mirror=False, mouth=0.9, arm=150, arm_l=-150, brows=1, look=(0, -40))
    _stick(img, L, 1060, 1200, 12); d = ImageDraw.Draw(img)
    hy = B.head_y(0.8, 1200)
    a = dict(x=1060, s=0.8, feet=1200); scarf_on(d, a)
    hat_tower(d, 1070, hy - 200, 6, 0.22, 1.15)
    for j, (x, y, r) in enumerate(((1550, 300, 0.6), (1700, 520, -0.5), (1450, 120, 0.9), (1800, 200, -0.3))):
        col, kind = HATS[(j + 2) % len(HATS)]; hat(d, x, y, col, kind, 0.75, r)
    S.penny_sticker(img, 0.5, 1740, 1070, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=0.9, arm=170, arm_l=-60), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["HAT", "PAPA?!"], 360, 30, [180, 180], [PURP, ORANGE])
    B.bubble(d, 1650, 90, "WOBBLE!", RED, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """BURRITO PAPA?! - Papa wrapped in the curtain like a burrito, Froggy on top."""
    img = _rm_bg(1000, 420); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.8, mirror=True, mouth=0.9, arm=30, arm_l=-30, brows=1), 1000, 1150, 12, rot=-8); d = ImageDraw.Draw(img)
    burrito_on(d, dict(x=1010, s=0.8, feet=1150), 1.0)
    hy = B.head_y(0.8, 1150); img.paste(B.frog_img(0.5), (900, int(hy - 420)), B.frog_img(0.5)); d = ImageDraw.Draw(img)
    ST.whoosh_lines(d, 1340, 600, 1, 3, 140)
    S.penny_sticker(img, 0.5, 1740, 1070, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BURRITO", "PAPA?!"], 360, 30, [150, 180], [GREEN, ORANGE])
    B.bubble(d, 1640, 90, "SPIN!", GREEN, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """LAMP PAPA?! - Papa's head lights up under the lampshade, ACHOO coming."""
    img = _rm_bg(1000, 360); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.8, mirror=True, mouth=0.6, arm=10, arm_l=-10, look=(0, -40), brows=1), 1000, 1170, 12); d = ImageDraw.Draw(img)
    hy = B.head_y(0.8, 1170); lampshade(d, 1006, hy - 330 * 0.8 / 0.74, 1.25 * 0.8 / 0.74, True)
    S.penny_sticker(img, 0.5, 1740, 1070, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["LAMP", "PAPA?!"], 360, 30, [180, 180], [GOLD, BLUE])
    B.bubble(d, 1640, 90, "ACHOO!", ORANGE, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_hide_and_seek_mix_up", (W, H))
