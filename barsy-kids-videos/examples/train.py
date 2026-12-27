"""Papa's Train Ride Mix-Up! (Fizz returns, Cammy visits) - 16:9 story cartoon, ~8 min (2026-12-24, third long video,
TOWN special place).
Setting: a sunny little town TRAIN STATION (brick station house with a clock, a long platform with a yellow safety line, a
red-and-blue passenger car waiting, a ticket machine, a luggage trolley, lamp posts, benches, flower boxes) and INSIDE the
train car (red seats, big windows with the countryside rolling by, luggage racks, ceiling lamps) + the long platform strip
for the chase and a dark baggage room.
Story: train ride day! PLAN ticket / platform / seat / window = CHOO CHOO -> Fizz zips out of the train door -> SONG 1
"Choo-Choo Day" -> count 5 suitcases -> TRY 1 Papa presses the ticket button again and again -> a mile of ticket = TICKET
PAPA -> TRY 2 the big suitcase up to the rack... it pops open, clothes rain, the suitcase lands on his head = SUITCASE
PAPA -> call & response CHOO! CHUG! TOOT! -> which lunchbox is Froggy in? -> TRY 3 Papa opens the window all the way ->
WHOOSH, the wind blows him down the aisle = WINDY PAPA (hook) -> sub BONK -> TRY 4 a dark tunnel... bumps and boings...
light: Papa is lying in the luggage rack = RACK PAPA -> sad -> Fizz: HOLD the rail / SIT in your seat / window a LITTLE /
TOGETHER -> SONG 2 "Ten Little Toots" (ten puffs) -> arrive -> TWIST Froggy hops onto the luggage trolley and it rolls down
the platform -> CHASE (suitcase pile HOP, low sign DUCK, wet floor SLIDE, flower stand = FLOWER PAPA) -> QUIZ "What says
CHOO CHOO?" -> the trolley rolls into the dark baggage room... Fizz GLOWS, it stops in the mail sacks -> Cammy pops out of
a poster, the train toots goodbye -> dance -> reprise party -> outro.
Hook (first 5 s): WINDY PAPA flying down the aisle -> "How did THIS happen?!" -> "Earlier that day..."."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import toys as TY
import lights as LT
import stars as SR
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE
heart, arc, hop, badge_ui, cheer = TY.heart, TY.arc, TY.hop, TY.badge_ui, TY.cheer
whoa, chimes, bonk = TY.whoa, TY.chimes, TY.bonk
Tf = LT.Tf
night_veil = SR.night_veil

W, H = 1920, 1080
FL = 950
PX, PS = 760, 0.74
BX, KS = 360, 0.62
FX, FS = 540, 0.5
ZX, ZS = 1000, 0.34
HOV = 170
CS = 0.38
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); MINT = (25, 160, 110); PINK = (240, 100, 160); TEAL = (20, 140, 155); VIO = (150, 60, 190)
LIME = (75, 150, 20); BRICK = (190, 90, 70)
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]
WINS = [(160, 600), (740, 1180), (1320, 1760)]
WY0, WY1 = 250, 560
TMX = 1560                    # ticket machine
TRX = 1250                    # luggage trolley

mel = S.mel
SONG1 = [
    mel("Grab a tick ~et, wait in line,", "C5 E5 G5 E5 C5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Here's the train, it's right on time!", "D5 F5 A5 F5 D5 E5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Choo, choo, chug ~ga, chug ~ga, toot,", "E5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Wheels go round and round the route!", "F5 E5 D5 C5 D5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Fizz goes zip a ~long the track,", "G5 A5 G5 E5 C5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Wave hel ~lo and wave come back!", "A5 G5 F5 E5 D5 E5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Choo ~choo day, it's choo ~choo day,", "G5 E5 C5 G5 E5 C5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("All a ~board, we're on our way!", "E5 F5 G5 A5 G5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, lit ~tle toots go by,", "C5 D5 E5 E5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, puff ~y in the sky,", "D5 E5 F5 F5 A5 F5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, chug ~ging up the hill,", "E5 F5 G5 G5 C6 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Lit ~tle train is chug ~ging still!", "A5 G5 F5 E5 D5 C5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, the whis ~tle blows,", "E5 E5 G5 E5 C5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, a ~way it goes!", "F5 F5 A5 F5 D5 E5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Ten small toots, now count with me,", "G5 A5 G5 E5 F5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Choo ~choo, choo ~choo, one, two, three!", "C6 A5 G5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Train ride fun with Fizz, hoo ~ray!", "E5 F5 G5 A5 G5 D5 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 116, 112, 122
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 16.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 21.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 17.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 17.0), ("chase", 47.0),
         ("quiz", 15.0), ("land", 18.0), ("final", 19.0), ("dance", 14.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
OPEN3, BLOW3, HIT3 = 2.4, 4.0, 7.6          # try3
HOOK_BEAT, HOOK_U = "try3", 4.6
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Train ride day!"), ("open", 3.4, "papa", "I'll be the best train rider!"), ("open", 7.0, "kid", "Tickets, seats, windows!"),
    ("open", 9.6, "papa", "Easy! Watch me!"),
    ("plan", 0.6, "papa", "Ticket, platform, seat..."), ("plan", 4.4, "kid", "...and the window!"), ("plan", 8.4, "star", "Choo choo!"),
    ("meet", 0.6, "kid", "Who's on the train?"), ("meet", 3.4, "fizz", "Zip, zap... GLOW TIME!"), ("meet", 6.4, "kid", "Fizz! Hooray!"),
    ("meet", 8.8, "fizz", "Can I ride too?"), ("meet", 11.2, "papa", "All aboard, Fizz!"), ("meet", 13.4, "fizz", "My first train ride!"),
    ("count", 0.6, "fizz", "Let's count suitcases!"), ("count", 9.0, "kid", "FIVE suitcases!"),
    ("try1", 0.6, "papa", "First, a ticket!"), ("try1", 3.2, "kid", "Just one press, Papa!"), ("try1", 5.8, "papa", "Press, press, press!"),
    ("try1", 11.0, "fizz", "A TICKET PAPA!"), ("try1", 14.8, "papa", "That's a lot of tickets!"), ("try1", 17.6, "frog", "Ribbit! A ticket scarf!"),
    ("try2", 0.6, "papa", "Bags up on the rack!"), ("try2", 3.2, "kid", "It's so heavy!"), ("try2", 5.4, "papa", "Up... up... UP!"),
    ("try2", 11.2, "fizz", "A SUITCASE PAPA!"), ("try2", 15.4, "papa", "Who turned off the lights?"),
    ("callresp", 0.6, "fizz", "Say it with us!"), ("callresp", 4.6, "fizz", "Now CHUG!"), ("callresp", 8.6, "kid", "And... TOOT!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "fizz", "In a lunchbox!"), ("froggy", 7.0, "fizz", "Which lunchbox is Froggy?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Surprise!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.4, "papa", "Fresh air! Window open!"), ("try3", 2.8, "kid", "Just a little, Papa!"),
    ("try3", 11.0, "fizz", "A WINDY PAPA!"), ("try3", 14.2, "kid", "Your fur is so fluffy!"), ("try3", 17.4, "papa", "I'm a dandelion!"),
    ("try4", 0.4, "kid", "A tunnel!"), ("try4", 2.6, "papa", "Don't worry, I'm here!"), ("try4", 10.4, "kid", "Papa? Where are you?"),
    ("try4", 12.6, "fizz", "A RACK PAPA!"), ("try4", 15.6, "papa", "Comfy up here!"),
    ("sad", 1.0, "papa", "Trains are too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "fizz", "I know train tricks!"), ("lesson", 3.6, "fizz", "Hold on, and sit down..."), ("lesson", 7.2, "fizz", "...window just a little!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "fizz", "Let's count toots!"),
    ("twist", 0.6, "papa", "We're here!"), ("twist", 3.2, "frog", "Ribbit! A trolley ride!"), ("twist", 6.2, "kid", "The trolley is rolling!"),
    ("twist", 9.0, "papa", "Come back, trolley!"), ("twist", 11.8, "fizz", "Follow that trolley!"), ("twist", 14.0, "fizz", "Zip, zap... GO!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "fizz", "Suitcases! HOP!"), ("chase", 12.4, "kid", "A low sign!"),
    ("chase", 16.6, "fizz", "DUCK!"), ("chase", 22.0, "kid", "A wet floor!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "fizz", "Flowers! Look out!"), ("chase", 36.6, "papa", "Flower hat!"), ("chase", 39.4, "fizz", "Zip, zap!"),
    ("chase", 44.0, "kid", "The baggage room!"),
    ("land", 0.8, "kid", "It's so dark!"), ("land", 3.0, "fizz", "GLOW TIME!"), ("land", 7.4, "kid", "There's the trolley!"),
    ("land", 10.8, "papa", "Hooray for Fizz!"), ("land", 14.2, "kid", "The best light!"),
    ("final", 0.6, "kid", "Look at that poster!"), ("final", 3.6, "cammy", "Surprise! It's me!"), ("final", 6.4, "kid", "Cammy!"),
    ("final", 9.2, "papa", "Bye bye, train!"), ("final", 12.4, "fizz", "Best ride ever!"), ("final", 15.6, "cammy", "Party time!"),
    ("dance", 1.8, "fizz", "Choo-choo train dance!"), ("dance", 5.0, "kid", "Chugga, chugga!"), ("dance", 9.2, "papa", "I'm the engine!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- outside the windows: the rolling countryside ----------------
LW = 3840
def make_land():
    img = Image.new("RGB", (LW, WY1 - WY0)); d = ImageDraw.Draw(img); h = WY1 - WY0
    for y in range(0, h, 4):
        q = y / h; d.rectangle([0, y, LW, y + 4], fill=(int(140 + 60 * q), int(205 + 30 * q), 255))
    rnd = random.Random(3)
    for k in range(9): cx_ = rnd.uniform(0, LW); d.ellipse([cx_ - 70, 30 + rnd.uniform(0, 40), cx_ + 70, 80 + rnd.uniform(0, 40)], fill=(255, 255, 255))
    for k in range(8): cx_ = k * 520 + 100; d.ellipse([cx_ - 400, 150, cx_ + 400, 420], fill=(120, 195, 120))
    d.rectangle([0, 230, LW, h], fill=(110, 190, 95))
    for k in range(22):
        tx = rnd.uniform(0, LW); ty = rnd.uniform(200, 250)
        if k % 3 == 0:
            d.rectangle([tx - 40, ty - 50, tx + 40, ty], fill=[(250, 240, 220), (255, 220, 200), (230, 240, 255)][k % 3], outline=OUTL, width=3)
            d.polygon([(tx - 50, ty - 50), (tx + 50, ty - 50), (tx, ty - 90)], fill=RED, outline=OUTL); d.rectangle([tx - 10, ty - 30, tx + 10, ty], fill=BLUE)
        else:
            d.rectangle([tx - 6, ty - 30, tx + 6, ty], fill=(120, 80, 50)); d.ellipse([tx - 34, ty - 90, tx + 34, ty - 24], fill=(50, 140, 70), outline=OUTL, width=3)
    for x in range(0, LW, 60): d.rectangle([x, 262, x + 8, 300], fill=(255, 255, 255));
    d.line([(0, 272), (LW, 272)], fill=(255, 255, 255), width=5); d.line([(0, 290), (LW, 290)], fill=(255, 255, 255), width=5)
    return img
LAND = make_land()
def windows(img, scroll, dark=0.0, open_=0.0):
    d = ImageDraw.Draw(img)
    for i, (x0, x1) in enumerate(WINS):
        off = int(scroll + x0) % LW
        crop = LAND.crop((off, 0, off + (x1 - x0), WY1 - WY0)) if off + (x1 - x0) <= LW else None
        if crop is None:
            crop = Image.new("RGB", (x1 - x0, WY1 - WY0)); a_ = LW - off; crop.paste(LAND.crop((off, 0, LW, WY1 - WY0)), (0, 0)); crop.paste(LAND.crop((0, 0, x1 - x0 - a_, WY1 - WY0)), (a_, 0))
        if dark > 0: crop = Image.blend(crop, Image.new("RGB", crop.size, (20, 20, 30)), clamp(dark))
        m = Image.new("L", crop.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, crop.width - 1, crop.height - 1], radius=40, fill=255)
        img.paste(crop, (x0, WY0), m)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([x0, WY0, x1, WY1], radius=40, outline=(200, 170, 110), width=16); d.rounded_rectangle([x0 - 6, WY0 - 6, x1 + 6, WY1 + 6], radius=44, outline=OUTL, width=4)
        if i == 1:
            # the top window pane slides down when open_
            py = WY0 + 10 + 130 * open_
            d.rectangle([x0 + 14, py, x1 - 14, py + 8], fill=(200, 170, 110), outline=OUTL, width=2)
            if open_ < 0.05: d.line([(x0 + 14, WY0 + 140), (x1 - 14, WY0 + 140)], fill=(200, 170, 110), width=10)
    return img

# ---------------- the train car ----------------
def make_car():
    img = Image.new("RGB", (W, H), (250, 240, 215)); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 120], fill=(235, 225, 200)); d.line([(0, 120), (W, 120)], fill=OUTL, width=4)
    for k in range(4): x = 240 + 480 * k; d.ellipse([x - 60, 70, x + 60, 120], fill=(255, 245, 190), outline=OUTL, width=4)
    d.rectangle([0, 600, W, 790], fill=(60, 150, 150)); d.line([(0, 600), (W, 600)], fill=OUTL, width=5)
    for x in range(0, W, 90): d.line([(x, 610), (x, 780)], fill=(50, 130, 130), width=4)
    d.rectangle([0, 790, W, H], fill=(150, 50, 60)); d.line([(0, 790), (W, 790)], fill=OUTL, width=5)
    for k in range(6): d.line([(0, 830 + 45 * k), (W, 830 + 45 * k)], fill=(130, 40, 50), width=3)
    # luggage racks
    for (x0, x1) in WINS:
        d.rectangle([x0 - 20, 175, x1 + 20, 190], fill=(200, 200, 210), outline=OUTL, width=4)
        for k in range(int((x1 - x0) / 40) + 1): d.line([(x0 - 10 + 40 * k, 190), (x0 - 10 + 40 * k, 214)], fill=(180, 180, 190), width=4)
        d.rectangle([x0 - 20, 210, x1 + 20, 220], fill=(200, 200, 210), outline=OUTL, width=3)
    # seats under the windows
    for (x0, x1) in WINS:
        for sx in (x0 + 10, (x0 + x1) / 2 + 10):
            d.rounded_rectangle([sx, 580, sx + (x1 - x0) / 2 - 20, 800], radius=30, fill=(220, 60, 60), outline=OUTL, width=5)
            d.rounded_rectangle([sx + 20, 600, sx + (x1 - x0) / 2 - 40, 640], radius=14, fill=(240, 90, 90))
    return img
CAR = make_car()
def car_bg(scroll, dark=0.0, open_=0.0):
    img = CAR.copy(); return windows(img, scroll, dark, open_)

# ---------------- the station ----------------
def train_body(d, x0, x1, y0=360, y1=790, col=RED, door=0.0):
    d.rounded_rectangle([x0, y0, x1, y1], radius=40, fill=col, outline=OUTL, width=7)
    d.rectangle([x0 + 6, y1 - 120, x1 - 6, y1 - 80], fill=(40, 70, 160))
    d.rounded_rectangle([x0 + 30, y0 - 40, x1 - 30, y0 + 20], radius=30, fill=(60, 60, 80), outline=OUTL, width=5)
    n = int((x1 - x0) / 230)
    for k in range(n):
        wx = x0 + 60 + 230 * k
        if abs(wx + 80 - (x0 + x1) / 2) < 140: continue
        d.rounded_rectangle([wx, y0 + 60, wx + 160, y0 + 200], radius=24, fill=(190, 230, 255), outline=OUTL, width=5)
        d.line([(wx + 20, y0 + 80), (wx + 60, y0 + 120)], fill=(255, 255, 255), width=6)
    cx_ = (x0 + x1) / 2
    d.rectangle([cx_ - 90, y0 + 50, cx_ + 90, y1 - 20], fill=(60, 50, 60), outline=OUTL, width=5)
    pw = 90 * (1 - door)
    if pw > 2:
        d.rectangle([cx_ - 90, y0 + 50, cx_ - 90 + pw, y1 - 20], fill=(240, 200, 60), outline=OUTL, width=4)
        d.rectangle([cx_ + 90 - pw, y0 + 50, cx_ + 90, y1 - 20], fill=(240, 200, 60), outline=OUTL, width=4)
def make_station():
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    for y in range(0, 800, 6): q = y / 800; d.rectangle([0, y, W, y + 6], fill=(int(120 + 80 * q), int(190 + 40 * q), 255))
    for (cx_, cy_) in ((300, 120), (900, 80), (1500, 140)): d.ellipse([cx_ - 90, cy_ - 30, cx_ + 90, cy_ + 30], fill=(255, 255, 255)); d.ellipse([cx_ - 40, cy_ - 60, cx_ + 60, cy_ + 10], fill=(255, 255, 255))
    for k in range(6): x = k * 360; d.rectangle([x, 520, x + 300, 800], fill=(180, 200, 230), outline=(150, 170, 200), width=3)
    # station house on the right
    d.rectangle([1340, 300, 1920, 800], fill=BRICK, outline=OUTL, width=6)
    for y in range(320, 800, 40): d.line([(1340, y), (1920, y)], fill=(170, 75, 60), width=2)
    d.polygon([(1300, 300), (1960, 300), (1880, 200), (1380, 200)], fill=(70, 90, 150), outline=OUTL)
    d.rounded_rectangle([1450, 230, 1820, 290], radius=14, fill=(255, 250, 230), outline=OUTL, width=5); B.big_text(d, (1635, 260), "STATION", 46, BLUE, 1.0)
    d.ellipse([1580, 110, 1690, 220], fill=(255, 255, 255), outline=OUTL, width=6); d.line([(1635, 165), (1635, 130)], fill=OUTL, width=5); d.line([(1635, 165), (1660, 175)], fill=OUTL, width=5)
    for wx in (1400, 1740): d.rounded_rectangle([wx, 400, wx + 130, 560], radius=20, fill=(190, 230, 255), outline=OUTL, width=5)
    d.rectangle([1590, 520, 1690, 800], fill=(120, 80, 50), outline=OUTL, width=5)
    # platform
    d.rectangle([0, 790, W, H], fill=(205, 205, 215)); d.line([(0, 790), (W, 790)], fill=OUTL, width=5)
    d.rectangle([0, 800, W, 822], fill=(255, 215, 60))
    for k in range(0, W, 120): d.line([(k, 830), (k - 60, H)], fill=(190, 190, 200), width=3)
    for lx in (120, 1270): d.rectangle([lx - 8, 380, lx + 8, 800], fill=(60, 70, 90)); d.ellipse([lx - 30, 350, lx + 30, 400], fill=(255, 245, 190), outline=OUTL, width=4)
    return img
STATION = make_station()
def ticket_machine(d, x=TMX, base=FL, blink=0.0):
    d.rounded_rectangle([x - 80, base - 330, x + 80, base], radius=20, fill=(60, 140, 210), outline=OUTL, width=6)
    d.rectangle([x - 56, base - 300, x + 56, base - 220], fill=(200, 240, 255) if blink < 0.5 else (255, 255, 180), outline=OUTL, width=4)
    B.big_text(d, (x, base - 260), "TICKETS", 24, BLUE, 1.0)
    d.ellipse([x - 26, base - 196, x + 26, base - 144], fill=RED if blink < 0.5 else (255, 120, 120), outline=OUTL, width=4)
    d.rectangle([x - 50, base - 110, x + 50, base - 94], fill=OUTL)
def suitcase(d, x, base, w=110, h=80, col=RED, open_=0.0, rot=0.0):
    T = Tf(x, base, 1.0, rot)
    body = [T(-w / 2, 0), T(w / 2, 0), T(w / 2, -h), T(-w / 2, -h)]
    d.polygon(body, fill=col, outline=OUTL); d.line(body + body[:1], fill=OUTL, width=5)
    hp = [T(-20, -h), T(-20, -h - 18), T(20, -h - 18), T(20, -h)]; d.line(hp, fill=OUTL, width=6)
    for sx in (-0.3, 0.3): d.line([T(sx * w, 0), T(sx * w, -h)], fill=tuple(int(c * 0.75) for c in col), width=6)
def trolley(d, x, base, roll=0.0, n=5, frog_spot=False):
    d.rectangle([x - 170, base - 60, x + 170, base - 40], fill=(120, 130, 150), outline=OUTL, width=5)
    d.line([(x + 170, base - 50), (x + 200, base - 260)], fill=OUTL, width=12); d.line([(x + 180, base - 260), (x + 230, base - 260)], fill=OUTL, width=12)
    for sx in (-1, 1):
        wx, wy, r = x + sx * 130, base - 22, 22
        d.ellipse([wx - r, wy - r, wx + r, wy + r], fill=(60, 60, 70), outline=OUTL, width=4)
        for j in range(3): a_ = roll + j * 2.1; d.line([(wx, wy), (wx + 16 * math.cos(a_), wy + 16 * math.sin(a_))], fill=(200, 200, 210), width=3)
    stack = [(0, -60, 300, 90, RED), (-20, -150, 240, 80, BLUE), (10, -230, 200, 70, YEL), (-10, -300, 160, 60, GREEN), (0, -360, 120, 50, PURP)]
    for k in range(min(n, 5)):
        dx, dy, w, h, col = stack[k]; suitcase(d, x + dx, base + dy, w, h, col)
def trolley_top(x, base, n=5):
    tops = [-150, -230, -300, -360, -410]; return base + tops[min(n, 5) - 1] if n > 0 else base - 60
def lunchbox(d, x, base, s=1.0, col=BLUE, lid=0.0):
    w, h = 110 * s, 110 * s
    d.rounded_rectangle([x - w, base - h, x + w, base], radius=int(16 * s), fill=col, outline=OUTL, width=max(2, int(6 * s)))
    d.rectangle([x - 24 * s, base - h * 0.6, x + 24 * s, base - h * 0.4], fill=(255, 255, 255), outline=OUTL, width=3)
    ly = base - h - 240 * lid
    d.rounded_rectangle([x - w - 8 * s, ly - 30 * s, x + w + 8 * s, ly], radius=int(14 * s), fill=tuple(int(c * 0.8) for c in col), outline=OUTL, width=max(2, int(5 * s)))
    d.arc([x - 50 * s, ly - 80 * s, x + 50 * s, ly - 10 * s], 180, 360, fill=OUTL, width=max(3, int(8 * s)))
def ticket_wrap(d, a, t, k=1.0):
    """long paper ticket ribbon wrapped round Papa."""
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); bot = a["feet"] - 20; top = hy + 120 * s
    n = int(9 * k)
    for j in range(n):
        y = bot - (bot - top) * j / 8; sl = 22 * (1 if j % 2 else -1)
        pts = [(x - 170, y + sl - 22), (x + 170, y - sl - 22), (x + 170, y - sl + 22), (x - 170, y + sl + 22)]
        d.polygon(pts, fill=(255, 245, 200), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=3)
        for q in range(4): xx = x - 120 + 80 * q; d.line([(xx, y - 12 + (sl * (-1 if xx > x else 1) * 0)), (xx, y + 12)], fill=(230, 160, 90), width=3)
    if k >= 1:
        d.polygon([(x + 160, top - 10), (x + 320, top + 120), (x + 300, top + 150), (x + 150, top + 30)], fill=(255, 245, 200), outline=OUTL)
def suitcase_head(d, a, t):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); tl = 6 * math.sin(t * 3)
    d.rounded_rectangle([x - 170 + tl, hy - 330, x + 170 + tl, hy - 70], radius=20, fill=ORANGE, outline=OUTL, width=7)
    for sx in (-0.3, 0.3): d.line([(x + sx * 340 + tl, hy - 330), (x + sx * 340 + tl, hy - 70)], fill=(200, 100, 30), width=8)
    d.line([(x - 20 + tl, hy - 330), (x - 20 + tl, hy - 355), (x + 20 + tl, hy - 355), (x + 20 + tl, hy - 330)], fill=OUTL, width=8)
    # a sock and a sun hat on top
    d.ellipse([x - 120, hy - 390, x + 20, hy - 340], fill=(255, 220, 90), outline=OUTL, width=4); d.ellipse([x - 90, hy - 420, x - 10, hy - 360], fill=(255, 220, 90), outline=OUTL, width=4)
    d.rounded_rectangle([x + 40, hy - 400, x + 90, hy - 330], radius=16, fill=(120, 200, 120), outline=OUTL, width=4)
def windy(d, a, t):
    """wild windblown fur tufts streaming to the left + a leaf."""
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); R = 175 * s / 0.74
    for k in range(7):
        an = math.radians(140 + 18 * k); bx, by = x + R * math.cos(an), hy - R * math.sin(an) * 0.95
        tx, ty = bx - 110 - 20 * math.sin(t * 25 + k), by - 20 + 25 * math.sin(t * 19 + k * 2)
        d.polygon([(bx, by - 22), (tx, ty), (bx + 6, by + 22)], fill=(245, 245, 250), outline=OUTL)
    lx, ly = x - R - 60, hy - R - 20
    d.ellipse([lx - 26, ly - 14, lx + 26, ly + 14], fill=(90, 190, 90), outline=OUTL, width=3)
def flower_hat(d, a, t):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 150 * s
    for k in range(7):
        fx_, fy_ = x - 120 + 40 * k, top + 10 * math.sin(k * 1.3) - 10
        for j in range(5): a_ = j * 1.256; d.ellipse([fx_ + 14 * math.cos(a_) - 12, fy_ + 14 * math.sin(a_) - 12, fx_ + 14 * math.cos(a_) + 12, fy_ + 14 * math.sin(a_) + 12], fill=RC[k % 6], outline=OUTL, width=2)
        d.ellipse([fx_ - 8, fy_ - 8, fx_ + 8, fy_ + 8], fill=YEL, outline=OUTL, width=2)
def puff(d, x, y, r=40, a_=1.0):
    for (dx, dy, rr) in ((-r * 0.6, 0, r * 0.7), (0, -r * 0.3, r), (r * 0.6, 0, r * 0.7)):
        d.ellipse([x + dx - rr, y + dy - rr, x + dx + rr, y + dy + rr], fill=(250, 250, 255), outline=(190, 195, 215), width=4)

# ---------------- audio ----------------
def swish(mix, st, amp=0.25): mix.add(st, S.whoosh(0.4, amp, True, seed=int(st * 7) % 50 + 2))
def glow(mix, st, amp=0.2): S.fizz_glow_sfx(mix, st, amp)
def buzz(mix, st, amp=0.05, dur=0.8): S.fizz_buzz_sfx(mix, st, amp, dur)
def clack(mix, a, b, amp=0.03):
    t = a
    while t < b: mix.tone(t, 150, 0.05, amp, "wood"); mix.tone(t + 0.18, 170, 0.05, amp, "wood"); t += 0.9
def toot(mix, st, amp=0.12, n=2):
    for k in range(n):
        for f in (440, 554, 659): mix.tone(st + 0.5 * k, f, 0.38, amp / 3, "flute")
def rattle(mix, a, b, amp=0.05):
    t = a
    while t < b: mix.tone(t, 180 + 30 * ((t * 13) % 2), 0.05, amp, "wood"); t += 0.09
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
    ST.bed(mix, T, T + 12, "calm", 0.32, 108); toot(mix, T + 0.2, 0.14); mix.add(T + 1.6, B.word_yay(), 0.6, mouth="kid")
    mix.add(T + 10.4, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 108)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    toot(mix, T + 10.0, 0.12)
REVEAL_U = 3.2
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + REVEAL_U, "sneaky", 0.32); mix.add(T + 0.6, S.whoosh(0.8, 0.2, False, seed=5))
    for st in (1.2, 2.0, 2.8): buzz(mix, T + st, 0.05, 0.4)
    glow(mix, T + REVEAL_U + 0.2, 0.3); mix.pop(T + REVEAL_U + 1.0, 0.4); chimes(mix, T + REVEAL_U + 1.2, 0.12)
    ST.bed(mix, T + REVEAL_U + 1.2, T + 16, "happy", 0.34, 112)
    mix.add(T + 6.4, B.word_yay(), 0.9, mouth="kid"); mix.add(T + 14.6, B.load_clip("ha_ha_ha"), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["fizz"] * 2 + ["all"] * 2, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] in (2, 6): toot(mix, L["t1"] - 1.0, 0.08, 1)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 108)
    for k, st in enumerate(COUNT_C): mix.thud(T + st, 0.2); mix.chime(T + st, (NOTE[["C5", "D5", "E5", "G5", "A5"][k]],), 0.12)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
PRESS1, SPEW1, WRAP1 = 2.0, 5.6, 8.0
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + SPEW1, "calm", 0.32, 108); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(8): mix.tone(T + PRESS1 + 0.45 * k, 1200, 0.06, 0.08, "glock")
    ST.bed(mix, T + SPEW1, T + WRAP1 + 0.6, "chase", 0.34)
    for k in range(int((WRAP1 - SPEW1) / 0.08)): mix.tone(T + SPEW1 + 0.08 * k, 900 + 40 * (k % 3), 0.04, 0.04, "wood")
    mix.add(T + WRAP1 - 1.2, S.whoosh(1.0, 0.3, True, seed=12)); S.hit(mix, T + WRAP1, 0.4); mix.add(T + WRAP1 + 0.2, whoa(3), 0.8, mouth="papa")
    ST.bed(mix, T + WRAP1 + 0.6, T + 21, "happy", 0.3, 112); mix.add(T + 12.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G5", "E5", "C5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
LIFT2, POP2, HEAD2 = 3.0, 7.6, 8.8
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + LIFT2, "calm", 0.3, 108); S.banner_sfx(mix, T + 0.2, 0.5)
    ST.bed(mix, T + LIFT2, T + POP2, "sneaky", 0.32, 104)
    for k in range(5): mix.tone(T + LIFT2 + 0.8 * k, 200 + 30 * k, 0.3, 0.08, "bass")
    mix.add(T + POP2, S.whistle_slide(500, 1500, 0.3, 0.12)); mix.pop(T + POP2, 0.5)
    for k in range(6): swish(mix, T + POP2 + 0.15 * k, 0.12)
    bonk(mix, T + HEAD2, 0.4); mix.thud(T + HEAD2, 0.4); mix.add(T + HEAD2 + 0.2, whoa(4), 0.8, mouth="papa")
    ST.bed(mix, T + HEAD2 + 0.8, T + 21, "happy", 0.3, 112); mix.add(T + 12.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G5", "E5", "C5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(3): toot(mix, T + 1.6 + 0.9 * k, 0.06, 1)
    clack(mix, T + 5.4, T + 8.4, 0.08); toot(mix, T + 9.6, 0.14, 2)
    chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
LBX = [1500, 1170, 840]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); clack(mix, T, T + 17, 0.02); mix.boing(T + 1.2, 0.4); mix.tone(T + 2.0, 900, 0.08, 0.1, "glock")
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.12)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12); mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + OPEN3, "happy", 0.34, 116); S.banner_sfx(mix, T + 0.1, 0.5); clack(mix, T, T + 22, 0.03)
    mix.add(T + OPEN3, S.whistle_slide(400, 300, 0.5, 0.08))
    ST.bed(mix, T + BLOW3, T + HIT3, "chase", 0.38)
    mix.add(T + BLOW3 - 0.4, S.whoosh(1.4, 0.6, False, seed=31)); mix.add(T + BLOW3 + 1.0, S.whoosh(1.4, 0.5, False, seed=32)); mix.add(T + BLOW3 + 2.2, S.whoosh(1.4, 0.5, False, seed=33))
    mix.add(T + BLOW3 + 0.2, whoa(6), 0.8, mouth="papa")
    S.hit(mix, T + HIT3, 0.6); mix.thud(T + HIT3, 0.5); mix.boing(T + HIT3 + 0.2, 0.4)
    mix.add(T + HIT3 + 1.4, S.whistle_slide(300, 500, 0.3, 0.08)); mix.thud(T + HIT3 + 1.7, 0.2)
    ST.bed(mix, T + HIT3 + 1.0, T + 22, "happy", 0.3, 116); mix.add(T + 12.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.clap(T + 19.4 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
DARK4, LIGHT4 = 1.6, 9.6
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + DARK4, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.5); toot(mix, T + 0.2, 0.12)
    mix.add(T + DARK4, S.whoosh(1.0, 0.4, False, seed=9)); clack(mix, T, T + 19, 0.04)
    ST.bed(mix, T + DARK4, T + LIGHT4, "sneaky", 0.3, 96)
    for k, st in enumerate((4.6, 5.4, 6.1, 6.9, 7.6, 8.4)):
        if k % 3 == 0: mix.thud(T + st, 0.3)
        elif k % 3 == 1: mix.boing(T + st, 0.3)
        else: bonk(mix, T + st, 0.3)
    mix.add(T + 5.0, whoa(2), 0.6, mouth="papa")
    mix.add(T + LIGHT4, S.whoosh(0.6, 0.3, False, seed=10)); chimes(mix, T + LIGHT4 + 0.2, 0.12)
    ST.bed(mix, T + LIGHT4 + 0.6, T + 19, "happy", 0.3, 112); mix.add(T + 13.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80); clack(mix, T, T + 9, 0.02)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("HOLD the rail", 1.0, 3.0), ("SIT in your seat", 3.6, 5.0), ("Window a LITTLE", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 104); clack(mix, T, T + 22, 0.02); glow(mix, T + 0.2, 0.1)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
GL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): GL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["fizz"] * 2 + ["all"] * 6, chords=("C", "F", "G", "C"))
    for k, ht in enumerate(GL_T): mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.18, 0.07, "flute")
    toot(mix, L2[7]["t0"] + 0.2, 0.12)
HOPIN_U, AWAY_U = 2.4, 4.6
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + AWAY_U, "happy", 0.32, 112); toot(mix, T + 0.3, 0.1); mix.boing(T + HOPIN_U, 0.5); mix.thud(T + HOPIN_U + 0.8, 0.2)
    mix.add(T + AWAY_U, S.whistle_slide(300, 900, 0.8, 0.1)); rattle(mix, T + AWAY_U, T + 9, 0.05)
    ST.bed(mix, T + AWAY_U + 0.4, T + 17, "chase", 0.34); glow(mix, T + 14.0, 0.2)
CASE_U, SIGN_U, WET_U, FLOW_U = 8.0, 17.0, 26.0, 32.0
HX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    rattle(mix, T, T + 47, 0.02)
    bu = CASE_U + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = SIGN_U + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = WET_U + PAPA_LAG; mix.add(T + tu, S.whistle_slide(500, 1400, 1.0, 0.12)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = FLOW_U + PAPA_LAG; mix.thud(T + su, 0.3); mix.pop(T + su + 0.3, 0.3); chimes(mix, T + su + 0.4, 0.08)
    glow(mix, T + 39.6, 0.2); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); toot(mix, T + 11.2, 0.14); mix.riser(T + 12.0, 2.5, 0.12)
GLOW_U, STOP_U, HOPF_U = 3.0, 6.4, 8.6
@a
def A_land(mix, T):
    ST.bed(mix, T, T + GLOW_U, "sneaky", 0.3, 96)
    glow(mix, T + GLOW_U, 0.34); mix.riser(T + GLOW_U - 0.6, 0.6, 0.1)
    rattle(mix, T + GLOW_U + 0.6, T + STOP_U, 0.05); mix.thud(T + STOP_U, 0.3); mix.add(T + STOP_U, S.whoosh(0.4, 0.2, False, seed=7))
    ST.bed(mix, T + STOP_U, T + 18, "happy", 0.3, 116)
    mix.boing(T + HOPF_U, 0.5); mix.pop(T + HOPF_U + 0.7, 0.5); chimes(mix, T + HOPF_U + 0.8, 0.14)
    mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
CAM_U, GOODBYE_U = 2.6, 8.6
@a
def A_final(mix, T):
    ST.bed(mix, T, T + CAM_U, "sneaky", 0.3, 100)
    S.cammy_switch_sfx(mix, T + CAM_U, 0.2); S.cammy_blink_sfx(mix, T + CAM_U + 0.6, 0.15); chimes(mix, T + CAM_U + 0.8, 0.12)
    ST.bed(mix, T + CAM_U + 0.6, T + 19, "happy", 0.34, 112); mix.add(T + 6.6, B.word_yay(), 1.0, mouth="kid")
    toot(mix, T + GOODBYE_U, 0.16, 3); rattle(mix, T + GOODBYE_U + 1.0, T + GOODBYE_U + 4.0, 0.03)
    mix.add(T + 17.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124); clack(mix, T, T + 14, 0.05)
    toot(mix, T + 4.0, 0.08, 1); toot(mix, T + 8.0, 0.08, 1); mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); toot(mix, e + 3.0, 0.1); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    glow(mix, T + 9.0, 0.16)

MOUTH = {}

# ---------------- scene helpers ----------------
def fz_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=False); k.update(kw); s = k.pop("s", ZS)
    return sc.actor("fizz", "fizz", x, feet, s, **k)
def cam_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=True); k.update(kw); s = k.pop("s", CS)
    return sc.actor("cammy", "cammy", x, feet, s, **k)
def station(sc, train=True, door=0.0, tm=True, troll=True, n=5, train_x=0.0):
    t = sc.t; sc.bg = "station"
    if train: sc.back.append(lambda img, d: train_body(d, -80 + train_x, 1260 + train_x, door=door))
    if tm: sc.back.append(lambda img, d: ticket_machine(d, TMX, FL - 10))
    if troll: sc.back.append(lambda img, d: trolley(d, TRX, FL - 10, 0, n))
def car(sc, moving=True, dark=0.0, open_=0.0):
    sc.bg = "car"; sc.car_scroll = (sc.te * 260.0) if moving else 0.0; sc.car_dark = dark; sc.car_open = open_
def cast(sc, papa=True, kid=True, frog=True, star=True, fizz=True):
    t = sc.t; br = math.sin(t * 2.2)
    if fizz is True: fizz = sc.te >= TL["meet"] + REVEAL_U
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 1000 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if fizz: fz_at(sc, (1300 if sc.bg == "car" else ZX) + 20 * math.sin(t * 1.1), FL - HOV + 14 * math.sin(t * 2.3), z=3, arm=30 + 8 * br, mirror=True)
def hand(px, feet=FL, s=PS): return px + 230 * s / 0.74, B.head_y(s, feet) + 250 * s / 0.74
V = {}
def v(f): V[f.__name__[2:]] = f; return f

@v
def V_open(sc):
    u, t = sc.u, sc.t; tx = -1400 * (1 - ease(clamp(u / 2.4))); station(sc, train_x=tx); cast(sc, fizz=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    if u < 2.6: sc.over.append(lambda img, d: [puff(d, 1100 + tx + 60 * k, 280 - 60 * k - 30 * u, 40 + 10 * k) for k in range(3)])
    if u < 3.4: Kd.update(arm=170, arm_l=-170, laugh=u > 0.8, feet=hop(u, 6, 30))
    if 3.4 < u < 7.0: P.update(arm=150, arm_l=-40, laugh=True, look=(30, -40))
    if 7.0 < u < 9.4: Kd.update(arm=170, arm_l=-60, mouth=0.8)
    if u > 9.6: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    if u < 2.0: sc.word("CHOO CHOO!", 900, 220, 130, RED, u)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 560, "Train Ride Day!", 120, pop(u - 2.0, 0.4) * (1 - clamp((u - 3.8) / 0.4))) if 2.0 < u < 4.2 else None)
    if 7.2 < u < 8.0: sc.word("TICKETS!", TMX, 520, 80, BLUE, u - 7.2)
    if 7.9 < u < 8.7: sc.word("SEATS!", 600, 330, 80, ORANGE, u - 7.9)
    if 8.6 < u < 9.4: sc.word("WINDOWS!", 1000, 330, 80, GREEN, u - 8.6)

@v
def V_sub(sc): station(sc); cast(sc, fizz=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0: d.rectangle([cx - 40, cy - 22, cx + 40, cy + 22], fill=(255, 245, 200), outline=OUTL, width=4); d.line([(cx + 10, cy - 22), (cx + 10, cy + 22)], fill=OUTL, width=3)
        elif k == 1: d.rectangle([cx - 44, cy + 6, cx + 44, cy + 22], fill=(255, 215, 60), outline=OUTL, width=3); d.rectangle([cx - 44, cy - 30, cx + 44, cy + 6], fill=(205, 205, 215), outline=OUTL, width=3)
        elif k == 2: d.rounded_rectangle([cx - 34, cy - 34, cx + 34, cy + 34], radius=12, fill=RED, outline=OUTL, width=4)
        elif k == 3: d.rounded_rectangle([cx - 40, cy - 30, cx + 40, cy + 30], radius=12, fill=(190, 230, 255), outline=OUTL, width=4)
        else: d.rounded_rectangle([cx - 46, cy - 30, cx + 46, cy + 26], radius=14, fill=RED, outline=OUTL, width=4); puff(d, cx + 20, cy - 46, 16)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        B.big_text(d, (cx, cy + 100), ["TICKET", "PLATFORM", "SEAT", "WINDOW", "CHOO!"][k], 30, BLUE if k < 4 else ORANGE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; station(sc); cast(sc, fizz=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1420, 300, 860, 330, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(arm=150, arm_l=-40)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1420, 560), "= CHOO CHOO!", 80, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; door = clamp((u - 0.4) / 0.8); station(sc, door=door); cast(sc, fizz=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    for nm in ("kid", "papa"): sc.A[nm].update(look=(-30, -30))
    if u < REVEAL_U:
        if u > 1.0: sc.over.append(lambda img, d: SR.firefly_dot(d, 590 + 60 * math.sin(u * 5), 560 + 40 * math.sin(u * 7), t, 0, 16))
        if u > 0.6: sc.word("WHO'S THAT?!", 590, 240, 110, ORANGE, u - 0.6)
        Kd.update(arm=150, arm_l=-40, look=(30, -30))
    else:
        q = u - REVEAL_U
        if q < 1.4:
            k = clamp(q / 1.2); fx, fy = arc((590, 760), (ZX, FL - HOV), k, 260)
            fz_at(sc, fx, fy, glow=1.0, arm=170, arm_l=-170, z=5, s=ZS * (0.4 + 0.6 * k), mirror=True)
            sc.over.append(lambda img, d: [B.star(d, fx + 200 * math.cos(j * 1.25 + q * 4), fy - 260 + 150 * math.sin(j * 1.25 + q * 4), 24, RC[j % 6]) for j in range(6)])
            sc.word("GLOW TIME!", 1150, 220, 130, LIME, q)
        else:
            fz_at(sc, ZX, FL - HOV + 12 * math.sin(t * 2.3), laugh=6.0 < u < 8.6 or u > 13.4, arm=160 if u < 8.6 else 95, arm_l=-60, glow=0.6, z=6, look=(-30, 0))
            if 6.0 < u < 8.6: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 26))
            if 11.2 < u < 13.4: P.update(arm=150, arm_l=-150, laugh=True)
            for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -20))

@v
def V_song1(sc):
    t = sc.t; station(sc, door=1.0); cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 360), ("papa", 760)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    C = sc.A["fizz"]; C.update(x=ZX + 80 * math.sin(ph * math.pi / 4), laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - HOV - abs(math.sin(ph * math.pi + 1)) * 60, glow=0.5 + 0.5 * abs(sw))
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li in (2, 3, 6):
        for nm in ("kid", "papa"): sc.A[nm].update(arm=95 + 40 * math.sin(ph * math.pi), arm_l=-95 + 40 * math.sin(ph * math.pi))
        sc.over.append(lambda img, d: [puff(d, 300 + 260 * k, 200 + 30 * math.sin(t * 2 + k), 34) for k in range(3)])

@v
def V_count(sc):
    u, t = sc.u, sc.t; n = sum(1 for st in COUNT_C if u >= st + 0.3)
    station(sc, door=1.0, n=n); cast(sc); C = sc.A["fizz"]
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -20))
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), TRX + 280, 760 - 80 * k, 110, RC[k], u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=170, arm_l=-40, feet=hop(u - st, 6, 30))
    if 1.0 < u < 8.0: C.update(arm=170, arm_l=-40, glow=0.8)
    def ui(img, d):
        for k in range(5):
            x = 100 + k * 110
            d.ellipse([x - 40, 60, x + 40, 140], fill=(255, 245, 200) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: suitcase(d, x, 126, 50, 36, RC[k])
        if u > 8.6: B.big_text(d, (W / 2, 560), "5 suitcases!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        C.update(laugh=True, glow=1.0 if 9.4 < u < 10.4 else 0.5)

# ---------------- TRY 1: the ticket machine -> TICKET PAPA ----------------
@v
def V_try1(sc):
    u, t = sc.u, sc.t
    blink = 1.0 if (PRESS1 < u < SPEW1 and (u * 4) % 2 < 1) else 0.0
    station(sc, door=1.0, tm=False); sc.back.append(lambda img, d: ticket_machine(d, TMX, FL - 10, blink))
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["fizz"]; F = sc.A["frog"]
    C.update(x=1050, feet=FL - HOV - 160)
    badge_ui(sc, 1, "THE TICKET!", BLUE, None if u < 19.0 else False)
    px = TMX - 260
    if u < 1.6: P.update(x=PX + (px - PX) * ease(u / 1.6), run=0.6, laugh=True)
    elif u < WRAP1:
        P.update(x=px, arm=100 + (40 if (u * 4) % 2 < 1 and u < SPEW1 else 0), arm_l=-30, look=(40, -10), laugh=u < SPEW1, brows=1 if u > SPEW1 else 0, mouth=0.8 if u > SPEW1 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        if PRESS1 < u < SPEW1:
            for j in range(int((u - PRESS1) / 0.45) + 1): pass
            sc.word("PRESS! PRESS! PRESS!", TMX - 300, 420, 80, RED, u - PRESS1)
        if u > SPEW1:
            q = u - SPEW1; L = min(1300, 500 * q)
            def ribbon(img, d):
                x0, y0 = TMX - 50, FL - 100
                pts = [(x0 - k * 20, y0 + 40 * math.sin(k * 0.8 + u * 6)) for k in range(int(L / 20))]
                for k in range(len(pts) - 1): d.line([pts[k], pts[k + 1]], fill=OUTL, width=44)
                for k in range(len(pts) - 1): d.line([pts[k], pts[k + 1]], fill=(255, 245, 200), width=36)
            sc.over.append(ribbon); sc.word("BRRRRRR!", TMX, 420, 120, ORANGE, q)
            if q > 1.2: P.update(rot=20 * math.sin(q * 8), tilt=0, arm=170, arm_l=-170)
        if 3.0 < u < 5.4: Kd.update(arm=150, arm_l=-40)
    else:
        r = u - WRAP1
        P.update(x=px, arm=0, arm_l=0, brows=1 if r < 2 else 0, mouth=0.9 if r < 1.0 else None, laugh=r > 6.0, feet=FL - (abs(math.sin(r * 4.5)) * 30 if 2.0 < r < 5.0 else 0), tilt=5 * math.sin(r * 3))
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.ticket = clamp(r / 0.6)
        if r < 1.0: sc.word("WRAP!", px, 260, 140, RED, r); sc.shake = 5 * (1 - r)
        if 2.8 < r < 5.8: sc.word("TICKET PAPA!", 1050, 250, 130, BLUE, r - 2.8)
        if r > 1.4: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 3.0: C.update(laugh=True)
        if 8.8 < r < 12.0:
            q = r - 8.8; fx, fy = arc((FX, FL + 5), (px + 170, B.head_y(PS, FL) + 180), clamp(q / 0.7), 220)
            F.update(x=fx, feet=fy, z=8, noshadow=True, laugh=q > 0.7)
            if q > 0.7: sc.over.append(lambda img, d: d.polygon([(px + 130, B.head_y(PS, FL) + 150), (px + 260, B.head_y(PS, FL) + 230), (px + 240, B.head_y(PS, FL) + 260), (px + 120, B.head_y(PS, FL) + 190)], fill=(255, 245, 200), outline=OUTL))

# ---------------- TRY 2: the heavy suitcase -> SUITCASE PAPA ----------------
@v
def V_try2(sc):
    u, t = sc.u, sc.t; car(sc); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["fizz"]
    badge_ui(sc, 2, "THE SUITCASE!", ORANGE, None if u < 19.0 else False)
    px = 960; P.update(x=px)
    if u < LIFT2:
        P.update(arm=40, arm_l=-40, look=(20, 20), laugh=u < 1.6)
        sc.mid.append(lambda img, d: suitcase(d, px + 60, FL + 10, 240, 170, ORANGE))
    elif u < POP2:
        q = (u - LIFT2) / (POP2 - LIFT2); yy = FL + 10 - 640 * ease(q) + 30 * math.sin(u * 9) * (1 - q)
        P.update(arm=170, arm_l=-170, look=(0, -40), brows=1, mouth=0.8, feet=FL, tilt=6 * math.sin(u * 7))
        sc.mid.append(lambda img, d: suitcase(d, px, yy, 240, 170, ORANGE, rot=8 * math.sin(u * 7)))
        if 5.4 < u < POP2: sc.word("UP... UP... UP!", px, 140, 100, PURP, u - 5.4)
        Kd.update(arm=150, arm_l=-40, brows=1, look=(30, -40))
    else:
        r = u - POP2
        if u < HEAD2:
            q = (u - POP2) / (HEAD2 - POP2)
            sc.mid.append(lambda img, d: suitcase(d, px, FL + 10 - 640 + 300 * q * q, 240, 170, ORANGE, rot=40 * q))
            P.update(arm=170, arm_l=-170, mouth=1.0, brows=1)
            sc.word("POP!", px, 200, 140, RED, r)
        else:
            r2 = u - HEAD2
            sc.suit = True
            P.update(arm=95 + 30 * math.sin(r2 * 5) if r2 < 6 else 150, arm_l=-95 if r2 < 6 else -150, tilt=5 * math.sin(r2 * 2), x=px + 40 * math.sin(r2 * 1.3) if r2 < 6 else px)
            if r2 < 1.0: sc.word("BONK!", px, 200, 140, ORANGE, r2); sc.shake = 6 * (1 - r2)
            if 1.8 < r2 < 4.8: sc.word("SUITCASE PAPA!", 1100, 250, 120, ORANGE, r2 - 1.8)
            if r2 > 1.0: cheer(sc, "kid", u) if r2 < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
            if r2 > 2.0: C.update(laugh=True)
        if r < 2.4:
            sc.over.append(lambda img, d: [clothes(d, j, px - 300 + 120 * j + 40 * math.sin(r * 3 + j), 120 + 380 * r + 30 * math.sin(j * 2), r * 3 + j) for j in range(6)])
def clothes(d, j, x, y, rot):
    if j % 3 == 0: d.ellipse([x - 30, y - 16, x + 30, y + 16], fill=(255, 220, 90), outline=OUTL, width=4); d.ellipse([x + 10, y - 40, x + 40, y], fill=(255, 220, 90), outline=OUTL, width=4)
    elif j % 3 == 1: d.chord([x - 50, y - 30, x + 50, y + 30], 180, 360, fill=(250, 200, 120), outline=OUTL, width=4); d.ellipse([x - 70, y - 6, x + 70, y + 14], fill=(250, 200, 120), outline=OUTL, width=4)
    else: d.rounded_rectangle([x - 40, y - 30, x + 40, y + 30], radius=12, fill=(120, 200, 120), outline=OUTL, width=4)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; car(sc); cast(sc); C = sc.A["fizz"]
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "CHOO!", 170, RED, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "CHUG!", 170, BLUE, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "TOOT TOOT!", 170, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, VIO, y=300))
    for nm in ("kid", "papa", "fizz"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: a_.update(arm=170, arm_l=-40, laugh=True)
        if 5.4 < u < 8.4: op = (u * 3) % 1 < 0.5; a_.update(arm=95 if op else 60, arm_l=-60 if op else -95, tilt=8 if op else -8)
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, laugh=True)
    if 9.4 < u < 13.4: sc.over.append(lambda img, d: [puff(d, 400 + 380 * k, 420 - 40 * ((u * 1.2 + k) % 2), 40) for k in range(4)])

@v
def V_froggy(sc):
    u, t = sc.u, sc.t; car(sc); cast(sc); F = sc.A["frog"]; C = sc.A["fizz"]
    sc.A["papa"].update(x=560, look=(40, -20)); C.update(x=1780, look=(-30, 10)); sc.A["kid"].update(x=260, look=(40, -20))
    sc.A["star"].update(x=700, feet=260)
    wig = 10.4 < u < 11.0; lift = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0; sh = 4.0 < u < 7.0
    def boxes(img, d):
        for i, x in enumerate(LBX):
            xx = x + (90 * math.sin(u * 5 + i * 2.1) if sh else 0); yy = FL + 10 - (12 * abs(math.sin(t * 20)) if (wig and i == 2) else 0)
            lunchbox(d, xx, yy, 1.0, [BLUE, RED, GREEN][i], lift if i == 1 else 0.0)
    sc.over.append(boxes)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (LBX[1], FL - 40), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=LBX[1], feet=FL - 40 - 120 * math.sin(math.pi * clamp((u - 11.6) / 0.6)) if u < 12.2 else FL - 100, z=9, noshadow=True)
        sc.word("SURPRISE!", LBX[1], 380, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, LBX[1], 600, u - 11.6, 26, seed=4))
    if sh: sc.word("SHUFFLE, SHUFFLE!", 1170, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Which lunchbox is Froggy?", 96, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, LBX[i], 700, 90, [RED, BLUE, ORANGE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", LBX[2], 620, 90, PINK, u - 10.4)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the window all the way open -> WINDY PAPA (hook) ----------------
@v
def V_try3(sc):
    u, t = sc.u, sc.t
    op = clamp((u - OPEN3) / 1.0) if u < HIT3 + 1.2 else clamp(1 - (u - HIT3 - 1.2) / 0.6)
    car(sc, open_=op); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["fizz"]
    badge_ui(sc, 3, "FRESH AIR!", TEAL, None if u < 20.0 else False)
    Kd.update(x=1500, mirror=False, look=(-40, -10)); C.update(x=1750, feet=FL - HOV - 100, mirror=False); sc.A["frog"].update(x=1680)
    wx = (WINS[1][0] + WINS[1][1]) / 2
    if u < OPEN3: P.update(x=wx + 100 * clamp(u / 1.2), laugh=True, arm=150, arm_l=-40)
    elif u < BLOW3:
        P.update(x=wx + 100, arm=170, arm_l=-60, look=(0, -30), laugh=True)
        if u > OPEN3 + 0.4: sc.word("WIDE OPEN!", wx, 180, 100, BLUE, u - OPEN3 - 0.4)
        Kd.update(arm=150, arm_l=-40, brows=1)
    elif u < HIT3:
        q = (u - BLOW3) / (HIT3 - BLOW3); x = wx + 100 - (wx + 100 - 220) * ease(q)
        P.update(x=x, feet=FL - 120 * math.sin(math.pi * min(1.0, q * 1.3)), rot=50 + 10 * math.sin(u * 14), cy=FL - 300, arm=170, arm_l=-170, mouth=1.0, noshadow=True, z=6)
        sc.windy = True
        sc.over.append(lambda img, d: (ST.whoosh_lines(d, x + 260, FL - 400, -1, 5, 260), [d.ellipse([(x + 400 + 220 * j - 900 * (u * 1.6 % 1)) - 20, 300 + 70 * j - 12, (x + 400 + 220 * j - 900 * (u * 1.6 % 1)) + 20, 300 + 70 * j + 12], fill=[(90, 190, 90), (255, 200, 60), (240, 120, 60)][j % 3], outline=OUTL, width=3) for j in range(6)]))
        sc.word("WHOOOOSH!", 960, 200, 140, TEAL, u - BLOW3)
        Kd.update(arm=170, arm_l=-60, mouth=0.9, tilt=-10, brows=1)
        C.update(shock=True, x=1750 + 20 * math.sin(u * 20))
    else:
        r = u - HIT3
        P.update(x=220, feet=FL, arm=170, arm_l=-170, mouth=0.9 if r < 1.4 else None, laugh=r > 3.6, brows=1 if r < 2.0 else 0, tilt=-6, blink=r < 0.4)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.windy = True
        if r < 1.0: sc.word("BONK!", 420, 280, 140, RED, r); sc.shake = 8 * (1 - r)
        if 1.2 < r < 2.4: sc.word("CLICK!", wx, 200, 90, GREEN, r - 1.2); Kd.update(x=wx + 120, arm=170, arm_l=-40)
        if 2.8 < r < 6.4: sc.word("WINDY PAPA!", 900, 250, 130, TEAL, r - 2.8)
        if r > 2.4: Kd.update(x=wx + 120)
        if r > 1.6: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 3.0: C.update(laugh=True)

@v
def V_bonk(sc):
    car(sc); cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 300))

# ---------------- TRY 4: the dark tunnel -> RACK PAPA ----------------
@v
def V_try4(sc):
    u, t = sc.u, sc.t
    dk = clamp((u - DARK4) / 0.5) * (1 - clamp((u - LIGHT4) / 0.5))
    car(sc, dark=dk); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["fizz"]
    badge_ui(sc, 4, "THE TUNNEL!", PURP, None if u < 17.0 else False)
    C.update(blink=u < LIGHT4 + 1.0, glow=0.0 if u < LIGHT4 + 1.0 else 0.4, feet=FL - HOV + 30)
    if u < DARK4: sc.word("A TUNNEL!", 960, 200, 110, PURP, u - 0.2); Kd.update(arm=150, arm_l=-40)
    sc.dark = 0.88 * dk
    if DARK4 < u < LIGHT4:
        sc.eyes = [(P["x"] + 60 * math.sin(u * 2), B.head_y(PS, FL) - 20 - 200 * clamp((u - 6.0) / 2.0)), (Kd["x"], B.head_y(KS, FL) - 10)]
        for j, st in enumerate((4.6, 5.4, 6.1, 6.9, 7.6, 8.4)):
            if st < u < st + 0.7: sc.word(["BUMP!", "BOING!", "OOPS!", "THUD!", "BOING!", "BONK!"][j], 500 + 220 * j, 300 + 80 * (j % 2), 90, [YEL, PINK, ORANGE, YEL, PINK, RED][j], u - st)
    if u > LIGHT4:
        r = u - LIGHT4
        P.update(x=1000, rot=-90, cy=150, feet=FL, noshadow=True, arm=170, arm_l=-170, z=0, laugh=r > 4.0, mouth=0.8 if r < 1.6 else None, brows=1 if r < 2.0 else 0)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.rack_front = True
        if r < 1.4: sc.word("WHERE'S PAPA?", 960, 420, 100, BLUE, r); Kd.update(arm=95, arm_l=-95, look=(0, 0))
        if 1.4 < r < 2.4: Kd.update(look=(0, -40))
        if 2.8 < r < 5.8: sc.word("RACK PAPA!", 960, 420, 130, PURP, r - 2.8)
        if r > 2.0: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 3.0: C.update(laugh=True)
    elif u > DARK4 + 0.5: P.update(nodraw=True) if u > 8.4 else None

@v
def V_sad(sc):
    u, t = sc.u, sc.t; car(sc); cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10)
    sc.A["fizz"].update(look=(-10, 20), brows=2, glow=0.1)
    sc.A["kid"].update(brows=2, look=(20, 10), x=480, arm=120, arm_l=-30); sc.A["frog"].update(x=260)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; car(sc); cast(sc); C = sc.A["fizz"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    C.update(arm=150, arm_l=-40, look=(-10, 10), glow=0.6); P.update(look=(30, 10))
    def steps(img, d):
        if u > 10.6: return
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 96 + k * 82; kk = pop(u - st, 0.3)
            d.rounded_rectangle([30, y - 36, 30 + 640 * kk, y + 36], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (78, y), str(k + 1), 54, ORANGE, kk); B.big_text(d, (350, y), lab, 38, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(608, y), (625, y + 18 * c), (653, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    if 1.0 < u < 3.6: sc.word("HOLD ON!", 1200, 420, 90, BLUE, u - 1.0); P.update(arm=170, arm_l=-30)
    elif 3.6 <= u < 5.4: sc.word("SIT DOWN!", 1200, 420, 90, PURP, u - 3.6); P.update(feet=FL + 40, arm=40, arm_l=-40)
    elif 5.4 <= u < 7.4: sc.word("A LITTLE!", 1200, 420, 100, TEAL, u - 5.4)
    elif 7.4 <= u < 10.6: C.update(laugh=True, arm=170, arm_l=-170, glow=1.0)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: C.update(laugh=True, feet=FL - HOV - 40 * abs(math.sin(u * 5)), glow=1.0)

@v
def V_song2(sc):
    t = sc.t; u = sc.u; n = sum(1 for x in GL_T if t >= x)
    car(sc); cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t)
    for nm, x in (("kid", 360), ("papa", 760)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16, tilt=6 * math.sin(ph * math.pi / 2))
    sc.A["fizz"].update(laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - HOV - abs(math.sin(ph * math.pi + 1)) * 40, glow=0.6 + 0.4 * abs(math.sin(ph * math.pi / 2)))
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    def puffs(img, d):
        for k in range(n): puff(d, 230 + 165 * k, 150 + 20 * math.sin(t * 2 + k), 30 + 4 * math.sin(t * 3 + k))
    sc.over.append(puffs)
    for k, ht in enumerate(GL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), 230 + 165 * k, 260, 80, RC[k % 6], t - ht)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy hops on the luggage trolley, it rolls down the platform ----------------
def troll_x(u):
    if u < AWAY_U: return TRX
    q = u - AWAY_U; return TRX + 120 * q + 30 * q * q
@v
def V_twist(sc):
    u, t = sc.u, sc.t; station(sc, door=1.0, troll=False); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; C = sc.A["fizz"]
    C.update(x=600, feet=FL - HOV - 280)
    x = troll_x(u); roll = (x - TRX) / 22
    if x < W + 400: sc.mid.append(lambda img, d: trolley(d, x, FL - 10 + (4 * math.sin(u * 20) if u > AWAY_U else 0), roll))
    top = trolley_top(x, FL - 10)
    if u < HOPIN_U: cheer(sc, "kid", u) if u > 0.6 else None
    elif u < HOPIN_U + 0.8:
        fx, fy = arc((FX, FL + 5), (TRX, top + 10), (u - HOPIN_U) / 0.8, 380); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif x < W + 200: F.update(x=x, feet=top + 10 + 4 * math.sin(t * 4), z=6, noshadow=True, s=0.42)
    else: F.update(nodraw=True)
    if HOPIN_U + 0.8 < u < HOPIN_U + 2.0: sc.word("PLOP!", TRX, 300, 110, GREEN, u - HOPIN_U - 0.8)
    if AWAY_U < u < AWAY_U + 1.6: sc.word("ROLL, ROLL!", 1300, 260, 110, RED, u - AWAY_U)
    if u > AWAY_U and x < W + 200: sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 300, FL - 120, 1, 2, 100))
    if u > 5.6: P.update(arm=170, arm_l=-60, look=(40, -10), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -10), laugh=False)
    if 11.6 < u < 14.0: C.update(laugh=True)
    if 13.8 < u < 14.8: C.update(glow=1.0, mouth=0.8)
    if u > 14.0:
        P.update(x=PX + 1300 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=1000 + 1100 * ease(clamp((u - 15.4) / 2.0)))
        C.update(x=1000 + 1000 * ease(clamp((u - 14.6) / 1.4)))

# ---------------- chase down the long platform ----------------
def make_plat_tile(i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    for y in range(0, 800, 6): q = y / 800; d.rectangle([0, y, W, y + 6], fill=(int(120 + 80 * q), int(190 + 40 * q), 255))
    rnd = random.Random(40 + i)
    d.rectangle([0, 560, W, 800], fill=(185, 95, 75)); d.line([(0, 560), (W, 560)], fill=OUTL, width=4)
    for y in range(580, 800, 40): d.line([(0, y), (W, y)], fill=(165, 80, 62), width=2)
    for k in range(4):
        x = 200 + 480 * k
        if i % 2 == 0: d.rounded_rectangle([x - 110, 600, x + 110, 760], radius=16, fill=(190, 230, 255), outline=OUTL, width=5)
        else:
            d.rectangle([x - 100, 590, x + 100, 760], fill=(255, 250, 235), outline=OUTL, width=5)
            B.star(d, x, 660, 40, RC[(k + i) % 6]) if k % 2 else heart(d, x, 670, 40, RC[(k + i) % 6])
    d.polygon([(0, 560), (W, 560), (W, 500), (0, 500)], fill=(70, 90, 150), outline=OUTL)
    for k in range(5): lx = 100 + 420 * k; d.rectangle([lx - 8, 380, lx + 8, 800], fill=(60, 70, 90)); d.ellipse([lx - 30, 350, lx + 30, 400], fill=(255, 245, 190), outline=OUTL, width=4)
    d.rectangle([0, 790, W, H], fill=(205, 205, 215)); d.line([(0, 790), (W, 790)], fill=OUTL, width=5)
    d.rectangle([0, 800, W, 822], fill=(255, 215, 60))
    for k in range(0, W, 120): d.line([(k, 830), (k - 60, H)], fill=(190, 190, 200), width=3)
    for k in range(2): bx = 600 + 900 * k + rnd.uniform(-60, 60); d.rectangle([bx - 120, 860, bx + 120, 880], fill=(150, 100, 60), outline=OUTL, width=4); d.rectangle([bx - 110, 880, bx - 96, 930], fill=OUTL); d.rectangle([bx + 96, 880, bx + 110, 930], fill=OUTL)
    return img
_TILES = {}
def tile(i):
    key = i % 3
    if key not in _TILES: _TILES[key] = make_plat_tile(key)
    return _TILES[key]
def strip_bg(scroll):
    i0 = int(scroll // W); off = scroll - i0 * W
    img = Image.new("RGB", (W, H)); img.paste(tile(i0), (int(-off), 0)); img.paste(tile(i0 + 1), (int(W - off), 0))
    return img
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=95 + 10 * math.sin(u * 4), arm_l=-95 - 10 * math.sin(u * 4), brows=1, look=(30, -20), tilt=10 + 3 * math.sin(u * 4), run=1.0); p.update(kw)
    return sc.actor("papa", "papa", PXC + 30 * math.sin(u * 1.3), FL - abs(math.sin(u * 5)) * 14, PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=95 + 10 * math.sin(u * 4 + 1), arm_l=-95 - 10 * math.sin(u * 4 + 1), look=(30, -20), tilt=10, run=1.0); k.update(kw)
    return sc.actor("kid", "kid", KXC + 30 * math.sin(u * 1.3 + 1), FL - abs(math.sin(u * 5 + 1)) * 14, KS, **k)
def troll_ahead(sc, x, u, t):
    sc.over.append(lambda img, d: trolley(d, x, FL - 10 + 4 * math.sin(u * 20), u * 8))
    sc.actor("frog", "frog", x, trolley_top(x, FL - 10) + 10 + 6 * math.sin(t * 6), 0.42, z=0, noshadow=True)
def case_pile(d, x):
    for k, (dx, dy, w, h, col) in enumerate([(-120, 0, 220, 110, BLUE), (110, 0, 220, 110, GREEN), (0, -110, 240, 100, RED), (0, -200, 160, 80, YEL)]):
        suitcase(d, x + dx, FL + 10 + dy, w, h, col)
def low_sign(d, x):
    d.line([(x - 200, 0), (x - 200, 470)], fill=OUTL, width=8); d.line([(x + 200, 0), (x + 200, 470)], fill=OUTL, width=8)
    d.rounded_rectangle([x - 260, 470, x + 260, 600], radius=20, fill=(40, 90, 170), outline=OUTL, width=6)
    B.big_text(d, (x, 535), "PLATFORM 2", 56, (255, 255, 255), 1.0)
def wet_floor(d, x):
    d.ellipse([x - 330, FL - 14, x + 330, FL + 40], fill=(170, 210, 250), outline=(120, 170, 220), width=3)
    d.polygon([(x - 380, FL + 10), (x - 330, FL - 150), (x - 280, FL + 10)], fill=YEL, outline=OUTL); B.big_text(d, (x - 330, FL - 50), "!", 60, OUTL, 1.0)
def flower_stand(d, x, squash=0.0):
    d.rectangle([x - 200, FL - 200, x + 200, FL], fill=(160, 110, 70), outline=OUTL, width=6)
    for k in range(9):
        fx_, fy_ = x - 180 + 45 * k, FL - 230 - 30 * math.sin(k * 1.7) + 40 * squash
        d.line([(fx_, fy_), (fx_, FL - 200)], fill=(60, 140, 70), width=5)
        for j in range(5): a_ = j * 1.256; d.ellipse([fx_ + 16 * math.cos(a_) - 13, fy_ + 16 * math.sin(a_) - 13, fx_ + 16 * math.cos(a_) + 13, fy_ + 16 * math.sin(a_) + 13], fill=RC[k % 6], outline=OUTL, width=2)
        d.ellipse([fx_ - 9, fy_ - 9, fx_ + 9, fy_ + 9], fill=YEL, outline=OUTL, width=2)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    dark = clamp((u - 40.0) / 7.0) * 0.35
    if dark > 0: sc.night = dark
    troll_ahead(sc, chase_hx(u), u, t)
    P = papa_runner(sc, u); Kd = kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(CASE_U); bu = CASE_U + PAPA_LAG
    if -600 < xb < W + 600: sc.back.append(lambda img, d: case_pile(d, xb))
    if bu - 0.3 < u < bu + 0.9:
        q = (u - bu + 0.3) / 1.2; P.update(feet=FL - 360 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True); sc.word("HOP!", PXC, 200, 120, VIO, u - bu + 0.3)
    kq = u - bu - 0.95
    if 0 < kq < 1.2: Kd.update(feet=FL - 340 * math.sin(math.pi * kq / 1.2), noshadow=True)
    xg = at(SIGN_U); gu = SIGN_U + PAPA_LAG
    if -800 < xg < W + 800: sc.mid.append(lambda img, d: low_sign(d, xg))
    if gu - 0.5 < u < gu + 0.6: P.update(feet=FL + 50, tilt=32, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 230, 120, RED, u - gu + 0.5)
    kd = u - gu - 0.95
    if -0.5 < kd < 0.6: Kd.update(feet=FL + 30, tilt=30)
    xw = at(WET_U); tu = WET_U + PAPA_LAG
    if -700 < xw < W + 700: sc.under.append(lambda img, d: wet_floor(d, xw))
    if tu - 0.2 < u < tu + 1.6:
        P.update(tilt=-25, arm=170, arm_l=-170, mouth=0.9, feet=FL - 10, run=0.0)
        if u < tu + 1.4: sc.word("SLIDE!", PXC + 330, 380, 120, ORANGE, u - tu + 0.2)
    xs = at(FLOW_U); su = FLOW_U + PAPA_LAG
    if -500 < xs < W + 500: sc.mid.append(lambda img, d: flower_stand(d, xs + 60, 1.0 if su < u < su + 0.8 else 0.0))
    if su < u < su + 1.2: P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("BOOF!", PXC + 200, 260, 110, PINK, u - su)
    if u > su + 0.3: sc.flowers = True
    cxx = PXC + 330 + 20 * math.sin(u * 2); ckw = dict(z=3, glow=0.6, mirror=True)
    if 39.4 < u < 41.0: ckw.update(glow=1.0, z=7); sc.word("ZIP, ZAP!", 1250, 250, 100, LIME, u - 39.4)
    fz_at(sc, cxx, FL - HOV - abs(math.sin(u * 9)) * 20, **ckw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT TROLLEY!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    troll_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    papa_runner(sc, u); kid_runner(sc, u); sc.flowers = True
    fz_at(sc, PXC + 330, FL - HOV, z=3, glow=0.6, mirror=True)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0:
            d.rounded_rectangle([cx - 60 * s, cy - 30 * s, cx + 60 * s, cy + 30 * s], radius=int(12 * s), fill=RED, outline=OUTL, width=4)
            d.rectangle([cx - 40 * s, cy - 50 * s, cx - 14 * s, cy - 30 * s], fill=OUTL); puff(d, cx - 30 * s, cy - 70 * s, 14 * s)
            for sx in (-1, 1): d.ellipse([cx + sx * 34 * s - 14 * s, cy + 22 * s, cx + sx * 34 * s + 14 * s, cy + 50 * s], fill=(60, 60, 70), outline=OUTL, width=3)
        elif i == 1:
            d.polygon([(cx - 60 * s, cy), (cx + 60 * s, cy), (cx + 40 * s, cy + 34 * s), (cx - 40 * s, cy + 34 * s)], fill=BLUE, outline=OUTL)
            d.polygon([(cx, cy - 60 * s), (cx, cy - 4 * s), (cx + 40 * s, cy - 4 * s)], fill=(255, 255, 255), outline=OUTL)
        else:
            for sx in (-1, 1): d.ellipse([cx + sx * 40 * s - 26 * s, cy, cx + sx * 40 * s + 26 * s, cy + 52 * s], outline=OUTL, width=6)
            d.line([(cx - 40 * s, cy + 26 * s), (cx, cy - 10 * s), (cx + 40 * s, cy + 26 * s)], fill=RED, width=8)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What says CHOO CHOO?", 84, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "A train"), ("B", "A boat"), ("C", "A bike")], u - 1.0, 0 if u > 11.0 else None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "A TRAIN! Choo choo!", 110, GREEN, pop((u - 8.0) % 1, 0.25)))

def make_baggage():
    img = Image.new("RGB", (W, H), (120, 100, 90)); d = ImageDraw.Draw(img)
    for x in range(0, W, 80): d.rectangle([x, 0, x + 40, 830], fill=(110, 92, 82))
    d.rectangle([0, 830, W, H], fill=(150, 130, 110)); d.line([(0, 830), (W, 830)], fill=OUTL, width=4)
    for k in range(3): y = 260 + 180 * k; d.rectangle([150, y, 1000, y + 16], fill=(170, 120, 80), outline=OUTL, width=4)
    for k in range(8): suitcase(d, 220 + 100 * k, 260 + 180 * (k % 3), 90, 70, RC[k % 6])
    for k in range(5): d.ellipse([1450 + 80 * (k % 3), 700 - 90 * (k // 3), 1650 + 80 * (k % 3), 840 - 90 * (k // 3)], fill=(225, 205, 160), outline=OUTL, width=5)
    return img
BAGGAGE = make_baggage()
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "baggage"
    g = clamp((u - GLOW_U) / 0.6) if u > GLOW_U else 0.0
    sc.night = 0.62 * (1 - g) + 0.12 * g
    x = 1350 + (10 * math.sin(u * 20) * (1 - (u - GLOW_U) / (STOP_U - GLOW_U)) if GLOW_U < u < STOP_U else 0)
    sc.mid.append(lambda img, d: trolley(d, x, FL - 10, (x - 1350) / 30))
    top = trolley_top(x, FL - 10)
    if u < HOPF_U: sc.actor("frog", "frog", x, top + 10 + 4 * math.sin(t * 4), 0.42, z=0, noshadow=True)
    else:
        q = u - HOPF_U; fx, fy = arc((x, top + 10), (760, B.head_y(PS, FL) - 150), clamp(q / 0.7), 320)
        sc.actor("frog", "frog", fx, fy if q < 0.7 else B.head_y(PS, FL) - 150 - 20 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45, z=8, noshadow=True)
        if 0.6 < q < 1.4: sc.over.append(lambda img, d: K.confetti(d, 760, 300, q - 0.6, 30, seed=5))
        if 0.7 < q < 2.2: sc.word("GOT YOU!", 760, 220, 120, GREEN, q - 0.7)
    fz_at(sc, 1080, FL - HOV - 60 * g, glow=0.2 + 0.8 * g if u < 13.0 else 0.6, arm=170 if g > 0 and u < 10.0 else 95, arm_l=-170 if g > 0 and u < 10.0 else -60, mouth=0.9 if 3.0 < u < 4.2 else None, laugh=u > STOP_U + 0.4, z=9)
    if sc.A["fizz"].get("mouth") is None: sc.A["fizz"].pop("mouth", None)
    sc.light = (1080, FL - HOV - 60 * g - 70, g)
    if GLOW_U < u < GLOW_U + 1.6: sc.word("GLOW TIME!", 1080, 250, 130, LIME, u - GLOW_U)
    if u < GLOW_U: sc.word("SO DARK...", 960, 300, 100, (200, 200, 255), u - 0.4)
    if STOP_U < u < STOP_U + 1.2: sc.word("THERE!", 1350, 420, 110, ORANGE, u - STOP_U)
    sc.actor("papa", "papa", 760, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170 if u > HOPF_U else 30, arm_l=-170 if u > HOPF_U else -30, laugh=u > 10.4, look=(30, -10), brows=1 if u < GLOW_U else 0)
    sc.actor("kid", "kid", 420, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=5, mirror=True, arm=150 if u > HOPF_U + 0.5 else 40, arm_l=-150 if u > HOPF_U + 0.5 else -30, laugh=u > 10.4, look=(30, -20))
    sc.flowers = u < 11.0
    sc.actor("star", "star", 300 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 900 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])

def poster(d, x, y, k=0.0):
    d.rectangle([x - 130, y - 170, x + 130, y + 170], fill=(255, 250, 235), outline=OUTL, width=6)
    B.big_text(d, (x, y - 120), "VISIT THE", 30, BLUE, 1.0); B.big_text(d, (x, y - 80), "SEASIDE!", 40, ORANGE, 1.0)
    d.rectangle([x - 110, y - 40, x + 110, y + 150], fill=(150, 210, 250)); d.rectangle([x - 110, y + 80, x + 110, y + 150], fill=(250, 220, 150))
    d.ellipse([x + 40, y - 30, x + 100, y + 30], fill=YEL)
@v
def V_final(sc):
    u, t = sc.u, sc.t
    tx = 0 if u < GOODBYE_U + 1.0 else -2200 * ease(clamp((u - GOODBYE_U - 1.0) / 3.0))
    station(sc, door=0.0, train_x=tx, troll=False); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["fizz"]
    C.update(x=1000, feet=FL - HOV - 120)
    px_, py_ = 1560, 470
    sc.back.append(lambda img, d: poster(d, px_, py_))
    if u < CAM_U:
        cam_at(sc, px_, py_ + 140, fade=1.0 - 0.15 * abs(math.sin(u * 3)), z=0, noshadow=True, look=(-30, 10))
        Kd.update(arm=150, arm_l=-40, look=(40, -10))
    else:
        q = u - CAM_U
        if q < 1.0:
            fx, fy = arc((px_, py_ + 140), (1560, FL), clamp(q / 0.8), 200)
            cam_at(sc, fx, fy, fade=1 - clamp(q / 0.4), shimmer=1.0, arm=170, arm_l=-170, laugh=True, z=6, noshadow=q < 0.8)
            sc.word("SURPRISE!", 1560, 240, 120, PURP, q)
        else:
            cam_at(sc, 1560, FL, shimmer=0.4 if u < 7.0 else 0.0, arm=150 + 20 * math.sin(t * 6), arm_l=-60, laugh=True, z=6, look=(-30, 0))
        if 3.8 < u < 6.6: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 26))
    if u > GOODBYE_U:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 8), arm_l=-30, laugh=True, look=(-40, -10))
        if u < GOODBYE_U + 4.0: sc.over.append(lambda img, d: [puff(d, 1000 + tx + 80 * k, 260 - 60 * k - 40 * ((u * 2) % 1), 40 + 10 * k) for k in range(3)])
        if GOODBYE_U < u < GOODBYE_U + 2.4: sc.word("TOOT TOOT!", 700, 200, 130, RED, u - GOODBYE_U)
    if u > 12.4: C.update(laugh=True, glow=1.0)
    if u > 15.6: sc.word("PARTY TIME!", 960, 250, 130, PINK, u - 15.6)

def dance_floor(sc, t):
    sc.over.append(lambda img, d: [puff(d, W / 2 + 760 * math.cos(t * 0.6 + k * 0.9), 200 + 60 * math.sin(t * 1.1 + k), 26) for k in range(7)])
@v
def V_dance(sc):
    u, t = sc.u, sc.t; station(sc, train=False, troll=False); cast(sc)
    for i, (nm, x) in enumerate((("papa", 360), ("kid", 760), ("fizz", 1080))):
        sc.A[nm].update(x=x + 110 * math.sin(u * 1.6), mirror=True, arm=95 + 30 * math.sin(u * 8 + i), arm_l=-95 - 30 * math.sin(u * 8 + i), laugh=True, tilt=6 * math.sin(u * 8))
        if nm != "fizz": sc.A[nm].update(feet=FL - abs(math.sin(u * 8 + i)) * 20)
    sc.A["fizz"].update(glow=[0.2, 0.6, 1.0, 0.6][int(u * 2) % 4])
    cam_at(sc, 1400 + 110 * math.sin(u * 1.6), FL - abs(math.sin(u * 8 + 3)) * 20, arm=95 + 30 * math.sin(u * 8 + 3), arm_l=-95, laugh=True, shimmer=0.5)
    sc.A["frog"].update(x=1560, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    dance_floor(sc, t)
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "CHOO-CHOO TRAIN DANCE!", u + 0.4, RED, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word("CHUGGA CHUGGA!", 960, 230, 100, BLUE, u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; station(sc, troll=False, door=1.0); cast(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 360), ("papa", 700)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["fizz"].update(x=1000 + 60 * math.sin(ph * math.pi / 8), feet=FL - HOV - abs(math.sin(ph * math.pi / 2)) * 60, arm=150 + 25 * sw, arm_l=-150, laugh=True, glow=0.5 + 0.5 * abs(sw))
    cam_at(sc, 1560, FL - abs(math.sin(ph * math.pi / 2)) * 30, arm=150 + 25 * sw, arm_l=-150, laugh=True, shimmer=0.6)
    sc.A["frog"].update(x=1300, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=300)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "TRAIN PARTY!", u + 0.4, RED, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; station(sc, troll=False, door=1.0); cast(sc)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["fizz"].update(arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True, glow=0.7)
    cam_at(sc, 1560, FL, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Fizz will be back! GLOW TIME!", 66, LIME, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["fizz"].update(glow=1.0, laugh=False)

# ---------------- render ----------------
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = TL[beat] + u
    sc.bg = "station"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.car_scroll = 0.0; sc.car_dark = 0.0; sc.car_open = 0.0; sc.dark = 0.0; sc.eyes = []; sc.rack_front = False
    sc.ticket = 0.0; sc.suit = False; sc.windy = False; sc.flowers = False; sc.night = 0.0; sc.light = None
    V[beat](sc)
    if sc.bg == "station": img = STATION.copy()
    elif sc.bg == "car": img = car_bg(sc.car_scroll, sc.car_dark, sc.car_open)
    elif sc.bg == "baggage": img = BAGGAGE.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    shc = (150, 150, 160) if sc.bg != "car" else (110, 35, 45)
    for a in acts:
        if a["feet"] > FL - 300 and a["feet"] <= FL + 40 and not a.get("nodraw") and not a.get("noshadow") and a["kind"] not in ("custom", "fizz"):
            ST.shadow(d, a, FL + 4, shc)
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.ticket > 0: ticket_wrap(d, a, t, sc.ticket)
            if sc.suit: suitcase_head(d, a, t)
            if sc.flowers: flower_hat(d, a, t)
        if a["kind"] == "papa" and sc.windy: windy(d, a, t)
    if sc.rack_front:
        for (x0, x1) in WINS[1:2]: d.rectangle([x0 - 20, 210, x1 + 20, 220], fill=(200, 200, 210), outline=OUTL, width=3)
    for f in sc.mid: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.over: f(img, d); d = ImageDraw.Draw(img)
    if sc.dark > 0:
        img = Image.blend(img, Image.new("RGB", img.size, (10, 10, 25)), clamp(sc.dark)); d = ImageDraw.Draw(img)
        for (ex, ey) in sc.eyes:
            for sx in (-1, 1): d.ellipse([ex + sx * 34 - 16, ey - 20, ex + sx * 34 + 16, ey + 20], fill=(255, 255, 255)); d.ellipse([ex + sx * 34 - 7, ey - 6, ex + sx * 34 + 7, ey + 8], fill=OUTL)
    if sc.night > 0:
        img = night_veil(img, sc.night, sc.light); d = ImageDraw.Draw(img)
        if sc.light is not None and sc.light[2] > 0:
            fa = sc.A.get("fizz")
            if fa is not None: img = ST.draw_actor(img, fa, t, MOUTH); d = ImageDraw.Draw(img)
    if sc.flash > 0: img = Image.blend(img, Image.new("RGB", img.size, (255, 255, 230)), clamp(sc.flash)); d = ImageDraw.Draw(img)
    if sc.veil > 0: img = Image.blend(img, Image.new("RGB", img.size, (255, 255, 255)), clamp(sc.veil)); d = ImageDraw.Draw(img)
    for (txt, x, y, sz, col, tt, stp) in sc.words:
        B.big_text(d, (x, y), txt, sz, col, pop(tt, 0.25) * (1 + 0.04 * math.sin(tt * 10)))
    img, cmap = ST.cam_apply(img, sc); d = ImageDraw.Draw(img)
    if sc.bubbles:
        for (t0, t1, who, txt, b) in DLGT:
            if t0 <= t < t1 and b == beat:
                a_ = sc.A.get(who if who != "all" else "kid")
                if a_ is None or a_.get("hide"): continue
                if a_.get("nodraw"):
                    if who == "papa" and sc.dark > 0: hx, hy = 960, 420
                    else: continue
                else: hx, hy = ST.head_top(a_); hx, hy = cmap(hx, hy)
                if beat.startswith("try") and not sc.hook and hy < 470: hx = min(hx, W - 530)
                if who == "papa" and (sc.suit or sc.flowers): hy -= 180
                if who == "papa" and abs(a_.get("rot", 0.0)) > 40: hy = 330
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 760, 560
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.3, 1.4, 0.8, (3.0,), 34)
        img = ST.hook_ui(img, t, "WINDY PAPA!", TEAL, rw_txt="Earlier that day...")
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- covers ----------------
_stick = TY._stick
def _car_bg(cx, cy, blur=3, op=1.0):
    img = car_bg(600, 0.0, op).filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (220, 245, 255), (200, 255, 220), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=110)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """WINDY PAPA?! - Papa blown sideways down the aisle, fur flying, leaves everywhere."""
    img = _car_bg(1000, 520); d = ImageDraw.Draw(img)
    a_ = dict(x=900, feet=1120, s=0.9)
    _stick(img, B.char_layer("papa", 0.9, mouth=1.0, brows=1, arm=170, arm_l=-170, mirror=True), 900, 1120, 14, rot=40); d = ImageDraw.Draw(img)
    ST.whoosh_lines(d, 1350, 500, -1, 5, 300)
    for j in range(9): d.ellipse([500 + 150 * j - 26, 200 + 90 * (j % 4) - 16, 500 + 150 * j + 26, 200 + 90 * (j % 4) + 16], fill=[(90, 190, 90), (255, 200, 60), (240, 120, 60)][j % 3], outline=OUTL, width=4)
    S.fizz_sticker(img, 0.46, 1640, 760, 12, t=0.3, laugh=True, arm=170, arm_l=-170, glow=1.0); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 250, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    fr = B.frog_img(0.5); img.paste(fr, (1300, 930), fr)
    S.thumb_words(d, ["WINDY", "PAPA?!"], 330, 30, [180, 180], [TEAL, ORANGE])
    B.bubble(d, 1680, 90, "WHOOSH!", BLUE, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """SUITCASE PAPA?! - a suitcase stuck on Papa's head, socks on top."""
    img = _car_bg(980, 520, op=0.0); d = ImageDraw.Draw(img)
    a_ = dict(x=960, feet=1230, s=0.9)
    _stick(img, B.char_layer("papa", 0.9, mouth=1.0, arm=150, arm_l=-150, mirror=True), 960, 1230, 14); d = ImageDraw.Draw(img)
    suitcase_head(d, a_, 0.3)
    for j in range(4): clothes(d, j, 560 + 260 * j, 160 + 60 * (j % 2), 0)
    S.fizz_sticker(img, 0.46, 1640, 760, 12, t=0.3, laugh=True, arm=170, arm_l=-170, glow=1.0); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 250, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    fr = B.frog_img(0.5); img.paste(fr, (1300, 930), fr)
    S.thumb_words(d, ["SUITCASE", "PAPA?!"], 380, 30, [140, 180], [ORANGE, RED])
    B.bubble(d, 1680, 90, "BONK!", RED, 1.1)
    return S.thumb_save(img, path)
