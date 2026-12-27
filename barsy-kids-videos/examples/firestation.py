"""Papa's Fire Station Mix-Up! - 16:9 story cartoon, ~8 min (2026-12-26, third long video of the day: Sunny the Duckling
helps at the town fire station OPEN HOUSE (no real fire anywhere), Ellie the Elephant comes back at the end).
Setting: TOWN a red-brick FIRE STATION on open-house day (big open garage with a shiny red fire truck and its ladder, a
brass slide pole by the side door, a rack of helmets, a yellow hydrant, a hose reel cart, a kitty on the roof), a
scrolling MAIN STREET (shops with awnings) for the chase.
Story: open house! PLAN boots / helmet / hose / ladder = FIREFIGHTER! -> "Quack-quack!" Sunny is here too -> SONG 1
"Shiny Truck So Red" -> count 5 helmets -> TRY 1 Papa jumps into the giant boots and sinks = BOOTS PAPA (Sunny's splash
pops him out like a cork) -> TRY 2 the slide pole spins him round and round = POLE PAPA -> call & response WEE-OO!
SPRAY! RESCUE! -> which helmet is Froggy under? -> TRY 3 the hose at full blast lifts Papa into the sky = ROCKET PAPA
(hook), the kid turns it off, Sunny's SPLISH-SPLASH catches him -> sub BONK -> TRY 4 the truck ladder goes up too far =
LADDER PAPA (the roof kitty sits on his head) -> sad -> Sunny: SAFETY first / ASK a firefighter / ONE step / TOGETHER ->
SONG 2 "Ten Red Buckets" -> TWIST Froggy rides the hose reel cart onto Main Street -> CHASE (cones HOP, open-house banner
DUCK, puddle SLIDE, boxes = BOX PAPA) -> QUIZ "What color is a fire truck?" -> Sunny's splash stops the cart -> junior
firefighter badges TA-DA, Ellie sprays a rainbow -> siren dance -> reprise party -> outro.
Hook (first 5 s): ROCKET PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
TRUCK = (220, 45, 45)
CHROME = (205, 210, 222)
BOOT = (250, 200, 40)

W, H = 1920, 1080
FL = 950
PX, PS = 760, 0.74
BX, KS = 180, 0.62
FX, FS = 330, 0.5
UX, US = 1560, 0.42            # Sunny
ES = 0.5                       # Ellie
POLEX = 440
HYX = 520                      # hydrant
RCX = 1300                     # hose reel cart
GX0, GX1 = 1000, 1800          # garage bay
LPV = (1100, 545)              # ladder pivot on the truck
HANG = 533
SHADOW = (150, 150, 160)

mel = S.mel
SONG1 = [
    mel("Shi ~ny truck so big and red,", "C5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Hel ~met on my lit ~tle head!", "F5 F5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Wee ~oo, wee ~oo, here we go,", "E5 C5 E5 C5 G5 G5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Hold the hose and watch it flow!", "A5 G5 F5 E5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Sun ~ny splash ~es, one, two, three,", "E5 G5 A5 C6 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Help ~ers brave as brave can be!", "F5 A5 G5 F5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Climb the lad ~der, ring the bell,", "C6 C6 B5 A5 G5 A5 B5", ".5 .5 .5 .5 1 1 4"),
    mel("Ding, ding, ding, and all is well!", "C6 C6 C6 G5 E5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, buck ~ets in a line,", "G4 G4 B4 D5 E5 D5 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, wa ~ter, splash and shine!", "C5 C5 E5 G5 F#5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, hand them one by one,", "B4 B4 D5 G5 F#5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Sun ~ny says it's lots of fun!", "E5 G5 F#5 E5 D5 C5 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, we pass and cheer,", "G4 B4 D5 G5 A5 G5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, the help is here!", "E5 D5 C5 B4 C5 D5 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Ten red buck ~ets, count a ~gain,", "B4 D5 G5 G5 F#5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Count ~ing with my fire ~truck friends!", "C5 E5 D5 B4 A4 B4 G4", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Fire ~fight ~er fun with Sun ~ny!", "C6 B5 A5 G5 E5 D5 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 114, 108, 120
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
TURN3, FULL3, TOP3, OFF3, STOMP3, CATCH3 = 1.6, 3.4, 4.6, 8.0, 8.2, 9.0       # try3 (hose)
HOOK_BEAT, HOOK_U = "try3", 5.2
HOOK_WORD, HOOK_COL, HOOK_CX, HOOK_CY, HOOK_RW = "ROCKET PAPA!", BLUE, 900, 420, "Earlier that morning..."
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Papa, a fire truck!"), ("open", 3.6, "papa", "It's open house day!"), ("open", 6.4, "kid", "Wee-oo! Wee-oo!"),
    ("open", 9.0, "papa", "Easy! Watch me!"),
    ("plan", 0.6, "papa", "Boots, helmet, hose..."), ("plan", 4.4, "kid", "...and the big ladder!"), ("plan", 8.4, "star", "A firefighter!"),
    ("meet", 0.6, "kid", "Who's that?"), ("meet", 3.0, "sunny", "Quack-quack... SPLISH-SPLASH!"), ("meet", 6.2, "kid", "Sunny! You came!"),
    ("meet", 9.0, "sunny", "I love fire trucks!"), ("meet", 11.6, "papa", "Let's be firefighters!"), ("meet", 14.4, "sunny", "Splash-tastic!"),
    ("count", 0.6, "sunny", "Let's count helmets!"), ("count", 9.0, "kid", "FIVE helmets!"),
    ("try1", 0.6, "papa", "First, the boots!"), ("try1", 2.2, "papa", "Jump in!"), ("try1", 5.0, "kid", "Papa, they're too big!"),
    ("try1", 8.0, "sunny", "A BOOTS PAPA!"), ("try1", 10.6, "frog", "Ribbit! Peek-a-boo!"), ("try1", 12.8, "sunny", "I'll pop you out!"),
    ("try1", 17.6, "papa", "Pop goes Papa!"),
    ("try2", 0.4, "papa", "Now, the pole!"), ("try2", 2.4, "papa", "Here I come!"), ("try2", 5.0, "kid", "Round and round!"),
    ("try2", 8.4, "sunny", "A POLE PAPA!"), ("try2", 11.0, "frog", "Ribbit! My turn!"), ("try2", 15.0, "papa", "So dizzy!"),
    ("callresp", 0.6, "sunny", "Say it with us!"), ("callresp", 4.6, "sunny", "Now SPRAY!"), ("callresp", 8.6, "kid", "And... RESCUE!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "sunny", "Under a helmet!"), ("froggy", 7.0, "sunny", "Which helmet is Froggy?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Surprise!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.2, "papa", "Now, the hose!"), ("try3", 1.8, "papa", "Turn it on!"), ("try3", 5.0, "kid", "Papa is flying!"),
    ("try3", 6.4, "kid", "I'll turn it off!"), ("try3", 8.2, "sunny", "Quack-quack... SPLISH-SPLASH!"), ("try3", 12.4, "kid", "What a catch!"),
    ("try3", 15.0, "papa", "I'm a rocket!"), ("try3", 18.0, "sunny", "Quack, quack, Papa!"),
    ("try4", 0.4, "papa", "Last, the ladder!"), ("try4", 3.0, "papa", "Up, up, up!"), ("try4", 6.0, "kid", "Too far, Papa!"),
    ("try4", 8.6, "sunny", "A LADDER PAPA!"), ("try4", 11.0, "kid", "A kitty!"), ("try4", 15.4, "papa", "The kitty saved me!"),
    ("sad", 1.0, "papa", "Firefighting is too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "sunny", "I know safety tricks!"), ("lesson", 3.6, "sunny", "Safety first..."), ("lesson", 7.2, "sunny", "...one step at a time!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "sunny", "Let's count buckets!"),
    ("twist", 0.6, "kid", "Look! Froggy!"), ("twist", 2.6, "frog", "Ribbit! Wheee!"), ("twist", 5.6, "kid", "The hose cart!"),
    ("twist", 8.6, "papa", "Onto Main Street!"), ("twist", 11.6, "sunny", "Follow that cart!"), ("twist", 13.8, "sunny", "Quack-quack... GO!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "sunny", "Cones! HOP!"), ("chase", 12.4, "kid", "A big banner!"),
    ("chase", 16.6, "sunny", "DUCK!"), ("chase", 22.0, "kid", "A puddle!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "sunny", "Boxes! Look out!"), ("chase", 36.6, "papa", "I'm a box robot!"), ("chase", 40.4, "kid", "It's turning back!"),
    ("land", 0.8, "kid", "Here it comes!"), ("land", 3.0, "sunny", "SPLISH-SPLASH!"), ("land", 7.4, "kid", "It stopped!"),
    ("land", 10.8, "papa", "Hooray for Sunny!"), ("land", 14.2, "kid", "The best splash!"),
    ("final", 0.6, "sunny", "Now, all together!"), ("final", 3.6, "kid", "A badge for me!"), ("final", 7.0, "papa", "And for Sunny!"),
    ("final", 11.0, "kid", "Who's that?"), ("final", 13.2, "ellie", "Toot-toot! Rainbow time!"), ("final", 16.0, "sunny", "Party time!"),
    ("dance", 1.8, "sunny", "Siren dance!"), ("dance", 5.0, "kid", "Wee-oo!"), ("dance", 9.2, "ellie", "Toot-toot!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def helmet(d, x, y, s=1.0, col=RED):
    d.chord([x - 70 * s, y - 70 * s, x + 70 * s, y + 60 * s], 180, 360, fill=col, outline=OUTL, width=max(3, int(5 * s)))
    d.ellipse([x - 100 * s, y - 14 * s, x + 110 * s, y + 18 * s], fill=col, outline=OUTL, width=max(3, int(5 * s)))
    d.line([(x, y - 66 * s), (x, y - 10 * s)], fill=tuple(max(0, c - 50) for c in col), width=max(3, int(8 * s)))
    d.polygon([(x - 26 * s, y - 50 * s), (x + 26 * s, y - 50 * s), (x + 20 * s, y - 14 * s), (x, y - 4 * s), (x - 20 * s, y - 14 * s)], fill=GOLD, outline=OUTL)
def boots(d, x, base, s=1.0, wob=0.0):
    for k, dx in enumerate((-80, 80)):
        bx = x + dx * s + wob * (1 if k else -1)
        d.rounded_rectangle([bx - 72 * s, base - 270 * s, bx + 72 * s, base - 40 * s], radius=int(20 * s), fill=BOOT, outline=OUTL, width=max(3, int(7 * s)))
        d.rounded_rectangle([bx - 72 * s, base - 60 * s, bx + 120 * s, base], radius=int(26 * s), fill=BOOT, outline=OUTL, width=max(3, int(7 * s)))
        d.rectangle([bx - 70 * s, base - 150 * s, bx + 70 * s, base - 120 * s], fill=(60, 60, 70))
        d.rectangle([bx - 74 * s, base - 22 * s, bx + 122 * s, base], fill=(60, 60, 70))
        d.ellipse([bx - 72 * s, base - 290 * s, bx + 72 * s, base - 250 * s], fill=(70, 60, 50), outline=OUTL, width=max(3, int(6 * s)))
def boots_front(d, x, base, s=1.0, wob=0.0):
    """only the front lip of the boot tops (drawn OVER Papa sitting inside)."""
    for k, dx in enumerate((-80, 80)):
        bx = x + dx * s + wob * (1 if k else -1)
        d.rounded_rectangle([bx - 72 * s, base - 270 * s + 18 * s, bx + 72 * s, base - 40 * s], radius=int(20 * s), fill=BOOT, outline=OUTL, width=max(3, int(7 * s)))
        d.rounded_rectangle([bx - 72 * s, base - 60 * s, bx + 120 * s, base], radius=int(26 * s), fill=BOOT, outline=OUTL, width=max(3, int(7 * s)))
        d.rectangle([bx - 70 * s, base - 150 * s, bx + 70 * s, base - 120 * s], fill=(60, 60, 70))
        d.rectangle([bx - 74 * s, base - 22 * s, bx + 122 * s, base], fill=(60, 60, 70))
        d.arc([bx - 72 * s, base - 290 * s, bx + 72 * s, base - 250 * s], 0, 180, fill=OUTL, width=max(3, int(6 * s)))
def hydrant(d, x, base, s=1.0):
    d.rounded_rectangle([x - 50 * s, base - 190 * s, x + 50 * s, base], radius=int(16 * s), fill=YEL, outline=OUTL, width=max(3, int(6 * s)))
    d.chord([x - 56 * s, base - 250 * s, x + 56 * s, base - 140 * s], 180, 360, fill=YEL, outline=OUTL, width=max(3, int(6 * s)))
    d.rectangle([x - 66 * s, base - 200 * s, x + 66 * s, base - 180 * s], fill=YEL, outline=OUTL, width=max(3, int(5 * s)))
    for sx in (-1, 1): d.ellipse([x + sx * 80 * s - 22 * s, base - 130 * s, x + sx * 80 * s + 22 * s, base - 86 * s], fill=YEL, outline=OUTL, width=max(3, int(5 * s)))
    d.rectangle([x - 70 * s, base - 20 * s, x + 70 * s, base], fill=(230, 180, 30), outline=OUTL, width=max(3, int(5 * s)))
    d.ellipse([x - 14 * s, base - 276 * s, x + 14 * s, base - 248 * s], fill=YEL, outline=OUTL, width=3)
def reel_cart(d, x, base, t=0.0, moving=False, s=1.0):
    a = t * 10 if moving else 0.0
    d.line([(x - 120 * s, base - 60 * s), (x - 220 * s, base - 200 * s)], fill=OUTL, width=max(6, int(12 * s)))
    d.rectangle([x - 130 * s, base - 80 * s, x + 130 * s, base - 50 * s], fill=TRUCK, outline=OUTL, width=max(3, int(5 * s)))
    for sx in (-1, 1): d.polygon([(x + sx * 110 * s, base - 70 * s), (x + sx * 40 * s, base - 200 * s), (x + sx * 60 * s, base - 200 * s), (x + sx * 130 * s, base - 70 * s)], fill=TRUCK, outline=OUTL)
    d.ellipse([x - 110 * s, base - 310 * s, x + 110 * s, base - 90 * s], fill=(235, 200, 140), outline=OUTL, width=max(3, int(6 * s)))
    for k in range(4): d.ellipse([x - 90 * s + 18 * k * s, base - 290 * s + 18 * k * s, x + 90 * s - 18 * k * s, base - 110 * s - 18 * k * s], outline=(200, 160, 100), width=max(3, int(6 * s)))
    d.ellipse([x - 22 * s, base - 222 * s, x + 22 * s, base - 178 * s], fill=TRUCK, outline=OUTL, width=4)
    for wx in (-90, 90):
        d.ellipse([x + wx * s - 46 * s, base - 92 * s, x + wx * s + 46 * s, base], fill=(60, 60, 70), outline=OUTL, width=5)
        d.line([(x + wx * s, base - 46 * s), (x + wx * s + 30 * s * math.cos(a), base - 46 * s + 30 * s * math.sin(a))], fill=CHROME, width=5)
def ladder_tip(ang, ln): return (LPV[0] + ln * math.cos(ang), LPV[1] + ln * math.sin(ang))
def truck_ladder(d, ang=0.0, ln=440):
    tip = ladder_tip(ang, ln); dx, dy = tip[0] - LPV[0], tip[1] - LPV[1]; L_ = math.hypot(dx, dy); px, py = -dy / L_ * 34, dx / L_ * 34
    for s_ in (-1, 1):
        d.line([(LPV[0] + s_ * px, LPV[1] + s_ * py), (tip[0] + s_ * px, tip[1] + s_ * py)], fill=OUTL, width=16)
        d.line([(LPV[0] + s_ * px, LPV[1] + s_ * py), (tip[0] + s_ * px, tip[1] + s_ * py)], fill=CHROME, width=8)
    n = int(L_ / 50)
    for k in range(1, n + 1):
        q = k / (n + 1); cx_, cy_ = LPV[0] + dx * q, LPV[1] + dy * q
        d.line([(cx_ - px, cy_ - py), (cx_ + px, cy_ + py)], fill=OUTL, width=9); d.line([(cx_ - px, cy_ - py), (cx_ + px, cy_ + py)], fill=CHROME, width=4)
    d.ellipse([LPV[0] - 40, LPV[1] - 30, LPV[0] + 40, LPV[1] + 30], fill=(150, 155, 170), outline=OUTL, width=5)
def truck(d, ang=0.0, ln=440):
    d.rounded_rectangle([1020, 560, 1590, FL - 50], radius=16, fill=TRUCK, outline=OUTL, width=7)
    for k in range(3): d.rounded_rectangle([1050 + 170 * k, 600, 1200 + 170 * k, 720], radius=10, fill=(190, 35, 35), outline=OUTL, width=4)
    d.rectangle([1020, 740, 1590, 770], fill=CHROME, outline=OUTL, width=4)
    d.polygon([(1580, 460), (1720, 460), (1790, 600), (1790, FL - 50), (1580, FL - 50)], fill=TRUCK, outline=OUTL)
    d.line([(1580, 460), (1720, 460), (1790, 600), (1790, FL - 50), (1580, FL - 50), (1580, 460)], fill=OUTL, width=7)
    d.polygon([(1610, 490), (1705, 490), (1760, 600), (1610, 600)], fill=(180, 225, 255), outline=OUTL)
    d.rectangle([1600, 430, 1700, 460], fill=(255, 210, 60), outline=OUTL, width=4)
    d.rectangle([1770, 820, 1820, 880], fill=CHROME, outline=OUTL, width=4)
    d.ellipse([1756, 700, 1790, 734], fill=(255, 240, 150), outline=OUTL, width=3)
    for wx in (1160, 1460, 1680):
        d.ellipse([wx - 72, FL - 130, wx + 72, FL + 14], fill=(50, 50, 60), outline=OUTL, width=6)
        d.ellipse([wx - 30, FL - 88, wx + 30, FL - 28], fill=CHROME, outline=OUTL, width=4)
    truck_ladder(d, ang, ln)
def kitty(d, x, base, s=1.0, t=0.0):
    org, dk = (250, 165, 70), (215, 120, 40)
    d.arc([x + 40 * s, base - 160 * s, x + 140 * s, base - 20 * s], 200, 80 + 20 * math.sin(t * 3), fill=OUTL, width=max(8, int(22 * s)))
    d.arc([x + 40 * s, base - 160 * s, x + 140 * s, base - 20 * s], 200, 80 + 20 * math.sin(t * 3), fill=org, width=max(5, int(14 * s)))
    d.ellipse([x - 70 * s, base - 110 * s, x + 80 * s, base], fill=org, outline=OUTL, width=max(3, int(5 * s)))
    for k in range(3): d.arc([x - 30 * s + 30 * k * s, base - 100 * s, x + 10 * s + 30 * k * s, base - 60 * s], 200, 340, fill=dk, width=max(3, int(6 * s)))
    hy = base - 140 * s
    for sx in (-1, 1): d.polygon([(x + sx * 60 * s, hy - 30 * s), (x + sx * 52 * s, hy - 100 * s), (x + sx * 10 * s, hy - 60 * s)], fill=org, outline=OUTL)
    d.ellipse([x - 70 * s, hy - 70 * s, x + 70 * s, hy + 60 * s], fill=org, outline=OUTL, width=max(3, int(5 * s)))
    d.ellipse([x - 34 * s, hy - 4 * s, x + 34 * s, hy + 50 * s], fill=(255, 245, 230))
    for sx in (-1, 1): d.ellipse([x + sx * 30 * s - 10 * s, hy - 24 * s, x + sx * 30 * s + 10 * s, hy - 2 * s], fill=OUTL)
    d.polygon([(x - 8 * s, hy + 6 * s), (x + 8 * s, hy + 6 * s), (x, hy + 16 * s)], fill=PINK)
    for sx in (-1, 1):
        for k in range(2): d.line([(x + sx * 20 * s, hy + 20 * s + 8 * k * s), (x + sx * 70 * s, hy + 12 * s + 16 * k * s)], fill=OUTL, width=2)
def bucket(d, x, base, s=1.0):
    d.polygon([(x - 50 * s, base - 90 * s), (x + 50 * s, base - 90 * s), (x + 38 * s, base), (x - 38 * s, base)], fill=TRUCK, outline=OUTL)
    d.line([(x - 50 * s, base - 90 * s), (x + 50 * s, base - 90 * s), (x + 38 * s, base), (x - 38 * s, base), (x - 50 * s, base - 90 * s)], fill=OUTL, width=max(3, int(5 * s)))
    d.ellipse([x - 50 * s, base - 100 * s, x + 50 * s, base - 80 * s], fill=LK.WATER, outline=OUTL, width=max(2, int(4 * s)))
    d.arc([x - 44 * s, base - 150 * s, x + 44 * s, base - 60 * s], 190, 350, fill=OUTL, width=max(3, int(5 * s)))
def jet(d, x, top, bot, t, w=34):
    n = max(4, int((bot - top) / 34))
    for j in range(n + 1):
        y = top + (bot - top) * j / n; r = w * (0.8 + 0.25 * math.sin(t * 14 + j)) * (1 + 0.6 * j / n)
        d.ellipse([x - r - 4 + 6 * math.sin(t * 9 + j), y - r - 4, x + r + 4 + 6 * math.sin(t * 9 + j), y + r + 4], fill=OUTL)
    for j in range(n + 1):
        y = top + (bot - top) * j / n; r = w * (0.8 + 0.25 * math.sin(t * 14 + j)) * (1 + 0.6 * j / n)
        d.ellipse([x - r + 6 * math.sin(t * 9 + j), y - r, x + r + 6 * math.sin(t * 9 + j), y + r], fill=LK.WATER if j % 3 else (200, 235, 255))
def hose(d, p0, p1, sag=120):
    pts = [(p0[0] + (p1[0] - p0[0]) * q, p0[1] + (p1[1] - p0[1]) * q + sag * math.sin(math.pi * q)) for q in [k / 16 for k in range(17)]]
    d.line(pts, fill=OUTL, width=26); d.line(pts, fill=(235, 200, 140), width=16)
def nozzle(d, x, y, ang=math.pi / 2, s=1.0):
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px_, py_): return (x + (px_ * ca - py_ * sa) * s, y + (px_ * sa + py_ * ca) * s)
    d.polygon([R(-30, -22), R(60, -14), R(60, 14), R(-30, 22)], fill=CHROME, outline=OUTL); d.line([R(-30, -22), R(60, -14), R(60, 14), R(-30, 22), R(-30, -22)], fill=OUTL, width=5)
    d.polygon([R(60, -18), R(80, -18), R(80, 18), R(60, 18)], fill=RED, outline=OUTL)
def badge(d, x, y, r=34): B.star(d, x, y, r, GOLD); d.ellipse([x - r * 0.35, y - r * 0.35, x + r * 0.35, y + r * 0.35], fill=RED, outline=OUTL, width=3)

def make_station():
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    LK.sky(d, W, 300); LK.cloud(d, 260, 40, 0.6); LK.cloud(d, 1500, 30, 0.5)
    d.rectangle([0, 90, W, FL - 120], fill=(195, 75, 65))
    for y in range(110, FL - 120, 40):
        d.line([(0, y), (W, y)], fill=(170, 60, 55), width=3)
        for x in range(((y // 40) % 2) * 45, W, 90): d.line([(x, y), (x, y + 40)], fill=(170, 60, 55), width=3)
    d.rectangle([0, 70, W, 110], fill=(160, 55, 50), outline=OUTL, width=5)
    # sign
    d.rounded_rectangle([1150, 140, 1650, 250], radius=24, fill=(255, 255, 255), outline=OUTL, width=6)
    B.big_text(d, (1400, 195), "FIRE STATION", 60, TRUCK, 1.0)
    for k in range(6): d.pieslice([300 + 120 * k, 100, 420 + 120 * k, 200], 0, 180, fill=[TRUCK, (255, 255, 255)][k % 2], outline=OUTL, width=3)
    d.line([(300, 150), (1020, 150)], fill=OUTL, width=4)
    # garage bay
    d.rectangle([GX0, 300, GX1, FL - 120], fill=(70, 70, 85), outline=OUTL, width=8)
    for k in range(4): d.rectangle([GX0 + 8, 308 + 22 * k, GX1 - 8, 322 + 22 * k], fill=(200, 200, 210))
    # side door + windows
    d.rectangle([330, 320, 550, FL - 120], fill=(70, 70, 85), outline=OUTL, width=8)
    for wx in (100, 620):
        d.rectangle([wx, 250, wx + 180 if wx == 100 else wx + 300, 420], fill=(200, 235, 255), outline=OUTL, width=6)
    d.line([(190, 250), (190, 420)], fill=OUTL, width=5); d.line([(770, 250), (770, 420)], fill=OUTL, width=5)
    # helmet pegs
    d.rectangle([590, 470, 960, 490], fill=(150, 100, 60), outline=OUTL, width=4)
    for k in range(5): d.ellipse([620 + 80 * k - 8, 480 - 8, 620 + 80 * k + 8, 480 + 8], fill=OUTL)
    # apron
    d.rectangle([0, FL - 120, W, H], fill=(205, 205, 210))
    for x in range(0, W, 240): d.line([(x, FL - 120), (x - 80, H)], fill=(185, 185, 195), width=4)
    d.line([(0, FL - 120), (W, FL - 120)], fill=OUTL, width=4)
    d.rectangle([0, H - 50, W, H], fill=(250, 210, 60)); [d.polygon([(x, H - 50), (x + 60, H - 50), (x + 20, H), (x - 40, H)], fill=(40, 40, 50)) for x in range(0, W + 100, 120)]
    # brass pole
    d.rectangle([POLEX - 14, 0, POLEX + 14, FL - 100], fill=(230, 190, 80), outline=OUTL, width=4)
    d.line([(POLEX - 4, 0), (POLEX - 4, FL - 110)], fill=(255, 235, 160), width=5)
    d.ellipse([POLEX - 60, FL - 130, POLEX + 60, FL - 90], fill=(150, 155, 170), outline=OUTL, width=4)
    return img
STATION = make_station()
SHOPS = [((255, 220, 200), (240, 100, 120), "BAKERY"), ((210, 230, 255), (70, 120, 210), "TOYS"), ((255, 245, 200), (230, 160, 40), "BOOKS"), ((215, 245, 215), (60, 160, 90), "FLOWERS")]
def make_street_tile(i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    LK.sky(d, W, FL - 250); LK.cloud(d, 400 + 600 * (i % 2), 110, 0.7)
    for k in range(2):
        wall, aw, name = SHOPS[(2 * i + k) % 4]; x0 = 80 + 960 * k; x1 = x0 + 800
        d.rectangle([x0, 160, x1, FL - 250], fill=wall, outline=OUTL, width=6)
        d.rectangle([x0 - 10, 140, x1 + 10, 180], fill=tuple(max(0, c - 40) for c in wall), outline=OUTL, width=5)
        d.rounded_rectangle([x0 + 200, 200, x1 - 200, 280], radius=20, fill=(255, 255, 255), outline=OUTL, width=5)
        B.big_text(d, ((x0 + x1) / 2, 240), name, 54, aw, 1.0)
        for j in range(8): d.polygon([(x0 + 100 * j, 330), (x0 + 100 * j + 100, 330), (x0 + 100 * j + 90, 410), (x0 + 100 * j + 10, 410)], fill=[aw, (255, 255, 255)][j % 2], outline=OUTL)
        d.rectangle([x0 + 60, 430, x0 + 420, FL - 270], fill=(200, 235, 255), outline=OUTL, width=6)
        d.rectangle([x1 - 300, 430, x1 - 120, FL - 250], fill=aw, outline=OUTL, width=6); d.ellipse([x1 - 150, 560, x1 - 130, 580], fill=YEL)
    d.rectangle([0, FL - 250, W, FL - 120], fill=(225, 220, 210)); d.line([(0, FL - 250), (W, FL - 250)], fill=OUTL, width=4)
    for x in range(0, W, 160): d.line([(x, FL - 250), (x - 40, FL - 120)], fill=(200, 195, 185), width=3)
    d.rectangle([0, FL - 120, W, H], fill=(120, 120, 130)); d.rectangle([0, FL - 126, W, FL - 112], fill=(240, 240, 240), outline=OUTL, width=3)
    for x in range(40, W, 300): d.rectangle([x, FL + 40, x + 140, FL + 56], fill=(255, 255, 255))
    return img
_TILES = {}
def strip_bg(scroll):
    i0 = int(scroll // W); off = scroll - i0 * W
    for i in (i0 % 4, (i0 + 1) % 4):
        if i not in _TILES: _TILES[i] = make_street_tile(i)
    img = Image.new("RGB", (W, H)); img.paste(_TILES[i0 % 4], (int(-off), 0)); img.paste(_TILES[(i0 + 1) % 4], (int(W - off), 0))
    return img
def box_on(d, a):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    d.polygon([(x - 190 * s, hy - 280 * s), (x + 190 * s, hy - 280 * s), (x + 190 * s, hy - 20 * s), (x - 190 * s, hy - 20 * s)], fill=(215, 170, 110), outline=OUTL)
    d.line([(x - 190 * s, hy - 280 * s), (x + 190 * s, hy - 280 * s), (x + 190 * s, hy - 20 * s), (x - 190 * s, hy - 20 * s), (x - 190 * s, hy - 280 * s)], fill=OUTL, width=6)
    d.polygon([(x - 190 * s, hy - 280 * s), (x - 250 * s, hy - 340 * s), (x - 60 * s, hy - 330 * s), (x - 20 * s, hy - 280 * s)], fill=(235, 190, 130), outline=OUTL)
    d.polygon([(x + 190 * s, hy - 280 * s), (x + 250 * s, hy - 340 * s), (x + 60 * s, hy - 330 * s), (x + 20 * s, hy - 280 * s)], fill=(235, 190, 130), outline=OUTL)
    d.rectangle([x - 120 * s, hy - 200 * s, x - 40 * s, hy - 140 * s], fill=OUTL); d.rectangle([x + 40 * s, hy - 200 * s, x + 120 * s, hy - 140 * s], fill=OUTL)
    d.ellipse([x - 100 * s, hy - 190 * s, x - 70 * s, hy - 160 * s], fill=(255, 255, 255)); d.ellipse([x + 60 * s, hy - 190 * s, x + 90 * s, hy - 160 * s], fill=(255, 255, 255))
    d.rectangle([x - 60 * s, hy - 100 * s, x + 60 * s, hy - 70 * s], fill=OUTL)

# ---------------- audio ----------------
def siren(mix, st, n=2, amp=0.05):
    for k in range(n): mix.add(st + 0.8 * k, S.whistle_slide(700, 1000, 0.4, amp)); mix.add(st + 0.8 * k + 0.4, S.whistle_slide(1000, 700, 0.4, amp))
def ding(mix, st, amp=0.1): mix.chime(st, (2093.0, 2637.0), amp)
def gush(mix, st, dur, amp=0.12):
    for k in range(int(dur / 0.4)): mix.add(st + 0.4 * k, S.whoosh(0.5, amp, False, seed=30 + k))
def meow(mix, st, amp=0.08): mix.add(st, S.whistle_slide(700, 1100, 0.18, amp)); mix.add(st + 0.18, S.whistle_slide(1100, 600, 0.3, amp))
def build_audio(path): return LK.build_audio(sys.modules[__name__], path)

A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 114); chimes(mix, T + 0.3); siren(mix, T + 6.6, 2, 0.05)
    mix.add(T + 10.0, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 104)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
MEET_POP = 2.4
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + MEET_POP, "sneaky", 0.3, 104); quack(mix, T + 1.0, 0.08, 1)
    splash(mix, T + MEET_POP + 0.6, 0.28); chimes(mix, T + MEET_POP + 1.6, 0.12)
    ST.bed(mix, T + MEET_POP + 1.0, T + 17, "happy", 0.34, 114)
    mix.add(T + 6.6, B.word_yay(), 0.9, mouth="kid"); quack(mix, T + 15.0, 0.1)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["sunny"] * 2 + ["all"] * 2, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 2: siren(mix, L["t0"] + 2.0 * 60 / BPM1, 1, 0.04)
        if L["li"] == 4: [quack(mix, L["t0"] + 2.0 * 60 / BPM1 + 0.27 * k, 0.05, 1) for k in range(3)]
        if L["li"] == 7: [ding(mix, L["t0"] + 0.26 * k, 0.06) for k in range(3)]
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 104)
    for k, st in enumerate(COUNT_C): LK.ding(mix, T + st, k, ("C5", "D5", "E5", "G5", "C6")); mix.pop(T + st, 0.2)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
JUMP1, SINK1, PEEK1, POP1 = 2.4, 3.2, 10.4, 14.0
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + JUMP1, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.boing(T + JUMP1, 0.4); mix.thud(T + SINK1, 0.4); mix.add(T + SINK1, S.whistle_slide(900, 300, 0.4, 0.1)); mix.add(T + SINK1 + 0.4, whoa(3), 0.8, mouth="papa")
    for k in range(6): mix.thud(T + 6.0 + 0.5 * k, 0.15)
    ST.bed(mix, T + SINK1 + 0.4, T + POP1, "sneaky", 0.3, 104); mix.add(T + 7.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.boing(T + PEEK1, 0.4); mix.pop(T + PEEK1 + 0.4, 0.4)
    splash(mix, T + POP1 - 0.4, 0.3); mix.pop(T + POP1, 0.6); mix.add(T + POP1, S.whistle_slide(400, 1600, 0.5, 0.1)); mix.thud(T + POP1 + 1.0, 0.3)
    ST.bed(mix, T + POP1 + 1.0, T + 21, "happy", 0.3, 112)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
SLIDE2, BOT2, LET2, FROG2 = 2.4, 4.0, 6.2, 11.0
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + SLIDE2, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.add(T + SLIDE2, S.whistle_slide(1600, 500, BOT2 - SLIDE2, 0.12)); mix.add(T + SLIDE2 + 0.2, whoa(4), 0.8, mouth="papa")
    for k in range(int((LET2 - BOT2) / 0.3)): swish(mix, T + BOT2 + 0.3 * k, 0.1)
    mix.thud(T + LET2 + 0.4, 0.3)
    ST.bed(mix, T + LET2, T + 21, "sneaky", 0.3, 104); mix.add(T + 7.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.add(T + FROG2 + 0.6, S.whistle_slide(1500, 600, 1.2, 0.08)); mix.boing(T + FROG2 + 2.0, 0.4)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    siren(mix, T + 1.6, 3, 0.05); gush(mix, T + 5.6, 2.4, 0.08)
    for k in range(3): ding(mix, T + 9.6 + 0.9 * k, 0.08)
    chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
HELX = [950, 1300, 1650]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); mix.thud(T + 2.0, 0.3)
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.12)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12)
    mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + FULL3, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(4): mix.tone(T + TURN3 + 0.3 * k, 400 + 40 * k, 0.08, 0.08, "wood")
    mix.add(T + TURN3 + 1.0, S.whoosh(0.5, 0.1, False, seed=40))
    gush(mix, T + FULL3, OFF3 - FULL3, 0.14); mix.add(T + FULL3, S.whistle_slide(300, 1500, 0.9, 0.12)); mix.add(T + FULL3 + 0.2, whoa(6), 0.8, mouth="papa")
    ST.bed(mix, T + FULL3, T + OFF3, "chase", 0.32)
    for k in range(4): mix.tone(T + OFF3 - 0.6 + 0.15 * k, 500 - 40 * k, 0.08, 0.08, "wood")
    mix.add(T + OFF3, S.whistle_slide(1400, 300, 1.0, 0.12)); splash(mix, T + STOMP3, 0.34); mix.thud(T + CATCH3, 0.3)
    for k in range(3): mix.boing(T + CATCH3 + 0.4 + 0.5 * k, 0.3 - 0.07 * k)
    ST.bed(mix, T + CATCH3 + 0.4, T + 22, "happy", 0.3, 116); mix.add(T + 12.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    quack(mix, T + 18.4, 0.1)
    for k in range(4): mix.clap(T + 19.6 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
EXT4, TOP4, KIT4, DOWN4, LAND4 = 1.6, 5.4, 9.6, 12.4, 15.0
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + EXT4, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(int((TOP4 - EXT4) / 0.2)): mix.tone(T + EXT4 + 0.2 * k, 300 + 15 * k, 0.08, 0.06, "wood")
    mix.add(T + EXT4 + 1.4, whoa(5), 0.7, mouth="papa"); mix.thud(T + TOP4, 0.3); mix.boing(T + TOP4 + 0.2, 0.4)
    ST.bed(mix, T + TOP4, T + 19, "sneaky", 0.3, 104); mix.add(T + 7.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    meow(mix, T + KIT4, 0.1); meow(mix, T + KIT4 + 2.0, 0.08); mix.pop(T + KIT4 + 1.2, 0.3)
    for k in range(int((LAND4 - DOWN4) / 0.2)): mix.tone(T + DOWN4 + 0.2 * k, 600 - 15 * k, 0.08, 0.05, "wood")
    mix.thud(T + LAND4, 0.3)
    for k in range(4): mix.clap(T + 16.4 + 0.3 * k, 0.2)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("SAFETY first", 1.0, 3.0), ("ASK for help", 3.6, 5.0), ("ONE step", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    LK.steps_audio(mix, T, STEPS); quack(mix, T + 18.6, 0.08)
CL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): CL_T += [_L["t0"], _L["t0"] + (0.5 if _L["li"] < 3 else 1.0) * _b]
ROW10 = [(520 + 110 * k, 130) for k in range(10)]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["sunny"] * 2 + ["all"] * 6, chords=("G", "D", "C", "G"))
    for k, ht in enumerate(CL_T): mix.pop(ht, 0.2); mix.tone(ht, NOTE[["G5", "A5", "B5", "C6", "D6", "E6", "F#6", "G6", "A5", "B5"][k]], 0.15, 0.07, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPIN_U, ROLL_U, AWAY_U = 2.0, 3.6, 7.0
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + ROLL_U, "happy", 0.32, 112); mix.boing(T + HOPIN_U, 0.5); mix.thud(T + HOPIN_U + 0.8, 0.2)
    for k in range(int((AWAY_U - ROLL_U) / 0.12)): mix.tone(T + ROLL_U + 0.12 * k, 150 + 5 * k, 0.1, 0.05, "wood")
    ST.bed(mix, T + AWAY_U, T + 17, "chase", 0.34); quack(mix, T + 14.0, 0.1); siren(mix, T + 14.8, 2, 0.04)
EV = [("hop", 8.0), ("duck", 17.0), ("slide", 26.0), ("bump", 32.0)]
HX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    bu = EV[0][1] + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = EV[1][1] + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = EV[2][1] + PAPA_LAG; splash(mix, T + tu - 0.3, 0.2); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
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
TADA = [(1.4, "kid"), (4.6, "papa"), (7.8, "sunny")]
ELL_U = 10.4
@a
def A_final(mix, T):
    ST.bed(mix, T, T + 19, "happy", 0.34, 108)
    for k, (st, _) in enumerate(TADA): mix.riser(T + st - 0.6, 0.6, 0.08); ding(mix, T + st, 0.1); mix.pop(T + st, 0.4); chimes(mix, T + st + 0.1, 0.1)
    S.toot_sfx(mix, T + ELL_U + 0.6, 0.3, 2); gush(mix, T + ELL_U + 3.6, 2.0, 0.08); mix.chime(T + ELL_U + 4.0, (1318.5, 1568.0, 2093.0, 2637.0), 0.1)
    mix.add(T + 14.4, B.word_yay(), 1.0, mouth="kid"); mix.add(T + 17.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124); siren(mix, T + 4.6, 2, 0.04); S.toot_sfx(mix, T + 9.6, 0.2, 2)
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
def room(sc, trk=True, ang=0.0, ln=440, hyd=True, cart=True, pegs=5, bts=True):
    t = sc.t
    if trk: sc.back.append(lambda img, d: truck(d, ang, ln))
    if pegs: sc.back.append(lambda img, d: [helmet(d, 620 + 80 * k, 470, 0.42, [RED, YEL][k % 2]) for k in range(pegs)])
    if hyd: sc.back.append(lambda img, d: hydrant(d, HYX, FL - 70, 0.6))
    if bts: sc.back.append(lambda img, d: boots(d, 1000, FL - 80, 0.42))
    if cart: sc.back.append(lambda img, d: reel_cart(d, RCX, FL + 30, t, False, 0.7))
def cast(sc, papa=True, kid=True, frog=True, star=True, sunny=True, ellie=False):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 960 + 30 * math.sin(t * 0.9), 220 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if sunny: su_at(sc, UX, FL, z=3, arm=30 + 8 * br)
    if ellie: sc.actor("ellie", "ellie", 1760, FL, ES, z=2, arm=30 + 8 * br, arm_l=-30, look=(-14, 4), mirror=False)
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def setup(sc):
    sc.box = False; sc.kitty = False; sc.helmet = False
def background(sc):
    if sc.bg == "strip": return strip_bg(sc.scroll)
    return STATION.copy()
def post_actor(img, d, a, t, sc):
    if a["kind"] != "papa" or abs(a.get("tilt", 0.0)) > 60: return img
    hy = B.head_y(a["s"], a["feet"])
    if sc.helmet: helmet(d, a["x"], hy - 170 * a["s"], 1.7 * a["s"] / 0.74 * 0.74, RED)
    if sc.kitty: kitty(d, a["x"] + 10, hy - 200 * a["s"], 0.75, t)
    if sc.box: box_on(d, a)
    return img
def bubble_adjust(who, a, hx, hy, sc):
    if who == "papa" and (sc.box or sc.kitty): hy -= 140
    return hx, max(150, hy)

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc, sunny=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    Kd.update(x=300); sc.A["frog"].update(x=440)
    if u < 3.4: Kd.update(arm=170, arm_l=-170, laugh=u > 0.8, feet=hop(u, 6, 30), look=(40, -40))
    if 3.6 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True, look=(30, -40))
    if 6.4 < u < 9.0:
        Kd.update(arm=170, arm_l=-60, mouth=0.8 * abs(math.sin(u * 4)))
        sc.word("WEE-OO! WEE-OO!", 960, 330, 100, RED, u - 6.4)
        sc.over.append(lambda img, d: d.ellipse([1630, 400, 1690, 440], fill=(255, 80, 80) if (u * 4) % 1 < 0.5 else (90, 150, 255), outline=OUTL, width=4))
    if u > 9.2: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 620, "Open House Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc): room(sc); cast(sc, sunny=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_icon(d, k, cx, cy):
    if k == 0: boots(d, cx - 10, cy + 60, 0.3)
    elif k == 1: helmet(d, cx, cy + 20, 0.55)
    elif k == 2: hose(d, (cx - 50, cy - 20), (cx + 30, cy + 30), 30); nozzle(d, cx + 30, cy + 30, -0.4, 0.6)
    elif k == 3:
        for sx in (-1, 1): d.line([(cx + sx * 26, cy + 50), (cx + sx * 26, cy - 50)], fill=OUTL, width=8)
        for j in range(4): d.line([(cx - 26, cy - 36 + 28 * j), (cx + 26, cy - 36 + 28 * j)], fill=OUTL, width=6)
    else: helmet(d, cx, cy + 10, 0.5); badge(d, cx, cy + 40, 22)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc, sunny=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: LK.plan_card(d, 1240, 330, 1000, 330, step, u, ["BOOTS", "HELMET", "HOSE", "LADDER", "FIREFIGHTER!"], plan_icon))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=260); sc.A["frog"].update(x=420)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1240, 600), "= FIREFIGHTER!", 80, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc, sunny=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    Kd.update(x=200, look=(40, 0)); P.update(x=700, look=(40, 0)); sc.A["frog"].update(x=340)
    BKX = 1500
    if u < MEET_POP:
        sc.over.append(lambda img, d: bucket(d, BKX + 6 * math.sin(t * 30) * (u > 0.8), FL + 20, 1.4))
        if u < 2.0: sc.word("WIGGLE... WIGGLE...", BKX, 600, 80, BLUE, u - 0.2)
        Kd.update(arm=150, arm_l=-40, brows=1)
    else:
        q = u - MEET_POP
        jump = FL - 80 - 300 * math.sin(math.pi * clamp(q / 0.8)) if q < 0.8 else FL
        sx = BKX + (1360 - BKX) * ease(clamp(q / 0.8))
        sc.over.append(lambda img, d: bucket(d, BKX + 120, FL + 20, 1.4))
        su_at(sc, sx, jump, z=7, splash=1.0 if 0.6 < q < 1.6 else max(0.0, 1 - (q - 1.6) / 0.6) if q > 1.6 else 0.0, arm=170 if q < 4.4 else 95, arm_l=-170 if q < 4.4 else -60,
              laugh=0.8 < q < 3.6, mirror=False, noshadow=q < 0.8)
        if 0.6 < q < 2.6: sc.word("SPLISH-SPLASH!", 960, 260, 120, BLUE, q - 0.6)
        if 3.6 < u < 8.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 26)); P.update(arm=150, arm_l=-150, laugh=True)
        if u > 11.6: P.update(arm=170, arm_l=-40, laugh=True); Kd.update(laugh=True, arm=150, arm_l=-40)
        if u > 14.4: sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 5)) * 60)

@v
def V_song1(sc):
    t = sc.t; room(sc); cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    sc.helmet = True
    for nm, x in (("kid", 300), ("papa", 760)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    C = sc.A["sunny"]; C.update(x=1560 + 40 * math.sin(ph * math.pi / 4), laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    sc.A["frog"].update(x=460, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li in (4, 5): C.update(splash=0.5 + 0.5 * abs(math.sin(ph * math.pi)), laugh=False, mouth=0.6)
    if li in (2, 3): sc.over.append(lambda img, d: d.ellipse([1630, 400, 1690, 440], fill=(255, 80, 80) if (ph % 1) < 0.5 else (90, 150, 255), outline=OUTL, width=4))

@v
def V_count(sc):
    u, t = sc.u, sc.t; room(sc, pegs=0); cast(sc); C = sc.A["sunny"]
    sc.A["kid"].update(look=(30, -40), x=260); sc.A["papa"].update(look=(30, -40), x=1100, mirror=False); sc.A["frog"].update(x=420)
    n = sum(1 for st in COUNT_C if u >= st + 0.3)
    def hel(img, d):
        for k, st in enumerate(COUNT_C):
            if u > st: helmet(d, 620 + 80 * k, 470 - 120 * (1 - clamp((u - st) / 0.4)), 0.42 * (0.6 + 0.4 * pop(u - st, 0.3)), [RED, YEL][k % 2])
    sc.back.append(hel)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), 620 + 80 * k, 300, 90, RED, u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=170, arm_l=-40, feet=hop(u - st, 6, 30))
    sc.ui.append(LK.dots_ui(n, 5, draw=lambda d, x, cy: helmet(d, x, cy + 8, 0.28)))
    if u > 8.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 620), "5 helmets!", 100, RED, pop(u - 8.6, 0.3)))
    if 1.4 < u < 8.0: C.update(arm=150, arm_l=-40, look=(-30, -10))
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        C.update(laugh=True, arm=170, arm_l=-170)

# ---------------- TRY 1: the giant boots -> BOOTS PAPA ----------------
BTX = 1000
SINKY = FL + 110
@v
def V_try1(sc):
    u, t = sc.u, sc.t; room(sc, bts=False); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["sunny"]; F = sc.A["frog"]
    Kd.update(x=200); F.update(x=330); C.update(x=1560)
    badge_ui(sc, 1, "THE BOOTS!", ORANGE, None if u < 19.0 else False)
    BS = 1.0; wob = 0.0
    if u < JUMP1:
        P.update(x=PX + (BTX - 260 - PX) * ease(clamp(u / 1.2)), run=0.6 if u < 1.2 else 0.0, laugh=True, arm=150, arm_l=-40, look=(40, 0))
        sc.back.append(lambda img, d: boots(d, BTX, FL + 10, BS))
    elif u < SINK1:
        q = (u - JUMP1) / (SINK1 - JUMP1); x_, y_ = arc((BTX - 260, FL), (BTX, SINKY), q, 380)
        P.update(x=x_, feet=y_, noshadow=True, arm=170, arm_l=-170, laugh=True)
        sc.back.append(lambda img, d: boots(d, BTX, FL + 10, BS))
        if q > 0.7: sc.over.append(lambda img, d: boots_front(d, BTX, FL + 10, BS))
    elif u < POP1:
        r = u - SINK1
        wob = 18 * math.sin(r * 6) if 2.8 < r < 6.0 else 0.0
        bx = BTX + (40 * math.sin((r - 2.8) * 1.2) if 2.8 < r < 6.0 else 0)
        P.update(x=bx, feet=SINKY + (10 * abs(math.sin(r * 6)) if 2.8 < r < 6 else 0), noshadow=True, arm=170 if r < 2 else 120 + 40 * math.sin(r * 6), arm_l=-170 if r < 2 else -120,
                 mouth=0.9 if r < 1.6 else None, brows=1 if r < 1.6 else 0, laugh=r > 6.4, tilt=6 * math.sin(r * 6) if 2.8 < r < 6 else 0)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.back.append(lambda img, d: boots(d, bx, FL + 10, BS, wob))
        sc.over.append(lambda img, d: boots_front(d, bx, FL + 10, BS, wob))
        if r < 1.0: sc.word("PLONK!", BTX, 200, 140, RED, r); sc.shake = 5 * (1 - r)
        if 1.0 < r < 4.0: sc.word("BOOTS PAPA!", 1360, 330, 110, ORANGE, r - 1.0)
        if 2.8 < r < 6.0: sc.word("CLOMP! CLOMP!", 560, 330, 100, BLUE, (r - 2.8) % 1.6)
        if r > 1.0: cheer(sc, "kid", u) if r < 5 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 1.4: C.update(laugh=True)
        if PEEK1 < u:
            q = u - PEEK1; F.update(x=bx - 80, feet=FL - 250 - 50 * pop(q, 0.3) - 10 * abs(math.sin(q * 5)), z=9, noshadow=True)
            sc.over.append(lambda img, d: boots_front(d, bx, FL + 10, BS, wob))
        if u > POP1 - 1.2:
            w_ = u - POP1 + 0.4; C.update(x=1360, splash=clamp(w_ / 0.3) if w_ > 0 else 0.0, arm=170, arm_l=-170, mouth=0.8)
            if w_ > 0: sc.word("SPLISH-SPLASH!", 960, 200, 110, BLUE, w_)
    else:
        r = u - POP1
        sc.back.append(lambda img, d: boots(d, BTX, FL + 10, BS))
        if r < 1.0: x_, y_ = arc((BTX, SINKY), (BTX - 300, FL), r, 520); P.update(x=x_, feet=y_, noshadow=True, arm=170, arm_l=-170, mouth=0.9, tilt=-20 * math.sin(math.pi * r))
        else: P.update(x=BTX - 300, feet=hop(r - 1.0, 4, 20) if r < 2.4 else FL, laugh=True, arm=170, arm_l=-170)
        if r < 1.2: sc.word("POP!", BTX, 220, 150, GREEN, r)
        if r < 1.6: sc.over.append(lambda img, d: [d.ellipse([BTX - 140 + 70 * k - 14, FL - 300 - 200 * r + 20 * (k % 2) - 14, BTX - 140 + 70 * k + 14, FL - 300 - 200 * r + 20 * (k % 2) + 14], fill=LK.WATER, outline=OUTL, width=3) for k in range(5)])
        C.update(x=1360, splash=max(0.0, 1 - r / 0.8), laugh=r > 0.6, arm=170, arm_l=-170)
        F.update(x=BTX - 80, feet=FL - 300 - 10 * abs(math.sin(r * 5)), z=9, noshadow=True, arm=150, arm_l=-150, laugh=True)
        sc.over.append(lambda img, d: boots_front(d, BTX, FL + 10, BS))
        Kd.update(laugh=True, arm=170, arm_l=-170)

# ---------------- TRY 2: the slide pole -> POLE PAPA ----------------
@v
def V_try2(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["sunny"]; F = sc.A["frog"]
    Kd.update(x=160); F.update(x=760); C.update(x=1560)
    badge_ui(sc, 2, "THE POLE!", BLUE, None if u < 19.0 else False)
    if u < SLIDE2:
        P.update(nodraw=True)
        if u > 0.4: sc.word("HERE I COME!", 960, 360, 100, ORANGE, u - 0.4)
        Kd.update(look=(30, -60), arm=150, arm_l=-40)
    elif u < LET2:
        q = clamp((u - SLIDE2) / (BOT2 - SLIDE2)); hand = -200 + (FL - HANG - 30 + 200) * q * q
        spin = (u - SLIDE2) * 10
        P.update(x=POLEX + 90 * math.sin(spin), feet=hand + HANG, mirror=math.cos(spin) > 0, arm=170, arm_l=-170, noshadow=u < BOT2, mouth=0.9 if u < BOT2 + 0.6 else None,
                 laugh=u > BOT2 + 0.6, z=1 if math.cos(spin) > 0 else 5)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, POLEX + 220, P["feet"] - 400, 1, 3, 80) if u < BOT2 else None)
        if u < BOT2: sc.word("WHEEE!", POLEX + 360, 300, 110, BLUE, u - SLIDE2)
        else: sc.word("SPIN! SPIN! SPIN!", 1100, 300, 100, PURP, u - BOT2)
        if u > 4.6: Kd.update(laugh=True, arm=170, arm_l=-170)
    else:
        r = u - LET2; x_ = POLEX + 160 + 40 * math.sin(r * 3) * max(0.0, 1 - r / 6)
        P.update(x=x_, feet=FL, tilt=14 * math.sin(r * 3) * max(0.0, 1 - r / 6), blink=r < 0.8, arm=95, arm_l=-95, mouth=0.6 if 0.8 < r < 3 else None, laugh=r > 6.0, mirror=True)
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 6.0: sc.over.append(lambda img, d: ST.dizzy(d, x_, B.head_y(PS, FL) - 250, t, 120, 5))
        if 0.6 < r < 3.6: sc.word("POLE PAPA!", 1250, 340, 120, BLUE, r - 0.6)
        if r > 0.8: cheer(sc, "kid", u) if r < 5 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 1.2: C.update(laugh=True)
        if u > FROG2:
            q = u - FROG2
            if q < 0.6: fx, fy = arc((760, FL + 5), (POLEX, 300), q / 0.6, 200); F.update(x=fx, feet=fy, noshadow=True, z=6)
            elif q < 2.0: F.update(x=POLEX + 30, feet=300 + (B.head_y(PS, FL) - 240 - 300) * ((q - 0.6) / 1.4) ** 2, noshadow=True, z=6, rot=q * 6)
            else: F.update(x=x_, feet=B.head_y(PS, FL) - 240 - 10 * abs(math.sin(q * 5)), noshadow=True, z=8, arm=150, arm_l=-150, laugh=True)
            if 2.0 < q < 3.2: sc.word("BOING!", x_ + 200, 220, 100, GREEN, q - 2.0)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); sc.helmet = True
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "WEE-OO!", 170, RED, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "SPRAY!", 170, BLUE, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "RESCUE!", 180, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, SUC, y=300))
    for nm in ("kid", "papa", "sunny"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: op = (u * 1.25) % 1 < 0.5; a_.update(arm=170 if op else 95, arm_l=-170 if op else -95, mouth=0.8)
        if 5.4 < u < 8.4: a_.update(arm=95, arm_l=-95, laugh=True, tilt=10 * math.sin(u * 4))
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, feet=hop(u, 6, 40), laugh=True)
    if 5.4 < u < 8.4: sc.A["sunny"].update(splash=0.7)

@v
def V_froggy(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); F = sc.A["frog"]; C = sc.A["sunny"]
    sc.A["papa"].update(x=560, look=(40, -20)); C.update(x=760, look=(30, 10), mirror=True); sc.A["kid"].update(x=200, look=(40, -20))
    wig = 10.4 < u < 11.0; lift = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0; sh = 4.0 < u < 7.0
    def hels(img, d):
        for i, x in enumerate(HELX):
            xx = x + (90 * math.sin(u * 5 + i * 2.1) if sh else 0); yy = FL - 30 - (12 * abs(math.sin(t * 20)) if (wig and i == 0) else 0) - (260 * lift if i == 1 else 0)
            helmet(d, xx, yy, 1.5, [RED, YEL, RED][i])
    sc.over.append(hels)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (HELX[1], FL + 5), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=HELX[1], feet=FL + 5 - 60 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=0, noshadow=True)
        sc.word("SURPRISE!", HELX[1], 380, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, HELX[1], 600, u - 11.6, 26, seed=4))
    if sh: sc.word("SHUFFLE, SHUFFLE!", 1250, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (820, 140), "Which helmet is Froggy?", 90, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, HELX[i], 640, 90, [RED, ORANGE, RED][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", HELX[0], 560, 90, PINK, u - 10.4)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: full blast -> ROCKET PAPA (hook) -> Sunny's SPLISH-SPLASH catches him ----------------
RX3 = 900
def papa_feet3(u):
    if u < FULL3: return FL
    if u < TOP3: return FL - (FL - 700) * ease(clamp((u - FULL3) / (TOP3 - FULL3)))
    if u < OFF3: return 700 + 40 * math.sin((u - TOP3) * 3.2)
    return None
@v
def V_try3(sc):
    u, t = sc.u, sc.t; room(sc, cart=False, bts=False); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["sunny"]; F = sc.A["frog"]
    F.update(x=200); C.update(x=1300, mirror=False)
    badge_ui(sc, 3, "THE HOSE!", BLUE, None if u < 20.0 else False)
    feet = papa_feet3(u)
    kx = 140 + (HYX - 120 - 140) * ease(clamp((u - 5.8) / 1.4)) if u > 5.8 else 140
    Kd.update(x=kx, run=0.8 if 5.8 < u < 7.2 else 0.0)
    if feet is not None:
        px = RX3 + (40 * math.sin((u - TOP3) * 1.3) if u > TOP3 else 0)
        P.update(x=px, feet=feet, noshadow=u > FULL3, z=5, arm=95, arm_l=-95, mirror=True, laugh=u < FULL3, mouth=0.9 if u > FULL3 else None, brows=1 if u > FULL3 else 0,
                 tilt=6 * math.sin(u * 5) if u > FULL3 else 0)
        if P.get("mouth") is None: P.pop("mouth", None)
        nx, ny = px + 60, feet - 300
        sc.under.append(lambda img, d: hose(d, (HYX + 40, FL - 150), (nx - 30, ny), 140 if u < FULL3 else 40))
        if u < FULL3:
            sc.over.append(lambda img, d: nozzle(d, nx, ny, 0.3 if u < TURN3 else 0.0, 1.0))
            if TURN3 < u: sc.over.append(lambda img, d: [d.ellipse([nx + 90 + 40 * k - 8, ny - 10 + 14 * ((u * 4 + k * 0.3) % 1) * k - 8, nx + 90 + 40 * k + 8, ny - 10 + 14 * ((u * 4 + k * 0.3) % 1) * k + 8], fill=LK.WATER, outline=OUTL, width=2) for k in range(4)])
            if TURN3 < u: sc.word("DRIP... DRIP...", 1300, 300, 90, BLUE, u - TURN3)
        else:
            sc.mid.append(lambda img, d: jet(d, nx, ny + 60, FL + 10, t))
            sc.over.append(lambda img, d: nozzle(d, nx, ny, math.pi / 2, 1.0))
            sc.over.append(lambda img, d: LK.splash_front(d, nx, FL + 10, 0.5 + 0.1 * math.sin(t * 9), t, 260))
            if u < FULL3 + 1.2 and not sc.hook: sc.word("WHOOOSH!", 1300, 260, 120, BLUE, u - FULL3)
            if TOP3 + 0.4 < u and not sc.hook: sc.word("ROCKET PAPA!", 1360, 560, 120, BLUE, u - TOP3 - 0.4)
        if FULL3 < u < 5.8: Kd.update(arm=170, arm_l=-60, mouth=0.9, brows=1)
        if u > 7.4: Kd.update(arm=150, arm_l=-150, mirror=True, look=(30, 20))
        if u > OFF3 - 0.6: C.update(x=1300 - 260 * ease(clamp((u - OFF3 + 0.6) / 0.4)), arm=170, arm_l=-170, mouth=0.8)
    else:
        r = u - OFF3; fall = clamp(r / (CATCH3 - OFF3)); px = RX3 + 40 * math.sin((OFF3 - TOP3) * 1.3)
        top_f = 700 + 40 * math.sin((OFF3 - TOP3) * 3.2)
        feet = top_f + (FL - 220 - top_f) * fall ** 2 if u < CATCH3 else FL - 220 - 160 * abs(math.sin((u - CATCH3) * 4.5)) * max(0.0, 1 - (u - CATCH3) / 2.4)
        if u > CATCH3 + 2.6: feet = FL
        P.update(x=px, feet=feet, noshadow=True, z=5, arm=170, arm_l=-170, mouth=0.9 if u < CATCH3 + 0.6 else None, laugh=u > CATCH3 + 0.6, mirror=True)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.under.append(lambda img, d: hose(d, (HYX + 40, FL - 150), (px + 100, FL - 20), 10))
        k = clamp((u - STOMP3) / 0.4) * (1 - clamp((u - CATCH3 - 2.4) / 0.8))
        C.update(x=1180, splash=1.0 if u < CATCH3 + 1.6 else max(0.0, 1 - (u - CATCH3 - 1.6) / 0.6), arm=170, arm_l=-170, laugh=u > CATCH3 + 0.8,
                 mouth=0.8 if u < CATCH3 else None)
        if C.get("mouth") is None: C.pop("mouth", None)
        sc.under.append(lambda img, d: LK.splash_back(d, px, FL + 10, k, t, 360))
        sc.over.append(lambda img, d: LK.splash_front(d, px, FL + 10, k, t, 360))
        if STOMP3 < u < STOMP3 + 1.6 and not sc.hook: sc.word("SPLISH-SPLASH!", 700, 330, 110, BLUE, u - STOMP3)
        if CATCH3 < u < CATCH3 + 1.2: sc.word("SPLOOSH!", 560, 600, 120, SUC, u - CATCH3)
        if u > CATCH3 + 0.8: cheer(sc, "kid", u) if u < CATCH3 + 5 else Kd.update(laugh=True, arm=170, arm_l=-170)
        else: Kd.update(arm=150, arm_l=-150, mirror=True)
        if u > 15.0: P.update(arm=150 + 20 * math.sin(u * 8), arm_l=-150 - 20 * math.sin(u * 8))
        if u > 18.0: C.update(wink=u < 19.0)
    if 7.6 < u < 8.4 and not sc.hook: sc.word("TURN! TURN!", HYX, 560, 90, ORANGE, u - 7.6)

@v
def V_bonk(sc):
    room(sc); cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 180))

# ---------------- TRY 4: the truck ladder goes up too far -> LADDER PAPA (+ the roof kitty) ----------------
TIPF = (1580, 170)
ANG1, LN1 = math.atan2(TIPF[1] - LPV[1], TIPF[0] - LPV[0]), math.hypot(TIPF[0] - LPV[0], TIPF[1] - LPV[1])
def lad4(u):
    if u < EXT4: q = 0.0
    elif u < TOP4: q = ease(clamp((u - EXT4) / (TOP4 - EXT4)))
    elif u < DOWN4: q = 1.0
    elif u < LAND4: q = 1 - ease(clamp((u - DOWN4) / (LAND4 - DOWN4)))
    else: q = 0.0
    return ANG1 * q, 440 + (LN1 - 440) * q
@v
def V_try4(sc):
    u, t = sc.u, sc.t; ang, ln = lad4(u); tip = ladder_tip(ang, ln)
    room(sc, ang=ang, ln=ln, cart=False); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["sunny"]; F = sc.A["frog"]
    Kd.update(x=200); F.update(x=330); C.update(x=760, mirror=True)
    badge_ui(sc, 4, "THE LADDER!", RED, None if u < 17.0 else False)
    kit_on = KIT4 + 1.2 < u
    if not kit_on:
        if u < KIT4: kx, ky = 1780, 92
        else: kx, ky = arc((1780, 92), (tip[0] + 10, tip[1] + 60), (u - KIT4) / 1.2, 120)
        sc.back.append(lambda img, d: kitty(d, kx, ky, 0.6, t))
    sc.kitty = kit_on
    if u < EXT4: P.update(x=PX + (1540 - PX) * ease(clamp(u / 1.2)), run=0.6 if u < 1.2 else 0.0, laugh=True, arm=150, arm_l=-40)
    else:
        feet = min(FL, tip[1] + HANG)
        P.update(x=tip[0], feet=feet, arm=170, arm_l=-170, noshadow=feet < FL - 5, z=5, mirror=True,
                 laugh=u < 3.0 or u > LAND4, mouth=0.9 if 3.0 < u < TOP4 + 1 else None, brows=1 if 3.0 < u < TOP4 else 0, look=(0, 30) if u < TOP4 else (0, -30))
        if P.get("mouth") is None: P.pop("mouth", None)
        if 3.0 < u < TOP4: sc.word("UP, UP, UP!", 760, 300, 110, ORANGE, u - 3.0)
        if TOP4 < u < TOP4 + 3.0: sc.word("TOO HIGH!", 760, 300, 120, RED, u - TOP4)
        if TOP4 + 1.0 < u < TOP4 + 4.4: sc.word("LADDER PAPA!", 960, 620, 120, RED, u - TOP4 - 1.0)
        if KIT4 < u < KIT4 + 2.4: sc.word("MEOW!", 1300, 200, 110, ORANGE, u - KIT4)
        if u > 4.0: cheer(sc, "kid", u) if u < 8.0 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if u > TOP4 + 1: C.update(laugh=True)
        if DOWN4 < u < LAND4: sc.word("DOWN WE GO!", 760, 300, 100, GREEN, u - DOWN4)
        if u > LAND4: P.update(feet=hop(u - LAND4, 4, 16) if u < LAND4 + 1.6 else FL, x=tip[0])

@v
def V_sad(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760, feet=FL)
    sc.A["sunny"].update(x=1300, look=(-10, 20), brows=2, mirror=False)
    sc.A["kid"].update(brows=2, look=(20, 10), x=420, arm=120, arm_l=-30); sc.A["frog"].update(x=260)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); C = sc.A["sunny"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    C.update(x=1300, arm=150, arm_l=-40, look=(-10, 10)); P.update(look=(30, 10), x=700)
    sc.ui.append(LK.steps_ui(u, STEPS))
    if 1.0 < u < 3.6: sc.word("SAFETY!", 1000, 330, 90, RED, u - 1.0); C.update(arm=170, arm_l=-30); sc.over.append(lambda img, d: helmet(d, 1000, 470, 0.9))
    elif 3.6 <= u < 5.4: sc.word("ASK!", 1000, 330, 90, BLUE, u - 3.6); sc.over.append(lambda img, d: B.bubble(d, 1000, 450, "?", BLUE, 1.0))
    elif 5.4 <= u < 7.4: sc.word("ONE STEP!", 1000, 330, 90, ORANGE, u - 5.4); C.update(feet=FL - 40 * abs(math.sin(u * 4)))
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
        d.rounded_rectangle([440, 40, 1560, 200], radius=40, fill=(255, 255, 255), outline=OUTL, width=6)
        for k in range(10):
            x, y = ROW10[k]
            if k < n:
                q = clamp((t - CL_T[k]) / 0.5); bucket(d, x, y + 50 - 160 * (1 - q) * (1 - q), 0.75 * (0.6 + 0.4 * pop(t - CL_T[k], 0.3)))
            else: d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(240, 215, 215))
    sc.ui.append(row)
    for nm, x in (("kid", 300), ("papa", 760)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["sunny"].update(x=1560, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20)
    sc.A["frog"].update(x=460, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(CL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), ROW10[k][0], 280, 90, [RED, BLUE, ORANGE, GREEN, PURP][k % 5], t - ht)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy rides the hose reel cart onto Main Street ----------------
def cart_x(u):
    if u < ROLL_U: return RCX
    return RCX + 100 * (u - ROLL_U) + 150 * (u - ROLL_U) ** 2
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cx = cart_x(u)
    room(sc, cart=False); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; C = sc.A["sunny"]
    P.update(x=760); Kd.update(x=420); C.update(x=200, mirror=True); F.update(x=1000)
    if cx < W + 400: sc.mid.append(lambda img, d: reel_cart(d, cx, FL + 30, t, u > ROLL_U, 0.7))
    top = FL + 30 - 310 * 0.7
    if u < HOPIN_U: cheer(sc, "kid", u)
    elif u < HOPIN_U + 0.8: fx, fy = arc((1000, FL + 5), (RCX, top), (u - HOPIN_U) / 0.8, 320); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif cx < W + 200: F.update(x=cx, feet=top + 4 * math.sin(t * 9), z=7, noshadow=True, arm=150, arm_l=-150, laugh=True)
    else: F.update(nodraw=True)
    if ROLL_U < u < AWAY_U: sc.word("ROLL, ROLL!", 1000, 300, 110, RED, u - ROLL_U); sc.over.append(lambda img, d: ST.whoosh_lines(d, cx - 260, FL - 150, 1, 3, 120))
    if AWAY_U - 1.0 < u < AWAY_U + 1.0: sc.word("WHEEE!", 1500, 400, 110, GREEN, u - AWAY_U + 1.0)
    if u > ROLL_U: P.update(arm=170, arm_l=-60, look=(40, 0), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, 0), laugh=False)
    if 11.6 < u < 14.0: C.update(laugh=True)
    if 13.8 < u < 14.8: C.update(splash=0.6, mouth=0.8)
    if u > 14.0:
        P.update(x=760 + 1400 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=420 + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=960 + 1000 * ease(clamp((u - 15.4) / 2.0)))
        C.update(x=200 + 2000 * ease(clamp((u - 14.6) / 2.2)), run=1.0, mirror=True)

# ---------------- chase down Main Street ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def cart_ahead(sc, x, u, t):
    sc.mid.append(lambda img, d: reel_cart(d, x, FL + 30, t, True, 0.7))
    sc.actor("frog", "frog", x, FL + 30 - 310 * 0.7 + 4 * math.sin(t * 9), 0.45, z=0, noshadow=True, arm=150, arm_l=-150, laugh=True)
def cones(d, x):
    for k in range(3):
        cx_ = x - 150 + 150 * k
        d.polygon([(cx_ - 60, FL), (cx_ + 60, FL), (cx_ + 14, FL - 190), (cx_ - 14, FL - 190)], fill=ORANGE, outline=OUTL)
        d.line([(cx_ - 60, FL), (cx_ + 60, FL), (cx_ + 14, FL - 190), (cx_ - 14, FL - 190), (cx_ - 60, FL)], fill=OUTL, width=5)
        d.polygon([(cx_ - 40, FL - 70), (cx_ + 40, FL - 70), (cx_ + 30, FL - 110), (cx_ - 30, FL - 110)], fill=(255, 255, 255))
        d.rectangle([cx_ - 76, FL - 14, cx_ + 76, FL + 6], fill=ORANGE, outline=OUTL, width=4)
def banner(d, x):
    for px_ in (x - 420, x + 300): d.rectangle([px_ - 14, FL - 700, px_ + 14, FL + 10], fill=(110, 110, 125), outline=OUTL, width=4)
    d.polygon([(x - 406, FL - 600), (x + 286, FL - 600), (x + 270, FL - 430), (x - 390, FL - 430)], fill=(255, 255, 255), outline=OUTL)
    d.line([(x - 406, FL - 600), (x + 286, FL - 600), (x + 270, FL - 430), (x - 390, FL - 430), (x - 406, FL - 600)], fill=OUTL, width=6)
    B.big_text(d, (x - 60, FL - 515), "OPEN HOUSE!", 70, TRUCK, 1.0)
def puddle(d, x):
    d.ellipse([x - 330, FL - 18, x + 330, FL + 34], fill=LK.WATER, outline=OUTL, width=4)
    d.ellipse([x - 200, FL - 6, x - 40, FL + 10], fill=(200, 235, 255))
def box_stack(d, x):
    for k, (bx, by) in enumerate(((x - 120, FL), (x + 120, FL), (x, FL - 200))):
        d.rectangle([bx - 110, by - 200, bx + 110, by], fill=(215, 170, 110), outline=OUTL, width=6)
        d.line([(bx - 110, by - 160), (bx + 110, by - 160)], fill=(180, 135, 80), width=6)
        d.rectangle([bx - 20, by - 200, bx + 20, by - 160], fill=(235, 220, 180))
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    cart_ahead(sc, chase_hx(u), u, t)
    P = LK.runner(sc, "papa", PXC, FL, PS, u); Kd = LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    def at(ev): return gx(ev) - sc.scroll
    evs = [("hop", EV[0][1], cones, "back", "HOP!", PURP), ("duck", EV[1][1], banner, "over", "DUCK!", RED),
           ("slide", EV[2][1], puddle, "under", "SLIDE!", BLUE), ("bump", EV[3][1], box_stack, "mid", "FLUMP!", ORANGE)]
    if LK.chase_events(sc, P, Kd, u, PAPA_LAG, PXC, FL, evs, at): sc.box = True
    su = EV[3][1] + PAPA_LAG
    if su < u < su + 1.6: sc.word("BOX PAPA!", 1450, 430, 110, ORANGE, u - su - 0.3)
    su_at(sc, PXC + 330 + 20 * math.sin(u * 2), FL - abs(math.sin(u * 5 + 2)) * 18, z=3, mirror=True, run=1.0, arm=95, arm_l=-95, tilt=8)
    if 39.4 < u < 41.0: sc.A["sunny"].update(mouth=0.7)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT CART!", u + 0.3, RED, y=300))

def mini_truck(d, cx, cy, s, col, dots=False):
    d.rounded_rectangle([cx - 80 * s, cy - 30 * s, cx + 40 * s, cy + 30 * s], radius=int(8 * s), fill=col, outline=OUTL, width=4)
    d.polygon([(cx + 40 * s, cy - 30 * s), (cx + 70 * s, cy - 30 * s), (cx + 84 * s, cy), (cx + 84 * s, cy + 30 * s), (cx + 40 * s, cy + 30 * s)], fill=col, outline=OUTL)
    d.rectangle([cx + 48 * s, cy - 22 * s, cx + 68 * s, cy - 2 * s], fill=(180, 225, 255), outline=OUTL, width=2)
    for wx in (-50, 50): d.ellipse([cx + wx * s - 18 * s, cy + 14 * s, cx + wx * s + 18 * s, cy + 50 * s], fill=(50, 50, 60), outline=OUTL, width=3)
    d.line([(cx - 76 * s, cy - 40 * s), (cx + 30 * s, cy - 40 * s)], fill=CHROME, width=6)
    if dots:
        for k in range(6): d.ellipse([cx - 70 * s + 22 * k * s, cy - 14 * s + 14 * (k % 2) * s, cx - 58 * s + 22 * k * s, cy - 2 * s + 14 * (k % 2) * s], fill=[PINK, BLUE, YEL][k % 3])
@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    cart_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    LK.runner(sc, "papa", PXC, FL, PS, u); LK.runner(sc, "kid", KXC, FL, KS, u, 1.0); sc.box = True
    su_at(sc, PXC + 330, FL, z=3, mirror=True, run=1.0)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        mini_truck(d, cx, cy, s, [TRUCK, PURP, (255, 255, 255)][i], i == 2)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What color is a fire truck?", 84, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Red"), ("B", "Purple"), ("C", "Polka dots")], u - 1.0, 0 if u > 11.0 else None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "RED! Wee-oo, wee-oo!", 100, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + TL.dur["quiz"]) * SPEED + 600
    CXL = 1300
    if u < BUMP_U: vx = -200 + (CXL - 300 + 200) * ease(clamp(u / BUMP_U))
    else: vx = CXL - 300 - 40 * abs(math.sin((u - BUMP_U) * 4)) * max(0.0, 1 - (u - BUMP_U) / 2.0)
    k = pop(u - POOF_U, 0.3) * (1 - clamp((u - BUMP_U - 3.0) / 0.8)) if u > POOF_U else 0.0
    top = FL + 30 - 310 * 0.7
    sc.under.append(lambda img, d: LK.splash_back(d, CXL - 100, FL + 10, k, t, 360))
    sc.mid.append(lambda img, d: reel_cart(d, vx, FL + 30, t, u < BUMP_U, 0.7))
    sc.over.append(lambda img, d: LK.splash_front(d, CXL - 100, FL + 10, k, t, 360))
    if u < HOPF_U: sc.actor("frog", "frog", vx, top + 4 * math.sin(t * 9), 0.45, z=0, noshadow=True, arm=150, arm_l=-150)
    else:
        q = u - HOPF_U; fx, fy = arc((vx, top), (500, B.head_y(PS, FL) - 150), clamp(q / 0.7), 320)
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
    sc.box = u < 11.0
    sc.actor("star", "star", 900 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 800 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])

# ---------------- FINAL: junior firefighter badges + Ellie's rainbow spray ----------------
def badges_ui(sc, qs):
    def f(img, d):
        for k, nm in enumerate(("kid", "papa", "sunny")):
            if qs[k] <= 0.05: continue
            a_ = sc.A[nm]; hy = B.head_y(a_["s"], a_["feet"]) if nm != "sunny" else a_["feet"] - 160
            y = hy + (260 * a_["s"] if nm != "sunny" else 0)
            badge(d, a_["x"] + (40 if nm != "sunny" else 0), y, 30 * qs[k] * (1.4 if nm == "papa" else 1.1))
    sc.over.append(f)
def rainbow(d, q):
    cx, cy, r0 = 1150, 760, 520
    for k, c in enumerate(((235, 60, 60), (250, 150, 40), (250, 220, 60), (80, 190, 90), (70, 140, 230), (140, 90, 200))):
        r = r0 - 34 * k
        d.arc([cx - r, cy - r, cx + r, cy + r], 180, 180 + 180 * q, fill=c, width=32)
@v
def V_final(sc):
    u, t = sc.u, sc.t; room(sc)
    cast(sc, ellie=u > ELL_U); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["sunny"]
    Kd.update(x=260); P.update(x=640); C.update(x=1000, mirror=True); sc.A["frog"].update(x=420)
    qs = [pop(u - st, 0.35) if u > st else 0.0 for st, _ in TADA]
    badges_ui(sc, qs); sc.helmet = u > TADA[1][0]
    for k, (st, nm) in enumerate(TADA):
        if st < u < st + 1.6:
            sc.word("TA-DA!", sc.A[nm]["x"], 180, 110, [BLUE, RED, ORANGE][k], u - st)
            sc.A[nm].update(arm=170, arm_l=-170, laugh=True)
    if u > ELL_U:
        q = u - ELL_U; E = sc.A["ellie"]
        E.update(x=2100 - 400 * ease(clamp(q / 1.4)), run=0.6 if q < 1.4 else 0.0, laugh=q > 1.4, trunk=1.0 if 2.0 < q < 7 else 0.0, point=1.0 if 3.4 < q < 7 else 0.0,
                 mirror=False, flap=0.6 if q > 1.4 else 0.0)
        if 0.6 < q < 2.4: sc.word("TOOT-TOOT!", 1500, 300, 110, (150, 120, 200), q - 0.6)
        if q > 3.4:
            rq = clamp((q - 3.4) / 1.2)
            sc.back.append(lambda img, d: rainbow(d, rq))
            if q < 6: sc.over.append(lambda img, d: [d.ellipse([1600 - 120 * j - 10, 560 - 60 * math.sin(j * 0.5 + q * 4) - 10, 1600 - 120 * j + 10, 560 - 60 * math.sin(j * 0.5 + q * 4) + 10], fill=LK.WATER, outline=OUTL, width=2) for j in range(5)])
            if 3.6 < q < 6.0: sc.word("A RAINBOW!", 1150, 520, 110, PURP, q - 3.6)
        if q > 3.0: Kd.update(laugh=True, arm=170, arm_l=-170); P.update(laugh=True, arm=150, arm_l=-150)
    if u > 16.0: sc.word("PARTY TIME!", 960, 220, 120, SUC, u - 16.0); C.update(laugh=True, arm=170, arm_l=-170)

def done(sc): sc.back.append(lambda img, d: rainbow(d, 1.0)); badges_ui(sc, [1, 1, 1]); sc.helmet = True
@v
def V_dance(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc, ellie=True); done(sc)
    for i, (nm, x) in enumerate((("kid", 380), ("papa", 760), ("sunny", 1180))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st])
        sc.A[nm].update(feet=FL - (24 if st % 2 else 0))
    sc.A["sunny"].update(splash=[0.0, 0.4, 0.8, 0.4][int(u * 2) % 4])
    sc.A["ellie"].update(x=1640, feet=FL - (20 if int(u * 2) % 2 else 0), trunk=1.0 if int(u * 2) % 2 else 0.3, laugh=True, flap=0.6)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=600)
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "SIREN DANCE!", u + 0.4, RED, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word(["WEE-OO!", "WEE-OO!", "TOOT-TOOT!"][j], 960, 520, 120, [RED, BLUE, PURP][j], u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; room(sc); cast(sc, ellie=True); done(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 380), ("papa", 760)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["sunny"].update(x=1180 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 30, arm=150 + 25 * sw, arm_l=-150, laugh=True, splash=0.3 * abs(sw))
    sc.A["ellie"].update(x=1640, feet=FL - abs(math.sin(ph * math.pi / 2)) * 20, arm=150 + 25 * sw, arm_l=-150, laugh=True, trunk=0.5 + 0.5 * abs(sw))
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=600)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "FIRE STATION PARTY!", u + 0.4, RED, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc, ellie=True); done(sc)
    sc.A["papa"].update(x=760); sc.A["kid"].update(x=380); sc.A["frog"].update(x=560)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["sunny"].update(x=1180, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["ellie"].update(x=1640, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.A["star"].update(x=960, feet=600)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Sunny will be back! SPLISH-SPLASH!", 64, SUC, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["sunny"].update(splash=1.0, laugh=False, mouth=0.8)

def frame(t): return LK.frame(sys.modules[__name__], t)

# ---------------- covers ----------------
_stick = TY._stick
def _st_bg(cx, cy, blur=3, ang=0.0, ln=440):
    img = STATION.copy(); d = ImageDraw.Draw(img); truck(d, ang, ln); hydrant(d, HYX, FL - 70, 0.6)
    img = img.filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 220, 140), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=130)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """ROCKET PAPA?! - Papa rides a huge water jet high into the sky."""
    img = _st_bg(1000, 420); d = ImageDraw.Draw(img)
    jet(d, 1080, 560, 1090, 0.3, 50); LK.splash_front(d, 1080, 1080, 0.8, 0.3, 420)
    _stick(img, B.char_layer("papa", 0.78, mirror=True, mouth=0.9, arm=95, arm_l=-95, brows=1), 1020, 640, 12, rot=-6); d = ImageDraw.Draw(img)
    nozzle(d, 1080, 520, math.pi / 2, 1.4)
    hose(d, (420, 1000), (1050, 520), 200)
    S.sunny_sticker(img, 0.5, 1720, 1070, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=0.9, arm=170, arm_l=-60), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["ROCKET", "PAPA?!"], 350, 30, [165, 180], [BLUE, ORANGE])
    B.bubble(d, 1640, 90, "WHOOOSH!", BLUE, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """BOOTS PAPA?! - Papa stuck chest-deep in giant firefighter boots, Froggy peeks out."""
    img = _st_bg(1000, 520); d = ImageDraw.Draw(img)
    boots(d, 1000, 1080, 1.7)
    _stick(img, B.char_layer("papa", 0.86, mirror=True, mouth=0.9, arm=170, arm_l=-170, brows=1), 1000, 1350, 12); d = ImageDraw.Draw(img)
    boots_front(d, 1000, 1080, 1.7)
    img.paste(B.frog_img(0.55), (700, 520), B.frog_img(0.55))
    S.sunny_sticker(img, 0.5, 1720, 1070, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BOOTS", "PAPA?!"], 300, 30, [180, 180], [ORANGE, RED])
    B.bubble(d, 1680, 90, "PLONK!", RED, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """LADDER PAPA?! - Papa hangs from the top of the truck ladder, a kitty sits on his head."""
    img = _st_bg(1300, 360, ang=ANG1, ln=LN1); d = ImageDraw.Draw(img)
    tip = ladder_tip(ANG1, LN1)
    _stick(img, B.char_layer("papa", 0.74, mirror=True, mouth=0.9, arm=170, arm_l=-170, brows=1), tip[0], tip[1] + HANG, 12); d = ImageDraw.Draw(img)
    kitty(d, tip[0] + 10, B.head_y(0.74, tip[1] + HANG) - 150, 0.9, 0.3)
    S.sunny_sticker(img, 0.46, 900, 1070, 12, t=0.3, laugh=True, arm=170, arm_l=-170, mirror=True); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=0.9, arm=170, arm_l=-60), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["LADDER", "PAPA?!"], 350, 30, [165, 180], [RED, ORANGE])
    B.bubble(d, 520, 520, "MEOW!", ORANGE, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_fire_station_mix_up", (W, H))
