"""Papa's Farm Mix-Up! (Meet Dex the Dino) - 16:9 story cartoon, ~8 min (2026-12-22, first long video of the day).
DEX THE DINO debuts (mint-green baby dinosaur, orange back spikes, half his lilac-spotted EGGSHELL still on his head as
a hat, tiny T-rex arms; he can only do a TINY squeaky roar: catchphrase "Tiny ROAR!").
Setting: OUTDOORS - a sunny family farm (big red barn, silo, hen house, haystack, fence, mud puddle) and a scrolling
chase across the farm (corn field, duck pond, cows behind the fence).
Story: farm day! PLAN feed / eggs / wash the piggy / tractor = HAPPY FARM -> a GIANT spotted egg in the hay wobbles...
CRACK... WHO'S THAT?! Dex hatches with the shell on his head: "Tiny ROAR!" -> SONG 1 "Farmyard Fun" -> Dex counts 5
eggs into the basket -> TRY 1 feed the goats = GOAT PAPA (goats jump on him) -> TRY 2 get the eggs: the hens fly up
and sit on his head = CHICKEN PAPA -> call & response animal sounds (MOO! OINK! QUACK!) -> which hay bale is Froggy?
-> TRY 3 wash the piggy: Papa slips into the mud = MUDDY PAPA (hook) -> sub BONK -> TRY 4 the tractor bumps the haystack:
Papa head-first in the hay, legs wiggling = HAY PAPA -> sad -> Dex: be GENTLE / go SLOW / a LITTLE food / TOGETHER
-> SONG 2 "Ten Little Eggs" -> TWIST Froggy rides the piglet away -> CHASE (puddle HOP, laundry line DUCK, mud SLIDE,
scarecrow BONK + straw hat) -> QUIZ "Which animal says OINK?" -> Dex's TINY ROAR stops the piglet, Froggy flips into the
water trough -> gentle feeding together, HAPPY FARM -> dino stomp dance -> reprise party -> outro.
Hook (first 5 s): MUDDY PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import toys as TY
import bike as BK
import apples as AP
import farm as FM
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE
heart, arc, hop, badge_ui, cheer = TY.heart, TY.arc, TY.hop, TY.badge_ui, TY.cheer
whoa, chimes, bonk, plop, clack, squeak = TY.whoa, TY.chimes, TY.bonk, TY.plop, TY.clack, TY.squeak

W, H = 1920, 1080
FL = 950
PX, PS = 700, 0.74
BX, KS = 300, 0.62
FX, FS = 480, 0.5
DX, DS = 1500, 0.36
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); MINT = (25, 160, 110); PINK = (240, 100, 160); BROWN = (150, 95, 55); MUD = (125, 85, 50)
MUD2 = (150, 105, 65); WATER = (120, 200, 255); HAYC = (240, 205, 100); HAYD = (210, 170, 70); PIGC = (250, 180, 195)
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]

mel = S.mel
SONG1 = [
    mel("Sun is up, it's farm ~ing day,", "E5 E5 C5 G4 A4 C5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Moo and oink and quack hoo ~ray!", "F5 F5 D5 A4 B4 D5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Hens go cluck and goats go baa,", "E5 G5 G5 E5 D5 C5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Dex goes ti ~ny roar, ha ha!", "C5 C5 E5 E5 D5 B4 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Hay for goats and corn for hens,", "A4 C5 F5 F5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Farm ~yard fun with all our friends!", "B4 D5 G5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Stomp your feet and clap your hands,", "C5 E5 G5 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Best farm day in all the land!", "A5 G5 F5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, eggs all in a row,", "G5 E5 G5 A5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, watch the chick ~ens go!", "A5 F5 A5 B5 A5 F5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, put them in the nest,", "G5 E5 C5 E5 G5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Dex says gen ~tle hands are best!", "F5 E5 D5 E5 F5 D5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, so ver ~y round,", "E5 E5 G5 G5 C6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, not on the ground!", "D5 D5 F5 F5 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Ten lit ~tle eggs, one, two, three,", "C6 C6 A5 G5 E5 F5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Bas ~ket full for you and me!", "A5 G5 E5 D5 E5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Farm ~yard fun with Dex, hoo ~ray!", "E5 F5 G5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 110, 112, 120
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 16.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 21.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 17.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 20.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 17.0), ("chase", 47.0),
         ("quiz", 15.0), ("land", 18.0), ("final", 18.0), ("dance", 14.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
POUR_U, GROW_U, BURST_U, TUL3_U, OFF_U = 1.4, 3.4, 7.0, 13.0, 14.6          # try3
HOOK_BEAT, HOOK_U = "try3", BURST_U + 1.6
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Yay! Farm day!"), ("open", 3.6, "papa", "I'm a super farmer!"), ("open", 6.4, "kid", "Moo! Oink! Quack!"),
    ("open", 9.2, "papa", "Easy! Watch me!"),
    ("plan", 0.6, "papa", "Feed the animals..."), ("plan", 4.4, "kid", "...and get the eggs!"), ("plan", 8.4, "star", "A happy farm!"),
    ("meet", 0.8, "kid", "Look! A GIANT egg!"), ("meet", 2.8, "papa", "Crack, crack?"), ("meet", 5.0, "kid", "WHO'S THAT?!"),
    ("meet", 6.6, "dex", "Tiny... ROAR!"), ("meet", 9.6, "dex", "I'm Dex! I can help!"), ("meet", 12.6, "kid", "Hi, Dex!"),
    ("count", 0.6, "dex", "Let's find eggs!"), ("count", 9.0, "kid", "FIVE eggs!"),
    ("try1", 0.6, "papa", "Lunch time, goats!"), ("try1", 4.0, "kid", "Papa, they're hungry!"), ("try1", 8.4, "papa", "Whoa! One at a time!"),
    ("try1", 11.6, "dex", "A GOAT PAPA!"), ("try1", 16.2, "kid", "Baa, baa, Papa!"), ("try1", 18.4, "papa", "I meant to do that!"),
    ("try2", 0.6, "papa", "I'll get the eggs!"), ("try2", 4.0, "kid", "The hens are flapping!"), ("try2", 11.4, "kid", "Papa has a chicken hat!"),
    ("try2", 13.6, "dex", "A CHICKEN PAPA!"), ("try2", 16.6, "papa", "Cluck... cluck?"),
    ("callresp", 0.4, "dex", "The cow says..."), ("callresp", 4.4, "dex", "The pig says..."), ("callresp", 8.4, "kid", "The duck says..."),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "dex", "He's in the hay!"), ("froggy", 7.0, "dex", "Which one is Froggy?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Achoo!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.4, "papa", "Bath time, piggy!"), ("try3", 3.8, "kid", "Papa, the mud!"), ("try3", 5.4, "papa", "Whoa, slippy!"),
    ("try3", 10.4, "kid", "Papa is a MUDDY PAPA!"), ("try3", 12.4, "dex", "Water! Splash, splash!"), ("try3", 15.6, "papa", "Thank you, Dex!"), ("try3", 18.6, "kid", "The piggy loves it!"),
    ("try4", 0.6, "papa", "Tractor time! Vroom!"), ("try4", 3.6, "kid", "Papa, the haystack!"), ("try4", 9.4, "kid", "Where's Papa?"),
    ("try4", 11.4, "dex", "Peek-a-boo, Papa!"), ("try4", 13.4, "papa", "Who turned off the lights?"), ("try4", 17.4, "kid", "A HAY PAPA!"),
    ("sad", 1.0, "papa", "Farming is too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "dex", "I know farm tricks!"), ("lesson", 3.6, "dex", "Be gentle, go slow..."), ("lesson", 7.2, "dex", "...a little food!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "dex", "Let's count eggs!"),
    ("twist", 0.6, "kid", "Happy animals!"), ("twist", 2.6, "frog", "Ribbit! Piggy ride!"), ("twist", 5.6, "kid", "Froggy! The piggy!"),
    ("twist", 8.6, "papa", "It's running away!"), ("twist", 11.6, "dex", "Tiny legs... BIG run!"), ("twist", 13.8, "dex", "Follow me!"),
    ("chase", 2.4, "papa", "Come back, piggy!"), ("chase", 7.0, "dex", "A puddle! HOP!"), ("chase", 12.4, "kid", "The laundry!"),
    ("chase", 16.6, "dex", "DUCK!"), ("chase", 22.0, "kid", "The mud! Uh-oh!"), ("chase", 27.4, "papa", "Slippy!"),
    ("chase", 31.4, "dex", "The scarecrow! Look out!"), ("chase", 36.6, "papa", "A straw hat!"), ("chase", 39.4, "dex", "Tiny... ROAR!"),
    ("chase", 44.0, "kid", "Almost there!"),
    ("land", 0.8, "kid", "Go, Dex, go!"), ("land", 2.4, "dex", "Gentle, piggy!"), ("land", 5.8, "frog", "Ribbit! Splash!"),
    ("land", 10.8, "papa", "Hooray for Dex!"), ("land", 14.2, "kid", "Tiny roar, big help!"),
    ("final", 0.6, "dex", "Now, all together!"), ("final", 4.0, "kid", "Gentle and slow!"), ("final", 9.6, "papa", "A happy farm!"),
    ("final", 13.4, "kid", "We did it together!"),
    ("dance", 1.8, "dex", "Dino stomp!"), ("dance", 5.0, "kid", "Stomp, stomp!"), ("dance", 9.2, "papa", "Tiny roar? BIG ROAR!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def hen(d, x, feet, s=1.0, t=0.0, flap=0.0, face=1, col=(255, 255, 255)):
    """a plump hen (side view), face=1 looks right; flap 0..1 = wings up."""
    def R(px, py): return (x + px * s * face, feet + py * s)
    bx, by = R(0, -80)
    for sx in (-14, 14): d.line([R(sx, -30), R(sx, 0)], fill=(240, 150, 40), width=max(3, int(7 * s)))
    d.polygon([R(-70, -110), R(-120, -170), R(-100, -105), R(-130, -130), R(-80, -80)], fill=col, outline=OUTL)
    d.ellipse([bx - 80 * s, by - 60 * s, bx + 80 * s, by + 55 * s], fill=col, outline=OUTL, width=max(2, int(5 * s)))
    hx, hy = R(55, -150); r = 38 * s
    d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=col, outline=OUTL, width=max(2, int(5 * s)))
    for k in range(3):
        cx_, cy_ = R(35 + 16 * k, -188 - 6 * (k == 1)); rr = 12 * s; d.ellipse([cx_ - rr, cy_ - rr, cx_ + rr, cy_ + rr], fill=RED, outline=OUTL, width=2)
    d.polygon([R(88, -158), R(118, -146), R(88, -136)], fill=(255, 170, 40), outline=OUTL)
    wx, wy = R(70, -120); d.ellipse([wx - 8 * s, wy - 4 * s, wx + 8 * s, wy + 18 * s], fill=RED)
    ex, ey = R(62, -158); d.ellipse([ex - 6 * s, ey - 7 * s, ex + 6 * s, ey + 7 * s], fill=OUTL)
    fa = flap * (0.5 + 0.5 * math.sin(t * 30)) if flap > 0 else 0
    wpts = [R(-30, -90), R(40, -95 - 90 * fa), R(30, -60 + 10 * fa)]
    d.polygon(wpts, fill=(235, 235, 240), outline=OUTL)
def feathers(d, x, y, t, n=10, spread=260, seed=3):
    rnd = random.Random(seed)
    for k in range(n):
        ph = (t * 0.5 + k / n) % 1; fx = x + rnd.uniform(-spread, spread) + 40 * math.sin(t * 3 + k); fy = y - 120 + 320 * ph
        a = math.sin(t * 4 + k) * 0.8
        d.ellipse([fx - 18, fy - 7, fx + 18, fy + 7], fill=(255, 255, 255), outline=(190, 190, 200), width=2)
        d.line([(fx - 16 * math.cos(a), fy - 16 * math.sin(a)), (fx + 16 * math.cos(a), fy + 16 * math.sin(a))], fill=(200, 200, 210), width=2)
def coop(d, x, base, door=False):
    """little red hen house on stilts with a ramp."""
    for sx in (-130, 130): d.rectangle([x + sx - 12, base - 160, x + sx + 12, base], fill=(150, 100, 60), outline=OUTL, width=4)
    d.rectangle([x - 170, base - 400, x + 170, base - 150], fill=(230, 80, 60), outline=OUTL, width=6)
    for k in range(5): d.line([(x - 170, base - 360 + 50 * k), (x + 170, base - 360 + 50 * k)], fill=(205, 60, 45), width=3)
    d.polygon([(x - 200, base - 395), (x, base - 520), (x + 200, base - 395)], fill=(255, 245, 230), outline=OUTL)
    d.line([(x - 200, base - 395), (x, base - 520), (x + 200, base - 395)], fill=OUTL, width=6)
    d.ellipse([x - 60, base - 330, x + 60, base - 190], fill=(70, 45, 40), outline=(255, 245, 230), width=10)
    d.line([(x + 40, base - 200), (x + 260, base)], fill=OUTL, width=22); d.line([(x + 40, base - 200), (x + 260, base)], fill=(190, 140, 90), width=14)
    for k in range(4): d.line([(x + 80 + 45 * k, base - 160 + 37 * k - 10), (x + 92 + 45 * k, base - 160 + 37 * k + 10)], fill=OUTL, width=4)
    for k in range(8): d.line([(x - 40 + 12 * k, base - 192), (x - 46 + 12 * k, base - 176)], fill=HAYD, width=4)
def goat(d, x, base, s=1.0, t=0.0, face=-1, chew=0.0, jump=0.0):
    """white goat (side view), face=-1 looks left."""
    y0 = base - jump
    def R(px, py): return (x + px * s * face, y0 + py * s)
    for k, lx in enumerate((-70, -40, 45, 75)):
        sw = 14 * math.sin(t * 10 + k * 1.6) if jump > 0 else 0
        d.line([R(lx, -90), R(lx + sw, -8)], fill=OUTL, width=max(6, int(20 * s))); d.line([R(lx, -90), R(lx + sw, -8)], fill=(250, 248, 240), width=max(4, int(12 * s)))
        hx_, hy_ = R(lx + sw, -4); d.ellipse([hx_ - 10 * s, hy_ - 8 * s, hx_ + 10 * s, hy_ + 8 * s], fill=(90, 80, 75))
    cx_, cy_ = R(0, -130); d.ellipse([cx_ - 120 * s, cy_ - 72 * s, cx_ + 120 * s, cy_ + 72 * s], fill=(250, 248, 240), outline=OUTL, width=max(3, int(5 * s)))
    d.polygon([R(-110, -150), R(-140, -185), R(-118, -130)], fill=(250, 248, 240), outline=OUTL)
    d.line([R(95, -150), R(130, -215)], fill=OUTL, width=max(10, int(40 * s))); d.line([R(95, -150), R(130, -215)], fill=(250, 248, 240), width=max(8, int(30 * s)))
    hx, hy = R(150, -235); r = 46 * s
    d.ellipse([hx - r, hy - r, hx + r, hy + r * 1.1], fill=(250, 248, 240), outline=OUTL, width=max(3, int(5 * s)))
    for hk in (-14, 14):
        b = R(140 + hk, -272); tp = R(120 + hk, -320); d.line([b, tp], fill=OUTL, width=max(5, int(14 * s))); d.line([b, tp], fill=(170, 160, 150), width=max(3, int(8 * s)))
    d.polygon([R(115, -250), R(70, -245), R(112, -230)], fill=(250, 220, 210), outline=OUTL)
    ex, ey = R(162, -245); d.ellipse([ex - 8 * s, ey - 9 * s, ex + 8 * s, ey + 9 * s], fill=OUTL)
    mx, my = R(185, -205); o = 8 * s * (0.5 + 0.5 * math.sin(t * 14)) * chew
    d.ellipse([mx - 10 * s, my - 3 * s, mx + 10 * s, my + 3 * s + o], fill=(150, 60, 70) if chew else (220, 180, 180), outline=OUTL, width=2)
    bx_, by_ = R(165, -190); d.polygon([(bx_ - 8 * s, by_), (bx_ + 8 * s, by_), (bx_, by_ + 30 * s)], fill=(200, 190, 180), outline=OUTL)
def piggy(d, x, base, s=1.0, t=0.0, face=1, run=0.0, mud=0.0, sit=False):
    """pink piglet, side view; face=1 looks right; run legs; mud spots."""
    bob = 10 * abs(math.sin(t * 14)) * run * s
    def R(px, py): return (x + px * s * face, base + py * s - bob)
    if not sit:
        for k, lx in enumerate((-60, -30, 40, 70)):
            sw = 18 * math.sin(t * 14 + k * 1.6) * run
            d.line([R(lx, -70), R(lx + sw, -4)], fill=OUTL, width=max(6, int(26 * s))); d.line([R(lx, -70), R(lx + sw, -4)], fill=(240, 160, 180), width=max(4, int(17 * s)))
    cx_, cy_ = R(0, -105 if not sit else -80); d.ellipse([cx_ - 110 * s, cy_ - 72 * s, cx_ + 110 * s, cy_ + 72 * s], fill=PIGC, outline=OUTL, width=max(3, int(5 * s)))
    tx, ty = R(-110, -120 if not sit else -95)
    d.arc([tx - 30 * s * face - 16 * s, ty - 26 * s, tx - 30 * s * face + 16 * s, ty + 6 * s], 0, 300, fill=OUTL, width=max(3, int(6 * s)))
    hx, hy = R(105, -140 if not sit else -115); r = 62 * s
    d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=PIGC, outline=OUTL, width=max(3, int(5 * s)))
    for ex_ in (-25, 25):
        b = R(105 + ex_, -190 if not sit else -165); d.polygon([b, R(105 + ex_ - 25, -240 if not sit else -215), R(105 + ex_ + 20, -205 if not sit else -180)], fill=(240, 140, 165), outline=OUTL)
    sx_, sy_ = R(160, -130 if not sit else -105); d.ellipse([sx_ - 26 * s, sy_ - 22 * s, sx_ + 26 * s, sy_ + 22 * s], fill=(245, 150, 175), outline=OUTL, width=max(2, int(4 * s)))
    for nx in (-9, 9): d.ellipse([sx_ + nx * s - 5 * s, sy_ - 6 * s, sx_ + nx * s + 5 * s, sy_ + 6 * s], fill=(130, 60, 75))
    ex, ey = R(120, -158 if not sit else -133); d.ellipse([ex - 9 * s, ey - 10 * s, ex + 9 * s, ey + 10 * s], fill=OUTL); d.ellipse([ex - 2 * s, ey - 7 * s, ex + 4 * s, ey - 1 * s], fill=(255, 255, 255))
    ckx, cky = R(95, -120 if not sit else -95); d.ellipse([ckx - 14 * s, cky - 8 * s, ckx + 14 * s, cky + 8 * s], fill=(255, 130, 160))
    if mud > 0:
        rnd = random.Random(5)
        for k in range(int(9 * mud)):
            mx, my = R(rnd.uniform(-90, 130), rnd.uniform(-160, -60) + (25 if sit else 0)); mr = rnd.uniform(12, 24) * s
            d.ellipse([mx - mr, my - mr * 0.8, mx + mr, my + mr * 0.8], fill=MUD)
def tractor(d, x, base, s=1.0, t=0.0, roll=0.0, puff=True, part="all"):
    """little red tractor facing LEFT; roll = wheel rotation; part "back" = cab + exhaust, "front" = hood + wheels."""
    def R(px, py): return (x + px * s, base + py * s)
    if part in ("all", "back"):
        d.rectangle([R(30, -330)[0], R(30, -330)[1], R(200, -110)[0], R(200, -110)[1]], fill=(220, 50, 40), outline=OUTL, width=max(3, int(6 * s)))
        d.rectangle([R(55, -305)[0], R(55, -305)[1], R(175, -205)[0], R(175, -205)[1]], fill=(190, 225, 250), outline=OUTL, width=max(2, int(4 * s)))
        d.rectangle([R(10, -355)[0], R(10, -355)[1], R(225, -330)[0], R(225, -330)[1]], fill=YEL, outline=OUTL, width=max(2, int(4 * s)))
        d.rectangle([R(-180, -320)[0], R(-180, -320)[1], R(-160, -230)[0], R(-160, -230)[1]], fill=(80, 80, 90), outline=OUTL, width=3)
        if puff:
            for k in range(3):
                q = (t * 1.2 + k / 3) % 1; px, py = R(-170 - 30 * q, -340 - 160 * q); r = (16 + 26 * q) * s
                d.ellipse([px - r, py - r, px + r, py + r], fill=(235, 235, 240), outline=(190, 190, 200), width=2)
    if part in ("all", "front"):
        d.rectangle([R(-230, -230)[0], R(-230, -230)[1], R(40, -110)[0], R(40, -110)[1]], fill=(220, 50, 40), outline=OUTL, width=max(3, int(6 * s)))
        for k in range(3): d.line([R(-210 + 30 * k, -210), R(-210 + 30 * k, -130)], fill=(170, 35, 30), width=max(2, int(5 * s)))
        d.rectangle([R(40, -150)[0], R(40, -150)[1], R(200, -110)[0], R(200, -110)[1]], fill=(200, 45, 35), outline=OUTL, width=max(3, int(5 * s)))
        for (wx, r) in ((-150, 75), (130, 125)):
            c = R(wx, -r); rr = r * s
            d.ellipse([c[0] - rr, c[1] - rr, c[0] + rr, c[1] + rr], fill=(45, 45, 55), outline=OUTL, width=4)
            d.ellipse([c[0] - rr * 0.55, c[1] - rr * 0.55, c[0] + rr * 0.55, c[1] + rr * 0.55], fill=YEL, outline=OUTL, width=3)
            for k in range(4):
                a = roll + k * math.pi / 2; d.line([c, (c[0] + rr * 0.5 * math.cos(a), c[1] + rr * 0.5 * math.sin(a))], fill=(200, 150, 20), width=max(2, int(6 * s)))
def egg(d, x, y, r=30, col=(255, 250, 238), spots=False):
    d.ellipse([x - r * 0.8, y - r, x + r * 0.8, y + r], fill=col, outline=OUTL, width=max(2, int(r / 9)))
    if spots:
        for (dx, dy, rr) in ((-0.3, -0.4, 0.16), (0.25, -0.1, 0.12), (-0.1, 0.35, 0.14)): d.ellipse([x + dx * r - rr * r, y + dy * r - rr * r, x + dx * r + rr * r, y + dy * r + rr * r], fill=S.DINO_SP)
def big_egg(d, x, base, s=1.0, crack=0.0, wob=0.0, half=False):
    """giant cream egg with lilac spots (Dex's egg); crack 0..1 draws zig-zag cracks; half = bottom shell only."""
    w, h = 170 * s, 230 * s; cy = base - h
    if half:
        pts = [(x - w + 2 * w * j / 10, cy + 10 * s + (0 if j % 2 == 0 else 36 * s)) for j in range(11)]
        d.chord([x - w, cy - h, x + w, cy + h], 0, 180, fill=(255, 250, 238), outline=OUTL, width=max(3, int(6 * s)))
        d.polygon(pts + [(x + w * 0.98, cy + 30 * s), (x - w * 0.98, cy + 30 * s)], fill=(255, 250, 238))
        d.line(pts, fill=OUTL, width=max(3, int(6 * s)))
        return
    sh = wob * math.sin(base * 0.0 + wob * 50)
    d.ellipse([x - w + sh, cy - h, x + w + sh, cy + h], fill=(255, 250, 238), outline=OUTL, width=max(3, int(7 * s)))
    for (dx, dy, r) in ((-0.45, -0.5, 0.18), (0.3, -0.7, 0.13), (0.5, -0.1, 0.16), (-0.2, 0.2, 0.12), (0.15, 0.55, 0.14), (-0.55, 0.45, 0.1)):
        d.ellipse([x + sh + dx * w - r * w, cy + dy * h - r * w, x + sh + dx * w + r * w, cy + dy * h + r * w], fill=S.DINO_SP)
    if crack > 0:
        n = int(2 + 8 * crack); pts = [(x + sh - w * 0.9 + 1.8 * w * j / 10, cy - 20 * s + (0 if j % 2 == 0 else 30 * s)) for j in range(n + 1)]
        d.line(pts, fill=OUTL, width=max(3, int(6 * s)))
        if crack > 0.6: d.line([(x + sh + 20 * s, cy - 20 * s), (x + sh + 50 * s, cy - 90 * s), (x + sh + 30 * s, cy - 130 * s)], fill=OUTL, width=max(3, int(5 * s)))
def shell_bits(d, x, y, tt, n=10, seed=6):
    rnd = random.Random(seed)
    for k in range(n):
        a = rnd.uniform(math.pi * 1.1, math.pi * 1.9); v = rnd.uniform(300, 650)
        px = x + math.cos(a) * v * tt; py = y + math.sin(a) * v * tt + 700 * tt * tt; r = rnd.uniform(14, 26); b = tt * 6 + k
        d.polygon([(px + r * math.cos(b), py + r * math.sin(b)), (px + r * math.cos(b + 2.2), py + r * math.sin(b + 2.2)), (px + r * 0.6 * math.cos(b + 4), py + r * 0.6 * math.sin(b + 4))], fill=(255, 250, 238), outline=OUTL)
def egg_basket(d, x, base, n=0, s=1.0):
    for k in range(n):
        ex = x + (-60 + 30 * k) * s; egg(d, ex, base - 95 * s - 8 * (k % 2) * s, 26 * s)
    d.polygon([(x - 110 * s, base - 90 * s), (x + 110 * s, base - 90 * s), (x + 85 * s, base), (x - 85 * s, base)], fill=(200, 140, 70), outline=OUTL)
    d.line([(x - 110 * s, base - 90 * s), (x + 110 * s, base - 90 * s), (x + 85 * s, base), (x - 85 * s, base), (x - 110 * s, base - 90 * s)], fill=OUTL, width=max(3, int(5 * s)))
    for k in range(3): d.line([(x - 100 * s + 8 * k * s, base - 64 * s + 26 * k * s), (x + 100 * s - 8 * k * s, base - 64 * s + 26 * k * s)], fill=(160, 105, 50), width=max(2, int(5 * s)))
    d.arc([x - 100 * s, base - 230 * s, x + 100 * s, base - 40 * s], 190, 350, fill=OUTL, width=max(4, int(8 * s)))
def feed_bucket(d, x, y, s=1.0, full=True):
    d.polygon([(x - 60 * s, y - 50 * s), (x + 60 * s, y - 50 * s), (x + 45 * s, y + 50 * s), (x - 45 * s, y + 50 * s)], fill=(120, 170, 220), outline=OUTL)
    d.line([(x - 60 * s, y - 50 * s), (x + 60 * s, y - 50 * s), (x + 45 * s, y + 50 * s), (x - 45 * s, y + 50 * s), (x - 60 * s, y - 50 * s)], fill=OUTL, width=max(3, int(5 * s)))
    if full: d.chord([x - 58 * s, y - 80 * s, x + 58 * s, y - 20 * s], 180, 360, fill=HAYC, outline=OUTL, width=3)
def trough(d, x, base, s=1.0, splash=0.0):
    d.polygon([(x - 200 * s, base - 110 * s), (x + 200 * s, base - 110 * s), (x + 170 * s, base), (x - 170 * s, base)], fill=(160, 165, 180), outline=OUTL)
    d.line([(x - 200 * s, base - 110 * s), (x + 200 * s, base - 110 * s), (x + 170 * s, base), (x - 170 * s, base), (x - 200 * s, base - 110 * s)], fill=OUTL, width=6)
    d.ellipse([x - 190 * s, base - 126 * s, x + 190 * s, base - 94 * s], fill=WATER, outline=OUTL, width=3)
    if splash > 0:
        for k in range(10):
            a = math.pi + k * math.pi / 9; L_ = 170 * splash
            px, py = x + L_ * math.cos(a) * 1.3, base - 110 * s + L_ * math.sin(a) * 1.2
            d.ellipse([px - 14, py - 14, px + 14, py + 14], fill=WATER, outline=(70, 150, 220), width=2)
def mud_puddle(d, x, base, s=1.0):
    d.ellipse([x - 300 * s, base - 50 * s, x + 300 * s, base + 50 * s], fill=MUD, outline=OUTL, width=5)
    d.ellipse([x - 220 * s, base - 30 * s, x + 160 * s, base + 20 * s], fill=MUD2)
    for k in range(4): d.ellipse([x - 200 * s + 120 * k * s, base - 10 * s, x - 170 * s + 120 * k * s, base + 4 * s], fill=(175, 130, 85))
def mud_drops(d, x, y, tt, n=10, seed=3):
    AP.drops(d, x, y, tt, n, MUD)
def water_can(d, x, y, s=1.0, tip=0.0):
    ca, sa = math.cos(tip), math.sin(tip)
    def R(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    body = [R(-60, -50), R(60, -50), R(60, 50), R(-60, 50)]
    d.polygon(body, fill=(80, 170, 120), outline=OUTL); d.line(body + [body[0]], fill=OUTL, width=max(3, int(5 * s)))
    d.line([R(60, 20), R(140, -50)], fill=OUTL, width=max(6, int(18 * s))); d.line([R(60, 20), R(140, -50)], fill=(80, 170, 120), width=max(4, int(10 * s)))
    d.arc([R(-50, -110)[0] - 0, R(-50, -110)[1], R(50, -10)[0], R(50, -10)[1]], 180, 360, fill=OUTL, width=max(3, int(7 * s)))
def spray(d, x, y, ang, t, L=420, n=14):
    for k in range(n):
        q = ((t * 3 + k / n) % 1); a = ang + 0.25 * math.sin(k * 2.3)
        px, py = x + L * q * math.cos(a), y + L * q * math.sin(a) + 120 * q * q; r = 8 + 10 * q
        d.ellipse([px - r, py - r, px + r, py + r], fill=WATER, outline=(70, 150, 220), width=2)

# Papa overlays
_MUDTEX = []
def mud_tex():
    if not _MUDTEX:
        im = Image.new("RGB", (W, H), MUD); dd = ImageDraw.Draw(im); rnd = random.Random(4)
        for _ in range(900):
            x, y = rnd.uniform(0, W), rnd.uniform(0, H); r = rnd.uniform(8, 30)
            dd.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=MUD2 if rnd.random() < 0.5 else (105, 70, 40))
        _MUDTEX.append(im)
    return _MUDTEX[0]
def mud_mask_k(a, k, size=(W, H), off=(0, 0)):
    bm = Image.new("L", size, 0); bd = ImageDraw.Draw(bm); rnd = random.Random(11); x, s = a["x"] - off[0], a["s"]; hy = B.head_y(s, a["feet"]) - off[1]
    for j in range(46):
        bx = x + rnd.uniform(-240, 240); by = rnd.uniform(hy - 220, a["feet"] - off[1]); r = rnd.uniform(30, 75) * k * 1.5
        if r > 2: bd.ellipse([bx - r, by - r, bx + r, by + r], fill=255)
    return bm
def mud_masked(img, a, t, k=1.0):
    """paint mud INSIDE Papa's silhouette (k<1 = only some blobs left)."""
    cv = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ST.draw_actor(cv, a, t, MOUTH); m = cv.split()[3]
    if k < 0.999: m = ImageChops.multiply(m, mud_mask_k(a, k))
    img.paste(mud_tex(), (0, 0), m)
    mud_coat(ImageDraw.Draw(img), a, t, k)
def mud_layer(L):
    tex = mud_tex().crop((0, 0, L.width, L.height)); out = L.copy(); out.paste(tex, (0, 0), L.split()[3]); return out
def mud_coat(d, a, t, k=1.0):
    """big white eyes + mud drips on a mud-covered Papa."""
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    if k > 0.7:
        for sx in (-1, 1):
            ex = x + sx * 62; d.ellipse([ex - 38, hy - 52, ex + 38, hy + 24], fill=(255, 255, 255), outline=OUTL, width=5); d.ellipse([ex - 15, hy - 26, ex + 15, hy + 6], fill=OUTL)
            d.ellipse([ex - 6, hy - 22, ex + 2, hy - 14], fill=(255, 255, 255))
        for j in range(5):
            ph = (t * 1.2 + j * 0.2) % 1; dx = -150 + 75 * j; y = hy + 80 + 260 * ph
            d.ellipse([x + dx - 10, y - 12, x + dx + 10, y + 12], fill=MUD)
def mud_spots(d, a):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    for (dx, dy, r) in ((-90, -120, 28), (70, -150, 22), (120, 40, 30), (-140, 260, 34), (60, 320, 26)):
        d.ellipse([x + dx - r, hy + dy - r * 0.8, x + dx + r, hy + dy + r * 0.8], fill=MUD)
def hen_hat(d, a, t, n=3):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 200 * s
    for k in range(n): hen(d, x + (-15 if k % 2 else 15), top - 120 * k, 0.75, t, 0.6 if k == n - 1 else 0.0, 1 if k % 2 else -1)
def goat_pile(d, a, t):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    goat(d, x - 260, a["feet"] + 10, 1.0, t, 1, 1.0)
    goat(d, x + 270, a["feet"] + 10, 1.0, t, -1, 1.0)
    goat(d, x - 40, hy - 150 * s - 40, 0.85, t, -1, 0.0)
def hay_legs(d, x, base, t):
    """Papa's legs sticking out of the haystack, wiggling."""
    for k, sx in enumerate((-1, 1)):
        w = 18 * math.sin(t * 9 + k * 2); bx = x + sx * 40
        d.line([(bx, base - 230), (bx + w + sx * 20, base - 430)], fill=OUTL, width=64); d.line([(bx, base - 230), (bx + w + sx * 20, base - 430)], fill=(110, 160, 230), width=50)
        fx_, fy_ = bx + w + sx * 20, base - 450; d.ellipse([fx_ - 46, fy_ - 30, fx_ + 46, fy_ + 30], fill=(240, 240, 245), outline=OUTL, width=6)
        for j in (-1, 0, 1): d.ellipse([fx_ + j * 22 - 7, fy_ - 18, fx_ + j * 22 + 7, fy_ - 4], fill=(255, 160, 180))
def straw_hat_on(d, a):
    x, s = a["x"], a["s"]; AP.straw_hat(d, x, B.head_y(s, a["feet"]) - 210 * s, 1.25)

# ---------------- the farmyard ----------------
def sky(d):
    for y in range(0, 840, 4): c = min(235, int(165 + 70 * y / 620)); d.rectangle([0, y, W, y + 4], fill=(c - 40, min(255, c + 10), 255))
def silo(d, x, base):
    d.rectangle([x - 90, base - 560, x + 90, base], fill=(205, 210, 220), outline=OUTL, width=6)
    for k in range(7): d.line([(x - 90, base - 500 + 70 * k), (x + 90, base - 500 + 70 * k)], fill=(175, 180, 195), width=4)
    d.chord([x - 92, base - 650, x + 92, base - 470], 180, 360, fill=(200, 80, 70), outline=OUTL, width=6)
def make_yard():
    img = Image.new("RGB", (W, H), (150, 210, 255)); d = ImageDraw.Draw(img); sky(d)
    K.sun(d, 1780, 110, 70, 0.0)
    for (x, y, s) in ((700, 120, 0.55), (1150, 80, 0.5), (1450, 170, 0.45)): K.cloud(d, x, y, s)
    d.ellipse([-300, 640, 1100, 1000], fill=(140, 205, 110), outline=OUTL, width=4); d.ellipse([900, 620, 2300, 1000], fill=(125, 195, 95), outline=OUTL, width=4)
    AP.barn(d, 330, 830, 2.5); silo(d, 760, 830)
    AP.haystack(d, 1130, 835, 0.9)
    coop(d, 1660, 840)
    d.rectangle([0, 830, W, H], fill=(120, 200, 90)); d.line([(0, 832), (W, 832)], fill=OUTL, width=5)
    AP.fence(d, 880, 1450, 815)
    d.polygon([(560, 832), (840, 832), (980, H), (420, H)], fill=(215, 185, 140), outline=OUTL)
    K.flowers(d, W, 1040, 1075, seed=7, n=10)
    return img
YARD = make_yard()
MUDX = 1180; HAYX = 1500

TILE_KIND = ["corn", "pond", "corn", "cows", "corn", "pond"]
def make_tile(kind, i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img); sky(d)
    for (x, y, s) in ((300 + 400 * (i % 2), 140, 0.55), (1300, 110, 0.45)): K.cloud(d, x, y, s)
    d.ellipse([-400, 600, 1200, 1000], fill=(140, 205, 110), outline=OUTL, width=4); d.ellipse([800, 620, 2400, 1000], fill=(125, 195, 95), outline=OUTL, width=4)
    if kind == "corn":
        for k in range(16):
            x = 60 + 120 * k + 30 * (i % 2)
            d.line([(x, 830), (x, 560)], fill=(70, 150, 60), width=10)
            for j in range(3): d.polygon([(x, 760 - 70 * j), (x + 70 * (1 if j % 2 else -1), 720 - 70 * j), (x, 740 - 70 * j)], fill=(90, 175, 70), outline=OUTL)
            d.ellipse([x - 14, 600, x + 14, 660], fill=YEL, outline=OUTL, width=3)
    elif kind == "pond":
        AP.barn(d, 300, 830, 1.2)
        d.ellipse([800, 760, 1700, 860], fill=(110, 190, 240), outline=OUTL, width=5)
        for k in range(3): FM.animal(d, "duck", 950 + 250 * k, 810, 0.28)
    else:
        for k in range(3): FM.animal(d, "cow" if k != 1 else "sheep", 350 + 600 * k, 820, 0.55)
    AP.fence(d, 0, W, 815)
    d.rectangle([0, 830, W, H], fill=(120, 200, 90)); d.line([(0, 832), (W, 832)], fill=OUTL, width=5)
    d.rectangle([0, 900, W, H], fill=(215, 185, 140)); d.line([(0, 900), (W, 900)], fill=OUTL, width=4)
    for k in range(8): d.line([(k * 260, 900), (k * 260 - 40, H)], fill=(195, 165, 120), width=3)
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
PEN = make_tile("cows", 1)

# ---------------- audio ----------------
def rawr(mix, st, amp=0.2, n=1): S.dex_rawr_sfx(mix, st, amp, n)
def stomp(mix, st, amp=0.12, n=3): S.dex_stomp_sfx(mix, st, amp, n)
def asnd(mix, st, kind, amp=0.5, dur=0.6): mix.add(st, FM.animal_sound(kind, dur), amp)
def cluck(mix, st, amp=0.1, n=3):
    for k in range(n): mix.tone(st + 0.13 * k, 900 - 80 * (k % 2), 0.07, amp, "wood")
def squish(mix, a, b, amp=0.05, seed=1):
    t = a; rnd = random.Random(seed)
    while t < b: mix.pop(t, amp * (0.5 + rnd.random())); mix.tone(t, 160 + 60 * rnd.random(), 0.06, amp * 0.6, "bass"); t += 0.12 + 0.08 * rnd.random()
def water(mix, a, b, amp=0.04, seed=1):
    t = a; rnd = random.Random(seed)
    while t < b: mix.pop(t, amp * (0.5 + rnd.random())); t += 0.07 + 0.05 * rnd.random()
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
    ST.bed(mix, T, T + 12, "happy", 0.32, 112); mix.add(T + 1.0, B.word_yay(), 0.6, mouth="kid")
    asnd(mix, T + 6.6, "moo", 0.3, 0.6); asnd(mix, T + 7.4, "oink", 0.3); asnd(mix, T + 8.0, "quack", 0.3)
    for k in range(3): mix.thud(T + 9.6 + 0.3 * k, 0.12)
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 100)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
POP_U = 4.6
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + POP_U, "sneaky", 0.34)
    for k in range(4): mix.tone(T + 0.8 + 0.9 * k, 300 + 60 * k, 0.12, 0.14, "wood"); mix.thud(T + 0.85 + 0.9 * k, 0.1)
    mix.riser(T + 3.0, 1.6, 0.12); mix.tone(T + POP_U - 0.1, 1400, 0.06, 0.2, "wood"); mix.pop(T + POP_U, 0.6)
    mix.boing(T + POP_U + 0.1, 0.4); mix.gong(T + POP_U + 0.2, 0.1)
    ST.bed(mix, T + POP_U + 0.4, T + 16, "happy", 0.34, 116); rawr(mix, T + 6.9, 0.22); chimes(mix, T + 8.0, 0.12)
    mix.add(T + 7.6, B.load_clip("ha_ha_ha"), 0.9, mouth="kid"); mix.add(T + 13.6, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["dex"] * 2 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 1: asnd(mix, L["t0"] + 0.2, "moo", 0.12, 0.4)
        if L["li"] == 3: rawr(mix, L["t0"] + 2.6, 0.12)
        if L["li"] == 6: stomp(mix, L["t0"] + 0.2, 0.1, 4)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k, st in enumerate(COUNT_C): cluck(mix, T + st - 0.4, 0.06, 2); mix.pop(T + st, 0.2); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
WILD_U, SOAK_U = 3.2, 7.0
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + WILD_U, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    asnd(mix, T + 2.4, "baa", 0.3, 0.5); ST.bed(mix, T + WILD_U, T + SOAK_U + 1.0, "chase", 0.32)
    for k in range(10): mix.thud(T + WILD_U + 0.3 * k, 0.08)
    asnd(mix, T + 5.0, "baa", 0.3, 0.4); asnd(mix, T + 6.0, "baa", 0.3, 0.5)
    mix.thud(T + SOAK_U, 0.5); mix.boing(T + SOAK_U + 0.1, 0.4); mix.add(T + SOAK_U + 0.2, whoa(), 0.8, mouth="papa")
    for k in range(8): mix.tone(T + SOAK_U + 1.4 + 0.25 * k, 220 + 30 * (k % 2), 0.08, 0.05, "wood")
    ST.bed(mix, T + SOAK_U + 1.6, T + 21, "happy", 0.3, 112); mix.add(T + 11.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    asnd(mix, T + 14.0, "baa", 0.3, 0.5)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.2 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
GRAB2, SPIN2, STOP2 = 2.2, 3.6, 9.4
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + SPIN2, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    cluck(mix, T + GRAB2, 0.1, 4); ST.bed(mix, T + SPIN2, T + STOP2, "chase", 0.34)
    t = T + SPIN2
    while t < T + STOP2: cluck(mix, t, 0.07, 2); mix.add(t + 0.2, S.whoosh(0.2, 0.05, True, seed=int(t * 9) % 30 + 1)); t += 0.6
    mix.add(T + SPIN2 + 0.2, whoa(4), 0.8, mouth="papa")
    mix.thud(T + STOP2, 0.3); mix.boing(T + STOP2 + 0.1, 0.4); cluck(mix, T + STOP2 + 0.4, 0.1, 3)
    ST.bed(mix, T + STOP2 + 0.8, T + 21, "happy", 0.3, 112); mix.add(T + 11.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    cluck(mix, T + 16.0, 0.08, 3)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.0 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    asnd(mix, T + 1.6, "moo", 0.55, 0.9); asnd(mix, T + 3.0, "moo", 0.4, 0.7)
    asnd(mix, T + 5.6, "oink", 0.55); asnd(mix, T + 6.8, "oink", 0.4)
    asnd(mix, T + 9.6, "quack", 0.55); asnd(mix, T + 10.4, "quack", 0.45); asnd(mix, T + 11.2, "quack", 0.4)
    chimes(mix, T + 12.0, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
FRX = [820, 1160, 1500]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.add(T + 10.4, S.whoosh(0.3, 0.1, True, seed=3)); mix.pop(T + 11.8, 0.5); mix.add(T + 12.2, S.whistle_slide(700, 1300, 0.25, 0.1))
    chimes(mix, T + 12.6, 0.12); mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + POUR_U, "happy", 0.34, 116); S.banner_sfx(mix, T + 0.1, 0.5)
    asnd(mix, T + POUR_U, "oink", 0.4); mix.add(T + POUR_U + 0.3, S.whoosh(0.3, 0.2)); squish(mix, T + POUR_U + 0.5, T + POUR_U + 1.2, 0.12)
    ST.bed(mix, T + GROW_U, T + BURST_U, "chase", 0.34)
    for k in range(5): mix.add(T + GROW_U + 0.7 * k, S.whistle_slide(500 + 200 * (k % 2), 900 - 200 * (k % 2), 0.4, 0.06))
    asnd(mix, T + 4.6, "oink", 0.35); asnd(mix, T + 6.0, "oink", 0.35)
    mix.thud(T + BURST_U, 0.6); S.hit(mix, T + BURST_U, 0.6); squish(mix, T + BURST_U, T + BURST_U + 1.4, 0.18, 4); mix.add(T + BURST_U + 0.1, whoa(), 0.8, mouth="papa")
    ST.bed(mix, T + BURST_U + 2.2, T + TUL3_U, "happy", 0.3, 112); mix.add(T + 10.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    stomp(mix, T + TUL3_U - 1.0, 0.1, 3); water(mix, T + TUL3_U, T + OFF_U + 0.4, 0.14, 5)
    chimes(mix, T + OFF_U + 0.2, 0.12); ST.bed(mix, T + OFF_U + 0.4, T + 22, "happy", 0.3, 116); asnd(mix, T + 18.4, "oink", 0.35)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 20.2 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
FAN_U, BLOW_U, WRAP_U, OUT_U = 2.0, 4.4, 7.6, 15.6
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + FAN_U, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    t = T + FAN_U
    while t < T + WRAP_U: mix.tone(t, 90 + 30 * ((t - T) > BLOW_U), 0.09, 0.07, "bass"); t += 0.12
    mix.add(T + FAN_U, S.whistle_slide(200, 500, 0.5, 0.06)); ST.bed(mix, T + BLOW_U, T + WRAP_U, "chase", 0.34)
    mix.thud(T + WRAP_U, 0.6); mix.boing(T + WRAP_U + 0.05, 0.6); mix.add(T + WRAP_U + 0.1, S.whistle_slide(400, 1300, 0.6, 0.1)); mix.add(T + WRAP_U + 0.1, whoa(5), 0.8, mouth="papa")
    mix.add(T + WRAP_U + 0.8, S.whoosh(0.5, 0.3, False, seed=4)); mix.thud(T + WRAP_U + 0.9, 0.3)
    ST.bed(mix, T + WRAP_U + 1.0, T + 20, "happy", 0.3, 116); mix.add(T + 10.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(8): mix.tone(T + 9.0 + 0.3 * k, 300 + 40 * (k % 2), 0.06, 0.04, "wood")
    mix.pop(T + OUT_U, 0.6); mix.add(T + OUT_U, S.whoosh(0.4, 0.3)); mix.boing(T + OUT_U + 0.1, 0.4); chimes(mix, T + OUT_U + 0.4, 0.1)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("Be GENTLE", 1.0, 3.0), ("Go SLOW", 3.6, 5.0), ("a LITTLE food", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100); rawr(mix, T + 0.2, 0.1)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    cluck(mix, T + 1.6, 0.06, 2); stomp(mix, T + 3.8, 0.06, 4); asnd(mix, T + 6.0, "baa", 0.2, 0.4); rawr(mix, T + 18.8, 0.12)
GL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): GL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["dex"] * 2 + ["all"] * 6, chords=("C", "G", "F", "C"))
    for k, ht in enumerate(GL_T): mix.pop(ht, 0.12); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPC_U, ROLLC_U = 3.0, 4.2
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + ROLLC_U, "happy", 0.32, 112)
    mix.boing(T + HOPC_U, 0.5); asnd(mix, T + HOPC_U + 0.7, "oink", 0.4)
    mix.add(T + ROLLC_U, S.whistle_slide(300, 900, 0.8, 0.1))
    ST.bed(mix, T + ROLLC_U + 0.4, T + 17, "chase", 0.34); stomp(mix, T + 11.2, 0.12, 4); rawr(mix, T + 14.6, 0.14)
POOL_U, BR_U, SPR_U, MAIL_U = 8.0, 17.0, 26.0, 32.0
WX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (WX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    for k in range(6): asnd(mix, T + 3.0 + 6.5 * k, "oink", 0.25)
    bu = POOL_U + PAPA_LAG; mix.boing(T + bu, 0.5); water(mix, T + bu + 0.9, T + bu + 1.4, 0.12)
    gu = BR_U + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25)); mix.tone(T + gu + 0.1, 700, 0.1, 0.1, "wood")
    tu = SPR_U + PAPA_LAG; squish(mix, T + tu - 0.2, T + tu + 1.2, 0.1); mix.add(T + tu, S.whistle_slide(500, 1300, 1.0, 0.1)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = MAIL_U + PAPA_LAG; bonk(mix, T + su, 0.7)
    rawr(mix, T + 39.6, 0.3); mix.add(T + 40.4, S.whistle_slide(900, 400, 0.4, 0.1)); asnd(mix, T + 40.8, "oink", 0.4); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); asnd(mix, T + 11.3, "oink", 0.45); mix.riser(T + 12.0, 2.5, 0.12)
JUMP_U, GRAB_U, STOP_U = 1.0, 2.2, 5.0
POOLX = 1520
@a
def A_land(mix, T):
    ST.bed(mix, T, T + GRAB_U, "chase", 0.4)
    stomp(mix, T + 0.2, 0.1, 4); rawr(mix, T + GRAB_U - 0.2, 0.18); mix.add(T + GRAB_U + 0.3, S.whistle_slide(1000, 400, 0.6, 0.08))
    asnd(mix, T + 3.4, "oink", 0.35)
    mix.boing(T + STOP_U + 0.3, 0.5); water(mix, T + STOP_U + 0.9, T + STOP_U + 1.6, 0.18)
    ST.bed(mix, T + STOP_U + 1.4, T + 18, "happy", 0.3, 116); mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
SHINE_U = 9.0
@a
def A_final(mix, T):
    ST.bed(mix, T, T + SHINE_U, "happy", 0.32, 112)
    asnd(mix, T + 1.6, "baa", 0.25, 0.4); cluck(mix, T + 3.4, 0.07, 3); asnd(mix, T + 6.4, "oink", 0.3)
    mix.gong(T + SHINE_U, 0.15); chimes(mix, T + SHINE_U + 0.2, 0.16)
    for k in range(6): mix.tone(T + SHINE_U + 0.4 + 0.15 * k, 1800 + 150 * k, 0.08, 0.06, "glock")
    mix.add(T + SHINE_U + 0.8, B.word_yay(), 1.0, mouth="kid"); ST.bed(mix, T + SHINE_U + 1.0, T + 18, "happy", 0.34, 116)
    asnd(mix, T + 12.0, "moo", 0.3, 0.6); mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(14): mix.thud(T + k, 0.14); mix.thud(T + k + 0.5, 0.1)
    rawr(mix, T + 4.0, 0.14); rawr(mix, T + 8.0, 0.14); rawr(mix, T + 12.0, 0.14)
    mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); rawr(mix, e + 3.0, 0.16); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    rawr(mix, T + 9.0, 0.16)

