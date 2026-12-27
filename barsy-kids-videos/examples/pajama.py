"""Papa's Pajama Party Mix-Up! - 16:9 story cartoon, ~8 min (2026-12-28, second long video of the day: Oscar the Otter's
second adventure; POPPY THE LLAMA comes back with her FLUFF POWER).
Setting: HOME at night - the cosy LIVING ROOM (lavender walls, string lights, a purple couch, a night window with the moon
and stars, a lit floor lamp, the round rug, a pile of colourful PILLOWS and a POPCORN POPPER on a little table), the
scrolling HALLWAY of the house for the chase (dim night light), and the PLAYROOM shelf for the landing.
Story: sleepover night! PLAN pajamas / pillows / flashlight / popcorn = PAJAMA PARTY! -> ding-dong: Oscar and Poppy arrive,
Papa trips and the popcorn bowl flies - "Squeak-squeak... JUGGLE TIME!" Oscar catches it all -> SONG 1 "Pillow Party" ->
count 5 pillows -> TRY 1 Papa stacks pillows taller and taller, the tower topples = PILLOW PAPA -> TRY 2 the popcorn popper
goes POP POP POP and the lid flies off = POPCORN PAPA -> call & response PILLOW! POP! SNORE! -> which pillow is Froggy
under? -> TRY 3 Papa flaps the big blanket, spins and rolls himself up = BURRITO PAPA (hook) -> sub BONK -> TRY 4 Poppy's
FLUFF POWER puffs the pillows... and Papa = FLUFFY PAPA -> sad -> Oscar & Poppy's tips: BIG pillows at the bottom / ONE at a
time / blanket on TOP / TOGETHER -> SONG 2 "Count the Pillows" -> TWIST Froggy grabs the flashlight and hops away down the
dark hall -> CHASE (toy truck HOP, hanging blanket DUCK, sock SLIDE, laundry basket = SOCK PAPA) -> QUIZ "What do we wear to
bed?" -> on the playroom shelf the flashlight and blocks fall, Oscar juggles them all and Froggy lands on Papa's head ->
the proper fort all together + flashlight bunny shadow + popcorn -> pajama dance -> reprise party -> outro.
Hook (first 5 s): BURRITO PAPA! -> "How did THIS happen?!" -> "Earlier that night..."."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import toys as TY
import long_kit as LK
import hideseek as HS
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE
heart, arc, hop, badge_ui, cheer = TY.heart, TY.arc, TY.hop, TY.badge_ui, TY.cheer
whoa, chimes, bonk = TY.whoa, TY.chimes, TY.bonk
swish, squeak, juggle, binks, fluff, hum = LK.swish, LK.squeak, LK.juggle, LK.binks, LK.fluff, LK.hum
RED, BLUE, ORANGE, GREEN, PURP, YEL, PINK, TEAL, MAG, GOLD = LK.RED, LK.BLUE, LK.ORANGE, LK.GREEN, LK.PURP, LK.YEL, LK.PINK, LK.TEAL, LK.MAG, LK.GOLD
RC = LK.RC
OSC = LK.OSC; PPC = (200, 30, 120)
PILC = [(120, 170, 245), (255, 150, 170), (255, 210, 80), (150, 215, 120), (190, 150, 240), (255, 160, 90), (110, 210, 210)]
NAVY = (40, 50, 110)

W, H = 1920, 1080
FL = 950
PX, PS = 860, 0.74
BX, KS = 200, 0.62
FX, FS = 330, 0.5
NX, NS = 470, 0.42                  # Oscar
YX, YS = 1230, 0.36                 # Poppy
ZX = 1500                           # the action zone (pillow tower / popper / blanket)
WALL_Y = HS.WALL_Y
SHADOW = (150, 120, 150)

mel = S.mel
SONG1 = [
    mel("Put your co ~zy jam ~mies on,", "C5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Pil ~low par ~ty, here we come!", "D5 F5 A5 A5 G5 F5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Fluf ~fy pil ~lows, one, two, three,", "E5 G5 C6 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Build a fort for you and me!", "F5 F5 E5 D5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Os ~car jug ~gles way up high,", "G5 A5 C6 E6 D6 C6 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Pil ~lows fly ~ing through the sky!", "A5 B5 C6 A5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Pop ~corn pop ~ping, pop pop pop,", "C6 C6 A5 A5 G5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Par ~ty time and nev ~er stop!", "D5 E5 G5 A5 B5 D6 C6", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, fluf ~fy pil ~lows down,", "G5 E5 G5 A5 G5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, soft ~est in the town!", "A5 F#5 A5 B5 A5 F#5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, big ones on the floor,", "B5 G5 B5 D6 C6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Pop ~py hums and fluffs some more!", "G5 G5 A5 B5 A5 F#5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, the blan ~ket on,", "D6 D6 B5 G5 A5 B5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, our fort is done!", "C6 C6 A5 F#5 G5 A5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Count the pil ~lows, one to ten,", "E5 G5 B5 B5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Let's go build it up a ~gain!", "D5 E5 G5 A5 B5 A5 G5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Sleep ~y time, now off to bed!", "D5 E5 G5 A5 G5 E5 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 112, 104, 116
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
FLAP3, SPIN3, WRAP3 = 0.8, 2.6, 4.2                                 # try3 (the blanket burrito)
HOOK_BEAT, HOOK_U = "try3", 5.6
HOOK_WORD, HOOK_COL, HOOK_CX, HOOK_CY, HOOK_RW = "BURRITO PAPA!", ORANGE, 1300, 520, "Earlier that night..."
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "It's sleepover night!"), ("open", 3.8, "papa", "Pajamas on!"), ("open", 7.0, "kid", "Yay! A party!"),
    ("plan", 0.6, "papa", "Pajamas, pillows..."), ("plan", 4.4, "kid", "...a flashlight..."), ("plan", 8.4, "star", "And popcorn!"),
    ("meet", 0.4, "kid", "Ding-dong! They're here!"), ("meet", 3.0, "papa", "Whoa! The popcorn!"), ("meet", 5.6, "oscar", "Squeak-squeak... JUGGLE TIME!"),
    ("meet", 9.0, "kid", "Oscar! Poppy!"), ("meet", 11.0, "poppy", "Hum-hum... we brought pillows!"), ("meet", 14.0, "papa", "Welcome, friends!"),
    ("count", 0.6, "oscar", "Count the pillows!"), ("count", 9.0, "kid", "FIVE pillows!"),
    ("try1", 0.2, "papa", "A pillow fort!"), ("try1", 3.0, "papa", "Taller... and taller!"), ("try1", 7.6, "kid", "Look out, Papa!"),
    ("try1", 10.8, "oscar", "A PILLOW PAPA!"), ("try1", 13.6, "frog", "Ribbit! So soft!"), ("try1", 16.6, "papa", "I'm a pillow!"),
    ("try2", 0.2, "papa", "Popcorn time!"), ("try2", 4.6, "kid", "Pop, pop, POP!"), ("try2", 8.0, "kid", "The lid flew off!"),
    ("try2", 10.6, "poppy", "A POPCORN PAPA!"), ("try2", 13.4, "frog", "Ribbit! Yummy!"), ("try2", 16.6, "papa", "Popcorn hat!"),
    ("callresp", 0.6, "poppy", "Say it with us!"), ("callresp", 4.6, "oscar", "Now POP!"), ("callresp", 8.6, "kid", "And... SNORE!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "poppy", "Under a pillow!"), ("froggy", 7.0, "oscar", "Which pillow?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Peekaboo!"), ("froggy", 14.4, "oscar", "Squeak-squeak!"),
    ("try3", 0.2, "papa", "Now the big blanket!"), ("try3", 7.6, "kid", "Papa is a BURRITO!"),
    ("try3", 10.0, "oscar", "Squeak! A burrito!"), ("try3", 12.6, "frog", "Ribbit! Hop, hop!"), ("try3", 15.4, "papa", "I can't move!"),
    ("try3", 18.4, "poppy", "We'll unroll you!"),
    ("try4", 0.4, "papa", "Poppy, fluff the pillows!"), ("try4", 3.2, "poppy", "Hum-hum... FLUFF POWER!"), ("try4", 7.6, "kid", "Papa is fluffy!"),
    ("try4", 10.0, "frog", "Ribbit! A cloud!"), ("try4", 12.6, "oscar", "A FLUFFY PAPA!"), ("try4", 15.6, "papa", "So cozy!"),
    ("sad", 1.0, "papa", "Pillow forts are tricky..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "oscar", "Four fort tips!"), ("lesson", 3.6, "poppy", "Big ones down, one at a time..."), ("lesson", 7.2, "oscar", "...blanket on top, together!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "poppy", "Let's count pillows!"),
    ("twist", 0.6, "kid", "Where's the flashlight?"), ("twist", 2.6, "frog", "Ribbit! I've got it!"), ("twist", 5.6, "kid", "Froggy took it!"),
    ("twist", 8.6, "papa", "Froggy, come back!"), ("twist", 11.6, "oscar", "Follow that light!"), ("twist", 13.8, "oscar", "Squeak... GO!"),
    ("chase", 2.4, "papa", "Wait, Froggy!"), ("chase", 7.0, "oscar", "A toy truck! HOP!"), ("chase", 12.4, "kid", "A blanket!"),
    ("chase", 16.6, "poppy", "DUCK!"), ("chase", 22.0, "kid", "Socks!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "oscar", "The basket! Look out!"), ("chase", 36.6, "papa", "Sock hat!"), ("chase", 40.4, "kid", "He's in the playroom!"),
    ("land", 0.8, "kid", "Froggy is up there!"), ("land", 3.0, "oscar", "Uh-oh! It's falling!"), ("land", 7.4, "kid", "Everything is falling!"),
    ("land", 10.2, "oscar", "JUGGLE TIME!"), ("land", 14.2, "papa", "You saved him!"),
    ("final", 0.6, "poppy", "Big pillows down!"), ("final", 3.6, "kid", "One at a time!"), ("final", 7.0, "papa", "Blanket on top... TOGETHER!"),
    ("final", 11.0, "oscar", "A bunny shadow!"), ("final", 15.4, "kid", "Best sleepover ever!"),
    ("dance", 1.8, "oscar", "Pajama dance!"), ("dance", 5.0, "poppy", "Hum-hum! Wiggle!"), ("dance", 9.2, "kid", "Pillow toss!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def pillow(d, x, y, w=150, h=95, col=PILC[0], rot=0.0, puff=1.0):
    """a plump pillow centred at (x, y); rot in radians."""
    ca, sa = math.cos(rot), math.sin(rot); w *= puff; h *= puff
    pts = []
    for k in range(32):
        a = 2 * math.pi * k / 32; c, s_ = math.cos(a), math.sin(a)
        px = w / 2 * np.sign(c) * abs(c) ** 0.45 * (1 - 0.06 * abs(s_)); py = h / 2 * np.sign(s_) * abs(s_) ** 0.6 * (1 - 0.1 * abs(c))
        pts.append((x + px * ca - py * sa, y + px * sa + py * ca))
    d.polygon(pts, fill=col, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=4)
    for sx in (-1, 1):
        for sy in (-1, 1):
            px, py = sx * w * 0.5, sy * h * 0.5
            d.line([(x + px * ca - py * sa, y + px * sa + py * ca), (x + px * 1.12 * ca - py * 1.12 * sa, y + px * 1.12 * sa + py * 1.12 * ca)], fill=OUTL, width=4)
    lc = tuple(min(255, int(v * 1.12) + 15) for v in col)
    d.line([(x - w * 0.3 * ca, y - w * 0.3 * sa), (x + w * 0.3 * ca, y + w * 0.3 * sa)], fill=lc, width=max(3, int(h * 0.12)))
def popcorn(d, x, y, r=14):
    for (dx, dy, rr) in ((-0.5, 0.2, 0.8), (0.5, 0.25, 0.8), (0, -0.35, 0.9)):
        d.ellipse([x + dx * r - rr * r, y + dy * r - rr * r, x + dx * r + rr * r, y + dy * r + rr * r], fill=(255, 252, 235), outline=(200, 170, 110), width=2)
    d.ellipse([x - r * 0.25, y + r * 0.1, x + r * 0.25, y + r * 0.5], fill=(255, 210, 80))
def bowl(d, x, base, s=1.0, full=True):
    if full:
        for k in range(9): popcorn(d, x - 80 * s + 20 * s * k, base - 110 * s - 18 * s * math.sin(k * 1.3) ** 2, 16 * s)
    d.chord([x - 110 * s, base - 200 * s, x + 110 * s, base], 0, 180, fill=(235, 70, 70), outline=OUTL, width=5)
    for k in range(4): d.line([(x - 80 * s + 50 * k * s, base - 95 * s), (x - 70 * s + 50 * k * s, base - 15 * s)], fill=(255, 255, 255), width=max(3, int(12 * s)))
    d.line([(x - 110 * s, base - 100 * s), (x + 110 * s, base - 100 * s)], fill=OUTL, width=5)
def popper(d, x, base, lid_y=None, t=0.0, shake=0.0):
    """a little round popcorn popper on a small table. lid_y = lid centre (None = on the pot)."""
    x += shake * math.sin(t * 40) * 8
    d.rectangle([x - 150, base - 220, x + 150, base - 196], fill=(200, 150, 95), outline=OUTL, width=4)
    for sx in (-1, 1): d.rectangle([x + sx * 130 - 10, base - 196, x + sx * 130 + 10, base], fill=(170, 120, 70), outline=OUTL, width=3)
    d.rounded_rectangle([x - 95, base - 360, x + 95, base - 220], radius=30, fill=(255, 120, 80), outline=OUTL, width=6)
    d.rectangle([x - 95, base - 300, x + 95, base - 280], fill=(255, 220, 100), outline=OUTL, width=3)
    for sx in (-1, 1): d.rounded_rectangle([x + sx * 95 - (24 if sx > 0 else 0), base - 330, x + sx * 95 + (24 if sx < 0 else 0) + (0 if sx > 0 else 0), base - 310], radius=8, fill=OUTL)
    ly = base - 370 if lid_y is None else lid_y; lx = x if lid_y is None else x + (base - 370 - lid_y) * 0.4
    d.chord([lx - 105, ly - 40, lx + 105, ly + 30], 180, 360, fill=(255, 210, 90), outline=OUTL, width=5)
    d.ellipse([lx - 16, ly - 60, lx + 16, ly - 30], fill=(235, 70, 70), outline=OUTL, width=4)
def flashlight(d, x, y, s=1.0, rot=0.0, on=True):
    ca, sa = math.cos(rot), math.sin(rot)
    def P(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    body = [P(-60, -16), P(30, -16), P(60, -28), P(60, 28), P(30, 16), P(-60, 16)]
    d.polygon(body, fill=(60, 130, 230), outline=OUTL); d.line(body + body[:1], fill=OUTL, width=max(2, int(4 * s)))
    d.line([P(60, -26), P(60, 26)], fill=(255, 250, 200) if on else (220, 220, 220), width=max(3, int(10 * s)))
    d.ellipse([P(-20, -6)[0] - 6 * s, P(-20, -6)[1] - 6 * s, P(-20, -6)[0] + 6 * s, P(-20, -6)[1] + 6 * s], fill=YEL)
def beam(img, x, y, tx, ty, r=140, a=95):
    """a soft yellow flashlight beam from (x, y) to a spot centred at (tx, ty)."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    ang = math.atan2(ty - y, tx - x); px, py = -math.sin(ang), math.cos(ang)
    od.polygon([(x + px * 14, y + py * 14), (x - px * 14, y - py * 14), (tx - px * r, ty - py * r), (tx + px * r, ty + py * r)], fill=(255, 245, 170, a))
    od.ellipse([tx - r, ty - r * 0.9, tx + r, ty + r * 0.9], fill=(255, 245, 170, a + 40))
    img.paste(ov, (0, 0), ov)
