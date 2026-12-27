"""This Is the Way We... (Good Morning, Papa!) — 16:9, ~6.6 min. Morning-routine song on the public-domain
"Here We Go Round the Mulberry Bush" tune (arranged here), original verses. Each verse: Barsy sings the action, then
"YOUR TURN!" - everybody sings it again and the viewer copies the move - then the silly gag:
WAKE UP (alarm clock hops, Papa flies out of bed with bed-head), STRETCH (Papa stretches so far he tips over), WASH (the tap
SPRAYS Papa), PAPA'S TURN comb (his fur puffs up into a giant POOF), FROGGY'S TURN socks (a HOPPING SOCK - Froggy inside!),
BARSY'S TURN pancakes (FLIP! - pancake hat for Papa), SING ALONG (the sun in the window says GOOD MORNING), SUPER SLOW cereal
(Papa nods off - bowl helmet SPLOSH), SUPER FAST shoes (shoes on his ears), SUPER SUPER FAST run to the bus (BUMP pile-up),
SURPRISE: the calendar flips - it's SATURDAY! - PAJAMA PARTY, jumping on the bed, pillow feathers.
Subscribe moment after the hello, a BONK reprise mid-video, subscribe outro."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
FL = 930
BX, KS = 800, 0.62
PX, PS = 1100, 0.74
SINKX = 1450
TBX = 1750                 # table (Froggy sits on it)
FS = 0.5
BED0, BED1 = 40, 500       # bed x range
BEDY = FL - 170            # mattress top
CLX = 565                  # alarm clock on the nightstand
CALX, CALY = 1750, 230     # calendar on the wall
WINX = 280                 # window above the bed

# ---------------- song ----------------
def la_line(act):
    k = len(act.split()); an = (["G5", "E5", "D5", "C5", "C5"][:k - 1] + ["C5"]); ad = ["1"] * (k - 1) + ["2"]
    return S.mel(f"This is the way we {act},", " ".join(["C5", "C5", "C5", "E5", "G5"] + an), " ".join([".5", ".5", ".5", ".5", "1"] + ad))
def l2_line(act):
    k = len(act.split()); a = act.split(); a[-1] = a[-1] + ","
    t = " ".join(a + a)
    n1 = (["D5", "D5", "B4", "B4", "B4"][:k - 1] + ["G4"]); n2 = (["E5", "E5", "C5", "C5", "C5"][:k - 1] + ["C5"])
    return S.mel(t, " ".join(n1 + n2), " ".join(["1"] * (k - 1) + ["1.5"] + ["1"] * (k - 1) + ["1.5"]))
END = S.mel("so ear ~ly in the morn ~ing!", "G4 D5 E5 D5 C5 B4 C5", "1 .5 .5 1 1 1 3")

def verse(gag, banner, act, bpm=148, voice="kid", after=5.0, end=None):
    l4 = end or END
    return dict(gag=gag, banner=banner, bpm=bpm, voice=voice, after=after, act=act,
                l=[la_line(act), l2_line(act), la_line(act), l4, la_line(act), l2_line(act), la_line(act), l4])

V = [
    verse("wake", None, "wake up"),
    verse("stretch", "STRETCH!", "stretch up high"),
    verse("wash", "WASH YOUR FACE!", "wash our face"),
    verse("comb", "PAPA'S TURN!", "comb our fur", voice="papa", after=5.4),
    verse("sock", "FROGGY'S TURN!", "put on socks", voice="frog", after=5.6),
    verse("pancake", "BARSY'S TURN!", "flip the pan ~cakes", after=5.2 + 3.2),
    verse("call", "SING ALONG!", "say good morn ~ing", voice="all", after=4.6),
    verse("slow", "SUPER SLOW...", "eat our ce ~re ~al", bpm=104, after=5.4),
    verse("fast", "SUPER FAST!", "put on shoes", bpm=190, voice="all", after=5.0),
    verse("ssfast", "SUPER SUPER FAST!", "run to the bus", bpm=228, voice="all", after=5.0),
    verse("twist", "SURPRISE!", "jump on the bed", voice="all", after=6.6, end=S.mel("be ~cause it's SAT ~UR ~DAY!", "G4 D5 E5 G5 E5 C5", "1 1 1 1 1 4")),
]
HOOK, MEET = 5.0, 6.5
SUB0 = HOOK + MEET + 0.2
LINES, VT, T_END = S.timeline(V, SUB0 + S.SUB_LEN + 0.3)
OUTRO = T_END + 0.3; TOTAL = OUTRO + 17.0
BONK_VI = 5
BONK0 = VT[BONK_VI][2] - 3.1
BCOL = [B.RAINBOW[(i * 2 + 4) % 6] for i in range(len(V))]
CH = [["C", "C"], ["G", "G"], ["C", "C"], ["G", "C"]] * 2

def vinfo(vi):
    ls = S.vlines(LINES, vi); return ls, VT[vi][1] + 0.25

# ---------------- audio ----------------
def papa_ho(n=3):
    return np.concatenate([np.concatenate([K.word([(0, "o"), (1, "o")], [(0, 230), (1, 200)], 0.2, 0.5, 9 + k), np.zeros(int(0.08 * K.SR))]) for k in range(n)])
def whoa(): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, 3)
def yawn(): return K.word([(0, "a"), (0.6, "a"), (1, "o")], [(0, 260), (0.4, 320), (1, 180)], 1.3, 0.5, 8)
def ring(dur=1.2, amp=0.25):
    tt = np.arange(int(dur * K.SR)) / K.SR; g = (np.sin(2 * np.pi * 18 * tt) > 0).astype(float)
    return amp * g * (np.sin(2 * np.pi * 2300 * tt) + 0.5 * np.sin(2 * np.pi * 3100 * tt)) * np.minimum(1, (dur - tt) / 0.05)
def tick(mix, a, b, amp=0.04):
    st = a
    while st < b: mix.tone(st, 2600, 0.03, amp, "glock"); st += 0.5

def gag_sfx(mix, g, G):
    if g == "wake":
        mix.add(G, ring(1.3)); mix.add(G + 1.2, whoa(), 1.0, mouth="papa"); mix.add(G + 1.3, S.whistle_slide(500, 1500, 0.5)); mix.thud(G + 1.9, 0.6)
        mix.add(G + 3.0, papa_ho(3), 0.7, mouth="papa")
    if g == "stretch":
        mix.add(G, K.word([(0, "a"), (1, "a")], [(0, 220), (1, 300)], 1.0, 0.5, 4), 0.8, mouth="papa"); mix.add(G + 1.0, S.whistle_slide(800, 300, 0.6)); mix.thud(G + 1.6, 0.8); mix.boing(G + 1.7, 0.35)
        mix.add(G + 3.2, papa_ho(2), 0.7, mouth="papa")
    if g == "wash":
        mix.add(G + 0.3, S.squeak(0.4)); mix.add(G + 0.6, S.splash(1.4, 0.8)); mix.add(G + 0.9, whoa(), 0.9, mouth="papa"); mix.add(G + 2.0, S.squeak(0.4))
    if g == "comb":
        for k in range(4): mix.add(G + k * 0.25, S.whoosh(0.2, 0.2, seed=k))
        mix.poof(G + 1.1, 0.8); mix.add(G + 1.15, S.whistle_slide(400, 1300, 0.4)); mix.add(G + 1.5, whoa(), 0.8, mouth="papa"); mix.add(G + 2.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    if g == "sock":
        for k in range(5): mix.boing(G + k * 0.35, 0.3)
        mix.add(G + 1.9, whoa(), 0.8, mouth="papa"); mix.pop(G + 2.4, 0.6); mix.add(G + 2.5, B.word_hey(), 1.0, mouth="frog")
    if g == "pancake":
        mix.add(G, S.whoosh(0.5, 0.4)); mix.add(G + 0.1, S.whistle_slide(500, 1400, 0.5)); mix.add(G + 0.6, S.whistle_slide(1400, 600, 0.5)); mix.add(G + 1.1, S.splat(0.6))
        mix.add(G + 1.3, whoa(), 0.8, mouth="papa"); mix.chime(G + 1.6, (783.99, 1046.5, 1318.5), 0.1)
    if g == "call":
        mix.riser(G - 0.2, 0.8, 0.15); mix.chime(G + 0.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.1); mix.add(G + 0.7, B.word_yay(), 1.0, mouth="kid")
    if g == "slow":
        mix.add(G, yawn(), 0.8, mouth="papa"); mix.add(G + 1.5, S.snore(1.4, 80, 0.4, 2)); mix.add(G + 2.9, S.splash(0.7, 0.6)); mix.add(G + 3.1, whoa(), 0.8, mouth="papa")
    if g == "fast":
        for k in range(6): mix.thud(G + k * 0.22, 0.25)
        mix.add(G + 1.4, S.whistle_slide(1500, 900, 0.6, 0.12)); mix.add(G + 1.7, whoa(), 0.8, mouth="papa")
    if g == "ssfast":
        mix.add(G, S.whoosh(1.0, 0.5)); mix.add(G + 0.4, S.honk(330, 0.3, 0.4)); mix.thud(G + 1.0, 0.8); mix.thud(G + 1.1, 0.6); mix.boing(G + 1.2, 0.35); mix.add(G + 1.3, whoa(), 0.8, mouth="papa")
    if g == "twist":
        for k in range(6): mix.boing(G + k * 0.4, 0.3); mix.poof(G + k * 0.4 + 0.2, 0.3)
        mix.chime(G + 0.3, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.12); mix.add(G + 1.0, papa_ho(3), 0.9, mouth="papa"); mix.add(G + 1.5, B.word_yay(), 1.0, mouth="kid")

def build_audio(path):
    mix = B.Mixer(TOTAL)
    S.hit(mix, 0.0); K.groove(mix, 0.0, 1.2, 0.35, ["C"], gain=0.6); gag_sfx(mix, "comb", -1.4); mix.add(2.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, 4.0, SUB0, 0.5, ["C", "G"], gain=0.7); mix.add(HOOK + 0.6, B.word_hey(), 0.9, mouth="kid"); mix.add(HOOK + 2.6, papa_ho(3), 0.7, mouth="papa")
    K.groove(mix, SUB0, SUB0 + S.SUB_LEN, 0.5, ["F", "G"], "bouncy", 0.55); S.sub_sfx(mix, SUB0)
    for vi, VV in enumerate(V):
        v0, v1, v2 = VT[vi]; beat = 60 / VV["bpm"]; ls, G = vinfo(vi)
        if VV["banner"]: S.banner_sfx(mix, v0, beat)
        style = "soft" if VV["bpm"] < 100 else "bouncy"
        for L in ls: K.groove(mix, L["t0"], L["t1"], beat, CH[L["li"]], style, 0.8)
        if VV["gag"] == "wake": mix.add(v0 + 0.5, S.snore(2.0, 80, 0.3, 1)); tick(mix, v0, v1)
        S.sing_verse(mix, dict(voice=VV["voice"]), ls[:4], seed=vi * 29)
        S.sing_verse(mix, dict(voice="all"), ls[4:], seed=vi * 29 + 3)
        mix.add(ls[4]["t0"] - 0.3, B.word_hey(), 0.6, mouth="kid")
        gag_sfx(mix, VV["gag"], G)
        if VV["gag"] not in ("slow", "twist", "comb"): mix.add(v1 + 2.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        K.groove(mix, v1, v2 - (3.1 if vi == BONK_VI else 0), beat, ["C", "G"], style, 0.5)
    S.sub_bonk_sfx(mix, BONK0)
    K.groove(mix, OUTRO, TOTAL, 0.5, ["C", "F", "G", "C"])
    mix.add(OUTRO + 0.3, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(OUTRO + 0.6, papa_ho(3), 0.8, mouth="papa")
    S.sub_outro_sfx(mix, OUTRO + 3.0)
    return mix.save(path)

MOUTH = {}

# ---------------- drawing ----------------
FUR = (245, 245, 250)
def tufts(d, hx, hy, s=1.0):
    """bed-head: spiky fur sticking up on top of the head (hy = head centre)."""
    for k, (dx, h, a) in enumerate(((-70, 70, -0.5), (-25, 95, -0.15), (25, 90, 0.2), (70, 65, 0.55))):
        bx, by = hx + dx * s, hy - 185 * s
        tip = (bx + math.sin(a) * h * s, by - math.cos(a) * h * s)
        d.polygon([(bx - 26 * s, by + 14 * s), tip, (bx + 26 * s, by + 14 * s)], fill=FUR, outline=OUTL)
        d.line([(bx - 26 * s, by + 14 * s), tip, (bx + 26 * s, by + 14 * s)], fill=OUTL, width=max(3, int(5 * s)))
def puff(d, hx, hy, k=1.0, s=1.0):
    """giant fur POOF on the head."""
    if k <= 0: return
    r = 170 * k * s; cy = hy - 150 * s - r * 0.55
    for j in range(12):
        a = j * math.pi / 6; x, y = hx + r * 0.8 * math.cos(a), cy + r * 0.55 * math.sin(a)
        d.ellipse([x - r * 0.42, y - r * 0.42, x + r * 0.42, y + r * 0.42], fill=OUTL)
    for j in range(12):
        a = j * math.pi / 6; x, y = hx + r * 0.8 * math.cos(a), cy + r * 0.55 * math.sin(a)
        if r * 0.42 > 7: d.ellipse([x - r * 0.42 + 6, y - r * 0.42 + 6, x + r * 0.42 - 6, y + r * 0.42 - 6], fill=FUR)
    d.ellipse([hx - r * 0.8, cy - r * 0.55, hx + r * 0.8, cy + r * 0.55], fill=FUR)
    rnd = random.Random(3)
    for _ in range(8 if k > 0.15 else 0): x = hx + rnd.uniform(-r * 0.7, r * 0.7); y = cy + rnd.uniform(-r * 0.4, r * 0.4); d.ellipse([x - 12 * k, y - 9 * k, x + 12 * k, y + 9 * k], outline=(170, 170, 185), width=4)

def clock(d, x, y, shake=0.0, t=0.0):
    j = 10 * math.sin(t * 60) * shake; x += j
    for sx in (-1, 1): d.ellipse([x + sx * 34 - 22, y - 92 - 22, x + sx * 34 + 22, y - 92 + 22], fill=(255, 215, 60), outline=OUTL, width=4)
    d.ellipse([x - 62, y - 120, x + 62, y + 4], fill=(232, 52, 52), outline=OUTL, width=6)
    d.ellipse([x - 46, y - 104, x + 46, y - 12], fill=(255, 255, 255), outline=OUTL, width=4)
    d.line([(x, y - 58), (x, y - 92)], fill=OUTL, width=5); d.line([(x, y - 58), (x + 26, y - 52)], fill=OUTL, width=5)
    for sx in (-1, 1): d.line([(x + sx * 30, y), (x + sx * 44, y + 20)], fill=OUTL, width=8)
    if shake > 0:
        for k in range(3): d.arc([x - 90 - k * 22, y - 150 - k * 22, x + 90 + k * 22, y + 30 + k * 22], 210, 330, fill=(255, 140, 40), width=6)

def bed(d, jump=0.0):
    d.rectangle([BED0, BEDY - 210, BED0 + 40, FL], fill=(170, 110, 70), outline=OUTL, width=6)
    d.rounded_rectangle([BED0, BEDY - 250, BED0 + 60, BEDY - 190], radius=20, fill=(170, 110, 70), outline=OUTL, width=6)
    d.rectangle([BED0 + 20, BEDY + 30, BED1, FL - 30], fill=(170, 110, 70), outline=OUTL, width=6)
    d.rectangle([BED1 - 30, BEDY - 60, BED1, FL], fill=(170, 110, 70), outline=OUTL, width=6)
    d.rounded_rectangle([BED0 + 30, BEDY - 6 + jump, BED1 - 20, BEDY + 50], radius=20, fill=(255, 255, 255), outline=OUTL, width=5)
    d.rounded_rectangle([BED0 + 60, BEDY - 60 + jump, BED0 + 230, BEDY + 6 + jump], radius=30, fill=(255, 245, 200), outline=OUTL, width=5)
def blanket(d, jump=0.0):
    d.rounded_rectangle([BED0 + 200, BEDY - 50 + jump, BED1 - 10, BEDY + 70], radius=24, fill=(120, 170, 240), outline=OUTL, width=6)
    for k in range(4): x = BED0 + 240 + k * 75; d.ellipse([x - 14, BEDY + 0 + jump, x + 14, BEDY + 28 + jump], fill=(255, 215, 60))

def sink(d, spray=0.0, t=0.0):
    x = SINKX
    d.rectangle([x - 130, 210, x + 130, 470], fill=(200, 235, 255), outline=OUTL, width=8)
    d.line([(x - 80, 250), (x - 20, 320)], fill=(255, 255, 255), width=12); d.line([(x - 40, 250), (x + 10, 300)], fill=(255, 255, 255), width=8)
    d.rectangle([x - 40, FL - 260, x + 40, FL], fill=(230, 230, 240), outline=OUTL, width=6)
    d.chord([x - 150, FL - 360, x + 150, FL - 200], 0, 180, fill=(240, 240, 248), outline=OUTL, width=6)
    d.rectangle([x - 150, FL - 290, x + 150, FL - 270], fill=(240, 240, 248), outline=OUTL, width=5)
    d.line([(x + 20, FL - 290), (x + 20, FL - 340), (x - 40, FL - 340)], fill=(180, 180, 195), width=16); d.ellipse([x + 40, FL - 352, x + 70, FL - 322], fill=(232, 52, 52), outline=OUTL, width=3)

def table(d):
    d.rectangle([TBX - 150, FL - 210, TBX + 150, FL - 180], fill=(200, 140, 90), outline=OUTL, width=6)
    for lx in (-120, 120): d.rectangle([TBX + lx - 14, FL - 180, TBX + lx + 14, FL], fill=(200, 140, 90), outline=OUTL, width=5)
    d.chord([TBX + 40, FL - 250, TBX + 130, FL - 190], 0, 180, fill=(255, 255, 255), outline=OUTL, width=4)

def bowl(d, x, y, rot=0.0, s=1.0, full=True):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    pts = [(-80, 0), (80, 0), (60, 50), (-60, 50)]
    P = [(x + (px * c - py * sn) * s, y + (px * sn + py * c) * s) for px, py in pts]
    if full and abs(rot) < 30:
        for k in range(7): d.ellipse([x - 66 * s + k * 20 * s - 10 * s, y - 14 * s - 8 * s * (k % 2), x - 66 * s + k * 20 * s + 10 * s, y + 6 * s - 8 * s * (k % 2)], fill=(250, 200, 90), outline=OUTL, width=2)
    d.polygon(P, fill=(90, 170, 240), outline=OUTL); d.line(P + P[:1], fill=OUTL, width=max(3, int(5 * s)))

def sock(d, x, y, rot=0.0, s=1.0, col=(232, 52, 52)):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    def R(px, py): return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    leg = [R(-30, -150), R(30, -150), R(30, -30), R(-30, -30)]; d.polygon(leg, fill=col, outline=OUTL)
    for k in range(3): d.line([R(-30, -130 + k * 35), R(30, -130 + k * 35)], fill=(255, 255, 255), width=max(4, int(10 * s)))
    d.line(leg + leg[:1], fill=OUTL, width=max(3, int(5 * s)))
    p = R(10, -10); r = 48 * s; d.ellipse([p[0] - r * 1.2, p[1] - r * 0.7, p[0] + r * 1.2, p[1] + r * 0.7], fill=col, outline=OUTL, width=max(3, int(5 * s)))
    p = R(-30, -40); d.rectangle([p[0] - 1, p[1] - 1, p[0] + 1, p[1] + 1], fill=col)

def shoe(d, x, y, s=1.0, rot=0.0):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    def R(px, py): return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    P = [R(-50, -40), R(-10, -40), R(10, -10), R(60, 0), R(60, 20), R(-50, 20)]
    d.polygon(P, fill=(232, 52, 52), outline=OUTL); d.line(P + P[:1], fill=OUTL, width=max(3, int(5 * s)))
    d.line([R(-50, 14), R(60, 14)], fill=(255, 255, 255), width=max(3, int(8 * s)))

def pan(d, x, y, s=1.0):
    d.line([(x - 60 * s, y), (x - 170 * s, y + 40 * s)], fill=OUTL, width=max(6, int(16 * s)))
    d.chord([x - 70 * s, y - 30 * s, x + 70 * s, y + 30 * s], 0, 180, fill=(70, 70, 80), outline=OUTL, width=max(3, int(5 * s)))
def pancake(d, x, y, s=1.0, rot=0.0):
    w = 72 * s * abs(math.cos(math.radians(rot))) + 8 * s
    d.ellipse([x - 72 * s, y - w * 0.35, x + 72 * s, y + w * 0.35], fill=(235, 180, 90), outline=OUTL, width=max(3, int(5 * s)))
    if math.cos(math.radians(rot)) > 0: d.ellipse([x - 20 * s, y - w * 0.15, x + 20 * s, y + w * 0.05], fill=(255, 230, 120), outline=OUTL, width=2)

def feathers(d, x, y, tt, n=30, seed=4):
    if tt < 0: return
    rnd = random.Random(seed)
    for i in range(n):
        a = rnd.uniform(-math.pi, 0); v = rnd.uniform(200, 600)
        px = x + math.cos(a) * v * min(tt, 1.0) + 40 * math.sin(tt * 3 + i); py = y + math.sin(a) * v * min(tt, 1.0) + 80 * max(0, tt - 0.8)
        d.ellipse([px - 18, py - 8, px + 18, py + 8], fill=(255, 255, 255), outline=OUTL, width=2)

def window(d, sun_y, t, face=True):
    x0, y0, x1, y1 = WINX - 190, 120, WINX + 190, 460
    d.rectangle([x0, y0, x1, y1], fill=(255, 200, 150))
    d.rectangle([x0, y0, x1, y0 + (y1 - y0) * 0.55], fill=(150, 205, 255))
    K.sun(d, WINX + 40, sun_y, 60, t, face)
    d.rectangle([x0, 380, x1, y1], fill=(110, 190, 100))
    d.rectangle([x0, y0, x1, y1], outline=OUTL, width=10); d.line([(WINX, y0), (WINX, y1)], fill=OUTL, width=8); d.line([(x0, 290), (x1, 290)], fill=OUTL, width=8)
    for sx in (-1, 1): d.polygon([(WINX + sx * 205, 100), (WINX + sx * 140, 100), (WINX + sx * 175, 480), (WINX + sx * 235, 480)], fill=(232, 90, 110), outline=OUTL)

def calendar(d, flip=0.0, sat=False):
    x, y = CALX, CALY
    d.rectangle([x - 90, y - 90, x + 90, y + 110], fill=(255, 255, 255), outline=OUTL, width=6)
    d.rectangle([x - 90, y - 90, x + 90, y - 30], fill=(232, 52, 52), outline=OUTL, width=6)
    if flip > 0 and flip < 1:
        hh = 200 * (1 - flip); d.rectangle([x - 90, y - 90, x + 90, y - 90 + hh], fill=(255, 255, 255), outline=OUTL, width=5)
    word, num = ("SAT", "7") if sat else ("MON", "2")
    d.text((x, y - 60), word, font=B.font(44), fill=(255, 255, 255), anchor="mm", stroke_width=3, stroke_fill=OUTL)
    d.text((x, y + 40), num, font=B.font(96), fill=OUTL if not sat else (232, 52, 52), anchor="mm")
    for k in range(2): d.ellipse([x - 50 + k * 100 - 10, y - 104, x - 50 + k * 100 + 10, y - 84], fill=OUTL)

def make_bg():
    img = Image.new("RGB", (W, H), (255, 236, 200)); d = ImageDraw.Draw(img)
    for x in range(0, W, 90): d.rectangle([x, 0, x + 45, FL - 140], fill=(255, 228, 188))
    d.rectangle([0, FL - 140, W, FL - 120], fill=(200, 140, 90), outline=OUTL, width=4)
    d.rectangle([0, FL - 120, W, H], fill=(220, 165, 110))
    for y in range(FL - 120, H, 46): d.line([(0, y), (W, y)], fill=(195, 140, 90), width=4)
    d.ellipse([60, FL + 40, 760, FL + 140], fill=(120, 190, 230), outline=OUTL, width=5)       # rug
    d.rectangle([CLX - 55, BEDY - 40, CLX + 55, FL], fill=(170, 110, 70), outline=OUTL, width=6)  # nightstand
    d.rectangle([CLX - 40, BEDY + 30, CLX + 40, BEDY + 80], outline=OUTL, width=4); d.ellipse([CLX - 7, BEDY + 50, CLX + 7, BEDY + 64], fill=OUTL)
    return img
BG = make_bg()

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    if t < HOOK: sub = "hook"; vi = 3
    elif t < SUB0 + S.SUB_LEN + 0.3: sub = "meet"; vi = 0
    elif t >= OUTRO: sub = "outro"; vi = len(V) - 1
    else: sub = "verse"; vi = S.verse_near(VT, t)
    VV = V[vi]; g = VV["gag"]; v0, v1, v2 = VT[vi]; ls, G = vinfo(vi)
    if sub == "hook": G = -1.4
    if sub in ("meet", "outro"): g = None
    u = t - G if g else -99
    settle = sub == "verse" and t > v2 - 0.6
    if settle: g = None; u = -99
    L = K.line_at(ls, t) if sub == "verse" else None
    img = BG.copy(); d = ImageDraw.Draw(img)
    hy0 = B.head_y(PS, FL)
    # ---------- state ----------
    P = dict(x=PX, dy=0.0, tilt=0.0, arm=40 + 20 * math.sin(t * 2), arm_l=-40, mirror=False, mouth=pm, brows=0, laugh=False, eyes="normal", blink=False,
             look=(-10, 4), lie=False, inbed=False)
    Kd = dict(x=BX, dy=0.0, tilt=0.0, arm=60, arm_l=-30, laugh=False, mouth=km, look=(12, 4))
    F = [TBX - 40, FL - 205, 0.0]; Fhide = False
    text = None; Ex = {}
    sun_y = 250
    if sub == "verse" and VV["gag"] == "call": sun_y = 250 + 120 * (1 - clamp((t - (G - 0.2)) / 1.0))
    bedhead = (sub == "verse" and (vi in (1, 2) or (vi == 0 and u > 1.2) or (vi == 3 and u < 0))) and not (vi == 3 and settle)
    sat = (sub == "verse" and vi == 10 and t > v0 - 1.6) or sub == "outro"
    cheer = (sub == "verse" and v1 < t and u > 3.0) or sub == "outro"
    # mime the action while singing (everybody copies; the 2nd half is "YOUR TURN!")
    mime = VV["gag"] if (L is not None) else None
    if mime and L is not None:
        w = math.sin(t * 8)
        if mime in ("stretch", "twist", "call"): P.update(arm=160 + 10 * w, arm_l=-160 - 10 * w); Kd.update(arm=160 + 10 * w, arm_l=-160 - 10 * w)
        if mime in ("wash", "comb"): P.update(arm=120 + 20 * w); Kd.update(arm=120 + 20 * w)
        if mime in ("fast", "ssfast", "sock"): P["dy"] = abs(math.sin(t * 6)) * 40; Kd["dy"] = abs(math.sin(t * 6 + 1)) * 40
        if mime == "twist": P["dy"] = abs(math.sin(t * 5)) * 60; Kd["dy"] = abs(math.sin(t * 5 + 1)) * 60
        if L["li"] >= 4: Ex["yourturn"] = True
    if sub == "verse" and vi == 0 and u < 1.2: P["inbed"] = True; P["blink"] = True
    if sub == "verse" and VV["gag"] == "wash": P["x"] = SINKX - 220
    if u >= 0 and g:
        if g == "wake":
            Ex["ring"] = clamp(1.4 - u) if u < 1.4 else 0
            if u < 1.2: text = ("RING RING!", (232, 52, 52), 0.0)
            elif u < 2.0:
                k2 = clamp((u - 1.2) / 0.7); P["inbed"] = False; P["x"] = 300 + (PX - 300) * k2; P["dy"] = 320 * math.sin(math.pi * k2); P.update(arm=165, arm_l=-165, brows=1, mouth=0.9)
            else: P.update(laugh=u > 2.8, mouth=0.6 if u < 2.8 else pm); text = ("GOOD MORNING!", (255, 140, 40), 2.0)
        if g == "stretch":
            if u < 1.0: P.update(arm=175, arm_l=-175, tilt=12 * clamp(u / 0.4) + 14 * clamp((u - 0.5) / 0.5), mouth=0.6)
            elif u < 1.6: P.update(arm=175, arm_l=-175, tilt=26, dy=-0.0, brows=1, mouth=0.9); P["x"] = PX - 120 * (u - 1.0)
            else: P["lie"] = True; Ex["stars"] = u < 3.2; P.update(brows=1 if u < 3.2 else 0, mouth=max(pm, 0.7 if u < 3.2 else 0), laugh=u >= 3.2); text = ("TIMBER!", (232, 52, 52), 1.0)
        if g == "wash":
            if u > 0.6: Ex["spray"] = u - 0.6; Ex["wet"] = True; P.update(brows=1 if u < 2.6 else 0, mouth=max(pm, 0.8 if u < 2.6 else 0), laugh=u >= 2.6, arm=150, arm_l=-150); text = ("SPLASH!", (45, 110, 230), 0.6)
            else: P.update(arm=120)
        if g == "comb":
            if u < 1.1: Ex["comb"] = u; P.update(arm=150)
            Ex["puff"] = ease(clamp((u - 1.1) / 0.3))
            if u > 1.1: P.update(brows=1 if u < 2.6 else 0, mouth=max(pm, 0.8 if u < 2.6 else 0), laugh=u >= 2.6, look=(0, -18)); text = ("POOF!", (150, 80, 200), 1.1)
        if g == "sock":
            Fhide = u < 2.4
            if u < 1.75: k2 = u / 1.75; Ex["sock"] = (TBX - 60 - (TBX - 60 - PX - 120) * k2, FL - 120 * abs(math.sin(u * math.pi / 0.35)), 12 * math.sin(u * 9))
            elif u < 2.4: k2 = clamp((u - 1.75) / 0.4); Ex["sock"] = (PX + 120 - 120 * k2, FL - (FL - hy0 + 140) * k2 - 200 * math.sin(math.pi * k2), 0)
            else: Ex["sock_head"] = True
            if u > 0.2 and u < 2.4: text = ("A HOPPING SOCK?!", (232, 52, 52), 0.2); P.update(brows=1, mouth=0.6, look=(12, 16))
            if u >= 2.4: F = [PX, hy0 - 160, 0.0]; text = ("BOO!", (70, 160, 60), 2.4); P.update(look=(0, -18), mouth=max(pm, 0.7) if u < 3.4 else pm, laugh=u > 3.4)
        if g == "pancake":
            Ex["pan"] = True; Kd.update(arm=150, x=BX - 60)
            k2 = clamp(u / 1.1)
            if k2 < 1: Ex["cake"] = (BX + 100 + (PX - BX - 100) * k2, FL - 420 - 330 * math.sin(math.pi * k2) + (hy0 - 230 - FL + 420) * k2, 720 * k2)
            else: Ex["cake_head"] = True
            if u < 1.1: text = ("FLIP!", (255, 140, 40), 0.0)
            else: P.update(look=(0, -18), brows=1 if u < 2.4 else 0, mouth=max(pm, 0.7 if u < 2.4 else 0), laugh=u >= 2.4); text = ("PANCAKE HAT!", (255, 140, 40), 1.1)
        if g == "call": P.update(arm=160, arm_l=-160, laugh=True); Ex["confetti"] = u - 0.6; text = ("GOOD MORNING!", (255, 140, 40), 0.6) if u > 0.6 else None
        if g == "slow":
            Ex["bowl"] = True
            if u < 1.5: P.update(mouth=0.9 if u < 1.2 else 0, eyes="half")
            elif u < 2.9: P.update(blink=True, tilt=-10 * clamp((u - 1.5) / 1.4)); Ex["zzz"] = True
            else: Ex["bowl"] = False; Ex["bowl_head"] = True; Ex["wet"] = True; P.update(brows=1 if u < 4.2 else 0, mouth=max(pm, 0.8 if u < 4.2 else 0), laugh=u >= 4.2); text = ("SPLOSH!", (45, 110, 230), 2.9)
        if g == "fast":
            if u < 1.4: P.update(x=PX + 60 * math.sin(u * 18), dy=abs(math.sin(u * 14)) * 60, arm=150, arm_l=-150); Ex["shoes_fly"] = u
            else: Ex["shoes_ears"] = True; P.update(brows=1 if u < 2.8 else 0, mouth=max(pm, 0.7 if u < 2.8 else 0), laugh=u >= 2.8); text = ("SHOES ON EARS?!", (232, 52, 52), 1.4)
        if g == "ssfast":
            if u < 1.0:
                a = u * 9; P.update(x=PX - 200 + 300 * math.cos(a), mirror=math.sin(a) > 0, dy=abs(math.sin(u * 16)) * 40, arm=150, arm_l=-150)
                Kd.update(x=PX - 200 + 300 * math.cos(a + 2.4), dy=abs(math.sin(u * 16 + 1)) * 40, arm=150, arm_l=-150); F = [PX - 200 + 300 * math.cos(a + 4.4), FL - 60 - abs(math.sin(u * 12)) * 120, 0.0]
            else:
                P["lie"] = True; Kd.update(x=PX - 260, laugh=u > 1.6, arm=150, arm_l=-150, tilt=-12); F = [PX + 160, FL - 300, 20.0]; Ex["stars"] = u < 2.8
                P.update(brows=1 if u < 2.8 else 0, mouth=max(pm, 0.6 if u < 2.8 else 0), laugh=u >= 2.8); text = ("BUMP!", (232, 52, 52), 1.0)
        if g == "twist":
            Ex["feathers"] = u; Ex["confetti"] = u - 0.3; text = ("PAJAMA PARTY!", (150, 80, 200), 0.3)
    jump_bed = 0.0
    if sub == "verse" and VV["gag"] == "twist" and not settle and t > ls[0]["t0"] - 0.5:
        P["x"] = 360; Kd["x"] = 190; F = [480, BEDY - 20, 0.0]; Fhide = False
        b = abs(math.sin(t * 5)); P["dy"] = FL - BEDY + 30 + b * 150; Kd["dy"] = FL - BEDY + 30 + abs(math.sin(t * 5 + 1.2)) * 150; F[1] = BEDY - 20 - abs(math.sin(t * 5 + 2.2)) * 200
        P.update(arm=165, arm_l=-165, laugh=True); Kd.update(arm=165, arm_l=-165, laugh=True); jump_bed = 10 * b
        if t < ls[0]["t0"] + 0.5: P["dy"] *= clamp((t - ls[0]["t0"] + 0.5) / 1.0); Kd["dy"] *= clamp((t - ls[0]["t0"] + 0.5) / 1.0)
    if sub == "verse" and vi == 10 and v0 - 2.6 < t < v0: Ex["calflip"] = clamp((t - (v0 - 2.6)) / 1.0); text = ("IT'S SATURDAY!", (232, 52, 52), -99) if t > v0 - 1.6 else None
    if cheer: Kd.update(laugh=True, arm=150, arm_l=-150, dy=Kd["dy"] + abs(math.sin(t * 7)) * 30)
    if sub == "outro": P.update(laugh=True, arm=150, arm_l=-150)
    # ---------- draw ----------
    window(d, sun_y, t, True)
    calendar(d, Ex.get("calflip", 0.0), sat)
    sink(d)
    table(d)
    bed(d, jump_bed)
    clock(d, CLX, BEDY - 40, Ex.get("ring", 0.0), t)
    if not Fhide and F[1] > FL - 260 and not (g == "sock" and u >= 2.4): K.frog(img, F[0], F[1] - (abs(math.sin(t * 6)) * 30 if cheer and g != "ssfast" else 0), FS, F[2]); d = ImageDraw.Draw(img)
    # Papa
    pkw = dict(mouth=P["mouth"], brows=P["brows"], eyes=P["eyes"], blink=P["blink"], look=P["look"], laugh=P["laugh"] and pm < 0.2)
    if P["inbed"]:
        S.lie(img, "papa", PS, BED0 + 150, BEDY - 70, **pkw); d = ImageDraw.Draw(img); hx, hy = BED0 + 150, BEDY - 70
        blanket(d); S.zzz(d, hx + 40, hy - 160, t) if u < 0 else None
    elif P["lie"]:
        S.lie(img, "papa", PS, PX + 220, FL - 120, mirror=True, **pkw); d = ImageDraw.Draw(img); hx, hy = PX + 220, FL - 120
    else:
        B.put(img, "papa", PS, P["x"], FL - P["dy"], arm=P["arm"], arm_l=P["arm_l"], tilt=P["tilt"], mirror=P["mirror"], **pkw); d = ImageDraw.Draw(img)
        hx, hy = P["x"], B.head_y(PS, FL - P["dy"])
    if bedhead and not P["inbed"] and not P["lie"]: tufts(d, hx, hy, PS / 0.74)
    if Ex.get("puff") and not P["lie"]: puff(d, hx, hy, Ex["puff"])
    if Ex.get("comb") is not None: cx = hx - 60 + 140 * math.sin(Ex["comb"] * 12); d.rectangle([cx - 70, hy - 200, cx + 70, hy - 180], fill=(255, 140, 180), outline=OUTL, width=4); [d.line([(cx - 64 + k * 14, hy - 180), (cx - 64 + k * 14, hy - 150)], fill=OUTL, width=4) for k in range(10)]
    if Ex.get("sock_head"): sock(d, hx + 10, hy - 120, 180, 0.9)
    if g == "sock" and u >= 2.4: K.frog(img, hx, hy - 240 - abs(math.sin(t * 6)) * 20, FS, 0.0); d = ImageDraw.Draw(img)
    if Ex.get("cake_head"): pancake(d, hx, hy - 180, 1.8, 0)
    if Ex.get("bowl"): bowl(d, hx + 10, hy + 190, 0, 1.0)
    if Ex.get("bowl_head"): bowl(d, hx, hy - 150, 180, 1.4, False)
    if Ex.get("shoes_ears"):
        for sx in (-1, 1): shoe(d, hx + sx * 165, hy - 140, 1.5, -sx * 30)
    if Ex.get("shoes_fly") is not None:
        su = Ex["shoes_fly"]
        for k in range(2): a = su * 6 + k * math.pi; shoe(d, hx + 220 * math.cos(a), hy - 150 + 120 * math.sin(a), 1.5, su * 400)
    if Ex.get("stars"):
        for j in range(5): aa = t * 6 + j * 1.26; B.star(d, hx + 150 * math.cos(aa), hy - 220 + 26 * math.sin(aa), 18, (255, 220, 60))
    if Ex.get("zzz"): S.zzz(d, hx + 60, hy - 200, t)
    if Ex.get("wet"): S.wet(d, hx, hy - 150, t)
    if Ex.get("spray") is not None:
        su = Ex["spray"]; sx, sy = SINKX - 40, FL - 340
        for k in range(16):
            ph = (su * 2.2 + k / 16) % 1; x = sx + (hx - sx) * ph; y = sy - 260 * math.sin(math.pi * ph) + (hy - sy) * ph
            d.ellipse([x - 16, y - 20, x + 16, y + 16], fill=(110, 190, 255), outline=OUTL, width=2)
    # Barsy
    B.put(img, "kid", KS, Kd["x"], FL - Kd["dy"], mirror=True, arm=Kd["arm"], arm_l=Kd["arm_l"], tilt=Kd["tilt"], mouth=Kd["mouth"], laugh=Kd["laugh"] and km < 0.2, look=Kd["look"]); d = ImageDraw.Draw(img)
    if Ex.get("pan"): pan(d, Kd["x"] + 180, B.head_y(KS, FL - Kd["dy"]) + 40, 1.0)
    if Ex.get("cake"): pancake(d, *Ex["cake"][:2], 1.5, Ex["cake"][2])
    if Ex.get("pan") and not Ex.get("cake") and not Ex.get("cake_head") and u < 0: pancake(d, Kd["x"] + 180, B.head_y(KS, FL - Kd["dy"]) + 30, 0.8)
    if Ex.get("sock"): sock(d, *Ex["sock"][:2], Ex["sock"][2], 0.9)
    if not Fhide and (F[1] <= FL - 260 or g == "ssfast") and not (g == "sock" and u >= 2.4): K.frog(img, F[0], F[1], FS, F[2]); d = ImageDraw.Draw(img)
    if Ex.get("feathers") is not None: feathers(d, 300, BEDY - 200, Ex["feathers"] % 2.0, 36, seed=int(Ex["feathers"] // 2))
    if Ex.get("confetti") is not None: K.confetti(d, W / 2, 300, Ex["confetti"], 60, seed=4, spread=2.0)
    # texts
    if text and (u >= text[2] or text[2] == -99) and sub != "hook" and not (BONK0 - 0.2 <= t < BONK0 + 3.0):
        B.big_text(d, (W / 2 + 100, 520 if vi == 10 else 240), text[0], 120 if len(text[0]) < 12 else 100, text[1], pop((u - text[2]) if text[2] != -99 else t - (v0 - 1.6), 0.2))
    if Ex.get("yourturn") and L is not None: B.bubble(d, 1500, 600, "YOUR TURN!", (232, 52, 52), (pop(t - ls[4]["t0"], 0.25) if L["li"] == 4 else 1.0) * 0.85)
    if sub == "verse" and VV["gag"] == "call" and L is not None and L["li"] >= 4:
        B.big_text(d, (W / 2 + 100, 360), "Say: GOOD MORNING!", 90, (232, 52, 52), 1 + 0.05 * math.sin(t * 8))
    if sub == "meet":
        tl = t - HOOK
        if t < SUB0 - 0.1: B.rainbow_text(d, W / 2, 110, "Good Morning, Papa!", 120, pop(tl - 0.2, 0.4))
        if 0.5 < tl < 6.2: B.bubble(d, 560, 420, "Rise and shine!", (45, 110, 230), pop(tl - 0.6, 0.3) * 0.85)
    elif sub == "verse" and t < v0 and vi != 10: S.banner(d, W, VV["banner"], t - (v0 - 3.0), BCOL[vi], y=250)
    elif sub == "verse" and t < v0 and vi == 10 and t < v0 - 1.6: S.banner(d, W, VV["banner"], t - (v0 - 3.0), BCOL[vi], y=250)
    if L is not None: K.karaoke(d, L, t, W, 1030, size=60)
    if sub == "verse": S.dots(d, len(V), vi, x0=1460)
    if sub == "meet" and t >= SUB0: img = S.sub_moment(img, t - SUB0)
    if sub == "verse" and BONK0 <= t < BONK0 + 3.0: img = S.sub_bonk(img, t - BONK0, PX + 10, B.head_y(PS, FL) - 250)
    if sub == "outro": d = ImageDraw.Draw(img); S.sub_outro(img, d, W, H, t - OUTRO - 3.0) if t - OUTRO > 3.0 else B.rainbow_text(d, W / 2, 200, "Have a great day!", 110, pop(t - OUTRO, 0.35))
    if sub == "hook":
        img = S.hook_cam(img, t, PX, hy0 - 120, 1.7, 1.0, 0.9, (0.0,), 26); dd = ImageDraw.Draw(img)
        S.stamp(dd, (W / 2, 930), "POOF!", 160, (150, 80, 200), t + 0.1)
        if t > 1.9: B.rainbow_text(dd, W / 2, 110, "GOOD MORNING, PAPA!", 110, pop(t - 1.9, 0.3))
    return B.cinematic(img, vignette=0.08)

# ---------------- thumbnails ----------------
def thumb_a(path):
    """Papa's giant fur POOF (bed-head) - huge shocked face; Barsy laughing; comb flying."""
    img = S.burst(W, H, (255, 150, 200), (235, 90, 160), 1150, 450).convert("RGB"); d = ImageDraw.Draw(img)
    s = 1.2; feet = 1400; hx = 1200; hy = B.head_y(s, feet)
    S.sticker(img, "papa", s, hx, feet, arm=165, arm_l=-165, mouth=1.0, brows=1, look=(0, -20)); d = ImageDraw.Draw(img)
    puff(d, hx, hy - 40, 1.3, 1.2)
    for k in range(3): d.line([(hx - 260 - k * 40, hy - 420 + k * 60), (hx - 330 - k * 40, hy - 470 + k * 60)], fill=(255, 255, 255), width=10)
    S.sticker(img, "kid", 0.85, 300, 1230, arm=165, arm_l=-165, laugh=True, mirror=True); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["MORNING", "HAIR!"], 420, 60, [130, 170], [(255, 255, 255), (255, 215, 60)])
    B.bubble(d, 1720, 640, "POOF!", (150, 80, 200), 1.4)
    return S.thumb_save(img, path)