MOUTH = {}

# ---------------- scene helpers ----------------
def dex_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=True); k.update(kw)
    return sc.actor("dex", "dex", x, feet, DS, **k)
def cast(sc, papa=True, kid=True, frog=True, star=True, dex=None):
    t = sc.t; br = math.sin(t * 2.2)
    if dex is None: dex = sc.te >= TL["meet"] + POP_U
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 520 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if dex: dex_at(sc, DX, FL, z=3, arm=30 + 8 * br)
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def hens_bg(sc, n=2):
    t = sc.t; sc.under.append(lambda img, d: [hen(d, 1840 - 80 * k, 845, 0.45, t + k, 0.0, -1) for k in range(n)])

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, dex=False); Kd = sc.A["kid"]; P = sc.A["papa"]; hens_bg(sc)
    sc.under.append(lambda img, d: piggy(d, 1250, FL - 20, 0.55, t, -1))
    if u < 3.4: Kd.update(arm=170, arm_l=-170, laugh=u > 0.8, feet=hop(u, 6, 30))
    if 3.6 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True)
    if 6.4 < u < 9.0: Kd.update(arm=170, arm_l=-60, mouth=0.8)
    if u > 9.2: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 210, "Farm Day!", 130, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)
    if 6.6 < u < 7.4: sc.word("MOO!", 1250, 520, 110, BROWN, u - 6.6)
    if 7.4 < u < 8.0: sc.word("OINK!", 1250, 520, 110, PINK, u - 7.4)
    if 8.0 < u < 9.0: sc.word("QUACK!", 1250, 520, 110, ORANGE, u - 8.0)