def bunny_shadow(d, x, y, s=1.0, t=0.0):
    c = (80, 65, 110); wig = 10 * math.sin(t * 6)
    d.ellipse([x - 55 * s, y - 30 * s, x + 55 * s, y + 50 * s], fill=c)
    for sx, wv in ((-1, wig), (1, -wig)):
        d.polygon([(x + sx * 20 * s, y - 20 * s), (x + sx * 45 * s + wv, y - 130 * s), (x + sx * 70 * s + wv, y - 120 * s), (x + sx * 45 * s, y - 10 * s)], fill=c)
    d.ellipse([x + 40 * s, y + 20 * s, x + 90 * s, y + 60 * s], fill=c)
def nightcap(d, a, t, col=(80, 110, 220)):
    """a floppy striped sleeping cap (post_actor) on Papa / Barsy."""
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f)
    k = s / 0.74 if a["kind"] == "papa" else s / 0.74 * 0.92
    mir = -1 if a.get("mirror") else 1
    by = hy - 150 * k; sw = 4 * math.sin(t * 3)
    tip = (x - mir * (180 * k), hy - 210 * k + sw * k)
    pts = [(x - 135 * k, by + 10 * k), (x - 60 * k, hy - 300 * k), (x + 40 * k, hy - 280 * k), tip, (x + 135 * k, by + 10 * k)] if mir < 0 else \
          [(x + 135 * k, by + 10 * k), (x + 60 * k, hy - 300 * k), (x - 40 * k, hy - 280 * k), tip, (x - 135 * k, by + 10 * k)]
    d.polygon(pts, fill=col, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=max(3, int(5 * k)))
    for j in range(2):
        q = 0.35 + 0.3 * j; xa = x + (pts[1][0] - x) * q; d.line([(xa - 40 * k, by - (110 + 60 * j) * k), (xa + 40 * k, by - (120 + 60 * j) * k)], fill=(255, 255, 255), width=max(3, int(12 * k)))
    d.rounded_rectangle([x - 140 * k, by - 10 * k, x + 140 * k, by + 28 * k], radius=int(14 * k), fill=(255, 255, 255), outline=OUTL, width=max(3, int(4 * k)))
    d.ellipse([tip[0] - 26 * k, tip[1] - 26 * k, tip[0] + 26 * k, tip[1] + 26 * k], fill=(255, 255, 255), outline=OUTL, width=max(3, int(4 * k)))
def pillow_pile(d, x, base, h, t=0.0):
    rnd = random.Random(5)
    for j in range(12):
        row = j // 4; px_ = x - 210 + 140 * (j % 4) + 30 * (row % 2) + 6 * math.sin(t * 3 + j)
        pillow(d, px_, base - 50 - row * (h / 3), 170, 100, PILC[j % 7], rnd.uniform(-0.5, 0.5))
def burrito(d, a, t):
    """Papa rolled up in the striped blanket from neck to toes - his head pokes out of the top."""
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); k = s / 0.74
    top = hy + 95 * k; bot = f + 5; w = 160 * k
    d.rounded_rectangle([x - w, top, x + w, bot], radius=int(70 * k), fill=(255, 175, 90), outline=OUTL, width=6)
    cols = [(240, 90, 90), (90, 160, 240), (255, 220, 80), (120, 200, 120), (190, 130, 230)]
    for j in range(5):
        y0 = top + (bot - top) * (0.2 + 0.17 * j)
        d.line([(x - w + 8, y0 + 30 * k), (x + w - 8, y0 - 30 * k)], fill=cols[j % 5], width=max(5, int(18 * k)))
    d.rounded_rectangle([x - w, top, x + w, bot], radius=int(70 * k), outline=OUTL, width=6)
    d.rounded_rectangle([x - w - 14 * k, top - 10 * k, x + w + 14 * k, top + 50 * k], radius=int(30 * k), fill=(255, 195, 120), outline=OUTL, width=5)
    flap = [(x + 20 * k, top + 50 * k), (x + w + 10 * k, top + 60 * k), (x + w - 10 * k, top + 190 * k)]
    d.polygon(flap, fill=(255, 195, 120), outline=OUTL); d.line(flap + flap[:1], fill=OUTL, width=4)
def fluff_cloud(d, a, t, q=1.0):
    """Poppy's wool cloud puffed round Papa's body - his face stays out."""
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); k = s / 0.74
    cy = hy + 300 * k; rx, ry = 240 * k * q, 150 * k * q
    for j in range(18):
        ang = 2 * math.pi * j / 18 + 0.15 * math.sin(t * 2 + j)
        cx_, cy_ = x + rx * math.cos(ang), cy + ry * math.sin(ang)
        r = (85 + 12 * math.sin(t * 3 + j)) * k * q
        d.ellipse([cx_ - r, cy_ - r, cx_ + r, cy_ + r], fill=(252, 250, 255), outline=(200, 195, 220), width=4)
    d.ellipse([x - rx, cy - ry, x + rx, cy + ry], fill=(252, 250, 255))
    for j in range(5):
        d.arc([x - rx * 0.7 + 60 * j * k * q, cy - 40 * k, x - rx * 0.7 + 60 * j * k * q + 70 * k * q, cy + 30 * k], 200, 340, fill=(215, 210, 235), width=4)
def socks_on(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); k = s / 0.74
    for j, (dx, dy, r, col) in enumerate(((-90, -190, -0.5, RED), (30, -220, 0.2, (90, 160, 240)), (130, -170, 0.7, YEL))):
        cx_, cy_ = x + dx * k, hy + dy * k + 4 * math.sin(t * 6 + j); ca, sa = math.cos(r), math.sin(r)
        pts = [(cx_ + (px * ca - py * sa) * k, cy_ + (px * sa + py * ca) * k) for px, py in ((-25, -60), (25, -60), (25, 30), (60, 40), (60, 70), (-25, 70))]
        d.polygon(pts, fill=col, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=4)
        d.line([pts[0], pts[1]], fill=(255, 255, 255), width=max(4, int(14 * k)))