def thumb_c(path):
    """TICKET PAPA?! - Papa wrapped in a mile of paper ticket at the station."""
    img = STATION.copy(); d = ImageDraw.Draw(img); train_body(d, -80, 1260, door=1.0); ticket_machine(d, TMX, FL - 10, 1.0)
    img = img.filter(ImageFilter.GaussianBlur(3)); d = ImageDraw.Draw(img)
    a_ = dict(x=960, feet=1230, s=0.9)
    _stick(img, B.char_layer("papa", 0.9, mouth=1.0, brows=1, arm=0, arm_l=0, mirror=True), 960, 1230, 14); d = ImageDraw.Draw(img)
    ticket_wrap(d, a_, 0.3, 1.0)
    pts = [(1500 - k * 20, 820 + 40 * math.sin(k * 0.8)) for k in range(20)]
    for k in range(len(pts) - 1): d.line([pts[k], pts[k + 1]], fill=OUTL, width=44)
    for k in range(len(pts) - 1): d.line([pts[k], pts[k + 1]], fill=(255, 245, 200), width=36)
    S.fizz_sticker(img, 0.46, 1640, 700, 12, t=0.3, laugh=True, arm=170, arm_l=-170, glow=1.0); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 250, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["TICKET", "PAPA?!"], 330, 30, [180, 180], [BLUE, ORANGE])
    B.bubble(d, 1680, 90, "BRRRR!", RED, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_train_ride_mix_up", (W, H))