@v
def V_sub(sc): cast(sc, dex=False); hens_bg(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0: feed_bucket(d, cx, cy + 10, 0.55)
        elif k == 1: egg_basket(d, cx, cy + 40, 3, 0.45)
        elif k == 2: piggy(d, cx - 12, cy + 40, 0.36, 0.0, 1)
        elif k == 3: tractor(d, cx + 6, cy + 46, 0.22, 0.0, 0.0, False)
        else: heart(d, cx, cy, 34)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        B.big_text(d, (cx, cy + 100), ["FEED", "EGGS", "WASH", "TRACTOR", "HAPPY!"][k], 36, BLUE if k < 4 else ORANGE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, dex=False); hens_bg(sc)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1360, 330, 1000, 330, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=230)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1360, 600), "= HAPPY FARM!", 90, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

MBX = 1180
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, dex=False); P = sc.A["papa"]; Kd = sc.A["kid"]; hens_bg(sc)
    wob = (3 + 10 * clamp((u - 0.6) / 4)) if 0.6 < u < POP_U else 0
    sh = wob * math.sin(u * 28)
    cr = clamp((u - 2.6) / 2.0)
    if u < POP_U: sc.mid.append(lambda img, d: big_egg(d, MBX + sh, FL + 10, 1.0, cr))
    else: sc.under.append(lambda img, d: big_egg(d, MBX, FL + 10, 1.0, 1.0, 0.0, True))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, 10), brows=1 if 0.6 < u < POP_U + 1 else 0)
    if u < POP_U:
        if 0.6 < u < 2.4: sc.word("WOBBLE!", MBX, 520, 100, PURP, u - 0.6)
        if 2.6 < u < 4.4: sc.word("CRACK, CRACK!", MBX, 470, 110, ORANGE, u - 2.6)
        if u < 2.4: Kd.update(arm=170, arm_l=-60, mouth=0.8)
    else:
        q = u - POP_U
        if q < 1.0: sc.over.append(lambda img, d: shell_bits(d, MBX, FL - 240, q, 12))
        if q < 0.6:
            fx, fy = arc((MBX, FL - 120), (MBX + 160, FL), q / 0.6, 380)
            dex_at(sc, fx, fy, arm=170, arm_l=-170, shock=True, z=6, noshadow=True)
            sc.word("POP!", MBX, 330, 150, ORANGE, q)
        else:
            dex_at(sc, MBX + 160, FL, roar=1.0 if 6.6 < u < 8.0 else 0.0, laugh=8.0 < u < 9.4 or u > 12.6, arm=160 if u < 6.6 else 95, arm_l=-60, wink=10.0 < u < 10.8)
            if 0.6 < q < 2.2: sc.word("WHO'S THAT?!", 640, 250, 120, PURP, q - 0.6)
            if 5.0 < u < 9.6: sc.ui.append(lambda img, d: ST.name_card(d, 1400, 200, "DEX", "the Dino!", u - 5.0, MINT))
            if 6.8 < u < 9.0: sc.word("TINY ROAR!", 1560, 620, 90, ORANGE, u - 6.8)
            if 7.6 < u < 9.6: P.update(laugh=True); Kd.update(laugh=True)
            if u > 12.6: cheer(sc, "kid", u); P.update(laugh=True, arm=150, arm_l=-150)

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2); hens_bg(sc, 3)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    sc.under.append(lambda img, d: big_egg(d, MBX - 60, FL + 10, 0.7, 1.0, 0.0, True))
    for nm, x in (("kid", 320), ("papa", 700)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    Dx = sc.A["dex"]; Dx.update(x=1450, laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30, run=0.5)
    sc.A["frog"].update(x=1000, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li == 3: Dx.update(roar=1.0, laugh=False)
    sc.under.append(lambda img, d: piggy(d, 1180, FL - 10, 0.5, t, -1, 0.3))
    if li in (6, 7): sc.over.append(lambda img, d: [heart(d, 960 + 400 * math.cos(k * 1.3 + t), 380 + 60 * math.sin(k + t * 2), 22) for k in range(5)])

@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); Dx = sc.A["dex"]; hens_bg(sc, 3)
    sc.A["papa"].update(x=560, look=(30, 10)); sc.A["kid"].update(x=240, look=(30, 10)); Dx.update(x=1400, arm=95, arm_l=-95)
    n = sum(1 for st in COUNT_C if u >= st + 0.5)
    def eggs(img, d):
        egg_basket(d, 1210, FL + 10, n, 1.0)
        for k, st in enumerate(COUNT_C):
            q = (u - st) / 0.5
            if 0 <= q < 1: ex, ey = arc((1660, FL - 370), (1210 - 60 + 30 * k, FL - 90), q, 220); egg(d, ex, ey, 26)
    sc.over.append(eggs)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), 1210, 500, 110, MINT, u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    def ui(img, d):
        for k in range(5):
            x = 100 + k * 110
            d.ellipse([x - 40, 60, x + 40, 140], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: egg(d, x, 100, 26)
        if u > 8.6: B.big_text(d, (W / 2, 240), "5 eggs!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        Dx.update(laugh=True, roar=1.0 if 9.4 < u < 10.4 else 0.0)

# ---------------- TRY 1: feed the goats -> GOAT PAPA ----------------
GOATS0 = [2100, 2300, 2500]
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Dx = sc.A["dex"]
    badge_ui(sc, 1, "FEED THE GOATS!", GREEN, None if u < 19.0 else False)
    Kd.update(x=230); sc.A["frog"].update(x=400); Dx.update(x=1720)
    P.update(x=760); a_ = P
    if u < SOAK_U:
        hx, hy = AP.hand(dict(x=760, feet=FL, s=PS, arm=120, mirror=True))
        P.update(arm=120, arm_l=-40, laugh=u < WILD_U, look=(40, 0))
        sc.over.append(lambda img, d: feed_bucket(d, hx + 20, hy + 20, 1.0))
        def goats(img, d):
            for k, x0 in enumerate(GOATS0):
                q = clamp((u - WILD_U - 0.3 * k) / (SOAK_U - WILD_U - 0.3 * k))
                x = x0 + (900 + 120 * k - x0) * ease(q)
                goat(d, x, FL + 10, 1.1, t + k, -1, 0.0, abs(math.sin(t * 9 + k)) * 40 if q > 0 else 0)
        sc.mid.append(goats)
        if WILD_U < u:
            P.update(brows=1, mouth=0.9, laugh=False); Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
            if u < WILD_U + 1.8: sc.word("BAA! BAA!", 1300, 300, 120, GREEN, u - WILD_U)
    else:
        q = u - SOAK_U
        if q < 9.0:
            sc.goats = True; P.update(arm=170, arm_l=-170, brows=1 if q < 4 else 0, mouth=0.8 if q < 2 else None, tilt=8 * math.sin(q * 3), laugh=q > 4)
            if P.get("mouth") is None: P.pop("mouth", None)
            if q < 1.0: sc.word("BOING!", 760, 260, 150, ORANGE, q); sc.shake = 8 * (1 - q)
            if 2.6 < q < 5.6: sc.word("GOAT PAPA!", 1250, 250, 130, GREEN, q - 2.6)
        else:
            qq = q - 9.0
            def goats_off(img, d):
                for k in range(3):
                    x = 900 + 300 * k + 500 * qq; goat(d, x, FL + 10, 1.1, t + k, 1, 0.0, abs(math.sin(t * 9 + k)) * 30)
            sc.mid.append(goats_off); P.update(arm=150, arm_l=-150, laugh=u > 18.4)
        if q > 3.6: cheer(sc, "kid", u) if q < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 4.4: Dx.update(laugh=True, roar=0.0)

# ---------------- TRY 2: get the eggs -> CHICKEN PAPA ----------------
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Dx = sc.A["dex"]
    badge_ui(sc, 2, "GET THE EGGS!", ORANGE, None if u < 19.0 else False)
    Kd.update(x=230); sc.A["frog"].update(x=400); Dx.update(x=1150)
    hy = B.head_y(PS, FL)
    if u < SPIN2:
        px = 760 + 640 * ease(clamp(u / 2.0)); P.update(x=px, arm=150 if u > 1.8 else 95, arm_l=-60, look=(40, -10), run=1.0 if u < 2.0 else 0.0, laugh=u < 1.6)
        if u > GRAB2: sc.word("CLUCK?!", 1660, 330, 100, RED, u - GRAB2); sc.over.append(lambda img, d: feathers(d, 1660, 520, t, 6, 80))
    elif u < STOP2:
        q = u - SPIN2; px = 1400 - 600 * ease(clamp(q / 3.0)) + 40 * math.sin(q * 5)
        P.update(x=px, mirror=int(q * 3) % 2 == 0, arm=170, arm_l=-170, mouth=0.9, brows=1, run=1.0, feet=FL - abs(math.sin(q * 7)) * 30)
        def flock(img, d):
            for k in range(3):
                a = q * 3.5 + k * 2.1; hx = px + 200 * math.cos(a); hy_ = hy - 220 + 70 * math.sin(a * 1.3)
                hen(d, hx, hy_ + 150, 0.7, t + k, 1.0, 1 if math.sin(a) > 0 else -1)
            feathers(d, px, hy - 100, t, 12, 260, 4)
        sc.over.append(flock)
        if q < 1.6: sc.word("FLAP! FLAP!", 960, 230, 130, ORANGE, q)
        Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9); Dx.update(look=(int(-40 * math.cos(u * 2)), 0), shock=True)
    else:
        q = u - STOP2; P.update(x=800, brows=1 if q < 3 else 0, arm=60, arm_l=-60, tilt=6 * math.sin(q * 3) * max(0, 1 - q / 4), laugh=q > 7, look=(0, -30))
        sc.henhat = 3
        if q < 1.0: sc.word("PLOP! PLOP! PLOP!", 960, 230, 100, RED, q)
        if 3.4 < q < 6.4: sc.word("CHICKEN PAPA!", 1250, 250, 120, ORANGE, q - 3.4)
        if q > 1.2: cheer(sc, "kid", u) if q < 3.4 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 3.6: Dx.update(laugh=True, roar=0.0)
        if q > 9.6: sc.henhat = 3 - int(clamp((q - 9.6) / 1.4) * 3)

ANIMALS = [("cow", "MOO!", BROWN, 1.4, 4.4), ("pig", "OINK!", PINK, 5.4, 8.4), ("duck", "QUACK!", ORANGE, 9.4, 13.4)]
@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); Dx = sc.A["dex"]; Dx.update(x=1650); hens_bg(sc)
    def f(img, d):
        for (kind, word, col, a0, a1) in ANIMALS:
            if a0 - 1.0 < u < a1:
                k = max(0.05, pop(u - a0 + 1.0, 0.35)); mo = 0.8 * abs(math.sin((u - a0) * 6)) if u > a0 else 0.0
                FM.animal(d, kind, 1120, FL + 10, 0.75 * k, mo, t)
            if a0 < u < a1: B.big_text(d, (W / 2, 160), word, 160, col, pop(u - a0, 0.3) * (1 + 0.06 * abs(math.sin(u * 8))))
    sc.mid.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, MINT, y=300))
    for nm in ("kid", "papa", "dex"):
        a_ = sc.A[nm]
        for (kind, word, col, a0, a1) in ANIMALS:
            if a0 < u < a1: a_.update(arm=150 + 20 * math.sin(u * 8), arm_l=-150, mouth=0.8 * abs(math.sin(u * 6)), feet=hop(u, 5, 20))
    if u > 12.6: sc.A["kid"].update(laugh=True)