def make_night():
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    HS.wallpaper(d, (215, 200, 245), (205, 188, 238))
    x0, y0, x1, y1 = HS.WIN
    d.rectangle([x0 - 16, y0 - 16, x1 + 16, y1 + 16], fill=(255, 255, 255), outline=OUTL, width=5)
    sky = B.gradient(int(x1 - x0), int(y1 - y0), (25, 35, 90), (80, 70, 150)).convert("RGB"); img.paste(sky, (x0, y0)); d = ImageDraw.Draw(img)
    d.ellipse([x1 - 120, y0 + 30, x1 - 40, y0 + 110], fill=(255, 245, 190)); d.ellipse([x1 - 100, y0 + 20, x1 - 30, y0 + 90], fill=(50, 55, 120))
    for k in range(9): B.star(d, x0 + 30 + 27 * k + 20 * (k % 3), y0 + 40 + 70 * (k % 4), 8, (255, 245, 190))
    d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(255, 255, 255), width=12); d.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], fill=(255, 255, 255), width=12)
    d.rectangle([x0, y0, x1, y1], outline=OUTL, width=4)
    for k, (x, y) in enumerate(((300, 240), (520, 200), (740, 260))): HS.frame_pic(d, x, y, k)
    # string lights
    pts = [(40 + 1840 * q, 70 + 50 * math.sin(math.pi * (q * 4 % 1))) for q in [j / 60 for j in range(61)]]
    d.line(pts, fill=(90, 80, 100), width=4)
    for j in range(0, 61, 3): x, y = pts[j]; d.ellipse([x - 12, y + 2, x + 12, y + 30], fill=RC[(j // 3) % 6], outline=OUTL, width=2)
    HS.floor_(d)
    HS.sofa(d, HS.COUCHX, WALL_Y + 60, 1.0, col=(170, 130, 230))
    HS.rug(d)
    HS.lamp(d, 1780, FL - 40, True, True)
    return img
NIGHT = make_night()

# ---------------- audio ----------------
def build_audio(path): return LK.build_audio(sys.modules[__name__], path)
def pops(mix, st, n=6, gap=0.22, amp=0.14):
    for k in range(n): mix.pop(st + gap * k + 0.03 * (k % 3), amp); mix.tone(st + gap * k, 900 + 120 * (k % 4), 0.05, amp * 0.3, "wood")
def dingdong(mix, st): mix.tone(st, NOTE["E6"], 0.5, 0.12, "glock"); mix.tone(st + 0.5, NOTE["C6"], 0.8, 0.12, "glock")
def snore(mix, st, amp=0.08): mix.add(st, S.whistle_slide(200, 140, 0.7, amp)); mix.add(st + 0.8, S.whistle_slide(500, 900, 0.4, amp * 0.6))
def plump(mix, st, amp=0.15): mix.thud(st, amp); mix.add(st, S.whoosh(0.25, amp * 0.4, False, seed=int(st * 3) % 40 + 3))
A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112); chimes(mix, T + 0.3); mix.chime(T + 1.0, (1318.5, 1568.0, 2093.0), 0.08)
    mix.add(T + 9.6, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 100)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
DING_M, TRIP_M, CATCH_M = 0.2, 3.0, 5.6
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 17, "happy", 0.34, 112); dingdong(mix, T + DING_M)
    mix.add(T + TRIP_M - 0.2, whoa(2), 0.7, mouth="papa"); mix.boing(T + TRIP_M, 0.4); mix.add(T + TRIP_M + 0.1, S.whistle_slide(600, 1500, 0.6, 0.08))
    juggle(mix, T + CATCH_M, 0.2); binks(mix, T + CATCH_M + 1.5, 0.08, 6, 0.3); fluff(mix, T + 11.0, 0.14); hum(mix, T + 11.4, 0.06)
    mix.add(T + 14.8, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["oscar"] * 2 + ["poppy"] * 2, chords=("C", "Dm", "G", "C"))
    for L in L1:
        if L["li"] == 6: pops(mix, L["t0"], 6, 0.26, 0.08)
        if L["li"] == 4: binks(mix, L["t0"] + 4.0 * 60 / BPM1, 0.08, 3, 0.26)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 100)
    for k, st in enumerate(COUNT_C): LK.ding(mix, T + st, k, ("C5", "D5", "E5", "G5", "C6")); plump(mix, T + st + 0.1, 0.08)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
STACK1, WOB1, FALL1 = 1.0, 5.4, 7.2
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + WOB1, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(8): plump(mix, T + STACK1 + 0.55 * k, 0.1); mix.tone(T + STACK1 + 0.55 * k, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6"][k]], 0.15, 0.07, "glock")
    ST.bed(mix, T + WOB1, T + FALL1, "sneaky", 0.3, 104)
    for k in range(4): mix.tone(T + WOB1 + 0.4 * k, 300 + 60 * (k % 2), 0.12, 0.06, "wood")
    mix.add(T + FALL1 - 0.3, whoa(3), 0.8, mouth="papa")
    for k in range(7): plump(mix, T + FALL1 + 0.12 * k, 0.2)
    ST.bed(mix, T + FALL1 + 1.0, T + 21, "happy", 0.3, 112); mix.add(T + 8.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.boing(T + 12.8 + 0.4 * k, 0.12)
    for k in range(4): mix.clap(T + 18.0 + 0.3 * k, 0.2)
POP2, LID2 = 2.0, 6.6
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + POP2, "calm", 0.3, 100); S.banner_sfx(mix, T + 0.1, 0.5); mix.tone(T + 1.4, 1200, 0.05, 0.1, "wood")
    ST.bed(mix, T + POP2, T + LID2, "sneaky", 0.3, 112); pops(mix, T + POP2, int((LID2 - POP2) / 0.2), 0.2, 0.1)
    mix.add(T + LID2 - 0.2, S.whistle_slide(500, 1800, 0.5, 0.1)); mix.boing(T + LID2, 0.5); pops(mix, T + LID2 + 0.1, 16, 0.09, 0.14)
    mix.add(T + LID2 + 0.3, whoa(4), 0.7, mouth="papa"); juggle(mix, T + 8.4, 0.12)
    ST.bed(mix, T + LID2 + 1.5, T + 21, "happy", 0.3, 112); mix.add(T + 9.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.clap(T + 17.8 + 0.3 * k, 0.2)
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(4): plump(mix, T + 1.6 + 0.6 * k, 0.12)
    pops(mix, T + 5.6, 8, 0.3, 0.12)
    for k in range(2): snore(mix, T + 9.6 + 1.6 * k, 0.08)
    chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
PILX = [700, 960, 1220]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); plump(mix, T + 2.0, 0.2)
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.12)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12); squeak(mix, T + 14.4, 0.1)
    mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + FLAP3, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(4): mix.add(T + FLAP3 + 0.45 * k, S.whoosh(0.35, 0.14, k % 2 == 0, seed=k + 3))
    mix.add(T + SPIN3, S.whistle_slide(700, 1500, 1.4, 0.1)); mix.add(T + SPIN3 + 0.2, whoa(6), 0.8, mouth="papa")
    for k in range(6): mix.add(T + SPIN3 + 0.25 * k, S.whoosh(0.2, 0.1, True, seed=k + 11))
    mix.thud(T + WRAP3, 0.3); mix.boing(T + WRAP3 + 0.1, 0.3)
    ST.bed(mix, T + WRAP3, T + 22, "happy", 0.3, 112)
    for k in range(int((14.6 - WRAP3) / 0.55)): mix.boing(T + WRAP3 + 0.6 + 0.55 * k, 0.12)
    mix.add(T + 7.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); squeak(mix, T + 10.0, 0.1)
    mix.add(T + 18.8, S.whistle_slide(1500, 600, 0.8, 0.1)); chimes(mix, T + 19.8, 0.12)
    for k in range(4): mix.clap(T + 20.0 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
HUM4, PUFF4, POOF4 = 2.6, 4.6, 15.0
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + HUM4, "happy", 0.3, 108); S.banner_sfx(mix, T + 0.1, 0.5)
    hum(mix, T + HUM4, 0.08); fluff(mix, T + PUFF4, 0.24); mix.add(T + PUFF4 + 0.2, whoa(5), 0.7, mouth="papa")
    ST.bed(mix, T + PUFF4 + 0.6, T + 19, "happy", 0.3, 112)
    mix.add(T + 8.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(T + POOF4, S.whoosh(0.4, 0.15, False, seed=8)); mix.pop(T + POOF4, 0.4)
    for k in range(4): mix.clap(T + 17.0 + 0.3 * k, 0.2)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("BIG pillows at the bottom", 1.0, 3.0), ("ONE at a time", 3.6, 5.0), ("Blanket on TOP", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T): LK.steps_audio(mix, T, STEPS); hum(mix, T + 1.2, 0.05); binks(mix, T + 18.4, 0.08, 3)
CL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): CL_T += [_L["t0"], _L["t0"] + (0.5 if _L["li"] < 3 else 1.0) * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["oscar"] * 2 + ["all"] + ["poppy"] + ["all"] * 4, chords=("G", "Em", "C", "D"))
    for k, ht in enumerate(CL_T): plump(mix, ht, 0.1); mix.tone(ht, NOTE[["G5", "A5", "B5", "C6", "D6", "E6", "F#6", "G6", "A5", "B5"][k]], 0.15, 0.07, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
GRAB_U, AWAY_U = 2.2, 6.0
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + GRAB_U, "happy", 0.32, 108); mix.boing(T + GRAB_U, 0.5); mix.tone(T + GRAB_U + 0.3, 2000, 0.05, 0.1, "wood")
    ST.bed(mix, T + GRAB_U, T + AWAY_U, "sneaky", 0.3, 104)
    for k in range(10): mix.boing(T + GRAB_U + 0.5 + 0.4 * k, 0.06)
    ST.bed(mix, T + AWAY_U + 2, T + 17, "chase", 0.34); squeak(mix, T + 13.8, 0.12)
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
    mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T): LK.quiz_audio(mix, T)
WOB_U, FALL_U, CATCH_U, HEAD_U = 2.6, 5.4, 6.8, 12.0
@a
def A_land(mix, T):
    ST.bed(mix, T, T + WOB_U, "calm", 0.3, 100)
    ST.bed(mix, T + WOB_U, T + CATCH_U, "sneaky", 0.3, 104)
    for k in range(5): mix.tone(T + WOB_U + 0.5 * k, 300 + 50 * (k % 2), 0.12, 0.06, "wood")
    mix.add(T + FALL_U, S.whistle_slide(1800, 500, 1.2, 0.1))
    juggle(mix, T + CATCH_U, 0.22); binks(mix, T + CATCH_U + 1.4, 0.1, 8, 0.3); ST.bed(mix, T + CATCH_U, T + 18, "happy", 0.3, 116)
    mix.boing(T + HEAD_U, 0.4); chimes(mix, T + HEAD_U + 0.2, 0.14); mix.add(T + HEAD_U + 1.0, B.word_yay(), 1.0, mouth="kid")
@a
def A_final(mix, T):
    ST.bed(mix, T, T + 19, "happy", 0.34, 104)
    for k in range(8): plump(mix, T + 0.8 + 0.8 * k, 0.1)
    mix.chime(T + 10.0, (1318.5, 1568.0, 2093.0, 2637.0), 0.12); mix.tone(T + 11.0, 1500, 0.05, 0.1, "wood")
    pops(mix, T + 13.0, 6, 0.3, 0.06)
    mix.add(T + 15.8, B.word_yay(), 1.0, mouth="kid"); [mix.clap(T + 16.4 + 0.3 * k, 0.2) for k in range(6)]
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 120)
    for k in range(14): plump(mix, T + 0.5 + k, 0.08)
    mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T): LK.party_audio(mix, T, L3, BPM3, TL.dur["party"], chords=("C", "Dm", "G", "C"))
@a
def A_outro(mix, T): LK.outro_audio(mix, T)

MOUTH = {}

# ---------------- scene helpers ----------------
def os_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(12, 4), mirror=False); k.update(kw); s = k.pop("s", NS)
    return sc.actor("oscar", "oscar", x, feet, s, **k)