def thumb_b(path):
    """pancake flying at Papa's face from Barsy's pan."""
    img = S.burst(W, H, (255, 225, 70), (255, 165, 40), 1100, 500).convert("RGB"); d = ImageDraw.Draw(img)
    S.sticker(img, "papa", 1.3, 1400, 1480, arm=165, arm_l=-165, mouth=1.0, brows=1, look=(-20, -14)); d = ImageDraw.Draw(img)
    pancake(d, 1130, 330, 2.6, 30); pancake(d, 1400, 130, 1.4, 60)
    S.sticker(img, "kid", 0.95, 380, 1300, arm=150, arm_l=-150, mouth=1.0, mirror=True); d = ImageDraw.Draw(img)
    pan(d, 640, 520, 2.0)
    S.thumb_words(d, ["PANCAKE", "HAT?!"], 520, 40, [120, 150], [(255, 255, 255), (232, 52, 52)])
    S.arrow(d, 760, 420, 920, 360)
    return S.thumb_save(img, path)

def big_clock(d, x, y, s):
    for sx in (-1, 1): d.ellipse([x + (sx * 34 - 22) * s, y + (-92 - 22) * s, x + (sx * 34 + 22) * s, y + (-92 + 22) * s], fill=(255, 215, 60), outline=OUTL, width=int(4 * s))
    d.line([(x - 34 * s, y - 92 * s), (x, y - 140 * s), (x + 34 * s, y - 92 * s)], fill=OUTL, width=int(4 * s))
    d.ellipse([x - 62 * s, y - 120 * s, x + 62 * s, y + 4 * s], fill=(232, 52, 52), outline=OUTL, width=int(4 * s))
    d.ellipse([x - 46 * s, y - 104 * s, x + 46 * s, y - 12 * s], fill=(255, 255, 255), outline=OUTL, width=int(3 * s))
    for k in range(12):
        a = k * math.pi / 6; d.ellipse([x + 38 * s * math.cos(a) - 3 * s, y - 58 * s + 38 * s * math.sin(a) - 3 * s, x + 38 * s * math.cos(a) + 3 * s, y - 58 * s + 38 * s * math.sin(a) + 3 * s], fill=OUTL)
    d.line([(x, y - 58 * s), (x, y - 92 * s)], fill=OUTL, width=int(5 * s)); d.line([(x, y - 58 * s), (x + 26 * s, y - 52 * s)], fill=OUTL, width=int(5 * s))
    for sx in (-1, 1): d.line([(x + sx * 30 * s, y), (x + sx * 44 * s, y + 20 * s)], fill=OUTL, width=int(8 * s))
    for k in range(3):
        for sg in (-1, 1):
            r = (95 + k * 30) * s; d.arc([x - r, y - 58 * s - r, x + r, y - 58 * s + r], 200 if sg < 0 else 290, 250 if sg < 0 else 340, fill=(255, 255, 255), width=int(5 * s))