# ---------------- which hay bale is Froggy? ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; Dx = sc.A["dex"]
    sc.A["papa"].update(x=560, look=(40, 20)); Dx.update(x=1790, look=(-30, 20)); sc.A["kid"].update(x=230, look=(40, 20))
    wig = 10.4 < u < 11.0
    def bales(img, d):
        for i, x in enumerate(FRX):
            AP.hay_bale(d, x + (8 * math.sin(u * 40) if (wig and i == 0) else 0), FL + 10)
    sc.mid.append(bales)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (FRX[1], FL - 100), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=FRX[1], feet=FL - 170 - 90 * math.sin(math.pi * clamp((u - 11.6) / 0.5)), z=6, noshadow=True)
        sc.word("ACHOO!", FRX[1], 470, 110, GREEN, u - 11.6)
        sc.over.append(lambda img, d: AP.hay_burst(d, FRX[1], FL - 260, clamp((u - 11.6) / 1.2), 22))
        if u > 12.6: sc.over.append(lambda img, d: AP.hay_hair(d, FRX[1], FL - 320 + (90 * math.sin(math.pi * clamp((u - 11.6) / 0.5)) if u < 12.1 else 0), 0.5, 8, t))
    if 4.0 < u < 7.0: sc.word("RUSTLE, RUSTLE!", 1120, 300, 100, BROWN, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Which one is Froggy?", 110, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, FRX[i], FL - 260, 90, [RED, BLUE, ORANGE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, 30))
    if wig: sc.word("WIGGLE?", FRX[0], 600, 90, PINK, u - 10.4)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: wash the piggy -> MUDDY PAPA (hook) ----------------
def pig_x(u):
    if u < POUR_U: return MUDX + 260
    if u < GROW_U: return MUDX + 260 - 200 * ease((u - POUR_U) / (GROW_U - POUR_U))
    if u < BURST_U: return MUDX + 60 + 170 * math.sin((u - GROW_U) * 2.4)
    return MUDX + 200
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Dx = sc.A["dex"]
    badge_ui(sc, 3, "WASH THE PIGGY!", PINK, None if u < 20.0 else False)
    Kd.update(x=220, look=(30, -10)); sc.A["frog"].update(x=400); Dx.update(x=1740)
    sc.back.append(lambda img, d: mud_puddle(d, MUDX, FL + 20, 1.0))
    px_ = pig_x(u); pface = -1 if (u < GROW_U or math.cos((u - GROW_U) * 2.4) < 0) else 1
    inmud = u > POUR_U + 0.5
    sc.mid.append(lambda img, d: piggy(d, px_, FL + 10 - (60 * math.sin(math.pi * clamp((u - POUR_U) / 0.6)) if POUR_U < u < POUR_U + 0.6 else 0), 0.75, t, pface, 1.0 if GROW_U < u < BURST_U else 0.0, 1.0 if inmud else 0.0, u > BURST_U))
    hy = B.head_y(PS, FL)
    if u < GROW_U:
        P.update(x=820, arm=150, arm_l=-60, look=(40, 30), laugh=u < POUR_U)
        if u > POUR_U:
            sc.word("SPLAT!", MUDX + 120, 470, 110, BROWN, u - POUR_U)
            sc.over.append(lambda img, d: mud_drops(d, MUDX + 60, FL - 60, clamp((u - POUR_U) / 1.2), 12))
            Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
    elif u < BURST_U:
        q = u - GROW_U
        P.update(x=840 + 160 * math.sin(q * 2.4 - 0.6), arm=170, arm_l=-170, brows=1, mouth=0.8, tilt=14 * math.sin(q * 7), run=1.0)
        if q > 0.4: sc.word("SLIP! SLIDE!", 1200, 260, 120, BLUE, q - 0.4)
    elif u < OFF_U:
        q = u - BURST_U
        P.update(x=MUDX - 60, feet=FL + 30, arm=150, arm_l=-150, z=6); sc.mud = 1.0
        if q < 0.9: sc.word("SPLOOSH!", 960, 220, 170, BROWN, q); sc.shake = 12 * (1 - q / 0.9); sc.flash = 0.4 * (1 - q / 0.3) if q < 0.3 else 0.0
        if q < 1.4: sc.over.append(lambda img, d: mud_drops(d, MUDX - 60, FL - 200, q, 16))
        if 1.4 < q < 4.4 and not sc.hook: sc.word("MUDDY PAPA!", 1300, 250, 130, BROWN, q - 1.4)
        if q > 2.0: cheer(sc, "kid", u) if u < 11.6 else Kd.update(arm=150, arm_l=-150, laugh=True)
        if u > TUL3_U - 1.4:
            if u < TUL3_U - 0.4: Dx.update(x=1740 - (1740 - (MUDX + 340)) * ease(clamp((u - TUL3_U + 1.4) / 1.0)), run=1.0, z=7)
            elif u < TUL3_U:
                fx, fy = arc((MUDX + 340, FL), (MUDX + 210, FL - 150), (u - TUL3_U + 0.4) / 0.4, 160); Dx.update(x=fx, feet=fy, z=7, noshadow=True, arm=170, arm_l=-170)
            else: Dx.update(x=MUDX + 210, feet=FL - 150, arm=150, arm_l=-60, laugh=True, z=7, noshadow=True)
            if u > TUL3_U:
                sc.over.append(lambda img, d: (water_can(d, MUDX + 110, 540, 1.0, -0.7), spray(d, MUDX + 30, 520, math.pi + 0.6, t, 300, 16)))
                sc.word("SPLASH, SPLASH!", 760, 220, 100, BLUE, u - TUL3_U)
                sc.mud = 1.0 - 0.7 * clamp((u - TUL3_U) / (OFF_U - TUL3_U))
    else:
        q = u - OFF_U; sc.mudspots = True
        P.update(x=MUDX - 60, arm=150, arm_l=-150, laugh=q > 1.6)
        dex_at(sc, MUDX + 340, FL, arm=170, arm_l=-60, laugh=True)
        if 3.4 < q < 6.4: sc.word("MUD SPOTS!", 1150, 250, 110, BROWN, q - 3.4)
        if q > 3.8: cheer(sc, "kid", u)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]; sc.mudspots = True; hens_bg(sc)
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 300))