def pp_at(sc, x, feet, **kw):
    k = dict(z=3, arm=30, arm_l=-30, look=(-12, 4), mirror=False); k.update(kw); s = k.pop("s", YS)
    return sc.actor("poppy", "poppy", x, feet, s, **k)
def cast(sc, papa=True, kid=True, frog=True, star=True, oscar=True, poppy=True):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 960 + 30 * math.sin(t * 0.9), 220 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if oscar: os_at(sc, NX, FL, z=3, arm=30 + 8 * br)
    if poppy: pp_at(sc, YX, FL, z=2)
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def setup(sc):
    sc.caps = True; sc.popcornhat = False; sc.burrito = False; sc.fluffy = 0.0; sc.socks = False; sc.beam = None
    sc.pile = 0; sc.bowl = True
    sc.osjug = False
def background(sc):
    if sc.bg == "strip": return HS.strip_bg(sc.scroll)
    img = NIGHT.copy(); d = ImageDraw.Draw(img)
    if sc.pile:                                         # the pillow pile by the couch
        for j in range(sc.pile): pillow(d, 1240 + 120 * (j % 3) - 40 * (j // 3), FL - 40 - 70 * (j // 3), 160, 95, PILC[j % 7], 0.15 * math.sin(j * 2.1))
    return img
def post_actor(img, d, a, t, sc):
    if a["kind"] not in ("papa", "kid") or abs(a.get("tilt", 0.0)) > 60: return img
    if a["kind"] == "papa":
        if sc.burrito: burrito(d, a, t)
        if sc.fluffy > 0.01: fluff_cloud(d, a, t, sc.fluffy)
    if sc.socks and a["kind"] == "papa": socks_on(d, a, t)
    elif sc.caps: nightcap(d, a, t, (80, 110, 220) if a["kind"] == "papa" else (240, 110, 150))
    if sc.popcornhat and a["kind"] == "papa":
        hy = B.head_y(a["s"], a["feet"])
        for j in range(14): popcorn(d, a["x"] - 150 + 23 * j, hy - 150 - 50 * abs(math.sin(j * 1.7)) - (14 if j % 2 else 0), 16)
    return img
def post_fx(img, sc):
    if sc.bg == "strip":
        ov = Image.new("RGB", (W, H), (40, 40, 110)); img = Image.blend(img, ov, 0.2)
    if sc.beam is not None: beam(img, *sc.beam)
    return img
def bubble_adjust(who, a, hx, hy, sc):
    if who == "oscar" and (sc.osjug or a.get("juggle", 0) > 0.05):
        hx = hx - 420 if hx > 700 else hx + 420; hy = max(hy, 330)
    if who in ("papa", "kid") and sc.caps: hy -= 90
    if who == "papa" and (sc.popcornhat or sc.socks): hy -= 60
    return hx, max(150, hy)

def basket_bowl(sc, x=640):
    if sc.bowl: sc.under.append(lambda img, d: (d.rectangle([x - 90, FL - 150, x + 90, FL - 130], fill=(200, 150, 95), outline=OUTL, width=4),
                                              d.rectangle([x - 75, FL - 130, x - 60, FL], fill=(170, 120, 70)), d.rectangle([x + 60, FL - 130, x + 75, FL], fill=(170, 120, 70)),
                                              bowl(d, x, FL - 150, 0.6)))

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, oscar=False, poppy=False); Kd = sc.A["kid"]; P = sc.A["papa"]; sc.pile = 5
    sc.under.append(lambda img, d: popper(d, 1500, FL))
    if u < 3.4: Kd.update(arm=170, arm_l=-60, laugh=u > 0.8, feet=hop(u, 6, 30), look=(30, -30))
    if 0.8 < u < 3.4: sc.word("SLEEPOVER NIGHT!", 1000, 330, 100, PURP, u - 0.8)
    if 3.8 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True, look=(40, -10))
    if u > 7.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 30)); P.update(arm=150, arm_l=-150, laugh=True)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 620, "Pajama Party!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc): sc.pile = 5; cast(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_icon(d, k, cx, cy):
    if k == 0:
        d.rounded_rectangle([cx - 45, cy - 40, cx + 45, cy + 50], radius=12, fill=(130, 170, 245), outline=OUTL, width=4)
        for j in range(3): d.line([(cx - 40, cy - 20 + 25 * j), (cx + 40, cy - 20 + 25 * j)], fill=(255, 255, 255), width=6)
    elif k == 1: pillow(d, cx, cy, 120, 75, PILC[1])
    elif k == 2: flashlight(d, cx, cy, 0.8, -0.3)
    elif k == 3: bowl(d, cx, cy + 55, 0.45)
    else: pillow(d, cx - 30, cy + 20, 90, 55, PILC[0]); pillow(d, cx + 30, cy + 20, 90, 55, PILC[2]); B.star(d, cx + 50, cy - 40, 16, YEL)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; sc.pile = 5; cast(sc, oscar=False, poppy=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: LK.plan_card(d, 1240, 330, 1000, 330, step, u, ["PAJAMAS", "PILLOWS", "FLASHLIGHT", "POPCORN", "PAJAMA PARTY!"], plan_icon))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=240); sc.A["frog"].update(x=400)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1240, 600), "= PAJAMA PARTY!", 76, PURP, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; sc.pile = 5; cast(sc, oscar=False, poppy=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    Kd.update(x=240, look=(40, 0)); sc.A["frog"].update(x=380)
    if u < DING_M + 1.4: sc.word("DING-DONG!", 1500, 300, 110, GOLD, u - DING_M)
    # Oscar and Poppy walk in from the right
    ox = 1900 - (1900 - 1250) * ease(clamp((u - 1.0) / 1.8)); yx = 2100 - (2100 - 1520) * ease(clamp((u - 1.3) / 1.8))
    # Papa carries the popcorn bowl, trips, the popcorn flies -> Oscar juggles it all
    if u < TRIP_M:
        px_ = 560 + 260 * ease(clamp((u - 0.8) / 2.2)); P.update(x=px_, mirror=False, arm=95, arm_l=-95, look=(40, 0), run=0.5)
        sc.over.append(lambda img, d: bowl(d, px_ + 10, B.head_y(PS, FL) + 260, 0.7))
    elif u < CATCH_M:
        r = u - TRIP_M; P.update(x=820, mirror=False, tilt=-30 * min(1, r / 0.4), arm=170, arm_l=-170, mouth=0.9, brows=1)
        bx_, by_ = arc((830, B.head_y(PS, FL) + 260), (ox - 20, 300), clamp(r / (CATCH_M - TRIP_M)), 320)
        sc.over.append(lambda img, d: bowl(d, bx_, by_, 0.7, False))
        for j in range(8):
            q = clamp(r / (CATCH_M - TRIP_M)); kx = 830 + (ox - 830) * q + 60 * math.sin(j * 1.9); ky = B.head_y(PS, FL) + 200 - 520 * math.sin(math.pi * q * 0.85) + 40 * math.cos(j * 2.3)
            sc.over.append(lambda img, d, kx=kx, ky=ky: popcorn(d, kx, ky, 18))
        sc.word("WHOOPS!", 900, 280, 110, RED, r)
        Kd.update(arm=170, arm_l=-170, mouth=0.9, brows=1)
    else:
        P.update(x=820, mirror=False, laugh=u > 9.0, arm=150 if u > 9 else 60, arm_l=-150 if u > 9 else -60, look=(40, -10))
    jg = 1.0 if CATCH_M - 0.3 < u < 10.5 else 0.0
    def bowl_item(d, ix, iy, it, k):
        if it == "bowl": bowl(d, ix, iy + 40, 0.55, False)
        else: popcorn(d, ix, iy, 30)
    O = os_at(sc, ox, FL, z=5, mirror=True, run=1.0 if u < 2.8 else 0.0, laugh=CATCH_M + 0.4 < u < 9.0, arm=170 if jg else 30, arm_l=-170 if jg else -30, look=(-30, -10))
    if jg:
        sc.osjug = True; sc.over.append(lambda img, d: LK.juggle_loop(d, ox, FL - (S._OS_FT - 150) * NS, t, ["bowl", 0, 1, 2], 280, 240, bowl_item))
        if u < CATCH_M + 2.4: sc.word("JUGGLE TIME!", 1250, 230, 110, OSC, u - CATCH_M)
    if u > 10.5: sc.over.append(lambda img, d: bowl(d, ox + 150, FL, 0.5))
    pp_at(sc, yx, FL, z=4, run=1.0 if u < 3.1 else 0.0, laugh=u > 11.0, hum=11.0 < u < 13.0, fluff=0.3 if 11.0 < u < 13.0 else 0.0)
    if u > 11.0:
        for j in range(3): sc.over.append(lambda img, d, j=j: pillow(d, yx - 160 + 90 * j, FL - 60 - 30 * (j % 2), 140, 80, PILC[j + 2]))
    if u > 14.4: Kd.update(laugh=True, arm=150, arm_l=-150); sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 5)) * 60)
    if u > 9.0: sc.ui.append(lambda img, d: B.big_text(d, (1400, 150), "OSCAR & POPPY!", 80, OSC, pop(u - 9.0, 0.3))) if u < 12.0 else None

@v
def V_song1(sc):
    t = sc.t; sc.pile = 5; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 200), ("papa", 860)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    O = sc.A["oscar"]; O.update(x=480, laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    Y = sc.A["poppy"]; Y.update(x=1230, laugh=True, arm=140 - 20 * sw, arm_l=-140 + 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 2)) * 20)
    sc.A["frog"].update(x=380, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li in (4, 5):
        O.update(laugh=False, mouth=0.6)
        sc.osjug = True; sc.over.append(lambda img, d: LK.juggle_loop(d, 480, FL - (S._OS_FT - 150) * NS, t, [0, 1, 2], 300, 250, lambda d, ix, iy, it, k: pillow(d, ix, iy, 110, 70, PILC[it])))
    if li in (6, 7):
        sc.under.append(lambda img, d: popper(d, 1500, FL, t=t, shake=1.0))
        for j in range(10):
            q = ((t * 1.1 + j / 10) % 1.0); kx = 1500 + 300 * math.sin(j * 2.3) * q; ky = FL - 380 - 420 * math.sin(math.pi * q) + 200 * q
            sc.over.append(lambda img, d, kx=kx, ky=ky: popcorn(d, kx, ky, 18))
    if li in (2, 3): Y.update(fluff=0.4, hum=True)

@v
def V_count(sc):
    u, t = sc.u, sc.t; sc.pile = 5; cast(sc); O = sc.A["oscar"]
    sc.A["kid"].update(look=(30, -10), x=240); sc.A["papa"].update(look=(30, -10), x=900); sc.A["frog"].update(x=380)
    n = sum(1 for st in COUNT_C if u >= st)
    O.update(x=560, mirror=False)
    sc.A["poppy"].update(x=1150)
    items = list(range(max(1, n)))
    if n: sc.osjug = True; sc.over.append(lambda img, d: LK.juggle_loop(d, 560, FL - (S._OS_FT - 150) * NS, t, items, 300, 250, lambda d, ix, iy, it, k: pillow(d, ix, iy, 100, 64, PILC[it])))
    O.update(arm=170 if n else 30, arm_l=-170 if n else -30, laugh=n == 5)
    for k, st in enumerate(COUNT_C):
        if st - 0.5 < u < st:
            q = clamp((u - st + 0.5) / 0.5); ex, ey = arc((1150, 640), (560, 560), q, 200)
            sc.over.append(lambda img, d, ex=ex, ey=ey, k=k: pillow(d, ex, ey, 100, 64, PILC[k]))
            sc.A["poppy"].update(arm=150, arm_l=-30)
        if st < u < st + 1.4: sc.word(str(k + 1), 560, 230, 110, RC[k], u - st)
    sc.ui.append(LK.dots_ui(n, 5))
    if u > 8.6: sc.ui.append(lambda img, d: B.big_text(d, (1450, 260), "5 pillows!", 100, PURP, pop(u - 8.6, 0.3)))
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)