def thumb_c(path):
    """(kept 2026-12-09, user: make covers really eye-catching) Papa out of bed by a giant ringing alarm clock, huge POOF bed-head, sunrise burst."""
    img = S.burst(W, H, (255, 215, 70), (255, 150, 50), 1200, 520).convert("RGB"); d = ImageDraw.Draw(img)
    # Papa jumping up in shock
    s, feet, hx = 1.45, 1520, 1380
    S.sticker(img, "papa", s, hx, feet, 16, arm=175, arm_l=-175, mouth=1.0, brows=1, look=(-18, -10)); d = ImageDraw.Draw(img)
    hy = B.head_y(s, feet)
    puff(d, hx, hy + 40, 1.05, 1.45)
    for k in range(4): d.line([(hx - 330 - k * 30, 760 + k * 80), (hx - 430 - k * 30, 760 + k * 80)], fill=(255, 255, 255), width=14)
    for k in range(3): d.line([(hx + 360 + k * 30, 760 + k * 80), (hx + 460 + k * 30, 760 + k * 80)], fill=(255, 255, 255), width=14)
    # giant ringing clock, shaking
    big_clock(d, 380, 900, 2.5)
    S.thumb_words(d, ["WAKE UP,", "PAPA!"], 430, 20, [125, 165], [(45, 110, 230), (232, 52, 52)])
    B.bubble(d, 720, 440, "RING RING!", (232, 52, 52), 1.05)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_c(path)          # C (giant ringing alarm clock + Papa's POOF bed-head, sunrise burst) replaced A after user feedback

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), [(round(a, 1), round(c, 1)) for a, b, c in VT])
    K.main(sys.modules[__name__], "good_morning_papa", (W, H))