# ---------------- TRY 4: the tractor -> HAY PAPA ----------------
def trac_x(u):
    if u < FAN_U: return 620
    if u < BLOW_U: return 620 + 60 * (u - FAN_U)
    if u < WRAP_U: return 764 + 420 * ease((u - BLOW_U) / (WRAP_U - BLOW_U)) * 1.0
    return 1184
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Dx = sc.A["dex"]
    badge_ui(sc, 4, "TRACTOR TIME!", RED, None if u < 18.0 else False)
    Kd.update(x=200); sc.A["frog"].update(x=330); Dx.update(x=1780, look=(-30, 0))
    tx = trac_x(u); moving = FAN_U < u < WRAP_U
    hs = 1.0 + (0.06 * math.sin(u * 30) * max(0, 1 - (u - WRAP_U) / 1.0) if u > WRAP_U else 0)
    sc.back.append(lambda img, d: AP.haystack(d, HAYX, FL + 10, 1.5 * hs))
    sc.under.append(lambda img, d: tractor(d, tx, FL + 10, 1.0, t, -t * 6 if moving else 0.0, u > FAN_U and u < WRAP_U + 2, "back"))
    sc.mid.append(lambda img, d: tractor(d, tx, FL + 10, 1.0, t, -t * 6 if moving else 0.0, False, "front"))
    if u < WRAP_U:
        sx_ = tx + 120 + (6 * math.sin(u * 40) if moving else 0)
        if u < FAN_U: P.update(x=640, arm=150, arm_l=-40, laugh=True)
        else: P.update(x=sx_, feet=FL - 110, arm=95, arm_l=-95, look=(-40, 0), mirror=False, z=0, laugh=u < BLOW_U, brows=1 if u > BLOW_U else 0, mouth=0.9 if u > BLOW_U else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        if FAN_U < u < FAN_U + 1.6: sc.word("VROOM!", 960, 300, 120, RED, u - FAN_U)
        if u > BLOW_U: Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
        if u > BLOW_U + 1.0: sc.over.append(lambda img, d: TY.ST.whoosh_lines(d, tx + 280, FL - 180, -1, 3, 120))
    elif u < WRAP_U + 0.8:
        q = (u - WRAP_U) / 0.8; fx, fy = arc((tx + 120, FL - 110), (HAYX, FL - 380), q, 380)
        P.update(x=fx, feet=fy, rot=-200 * q, arm=170, arm_l=-170, mouth=1.0, brows=1, noshadow=True, z=6)
        sc.word("BUMP!", tx, 420, 140, ORANGE, u - WRAP_U); sc.shake = 10 * (1 - q)
    elif u < OUT_U:
        q = u - WRAP_U - 0.8
        sc.actor("papa", "custom", HAYX, FL - 420, 1.0, z=6, draw=lambda img, d: hay_legs(d, HAYX, FL - 420, t))
        if q < 1.0: sc.over.append(lambda img, d: AP.hay_burst(d, HAYX, FL - 600, q, 30))
        if 2.0 < q < 5.0: sc.word("WIGGLE, WIGGLE!", 1200, 260, 100, ORANGE, q - 2.0)
        if q > 1.0: cheer(sc, "kid", u) if q < 4.0 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 3.0: Dx.update(laugh=True, x=1780)
    else:
        q = u - OUT_U; sc.hayhair = True
        P.update(x=HAYX - 60, feet=FL if q > 0.5 else FL - 200 * math.sin(math.pi * q / 0.5), arm=150 + 20 * math.sin(q * 4), arm_l=-150, laugh=q > 1.0, mirror=True, z=6)
        if q < 1.2: sc.over.append(lambda img, d: AP.hay_burst(d, HAYX, FL - 300, q, 30, 7)); sc.word("POP!", HAYX, 300, 140, ORANGE, q)
        if 1.6 < q < 4.4: sc.word("HAY PAPA!", 1100, 250, 120, ORANGE, q - 1.6)
        Kd.update(laugh=True, arm=170, arm_l=-170); Dx.update(laugh=True, roar=1.0 if 2.0 < q < 3.0 else 0.0)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); hens_bg(sc); sc.hayhair = True
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760, feet=FL)
    sc.A["dex"].update(look=(-10, 20), brows=2, x=1600)
    sc.A["kid"].update(brows=2, look=(20, 10), x=440, arm=120, arm_l=-30); sc.A["frog"].update(x=230)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); Dx = sc.A["dex"]; P = sc.A["papa"]; Kd = sc.A["kid"]; hens_bg(sc)
    Dx.update(x=1450, arm=150, arm_l=-40, look=(-10, 10)); P.update(x=700, look=(30, 10)); Kd.update(x=300)
    def steps(img, d):
        if u > 10.6: return
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 96 + k * 82; kk = pop(u - st, 0.3)
            d.rounded_rectangle([30, y - 36, 30 + 640 * kk, y + 36], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (78, y), str(k + 1), 54, ORANGE, kk); B.big_text(d, (350, y), lab, 40, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(608, y), (625, y + 18 * c), (653, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    if 1.0 < u < 3.6:
        sc.mid.append(lambda img, d: hen(d, 1620, FL + 10, 0.9, t, 0.0, -1)); Dx.update(arm=95, laugh=True)
        sc.over.append(lambda img, d: heart(d, 1620, 700 - 40 * ((u * 1.2) % 1), 26))
    elif 3.6 <= u < 5.4: Dx.update(x=1450 + 60 * (u - 3.6), run=0.3); sc.word("S-L-O-W...", 1300, 400, 90, MINT, u - 3.6)
    elif 5.4 <= u < 7.4:
        sc.mid.append(lambda img, d: goat(d, 1700, FL + 10, 1.0, t, -1, 1.0)); Dx.update(arm=95)
        sc.over.append(lambda img, d: feed_bucket(d, 1560, FL - 140, 0.6)); sc.word("YUM!", 1680, 520, 90, GREEN, u - 5.4)
    elif 7.4 <= u < 10.6: Dx.update(laugh=True, arm=170, arm_l=-170)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: Dx.update(laugh=True, roar=0.0, feet=hop(u, 6, 30))

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; hens_bg(sc, 3)
    L = K.line_at(L2, t); n = sum(1 for x in GL_T if t >= x)
    sc.mid.append(lambda img, d: egg_basket(d, 1180, FL + 10, min(5, n // 2), 1.2))
    for nm, x in (("kid", 300), ("papa", 640)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["dex"].update(x=1550, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, run=0.4, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20)
    sc.A["frog"].update(x=470, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(GL_T):
        if ht < t < ht + 0.9:
            x = 960 - 405 + k * 90
            sc.word(str(k + 1), 1180, 520, 100, [RED, BLUE, YEL, GREEN, PURP][k % 5], t - ht)
            sc.over.append(lambda img, d, x=x, q=t - ht: egg(d, 1180, 760 - 300 * pop(q, 0.4), 30))
    def ui(img, d):
        for k in range(10):
            x = W / 2 - 405 + k * 90
            d.ellipse([x - 34, 60, x + 34, 128], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: egg(d, x, 94, 22)
    sc.ui.append(ui)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy rides the piglet away ----------------
TRB = 1150
def bk_x(u): return TRB + (0 if u < ROLLC_U else 70 * (u - ROLLC_U) ** 2 + 90 * (u - ROLLC_U))
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; Dx = sc.A["dex"]; hens_bg(sc, 3)
    Dx.update(x=1750); x = bk_x(u); run = u > ROLLC_U
    if u < 2.0: cheer(sc, "kid", u)
    elif HOPC_U <= u < HOPC_U + 0.9:
        fx, fy = arc((FX, FL + 5), (x, FL - 170), (u - HOPC_U) / 0.9, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    if x < W + 300:
        sc.mid.append(lambda img, d: piggy(d, x, FL + 10, 0.75, t, 1, 1.0 if run else 0.0))
        if u > HOPC_U + 0.9: F.update(x=x - 10, feet=FL - 150 - (8 * abs(math.sin(t * 14)) if run else 0), z=7, noshadow=True, s=0.42)
        if run: sc.over.append(lambda img, d: TY.ST.whoosh_lines(d, x - 160, FL - 80, 1, 2, 100))
    else: F.update(nodraw=True)
    if ROLLC_U < u < ROLLC_U + 1.4: sc.word("OINK! OINK!", 1300, 300, 120, PINK, u - ROLLC_U)
    if u > 5.4: P.update(arm=170, arm_l=-60, look=(40, -10), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -10), laugh=False)
    if 11.6 < u < 14.0: Dx.update(run=1.0, laugh=True)
    if u > 14.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=520 + 1500 * ease(clamp((u - 15.4) / 2.0)))
        Dx.update(x=1750 + 400 * ease(clamp((u - 14.4) / 1.0)), run=1.0, mirror=False)

# ---------------- chase across the farm ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_bk(u):
    x = WX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=95 + 10 * math.sin(u * 4), arm_l=-95 - 10 * math.sin(u * 4), brows=1, look=(30, -20), tilt=10 + 3 * math.sin(u * 4), run=1.0); p.update(kw)
    return sc.actor("papa", "papa", PXC + 30 * math.sin(u * 1.3), FL - abs(math.sin(u * 5)) * 14, PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=95 + 10 * math.sin(u * 4 + 1), arm_l=-95 - 10 * math.sin(u * 4 + 1), look=(30, -20), tilt=10, run=1.0); k.update(kw)
    return sc.actor("kid", "kid", KXC + 30 * math.sin(u * 1.3 + 1), FL - abs(math.sin(u * 5 + 1)) * 14, KS, **k)
def frog_pig(sc, x, t, stop=0.0):
    sc.mid.append(lambda img, d: piggy(d, x, FL + 10, 0.75, t, 1, 1.0 - stop))
    if stop < 0.5: sc.over.append(lambda img, d: TY.ST.whoosh_lines(d, x - 160, FL - 80, 1, 2, 100))
    return sc.actor("frog", "frog", x - 10, FL - 150 - 8 * abs(math.sin(t * 14)) * (1 - stop), 0.42, z=7, noshadow=True)
def laundry(d, x, t):
    for px_ in (x - 420, x + 420):
        d.rectangle([px_ - 12, 380, px_ + 12, FL], fill=(150, 100, 60), outline=OUTL, width=5)
    pts = [(x - 420, 400), (x, 470), (x + 420, 400)]; d.line(pts, fill=OUTL, width=5)
    items = [(-300, (255, 120, 150), "sheet"), (-120, (110, 190, 250), "shirt"), (60, YEL, "sock"), (220, (150, 220, 150), "sheet")]
    for (dx, col, kind) in items:
        cx = x + dx; cy = 400 + 70 * (1 - abs(dx) / 420) + 6 * math.sin(t * 3 + dx)
        if kind == "sheet": d.rectangle([cx - 80, cy, cx + 80, cy + 220], fill=col, outline=OUTL, width=5)
        elif kind == "shirt": d.polygon([(cx - 70, cy), (cx + 70, cy), (cx + 100, cy + 50), (cx + 60, cy + 70), (cx + 60, cy + 180), (cx - 60, cy + 180), (cx - 60, cy + 70), (cx - 100, cy + 50)], fill=col, outline=OUTL)
        else: d.polygon([(cx - 20, cy), (cx + 20, cy), (cx + 20, cy + 100), (cx + 60, cy + 120), (cx + 50, cy + 150), (cx - 20, cy + 140)], fill=col, outline=OUTL)
        d.rectangle([cx - 6, cy - 14, cx + 6, cy + 10], fill=(200, 150, 90), outline=OUTL, width=2)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    sx = chase_bk(u); frog_pig(sc, sx, t)
    P = papa_runner(sc, u); Kd = kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(POOL_U); bu = POOL_U + PAPA_LAG
    if -600 < xb < W + 600: sc.back.append(lambda img, d: (d.ellipse([xb - 230, FL - 20, xb + 230, FL + 50], fill=WATER, outline=OUTL, width=5), d.ellipse([xb - 160, FL - 6, xb + 120, FL + 26], fill=(170, 225, 255))))
    if bu - 0.3 < u < bu + 0.9:
        q = (u - bu + 0.3) / 1.2; P.update(feet=FL - 300 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True); sc.word("HOP!", PXC, 200, 120, MINT, u - bu + 0.3)
    kq = u - bu - 0.95
    if 0 < kq < 1.2: Kd.update(feet=FL - 280 * math.sin(math.pi * kq / 1.2), noshadow=True)
    xg = at(BR_U); gu = BR_U + PAPA_LAG
    if -700 < xg < W + 700: sc.mid.append(lambda img, d: laundry(d, xg, t))
    if gu - 0.5 < u < gu + 0.6:
        P.update(feet=FL + 50, tilt=32, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 230, 120, RED, u - gu + 0.5)
    kd = u - gu - 0.95
    if -0.5 < kd < 0.6: Kd.update(feet=FL + 30, tilt=30)
    xw = at(SPR_U); tu = SPR_U + PAPA_LAG
    if -600 < xw < W + 600: sc.back.append(lambda img, d: mud_puddle(d, xw, FL + 20, 1.0))
    if tu - 0.2 < u < tu + 1.6:
        P.update(tilt=-20 * math.sin((u - tu) * 6), arm=170, arm_l=-170, mouth=0.9, feet=FL - 10)
        if u < tu + 1.4: sc.word("SLIDE!", PXC + 200, 240, 120, BROWN, u - tu + 0.2)
    if u > tu + 0.3: sc.mudspots = True
    xs = at(MAIL_U); su = MAIL_U + PAPA_LAG
    if -500 < xs < W + 500:
        hat = u < su + 0.3; sc.mid.append(lambda img, d: AP.scarecrow(d, xs + 60, FL + 10, hat, t))
    if su < u < su + 1.2:
        P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("BONK!", PXC + 100, 260, 120, ORANGE, u - su)
        if u - su < 0.6: sc.over.append(lambda img, d: ST.dizzy(d, PXC, B.head_y(PS, FL) - 200, t, 90, 4))
    if u > su + 0.3: sc.strawhat = True
    dxx = PXC + 330 + 20 * math.sin(u * 2); dkw = dict(run=1.0, mirror=False, z=3)
    if 39.4 < u < 41.4:
        dkw.update(roar=1.0, run=0.0, z=7)
        if u < 41.0: sc.word("TINY ROAR!", 1250, 250, 100, ORANGE, u - 39.4)
    if 40.4 < u < 42.4: sc.word("OINK?!", sx, 560, 90, PINK, u - 40.4)
    if u > 41.4: dkw.update(laugh=True)
    dex_at(sc, dxx, FL - abs(math.sin(u * 9)) * 20, **dkw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: TY.ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT PIGGY!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    sx = min(chase_bk(min(u + 2.0, 44.0)), WX + 300); frog_pig(sc, sx, t)
    papa_runner(sc, u); kid_runner(sc, u); sc.strawhat = True; sc.mudspots = True
    dex_at(sc, PXC + 330, FL, run=1.0, mirror=False, z=3)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        FM.animal(d, ["cow", "pig", "duck"][i], cx, cy + 110 * s, 0.42 * s)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "Which animal says OINK?", 86, PINK, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Cow"), ("B", "Pig"), ("C", "Duck")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "The PIG! OINK!", 110, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "pen"
    if u < GRAB_U: bx = 600 + 500 * u / GRAB_U
    elif u < STOP_U: q = (u - GRAB_U) / (STOP_U - GRAB_U); bx = 1100 + (POOLX - 420 - 1100) * (1 - (1 - q) ** 2)
    else: bx = POOLX - 420
    spl = clamp((u - STOP_U - 0.9) / 0.6) * (1 - clamp((u - STOP_U - 1.6) / 0.6))
    sc.under.append(lambda img, d: trough(d, POOLX, FL + 10, 1.0, spl))
    stop = clamp((u - GRAB_U) / (STOP_U - GRAB_U))
    sc.mid.append(lambda img, d: piggy(d, bx, FL + 10, 0.75, t, 1, 1.0 - stop, 0.0, u > STOP_U + 1.0))
    top = (bx - 10, FL - 150)
    if u < STOP_U + 0.3: sc.actor("frog", "frog", top[0], top[1], 0.42, z=7, noshadow=True)
    else:
        q = u - STOP_U - 0.3; fx, fy = arc(top, (POOLX, FL - 110), clamp(q / 0.6), 260)
        sc.actor("frog", "frog", fx, fy if q < 0.6 else FL - 110 - 30 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.42 if q < 0.6 else 0.45, z=6, noshadow=True)
        if 0.6 < q < 1.8: sc.word("SPLASH!", POOLX, 300, 120, BLUE, q - 0.6)
        if 1.8 < q < 3.8: sc.word("BATH TIME!", 960, 300, 100, GREEN, q - 1.8)
    if u < GRAB_U: dex_at(sc, 200 + (bx - 420) * ease(u / GRAB_U), FL - 20 * abs(math.sin(u * 16)), mirror=False, run=1.0, z=7, roar=1.0 if u > GRAB_U - 0.4 else 0.0)
    else: dex_at(sc, bx - 260, FL, mirror=False, arm=95 if u < STOP_U else 150, arm_l=-95 if u < STOP_U else -150, laugh=u > STOP_U + 1.0, z=7)
    if GRAB_U < u < GRAB_U + 1.4: sc.word("GENTLE, PIGGY!", 1100, 380, 90, MINT, u - GRAB_U)
    if STOP_U + 1.0 < u: sc.over.append(lambda img, d: heart(d, bx + 60, FL - 260 - 20 * math.sin(u * 3), 24))
    px = -300 + 860 * clamp((u - 7.0) / 2.0); kx = -500 + 760 * clamp((u - 7.4) / 2.0)
    sc.actor("papa", "papa", px, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -10), run=1.0 if u < 9.0 else 0.0)
    sc.actor("kid", "kid", kx, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=3, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -20), run=1.0 if u < 9.4 else 0.0)
    sc.strawhat = u < 11.0; sc.mudspots = u < 11.0
    sc.actor("star", "star", 1200 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 1000 + 90 * k, 600 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "GO, DEX, GO!", u + 0.6, MINT, y=300))

@v
def V_final(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Dx = sc.A["dex"]; hens_bg(sc, 3)
    P.update(x=560); Kd.update(x=260); Dx.update(x=1640); sc.A["frog"].update(x=420)
    def animals(img, d):
        goat(d, 1000, FL + 10, 0.95, t, -1, 1.0 if u < SHINE_U else 0.0)
        piggy(d, 1300, FL + 10, 0.65, t, -1, 0.0, 0.0, True)
        egg_basket(d, 820, FL + 10, min(5, int(u / 1.4)), 0.9)
    sc.mid.append(animals)
    if u < SHINE_U:
        for nm in ("kid", "papa", "dex"): sc.A[nm].update(arm=95 + 30 * math.sin(u * 4 + len(nm)), arm_l=-60, look=(30, 20) if nm != "dex" else (-30, 20))
        if 1.0 < u < 3.0: sc.word("GENTLE...", 1000, 330, 100, MINT, u - 1.0)
        if 3.4 < u < 5.4: sc.word("SLOW...", 1300, 330, 100, BLUE, u - 3.4)
        if 5.8 < u < 8.2: sc.word("A LITTLE!", 1100, 330, 100, ORANGE, u - 5.8)
    else:
        q = u - SHINE_U
        if q < 1.0: sc.word("HAPPY FARM!", 1100, 300, 140, ORANGE, q)
        for nm in ("kid", "papa"): cheer(sc, nm, u)
        Dx.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 5, 30))
        if q > 3.8: sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 180, "TA-DA!", 160, pop(q - 3.8, 0.3)))
        sc.over.append(lambda img, d: [heart(d, 900 + 160 * k, 560 - 40 * ((u * 1.2 + k * 0.3) % 2), 26) for k in range(4)])
        sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, q * 0.6, 40, seed=3))