# ---------------- TRY 1: the pillow tower -> PILLOW PAPA ----------------
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["oscar"]; F = sc.A["frog"]; Y = sc.A["poppy"]
    Kd.update(x=220); F.update(x=360); O.update(x=520); Y.update(x=1700, mirror=True)
    badge_ui(sc, 1, "THE TOWER!", ORANGE, None if u < 19.0 else False)
    tx = ZX
    nst = min(8, int(max(0.0, u - STACK1) / 0.55) + (1 if u > STACK1 else 0))
    if u < FALL1:
        wob = 0.0 if u < WOB1 else 0.06 * math.sin((u - WOB1) * 9) * (1 + (u - WOB1))
        def tower(img, d, nst=nst, wob=wob):
            for j in range(nst):
                yy = FL - 50 - 78 * j; xx = tx + math.sin(wob) * (FL - yy) * 0.8
                pillow(d, xx, yy, 190 - 8 * j, 90, PILC[j % 7], wob * 1.5)
        sc.under.append(tower)
        P.update(x=1150 if u > STACK1 else 860 + 290 * ease(clamp(u / 1.0)), mirror=False, arm=150 + 20 * math.sin(u * 8), arm_l=-60, look=(40, -40 * min(1, nst / 6)))
        if u > STACK1 and u < WOB1 and nst > 0: sc.word(str(nst), tx, FL - 120 - 78 * nst, 80, RC[nst % 6], (u - STACK1) % 0.55)
        if u > WOB1: P.update(arm=170, arm_l=-170, mouth=0.9, brows=1); sc.word("WOBBLE...", 1500, 260, 100, ORANGE, u - WOB1); Kd.update(arm=150, arm_l=-150, mouth=0.8, brows=1)
    else:
        r = u - FALL1; P.update(x=1180, mirror=False, laugh=r > 2.2, blink=r < 0.5, arm=170, arm_l=-170)
        if r < 0.6:
            for j in range(8):
                q = clamp(r / 0.6); sx_, sy_ = tx + 40 * j, FL - 50 - 78 * j; ex, ey = 1180 - 200 + 60 * j, FL - 60 - 50 * (j // 3)
                sc.over.append(lambda img, d, j=j, q=q, sx_=sx_, sy_=sy_, ex=ex, ey=ey: pillow(d, sx_ + (ex - sx_) * q, sy_ + (ey - sy_) * q, 180, 100, PILC[j % 7], q * 2))
            sc.shake = 6
        else:
            sc.over.append(lambda img, d: pillow_pile(d, 1180, FL + 10, 340, t))
            if r < 1.2: sc.word("FLUMP!", 1500, 280, 130, PURP, r - 0.6)
            if 2.0 < r < 6.0 and not sc.hook: sc.word("PILLOW PAPA!", 700, 300, 110, PURP, r - 2.0)
        if r > 1.0: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 2.0: O.update(laugh=True, arm=170, arm_l=-170)
        if u > 12.8:
            q = u - 12.8; hy = B.head_y(PS, FL)
            fx, fy = arc((360, FL + 5), (1180 + 60, hy - 200), clamp(q / 0.8), 300)
            F.update(x=fx, feet=fy if q < 0.8 else hy - 200 - 20 * abs(math.sin(q * 5)), z=9, noshadow=True, laugh=q > 0.8)
            if 1.0 < q < 3.0: sc.word("BOING!", 1500, 260, 100, GREEN, q - 1.0)
        if u > 16.4: Y.update(laugh=True, arm=150, arm_l=-150)

# ---------------- TRY 2: the popcorn popper -> POPCORN PAPA ----------------
@v
def V_try2(sc):
    u, t = sc.u, sc.t; sc.pile = 5; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["oscar"]; F = sc.A["frog"]; Y = sc.A["poppy"]
    Kd.update(x=220); F.update(x=360); O.update(x=560); Y.update(x=920)
    badge_ui(sc, 2, "THE POPCORN!", YEL, None if u < 19.0 else False)
    P.update(x=1250, mirror=False, look=(40, -10))
    lid = None
    if LID2 < u < LID2 + 1.6: lid = FL - 370 - 900 * math.sin(math.pi * clamp((u - LID2) / 1.6) * 0.5)
    sc.under.append(lambda img, d: popper(d, 1560, FL, lid if u < LID2 + 1.6 else (None if u > LID2 + 6 else FL + 600), t, 1.0 if POP2 < u < LID2 + 1.0 else 0.0))
    if u < POP2: P.update(arm=120, arm_l=-30)
    elif u < LID2:
        r = u - POP2
        for j in range(int(r * 3)):
            q = ((r * 1.2 + j * 0.37) % 1.0); kx = 1560 + 120 * math.sin(j * 2.3); ky = FL - 380 - 200 * math.sin(math.pi * q)
            sc.over.append(lambda img, d, kx=kx, ky=ky: popcorn(d, kx, ky, 16))
        sc.word("POP!", 1560 + 120 * math.sin(u * 7), 300, 90, YEL, (r * 2.5) % 1.0)
        P.update(arm=60, arm_l=-60, brows=1, mouth=0.6 if r > 2.4 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
    else:
        r = u - LID2; hy = B.head_y(PS, FL)
        if r < 1.6:
            for j in range(26):
                q = clamp(r / 1.2); a_ = j * 0.7; kx = 1560 + (1250 - 1560 + 260 * math.cos(a_)) * q; ky = FL - 380 - 500 * math.sin(math.pi * q * 0.9) + (hy - 100 - FL + 380) * q * 0.6 + 60 * math.sin(a_)
                sc.over.append(lambda img, d, kx=kx, ky=ky: popcorn(d, kx, ky, 18))
            sc.word("KA-POP!", 1400, 230, 140, ORANGE, r); sc.shake = 5 * max(0.0, 1 - r)
        sc.popcornhat = r > 1.0
        if r > 1.0:
            sc.under.append(lambda img, d: [popcorn(d, 1060 + 37 * j, FL + 20 + 18 * (j % 3), 16) for j in range(14)])
        P.update(arm=170 if r < 2 else 150, arm_l=-170 if r < 2 else -60, mouth=0.9 if r < 1.6 else None, laugh=r > 2.4, blink=0.6 < r < 1.0)
        if P.get("mouth") is None: P.pop("mouth", None)
        if 1.6 < r < 3.6:          # Oscar catches the flying lid
            O.update(arm=170, arm_l=-170)
            sc.osjug = True; sc.over.append(lambda img, d: LK.juggle_loop(d, 560, FL - (S._OS_FT - 150) * NS, t, ["lid", 0, 1], 260, 220,
                           lambda d, ix, iy, it, k: d.chord([ix - 60, iy - 25, ix + 60, iy + 20], 180, 360, fill=(255, 210, 90), outline=OUTL, width=4) if it == "lid" else popcorn(d, ix, iy, 20)))
        if 3.6 < u - LID2 + LID2 < 8.0 and not sc.hook and r > 3.6 - 2.0: sc.word("POPCORN PAPA!", 760, 300, 110, ORANGE, r - 1.6) if r < 5.4 else None
        if r > 1.6: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 3.6: O.update(laugh=True, arm=150, arm_l=-150)
        if u > 13.2:
            q = u - 13.2; fx, fy = arc((360, FL + 5), (1100, FL - 40), clamp(q / 0.8), 260)
            F.update(x=fx, feet=fy, z=9, noshadow=True, laugh=True)
            if q > 0.8: F.update(mouth=0.8 if (q * 3) % 1 < 0.5 else 0.0, laugh=False); sc.word("NOM NOM!", 1100, 600, 80, GREEN, q - 0.8) if q < 3 else None
        if u > 16.4: P.update(laugh=True, arm=170, arm_l=-170); Y.update(laugh=True)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; sc.pile = 5; cast(sc)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "PILLOW!", 170, PURP, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "POP!", 180, ORANGE, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "SNORE!", 170, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, PPC, y=300))
    for nm in ("kid", "papa", "oscar", "poppy"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: sw = math.sin(u * 5); a_.update(arm=95 + 50 * sw, arm_l=-95 + 50 * sw, tilt=10 * sw, mouth=0.8)
        if 5.4 < u < 8.4: a_.update(arm=170, arm_l=-170, feet=FL - 40 * abs(math.sin(u * 5)), laugh=True)
        if 9.4 < u < 13.4: a_.update(blink=True, tilt=12, arm=20, arm_l=-20)
    if 5.4 < u < 8.4: sc.over.append(lambda img, d: [popcorn(d, 300 + 160 * j, 400 + 200 * abs(math.sin(u * 3 + j)), 20) for j in range(10)])
    if 9.4 < u < 13.4: sc.over.append(lambda img, d: [B.big_text(d, (900 + 120 * j, 420 - 40 * j - 30 * ((u * 1.2) % 1)), "z", 60 + 12 * j, NAVY, 1.0) for j in range(3)])

@v
def V_froggy(sc):
    u, t = sc.u, sc.t; sc.pile = 0; cast(sc); F = sc.A["frog"]; O = sc.A["oscar"]
    sc.A["papa"].update(x=470, look=(40, -20)); O.update(x=1500, look=(-30, 10), mirror=True); sc.A["kid"].update(x=150, look=(40, -20))
    sc.A["poppy"].update(x=1720, mirror=True)
    wig = 10.4 < u < 11.0; lift = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0; sh = 4.0 < u < 7.0
    def pls(img, d):
        for i, x in enumerate(PILX):
            xx = x + (90 * math.sin(u * 5 + i * 2.1) if sh else 0) + (10 * math.sin(t * 25) if (wig and i == 0) else 0)
            pillow(d, xx, FL - 60 - (200 * lift if i == 0 else 0), 220, 130, [PILC[0], PILC[2], PILC[4]][i], 0.0)
    sc.over.append(pls)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (PILX[0], FL - 60), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=PILX[0], feet=FL - 10 - 120 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
        sc.word("PEEKABOO!", PILX[0], 380, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, PILX[0], 600, u - 11.6, 26, seed=4))
    if sh: sc.word("SHUFFLE, SHUFFLE!", 960, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (900, 140), "Which pillow is Froggy under?", 84, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, PILX[i], 650, 90, [BLUE, ORANGE, PURP][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", PILX[0], 600, 90, PINK, u - 10.4)
    if u > 13.6: O.update(laugh=True, juggle=1.0 if u < 16 else 0.0)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the big blanket -> BURRITO PAPA (hook) ----------------
def blanket_flap(d, x, y, t, q, w=520):
    """the big striped blanket held up and flapping (q 0..1 waviness)."""
    pts_t = [(x - w / 2 + w * j / 20, y + 30 * q * math.sin(t * 9 + j * 0.6)) for j in range(21)]
    pts_b = [(x + w / 2 - w * j / 20, y + 300 + 50 * q * math.sin(t * 9 + 1 + j * 0.6)) for j in range(21)]
    d.polygon(pts_t + pts_b, fill=(255, 175, 90), outline=OUTL); d.line(pts_t + pts_b + pts_t[:1], fill=OUTL, width=5)
    for k in range(4):
        yy = 60 + 60 * k
        d.line([(px, py + yy + 8 * q * math.sin(t * 9 + j)) for j, (px, py) in enumerate(pts_t)], fill=[(240, 90, 90), (90, 160, 240), (255, 220, 80), (120, 200, 120)][k], width=14)
@v
def V_try3(sc):
    u, t = sc.u, sc.t; sc.pile = 5; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["oscar"]; F = sc.A["frog"]; Y = sc.A["poppy"]
    Kd.update(x=220); F.update(x=360); O.update(x=520); Y.update(x=1720, mirror=True)
    badge_ui(sc, 3, "THE BLANKET!", RED, None if u < 20.0 else False)
    hy = B.head_y(PS, FL)
    if u < SPIN3:
        P.update(x=1150, mirror=False, arm=170, arm_l=-170, look=(0, -30), laugh=u < FLAP3 + 0.6)
        sc.over.append(lambda img, d: blanket_flap(d, 1150, hy - 340, t, clamp((u - FLAP3) / 0.4)))
        if u > FLAP3: sc.word("FLAP! FLAP!", 1500, 300, 100, ORANGE, (u - FLAP3) % 0.9)
    elif u < WRAP3:
        r = (u - SPIN3) / (WRAP3 - SPIN3); x_ = 1150 + 150 * r
        P.update(x=x_, mirror=int(r * 8) % 2 == 1, arm=170 - 170 * r, arm_l=-170 + 170 * r, mouth=0.9, brows=1, tilt=8 * math.sin(r * 20))
        sc.over.append(lambda img, d: blanket_flap(d, x_, hy - 340 + 400 * r, t * 2, 1.0, 520 * (1 - 0.6 * r)))
        sc.word("SPIN SPIN SPIN!", 1100, 260, 100, ORANGE, u - SPIN3)
    else:
        r = u - WRAP3; sc.burrito = u < 19.2
        hopping = r < 14.6 - WRAP3
        x_ = 1300 + 160 * math.sin(r * 0.8) if hopping else 1300
        P.update(x=x_, feet=FL - (abs(math.sin(r * math.pi / 0.55)) * 60 if hopping else 0), mirror=math.cos(r * 0.8) < 0, arm=0, arm_l=0,
                 laugh=r > 6.0 and u < 15.4, mouth=0.8 if r < 1.4 else None, brows=1 if 15.4 < u < 18.4 else 0, noshadow=False)
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 1.0: sc.word("ROLL!", 1500, 300, 120, RED, r)
        if 0.6 < r < 4.0 and not sc.hook: sc.word("BURRITO PAPA!", 760, 300, 110, ORANGE, r - 0.6)
        if hopping and r > 1.0: sc.word("HOP! HOP!", x_, 250, 80, GREEN, (r * 1.8) % 1.0) if 4.0 < r < 8 else None
        if r > 1.2: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if 10.0 < u < 13: O.update(laugh=True, arm=170, arm_l=-170)
        if 12.2 < u < 15.0:
            q = u - 12.2; F.update(x=360 + (x_ - 360) * ease(clamp(q / 1.2)) - 160, feet=FL + 5 - abs(math.sin(q * 6)) * 80, laugh=True)
        if u > 18.4:          # Poppy and Oscar unroll him
            q = u - 18.4; Y.update(x=1720 - 200 * ease(clamp(q / 0.6)), arm=150, arm_l=-150, laugh=True)
            if u > 19.2: P.update(tilt=0, laugh=True, arm=170, arm_l=-170, mirror=False); sc.word("UNROLL!", 1300, 260, 100, PPC, u - 19.2)

@v
def V_bonk(sc):
    sc.pile = 5; cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 180))

# ---------------- TRY 4: Poppy's FLUFF POWER -> FLUFFY PAPA ----------------
@v
def V_try4(sc):
    u, t = sc.u, sc.t; sc.pile = 5; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["oscar"]; F = sc.A["frog"]; Y = sc.A["poppy"]
    Kd.update(x=220); F.update(x=360); O.update(x=520); Y.update(x=1150, mirror=False)
    badge_ui(sc, 4, "THE FLUFF!", PINK, None if u < 17.0 else False)
    P.update(x=1500, mirror=True, look=(-30, 0))
    if u < HUM4: P.update(arm=150, arm_l=-40)
    elif u < PUFF4:
        Y.update(hum=True, fluff=clamp((u - HUM4) / 2.0) * 0.8)
        sc.over.append(lambda img, d: [B.big_text(d, (1150 + 60 * j, 380 - 60 * ((u * 1.3 + j * 0.3) % 1.0)), "~", 70, PPC, 1.0) for j in range(3)])
        sc.word("HUM-HUM...", 1150, 240, 100, PPC, u - HUM4)
        P.update(laugh=True, arm=150, arm_l=-150)
    else:
        r = u - PUFF4; sc.fluffy = clamp(r / 0.5) if u < POOF4 else max(0.0, 1 - (u - POOF4) / 0.4)
        Y.update(fluff=0.6 * max(0.0, 1 - r), laugh=r > 1.0)
        P.update(arm=170, arm_l=-170, mouth=0.9 if r < 1.4 else None, laugh=r > 2.0, feet=FL - 20 * abs(math.sin(r * 2)) if u < POOF4 else FL, tilt=5 * math.sin(r * 2))
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 1.3: sc.word("FLUFF POWER!", 1150, 250, 110, PPC, r)
        if 3.0 < r < 6.4 and not sc.hook: sc.word("FLUFFY PAPA!", 760, 300, 110, PINK, r - 3.0)
        if r > 1.4: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if u > 9.6:
            q = u - 9.6; hy = B.head_y(PS, FL)
            fx, fy = arc((360, FL + 5), (1500 + 160, hy + 20), clamp(q / 0.8), 340)
            F.update(x=fx, feet=fy if q < 0.8 else hy + 20 - 10 * abs(math.sin(q * 4)), z=9, noshadow=True, laugh=q > 0.8)
        if u > 12.0: O.update(laugh=True, arm=170, arm_l=-170)
        if POOF4 < u < POOF4 + 1.4: sc.word("POOF!", 1500, 300, 120, PPC, u - POOF4)
        if u > POOF4: P.update(laugh=True)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; sc.pile = 5; cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=860, feet=FL)
    sc.A["oscar"].update(x=1150, look=(-10, 20), brows=2, mirror=True)
    sc.A["poppy"].update(x=1420, brows=2, mirror=True)
    sc.A["kid"].update(brows=2, look=(20, 10), x=560, arm=120, arm_l=-30); sc.A["frog"].update(x=680)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; sc.pile = 0; cast(sc); O = sc.A["oscar"]; P = sc.A["papa"]; Kd = sc.A["kid"]; Y = sc.A["poppy"]
    O.update(x=1150, arm=150, arm_l=-40, look=(-10, 10), mirror=True); Y.update(x=1420, mirror=True); P.update(look=(30, 10), x=820); Kd.update(x=500); sc.A["frog"].update(x=640)
    sc.ui.append(LK.steps_ui(u, STEPS))
    n = 0 if u < 1.0 else (2 if u < 3.6 else (4 if u < 5.4 else 6))
    def fort(img, d, n=n):
        for j in range(min(n, 4)): pillow(d, 1650 - 110 + 75 * j - 30 * (j // 2) * 0, FL - 55 - 80 * (j // 2), 230 if j < 2 else 150, 110 if j < 2 else 80, PILC[j])
        if n >= 6: d.chord([1450, FL - 330, 1840, FL - 110], 180, 360, fill=(255, 175, 90), outline=OUTL, width=5)
    sc.under.append(fort)
    if 1.0 < u < 3.6: sc.word("BIG ONES DOWN!", 1600, 330, 80, ORANGE, u - 1.0)
    elif 3.6 <= u < 5.4: sc.word("ONE AT A TIME!", 1600, 330, 80, BLUE, u - 3.6)
    elif 5.4 <= u < 7.4: sc.word("BLANKET ON TOP!", 1600, 330, 80, GREEN, u - 5.4)
    elif 7.4 <= u < 10.6: O.update(laugh=True, arm=170, arm_l=-170); Y.update(laugh=True); sc.word("TOGETHER!", 1100, 300, 90, PURP, u - 7.4)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: Y.update(laugh=True, hum=True)

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in CL_T if t >= x)
    def row(img, d):
        d.rounded_rectangle([440, 40, 1560, 200], radius=40, fill=(255, 255, 255), outline=OUTL, width=6)
        for k in range(10):
            x, y = 520 + 110 * k, 120
            if k < n: q = pop(t - CL_T[k], 0.3); pillow(d, x, y, 80 * (0.6 + 0.4 * q), 52 * (0.6 + 0.4 * q), PILC[k % 7])
            else: d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(215, 225, 240))
    sc.ui.append(row)
    def fort(img, d, n=n):
        for j in range(min(n, 8)):
            row_ = j // 4; pillow(d, 1350 + 120 * (j % 4) + 40 * row_, FL - 55 - 90 * row_, 190 - 30 * row_, 110 - 15 * row_, PILC[j % 7])
        if n >= 9: d.chord([1270, FL - 420, 1900, FL - 160], 180, 360, fill=(255, 175, 90), outline=OUTL, width=5)
        if n >= 10: B.star(d, 1585, FL - 440, 30, YEL)
    sc.under.append(fort)
    jump = any(ht < t < ht + 0.45 for ht in CL_T)
    for nm, x in (("kid", 240), ("papa", 620)):
        sc.A[nm].update(x=x, laugh=True, arm=95 + 60 * math.sin(ph * math.pi), arm_l=-95 + 60 * math.sin(ph * math.pi), tilt=8 * math.sin(ph * math.pi), feet=FL - (20 if jump else 0))
    sc.A["oscar"].update(x=960, laugh=True, arm=170, arm_l=-170, feet=FL - (30 if jump else 0))
    sc.osjug = True; sc.over.append(lambda img, d: LK.juggle_loop(d, 960, FL - (S._OS_FT - 150) * NS, t, [0, 1, 2], 280, 230, lambda d, ix, iy, it, k: pillow(d, ix, iy, 100, 64, PILC[it + 3])))
    sc.A["poppy"].update(x=1180, hum=True, fluff=0.3 + 0.2 * math.sin(ph * math.pi))
    sc.A["frog"].update(x=420, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(CL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), 520 + 110 * k, 290, 90, RC[k % 6], t - ht)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy grabs the flashlight and hops off ----------------