@v
def V_dance(sc):
    u, t = sc.u, sc.t; cast(sc); hens_bg(sc, 3)
    for i, (nm, x) in enumerate((("kid", 300), ("papa", 700), ("dex", 1600))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st], feet=FL - (24 if st % 2 else 0))
    rr = (u % 4.0) < 0.8 and u > 3.9
    if rr: sc.A["dex"].update(roar=1.0, laugh=False)
    sc.A["frog"].update(x=880, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.mid.append(lambda img, d: piggy(d, 1220, FL + 10, 0.6, t, -1, 0.6))
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "DINO STOMP!", u + 0.4, MINT, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word("STOMP! STOMP!", 1300, 230, 110, ORANGE, u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc); hens_bg(sc, 3)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 300), ("papa", 700)):
        sc.A[nm].update(x=x + 60 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["dex"].update(x=1600 + 60 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 50, arm=150 + 25 * sw, arm_l=-150, laugh=True, run=0.5)
    sc.A["frog"].update(x=900, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.mid.append(lambda img, d: (piggy(d, 1220, FL + 10 - abs(math.sin(ph * math.pi)) * 30, 0.6, t, -1, 0.0), goat(d, 1880, FL + 10, 0.6, t, -1, 0.0, abs(math.sin(ph * math.pi + 1)) * 30)))
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "FARM PARTY!", u + 0.4, ORANGE, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); hens_bg(sc, 3)
    sc.A["papa"].update(x=660); sc.A["kid"].update(x=300); sc.A["frog"].update(x=880)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["dex"].update(x=1600, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Dex will be back! TINY ROAR!", 70, MINT, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["dex"].update(roar=1.0, laugh=False)

# ---------------- render ----------------
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = TL[beat] + u
    sc.bg = "yard"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.goats = False; sc.henhat = 0; sc.mud = 0.0; sc.mudspots = False; sc.hayhair = False; sc.strawhat = False
    V[beat](sc)
    if sc.bg == "yard": img = YARD.copy()
    elif sc.bg == "pen": img = PEN.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and a["feet"] <= FL + 40 and not a.get("nodraw") and not a.get("noshadow") and a["kind"] != "custom":
            ST.shadow(d, a, FL + 4, (90, 150, 70))
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.mud > 0: mud_masked(img, a, t, sc.mud); d = ImageDraw.Draw(img)
            if sc.mudspots: mud_spots(d, a)
            if sc.goats: goat_pile(d, a, t)
            if sc.henhat: hen_hat(d, a, t, sc.henhat)
            if sc.hayhair: AP.hay_hair(d, a["x"], B.head_y(a["s"], a["feet"]) - 150 * a["s"], 1.3, 16, t)
            if sc.strawhat: straw_hat_on(d, a)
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
                if who == "papa" and (sc.henhat or sc.goats): hy -= 330
                elif who == "papa" and (sc.strawhat or sc.hayhair or sc.mud): hy -= 90
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 1060, 600
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "MUDDY PAPA!", BROWN, rw_txt="Earlier that morning...")
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- covers ----------------
_stick = TY._stick
def _yard_bg(cx, cy, blur=3):
    img = YARD.copy().filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 225, 150), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=140)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """MUDDY PAPA?! - Papa sitting in the mud puddle, all brown with big eyes, the muddy piggy, Dex laughing."""
    img = _yard_bg(1000, 560); d = ImageDraw.Draw(img)
    mud_puddle(d, 960, 1060, 1.7)
    L = mud_layer(B.char_layer("papa", 0.95, arm=170, arm_l=-170, mouth=1.0, brows=1, mirror=True))
    _stick(img, L, 900, 1170, 14); d = ImageDraw.Draw(img)
    mud_coat(d, dict(x=900, feet=1170, s=0.95), 0.4, 1.0); mud_drops(d, 900, 520, 0.45, 18)
    piggy(d, 1380, 1060, 1.1, 0.3, -1, 0.0, 1.0)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.dex_sticker(img, 0.5, 1730, 1080, 14, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["MUDDY", "PAPA?!"], 330, 30, [190, 190], [(255, 255, 255), BROWN])
    B.bubble(d, 1640, 90, "SPLOOSH!", BROWN, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """WHO'S THAT?! - Dex bursting out of the giant spotted egg, shell bits flying, everyone shocked."""
    img = _yard_bg(1000, 520); d = ImageDraw.Draw(img)
    big_egg(d, 1000, 1100, 1.5, 1.0, 0.0, True)
    shell_bits(d, 1000, 820, 0.62, 16, 3)
    S.dex_sticker(img, 0.62, 1000, 860, 14, t=0.2, roar=1.0); d = ImageDraw.Draw(img)
    hen(d, 1330, 1060, 0.9, 0.3, 1.0, -1)
    _stick(img, B.char_layer("papa", 0.95, mouth=1.0, brows=1, arm=170, arm_l=-60, mirror=True), 380, 1180, 14); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mouth=1.0, brows=1, arm=170, arm_l=-170), 1640, 1120, 12, rot=-6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BABY", "DINO?!"], 330, 30, [190, 190], [(255, 255, 255), MINT])
    B.bubble(d, 1700, 90, "TINY ROAR!", ORANGE, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """CHICKEN PAPA?! - three hens stacked on Papa's head, feathers everywhere, Dex and Barsy laughing."""
    img = _yard_bg(960, 540); d = ImageDraw.Draw(img)
    coop(d, 1500, 1060)
    _stick(img, B.char_layer("papa", 0.95, mouth=1.0, brows=1, arm=170, arm_l=-170), 820, 1240, 14); d = ImageDraw.Draw(img)
    a_ = dict(x=820, feet=1240, s=0.95)
    hen_hat(d, a_, 0.3, 3); feathers(d, 820, 420, 0.3, 14, 420, 6)
    S.dex_sticker(img, 0.5, 1720, 1080, 14, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["CHICKEN", "PAPA?!"], 330, 30, [170, 190], [(255, 255, 255), ORANGE])
    B.bubble(d, 1680, 90, "CLUCK!", RED, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_b(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_farm_mix_up", (W, H))