@v
def V_twist(sc):
    u, t = sc.u, sc.t; sc.pile = 5; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; O = sc.A["oscar"]; Y = sc.A["poppy"]
    P.update(x=820); Kd.update(x=520); O.update(x=1100, mirror=False); Y.update(x=1380, mirror=True); F.update(x=660)
    fl_x, fl_y = 700, FL - 150
    sc.under.append(lambda img, d: d.rectangle([600, FL - 150, 800, FL - 130], fill=(200, 150, 95), outline=OUTL, width=4))
    if u < GRAB_U:
        sc.under.append(lambda img, d: flashlight(d, fl_x, fl_y - 22, 1.0, 0.0, True))
        sc.beam = (fl_x + 60, fl_y - 22, 1100, 380, 120, 80)
        if u < 2.0: Kd.update(look=(30, -10), arm=150, arm_l=-40)
    else:
        r = u - GRAB_U
        if r < 0.8: fx, fy = arc((660, FL + 5), (fl_x, fl_y - 10), r / 0.8, 160)
        else:
            q = r - 0.8; fx = fl_x + 280 * q; fy = FL + 5 - abs(math.sin(q * 5)) * 120
        if fx < W + 100:
            F.update(x=fx, feet=fy, z=9, noshadow=True, laugh=True, arm=150, arm_l=-40)
            hy_ = fy - 140
            sc.over.append(lambda img, d: flashlight(d, fx + 50, hy_, 0.8, -0.2 + 0.3 * math.sin(t * 6)))
            sc.beam = (fx + 100, hy_ - 10, fx + 600, 380 + 120 * math.sin(t * 3), 130, 80)
        else: F.update(nodraw=True)
        if r < 1.6: sc.word("GOT IT!", 900, 300, 100, GREEN, r)
        if 3.0 < r < 6: sc.word("HOP, HOP, AWAY!", 1300, 330, 100, GREEN, r - 3.0)
        if u > AWAY_U - 1: P.update(arm=170, arm_l=-60, look=(40, 0), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, 0))
    if 11.6 < u < 14.0: O.update(laugh=True, arm=170, arm_l=-60)
    if u > 14.0:
        P.update(x=820 + 1400 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8, mirror=False)
        Kd.update(x=520 + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8, mirror=False)
        sc.A["star"].update(x=960 + 1000 * ease(clamp((u - 15.4) / 2.0)))
        O.update(x=1100 + 1200 * ease(clamp((u - 14.6) / 1.6)), run=1.0, mirror=False)
        Y.update(x=1380 + 1000 * ease(clamp((u - 14.4) / 1.6)), run=1.0, mirror=False)

# ---------------- chase down the dark hallway ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def frog_ahead(sc, x, u, t):
    fy = FL + 5 - abs(math.sin(u * 5)) * 140
    sc.actor("frog", "frog", x, fy, 0.5, z=6, noshadow=True, laugh=True, arm=150, arm_l=-40)
    sc.over.append(lambda img, d: flashlight(d, x + 50, fy - 140, 0.8, -0.2))
    sc.beam = (x + 100, fy - 150, x + 600, 420, 130, 80)
def truck(d, x):
    d.rounded_rectangle([x - 150, FL - 150, x + 60, FL - 40], radius=14, fill=RED, outline=OUTL, width=5)
    d.rounded_rectangle([x + 60, FL - 120, x + 160, FL - 40], radius=14, fill=YEL, outline=OUTL, width=5)
    d.rectangle([x + 80, FL - 110, x + 140, FL - 80], fill=(200, 235, 255), outline=OUTL, width=3)
    for wx in (-100, 110): d.ellipse([x + wx - 36, FL - 76, x + wx + 36, FL - 4], fill=(60, 60, 70), outline=OUTL, width=4)
def hanging_blanket(d, x):
    d.line([(x - 500, FL - 560), (x + 500, FL - 580)], fill=(120, 100, 80), width=8)
    for j in range(3):
        bx = x - 300 + 300 * j
        d.polygon([(bx - 120, FL - 570), (bx + 120, FL - 575), (bx + 130, FL - 400), (bx - 110, FL - 390)], fill=PILC[j + 1], outline=OUTL)
        d.line([(bx - 120, FL - 570), (bx + 120, FL - 575), (bx + 130, FL - 400), (bx - 110, FL - 390), (bx - 120, FL - 570)], fill=OUTL, width=5)
        for cx_ in (bx - 80, bx + 80): d.rectangle([cx_ - 8, FL - 590, cx_ + 8, FL - 560], fill=(255, 220, 120), outline=OUTL, width=2)
def sock_pile(d, x):
    for j in range(9):
        sx, sy = x - 240 + 60 * j, FL - 10 + 10 * (j % 2); col = [RED, (90, 160, 240), YEL, GREEN][j % 4]
        d.rounded_rectangle([sx - 30, sy - 16, sx + 30, sy + 16], radius=14, fill=col, outline=OUTL, width=3)
def laundry(d, x):
    d.rounded_rectangle([x - 130, FL - 220, x + 130, FL], radius=24, fill=(120, 190, 235), outline=OUTL, width=6)
    for k in range(5): d.line([(x - 110 + 55 * k, FL - 200), (x - 110 + 55 * k, FL - 20)], fill=(80, 150, 200), width=6)
    for j in range(4): d.rounded_rectangle([x - 100 + 50 * j, FL - 250 + 10 * (j % 2), x - 50 + 50 * j, FL - 210], radius=10, fill=[RED, YEL, GREEN, (90, 160, 240)][j], outline=OUTL, width=3)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    frog_ahead(sc, chase_hx(u), u, t)
    P = LK.runner(sc, "papa", PXC, FL, PS, u); Kd = LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    def at(ev): return gx(ev) - sc.scroll
    evs = [("hop", EV[0][1], truck, "back", "HOP!", PURP), ("duck", EV[1][1], hanging_blanket, "over", "DUCK!", GREEN),
           ("slide", EV[2][1], sock_pile, "under", "SLIDE!", ORANGE), ("bump", EV[3][1], laundry, "mid", "BUMP!", BLUE)]
    if LK.chase_events(sc, P, Kd, u, PAPA_LAG, PXC, FL, evs, at): sc.socks = True
    su = EV[3][1] + PAPA_LAG
    if su < u < su + 1.6: sc.word("SOCK PAPA!", 1450, 430, 100, RED, u - su - 0.3)
    os_at(sc, PXC + 330 + 20 * math.sin(u * 2), FL - abs(math.sin(u * 5 + 2)) * 18, z=3, mirror=False, run=1.0, arm=95, arm_l=-95, tilt=8)
    pp_at(sc, KXC - 300 + 20 * math.sin(u * 1.7), FL - abs(math.sin(u * 5 + 1)) * 14, z=0, mirror=False, run=1.0, arm=95, arm_l=-95)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT LIGHT!", u + 0.3, OSC, y=300))

def quiz_icon(d, i, cx, cy, s):
    if i == 0:
        d.rounded_rectangle([cx - 60 * s, cy - 60 * s, cx + 60 * s, cy + 10 * s], radius=int(14 * s), fill=(130, 170, 245), outline=OUTL, width=4)
        for sx in (-1, 1): d.rounded_rectangle([cx + sx * 30 * s - 26 * s, cy + 5 * s, cx + sx * 30 * s + 26 * s, cy + 70 * s], radius=int(10 * s), fill=(130, 170, 245), outline=OUTL, width=4)
        for k in range(3): d.ellipse([cx - 6 * s, cy - 45 * s + 18 * k * s, cx + 6 * s, cy - 33 * s + 18 * k * s], fill=(255, 255, 255))
    elif i == 1:
        d.polygon([(cx - 70 * s, cy + 60 * s), (cx + 70 * s, cy + 60 * s), (cx + 40 * s, cy - 50 * s), (cx - 40 * s, cy - 50 * s)], fill=(255, 210, 60), outline=OUTL)
        d.ellipse([cx - 30 * s, cy - 80 * s, cx + 30 * s, cy - 30 * s], fill=(255, 210, 60), outline=OUTL, width=4)
    else:
        for sx in (-1, 1):
            d.polygon([(cx + sx * 35 * s - 25 * s, cy - 60 * s), (cx + sx * 35 * s + 20 * s, cy - 60 * s), (cx + sx * 35 * s + 20 * s, cy + 30 * s), (cx + sx * 35 * s + 55 * s, cy + 40 * s), (cx + sx * 35 * s + 55 * s, cy + 60 * s), (cx + sx * 35 * s - 25 * s, cy + 60 * s)], fill=(90, 90, 110), outline=OUTL)
@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED; sc.socks = True
    frog_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    LK.runner(sc, "papa", PXC, FL, PS, u); LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    sc.veil = 0.55; sc.bubbles = False
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What do we wear to bed?", 90, PURP, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Pajamas"), ("B", "A raincoat"), ("C", "Big boots")], u - 1.0, 0 if u > 11.0 else None, quiz_icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "PAJAMAS! Night-night!", 100, GREEN, pop((u - 8.0) % 1, 0.25)))

SHX, SHY = 1450, 420                         # the playroom shelf
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = 19 * W; sc.socks = u < HEAD_U
    hy = B.head_y(PS, FL); ox = 1150
    # Froggy on the shelf with the flashlight and two toy blocks
    if u < FALL_U:
        wob = 0.0 if u < WOB_U else 8 * math.sin((u - WOB_U) * 12)
        sc.actor("frog", "frog", SHX - 120, SHY - 2, 0.45, z=0, noshadow=True, laugh=u < WOB_U, mouth=0.8 if u > WOB_U else None, arm=150, arm_l=-150)
        if sc.A["frog"].get("mouth") is None: sc.A["frog"].pop("mouth", None)
        def shelf_items(img, d, wob=wob):
            flashlight(d, SHX + 40 + wob, SHY - 30, 0.9, 0.2 * math.sin(wob))
            d.rectangle([SHX + 160 + wob, SHY - 80, SHX + 230 + wob, SHY - 10], fill=RED, outline=OUTL, width=4); d.text((SHX + 180, SHY - 70), "A", fill=(255, 255, 255))
            d.rectangle([SHX + 250 - wob, SHY - 80, SHX + 320 - wob, SHY - 10], fill=BLUE, outline=OUTL, width=4)
        sc.mid.append(shelf_items)
        sc.beam = (SHX + 100, SHY - 30, 1000, 650, 130, 70)
        if u > WOB_U: sc.word("WOBBLE...", SHX, 250, 90, ORANGE, u - WOB_U)
    elif u < CATCH_U:
        q = (u - FALL_U) / (CATCH_U - FALL_U)
        for k, (sx_, col) in enumerate(((SHX + 40, "fl"), (SHX + 195, RED), (SHX + 285, BLUE))):
            ix, iy = arc((sx_, SHY - 40), (ox - 100 + 100 * k, FL - 420), q, 120)
            sc.over.append(lambda img, d, ix=ix, iy=iy, col=col: flashlight(d, ix, iy, 0.8, q * 6) if col == "fl" else d.rectangle([ix - 35, iy - 35, ix + 35, iy + 35], fill=col, outline=OUTL, width=4))
        fx, fy = arc((SHX - 120, SHY), (ox, FL - 420), q, 140)
        sc.actor("frog", "frog", fx, fy, 0.45, z=9, noshadow=True, rot=q * 360, mouth=0.9)
        sc.word("UH-OH!", 1300, 260, 120, RED, u - FALL_U)
    elif u < HEAD_U:
        q = u - CATCH_U; jy = FL - (S._OS_FT - 150) * NS
        def jd(d, ix, iy, it, k):
            if it == "fl": flashlight(d, ix, iy, 0.7, t * 4)
            elif it == "frog": pass
            else: d.rectangle([ix - 30, iy - 30, ix + 30, iy + 30], fill=it, outline=OUTL, width=4)
        sc.osjug = True; sc.over.append(lambda img, d: LK.juggle_loop(d, ox, jy, t, ["fl", "frog", RED, BLUE], 320, 280, jd))
        ph = (t * 1.6 + 1 / 4) % 1.0
        if ph < 0.5: qq = ph / 0.5; fxx = ox - 160 + 320 * qq; fyy = jy - 4 * 280 * qq * (1 - qq)
        else: qq = (ph - 0.5) / 0.5; fxx = ox + 160 - 320 * qq; fyy = jy + 30 * math.sin(math.pi * qq)
        sc.actor("frog", "frog", fxx, fyy + 50, 0.4, z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
        if q < 2.4: sc.word("JUGGLE TIME!", 1250, 200, 110, OSC, q)
    else:
        q = u - HEAD_U; fx, fy = arc((ox, FL - 420), (PX - 160, hy - 250), clamp(q / 0.8), 300)
        sc.actor("frog", "frog", fx, fy if q < 0.8 else hy - 250 - 20 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.5, z=8, noshadow=True, laugh=True)
        sc.over.append(lambda img, d: flashlight(d, ox + 120, FL - 330 * NS / 0.42, 0.7, -0.4))
    jg = CATCH_U - 0.3 < u < HEAD_U
    os_at(sc, ox, FL, z=5, mirror=True, arm=170 if jg else 60, arm_l=-170 if jg else -60, laugh=u > CATCH_U + 0.4, look=(-20, -30))
    pp_at(sc, 1720, FL, z=2, mirror=True, laugh=u > HEAD_U, arm=150 if u > CATCH_U else 30, arm_l=-150 if u > CATCH_U else -30)
    sc.actor("papa", "papa", PX - 160, hop(u, 6, 30) if HEAD_U + 0.8 < u < HEAD_U + 3 else FL, PS, z=4, mirror=False, arm=170 if u > FALL_U else 30, arm_l=-170 if u > FALL_U else -30,
             laugh=u > HEAD_U + 0.6, look=(40, -20), brows=1 if FALL_U < u < HEAD_U else 0)
    sc.actor("kid", "kid", 300, hop(u, 7, 40) if HEAD_U + 0.8 < u < HEAD_U + 4 else FL, KS, z=5, mirror=False, arm=150 if u > FALL_U else 40, arm_l=-150 if u > FALL_U else -30, laugh=u > HEAD_U + 0.6, look=(30, -20))
    sc.actor("star", "star", 560 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > HEAD_U + 1.4: sc.over.append(lambda img, d: [heart(d, 420 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])

# ---------------- FINAL: the proper fort all together + the bunny shadow ----------------
@v
def V_final(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["oscar"]; Y = sc.A["poppy"]; F = sc.A["frog"]
    n = min(8, int(u / 0.8)) if u < 7.0 else 8
    def fort(img, d, n=n):
        for j in range(n):
            row_ = j // 4; pillow(d, 1350 + 120 * (j % 4) + 40 * row_, FL - 55 - 90 * row_, 190 - 30 * row_, 110 - 15 * row_, PILC[j % 7])
        if u > 7.4: d.chord([1270, FL - 420, 1900, FL - 160], 180, 360, fill=(255, 175, 90), outline=OUTL, width=5)
        if u > 7.4:
            for k in range(4): d.arc([1270, FL - 420 + 30 * k, 1900, FL - 160 + 30 * k], 200, 340, fill=[(240, 90, 90), (90, 160, 240), (255, 220, 80), (120, 200, 120)][k], width=10)
    sc.under.append(fort)
    if u < 10.0:
        P.update(x=1050, mirror=False, arm=150 + 20 * math.sin(u * 4), arm_l=-60, laugh=True); Kd.update(x=760, mirror=False, laugh=True, arm=150, arm_l=-40)
        O.update(x=500); Y.update(x=300, mirror=False, hum=u < 4, fluff=0.3 if u < 4 else 0.0)
        if 0.6 < u < 3.4: sc.word("BIG ONES DOWN!", 1500, 300, 90, ORANGE, u - 0.6)
        if 3.6 < u < 6.4: sc.word("ONE AT A TIME!", 1500, 300, 90, BLUE, u - 3.6)
        if 7.0 < u < 9.6: sc.word("TOGETHER!", 1100, 260, 120, PURP, u - 7.0); cheer(sc, "kid", u)
    else:
        r = u - 10.0
        P.update(x=620, mirror=False, laugh=True, arm=95, arm_l=-60); Kd.update(x=330, mirror=False, laugh=True)
        O.update(x=1500, feet=FL - 40, z=0, mirror=True, laugh=True); Y.update(x=120, laugh=True)
        sc.over.append(lambda img, d: flashlight(d, 1400, FL - 200, 0.8, -2.6))
        sc.beam = (1350, FL - 230, 960, 330, 150, 90)
        sc.over.append(lambda img, d: bunny_shadow(d, 960, 350, 1.0, t))
        P.update(arm=170, arm_l=-170)
        sc.over.append(lambda img, d: bowl(d, 860, FL - 10, 0.6))
        F.update(x=860, feet=FL - 120 - abs(math.sin(u * 4)) * 30, z=9, noshadow=True, mouth=0.8 if (u * 3) % 1 < 0.5 else 0.0)
        if r < 2.4: sc.word("BUNNY SHADOW!", 960, 150, 100, PURP, r)
        if r > 4.0: cheer(sc, "kid", u)
        if u > 15.4: sc.word("BEST SLEEPOVER!", 900, 600, 90, OSC, u - 15.4)

def fort_done(d):
    for j in range(8):
        row_ = j // 4; pillow(d, 1350 + 120 * (j % 4) + 40 * row_, FL - 55 - 90 * row_, 190 - 30 * row_, 110 - 15 * row_, PILC[j % 7])
    d.chord([1270, FL - 420, 1900, FL - 160], 180, 360, fill=(255, 175, 90), outline=OUTL, width=5)
    for k in range(4): d.arc([1270, FL - 420 + 30 * k, 1900, FL - 160 + 30 * k], 200, 340, fill=[(240, 90, 90), (90, 160, 240), (255, 220, 80), (120, 200, 120)][k], width=10)
@v
def V_dance(sc):
    u, t = sc.u, sc.t; cast(sc); sc.under.append(lambda img, d: fort_done(d))
    for i, (nm, x) in enumerate((("kid", 240), ("papa", 620), ("oscar", 960), ("poppy", 1180))):
        sw = math.sin(u * math.pi * 1.0 + i)
        sc.A[nm].update(x=x, arm=95 + 60 * sw, arm_l=-95 + 60 * sw, laugh=True, tilt=14 * sw, feet=FL - (30 if int(u * 2 + i) % 2 else 0))
    sc.A["frog"].update(x=420, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=600)
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "PAJAMA DANCE!", u + 0.4, PURP, y=300))
    if 9 < u < 13:
        for j in range(4):
            q = ((u - 9) * 0.8 + j * 0.25) % 1.0; px_, py_ = arc((240 + 300 * j, FL - 300), (600 + 300 * j, FL - 300), q, 300)
            sc.over.append(lambda img, d, px_=px_, py_=py_, j=j: pillow(d, px_, py_, 110, 70, PILC[j], q * 6))
    if 5.0 < u < 7.0: sc.A["poppy"].update(hum=True, fluff=0.5)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc); sc.under.append(lambda img, d: fort_done(d))
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 240), ("papa", 620)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["oscar"].update(x=960 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 30, juggle=1.0, laugh=True)
    sc.A["poppy"].update(x=1180, laugh=True, fluff=0.3 + 0.2 * abs(sw), feet=FL - abs(math.sin(ph * math.pi / 2 + 1)) * 20)
    sc.A["frog"].update(x=420, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=600)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "PILLOW PARTY!", u + 0.4, PURP, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); sc.under.append(lambda img, d: fort_done(d))
    sc.A["papa"].update(x=620); sc.A["kid"].update(x=240); sc.A["frog"].update(x=420)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["oscar"].update(x=960, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["poppy"].update(x=1180, arm=150, arm_l=-150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.A["star"].update(x=960, feet=600)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Big pillows down... sweet dreams!", 64, PURP, pop(u - 9.0, 0.3)))

def frame(t): return LK.frame(sys.modules[__name__], t)

# ---------------- covers ----------------
_stick = TY._stick
def _room_bg(cx, cy, blur=3):
    img = NIGHT.filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 245, 225), (250, 200, 240), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=110)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def _papa_cover(img, x, feet, s, **kw):
    _stick(img, B.char_layer("papa", s, mirror=True, **kw), x, feet, 12)
    return dict(x=x, s=s, feet=feet, kind="papa", mirror=True)
def thumb_a(path):
    """BURRITO PAPA?! - Papa rolled up in the striped blanket, hopping."""
    img = _room_bg(1000, 420); d = ImageDraw.Draw(img)
    a_ = _papa_cover(img, 1000, 1150, 0.8, mouth=0.9, arm=0, arm_l=0, brows=1); d = ImageDraw.Draw(img)
    burrito(d, a_, 0.3); nightcap(d, a_, 0.3)
    S.oscar_sticker(img, 0.5, 1740, 1070, 12, t=0.9, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    _stick(img, B.frog_img(0.5, 0.0), 1240, 520, 10); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BURRITO", "PAPA?!"], 360, 30, [160, 180], [ORANGE, PURP])
    B.bubble(d, 1640, 90, "HOP! HOP!", GREEN, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """POPCORN PAPA?! - the lid flies, popcorn everywhere."""
    img = _room_bg(1000, 420); d = ImageDraw.Draw(img)
    a_ = _papa_cover(img, 1000, 1220, 0.85, mouth=0.9, arm=170, arm_l=-170, brows=1); d = ImageDraw.Draw(img)
    hy = B.head_y(0.85, 1220)
    for j in range(16): popcorn(d, 1000 - 170 + 23 * j, hy - 170 - 60 * abs(math.sin(j * 1.7)), 20)
    rnd = random.Random(3)
    for j in range(40): popcorn(d, rnd.uniform(500, 1500), rnd.uniform(250, 700), rnd.uniform(16, 26))
    S.oscar_sticker(img, 0.5, 1740, 1070, 12, t=0.9, juggle=1.0, laugh=True); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["POPCORN", "PAPA?!"], 360, 30, [160, 180], [ORANGE, PURP])
    B.bubble(d, 1640, 90, "KA-POP!", RED, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """FLUFFY PAPA?! - Papa inside Poppy's giant wool cloud."""
    img = _room_bg(1000, 420); d = ImageDraw.Draw(img)
    a_ = _papa_cover(img, 1000, 1150, 0.8, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    fluff_cloud(d, a_, 0.4, 1.0); nightcap(d, a_, 0.3)
    S.poppy_sticker(img, 0.4, 1700, 1090, 12, t=0.4, hum=True, fluff=0.6); d = ImageDraw.Draw(img)
    S.oscar_sticker(img, 0.42, 300, 1090, 12, t=0.9, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["FLUFFY", "PAPA?!"], 360, 30, [170, 180], [PINK, PURP])
    B.bubble(d, 1640, 90, "POOF!", PPC, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_pajama_party_mix_up", (W, H))
