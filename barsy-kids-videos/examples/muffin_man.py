"""Do You Know the Muffin Man? — 16:9, ~6.4 min. Muffin Man tune (PD), ORIGINAL lyrics, call-and-response
(Barsy asks "Oh, do you know the muffin man?", everyone answers "Oh YES, we know the muffin man!").
Papa is the Muffin Man in a chef hat; every verse the oven goes DING and something silly happens:
hop (a muffin hops onto Papa's head), bouncy (muffins bounce round the kitchen - BONK), giant (a giant muffin squishes Papa),
Papa's turn (cocoa ACHOO - brown face), Froggy's turn (Froggy pops out of a muffin cup), creamy (SPLAT in Papa's face),
SING ALONG ("Say YES WE DO!"), sprinkles (rainbow shower), SUPER SLOW (muffins float, Papa falls asleep), SUPER FAST
(Papa juggles), SUPER SUPER FAST (oven POOF - sooty Papa), twist: the GIANT cake... Froggy BOO! - Papa falls in the batter.
Subscribe moment after the hello, a BONK reprise mid-video and a subscribe outro."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
FL = 990
BX, KS = 300, 0.62
PX, PS = 800, 0.72
TX0, TX1, TY = 1060, 1400, 770          # table
OX0, OX1, OY = 1470, 1800, 470          # oven
FX, FY = 1330, TY                        # Froggy on the table
TRAY = 1180

Q1 = ("G4 C5 C5 D5 E5 C5 C5 D5", ".5 1 .5 .5 .5 1 .5 1")
Q2 = ("B4 G4 G4 G4 A4 F4 F4 F4", ".5 .5 .5 1 .5 .5 .5 1")
Q4 = ("G4 G4 C5 D5 B4 C5", ".5 .5 .5 .5 1 2")
def q(text, m): return S.mel(text, m[0], m[1])

def verse(gag, banner, l4, bpm=118, voice="kid", ans="all", after=4.6, l8="and HERE come the muf ~fins!", who="muf ~fin man"):
    a = f"Oh, do you know the {who}," if who == "muf ~fin man" else f"Oh, do you know the {who},"
    return dict(gag=gag, banner=banner, bpm=bpm, voice=voice, ans=ans, after=after,
                l=[q("Oh, do you know the muf ~fin man,", Q1), q("the muf ~fin man, the muf ~fin man?", Q2),
                   q("Oh, do you know the muf ~fin man", Q1), q(l4, Q4),
                   q("Oh YES, we know the muf ~fin man,", Q1), q("the muf ~fin man, the muf ~fin man!", Q2),
                   q("Oh YES, we know the muf ~fin man,", Q1), q(l8, Q4)])

V = [
    verse("hop", None, "who bakes for Bar ~sy's house?"),
    verse("bouncy", "BOUNCY MUFFINS!", "who bakes the bounc ~y ones?"),
    verse("giant", "GIANT MUFFIN!", "who bakes the gi ~ant ones?", after=5.0),
    verse("cocoa", "PAPA'S TURN!", "who bakes the choc ~o ~late?", voice="papa", ans="papa"),
    verse("frog", "FROGGY'S TURN!", "who bakes the frog ~gy ones?", voice="frog", ans="frog"),
    verse("splat", "CREAMY MUFFINS!", "who bakes the cream ~y ones?", after=4.6 + 3.2),     # + subscribe BONK reprise
    verse("call", "SING ALONG!", "who lives on Muf ~fin Lane?", voice="kid", ans="all", after=4.4),
    verse("sprinkles", "SPRINKLES!", "who bakes the sprink ~le ones?", voice="all"),
    verse("slow", "SUPER SLOW...", "who bakes the slee ~py ones?", bpm=80, after=5.0),
    verse("fast", "SUPER FAST!", "who bakes the speed ~y ones?", bpm=180, voice="all", after=4.4),
    verse("ssfast", "SUPER SUPER FAST!", "who bakes the craz ~y ones?", bpm=215, voice="all", after=4.6),
    verse("twist", "SURPRISE!", "who bakes the GI ~ANT cake?", voice="all", after=5.6, l8="and HERE comes the FROG ~GY!"),
]
HOOK, MEET = 5.0, 6.5
SUB0 = HOOK + MEET + 0.2
LINES, VT, T_END = S.timeline(V, SUB0 + S.SUB_LEN + 0.3)
OUTRO = T_END + 0.3; TOTAL = OUTRO + 17.0
BONK_VI = 5
BONK0 = VT[BONK_VI][2] - 3.1
BCOL = [B.RAINBOW[(i * 2 + 3) % 6] for i in range(len(V))]
CH = [["C", "G"], ["G", "C"], ["C", "F"], ["G", "C"]] * 2

def vinfo(vi):
    ls = S.vlines(LINES, vi); return ls, ls[3]["t1"] - 0.1, ls[7]["starts"][-2]   # lines, DING time, gag time

# ---------------- audio ----------------
def papa_ho(n=3):
    return np.concatenate([np.concatenate([K.word([(0, "o"), (1, "o")], [(0, 230), (1, 200)], 0.2, 0.5, 9 + k), np.zeros(int(0.08 * K.SR))]) for k in range(n)])
def whoa(): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, 3)
def achoo(): return np.concatenate([K.word([(0, "a"), (1, "a")], [(0, 240), (1, 300)], 0.5, 0.4, 5), K.word([(0, "u"), (1, "u")], [(0, 330), (1, 220)], 0.35, 0.7, 6)])
def ding(mix, t): mix.tone(t, 2093.0, 0.8, 0.14, "bell"); mix.tone(t + 0.02, 2637.0, 0.6, 0.06, "bell")

def gag_sfx(mix, g, G):
    if g == "hop":
        for k in range(3): mix.boing(G + 0.4 + k * 0.45, 0.3)
        mix.add(G + 1.8, whoa(), 0.8, mouth="papa")
    if g == "bouncy":
        for k in range(8): mix.boing(G + 0.2 + k * 0.33, 0.25)
        mix.thud(G + 1.2, 0.5); mix.thud(G + 2.0, 0.5); mix.add(G + 1.3, whoa(), 0.8, mouth="papa")
    if g == "giant":
        mix.sweep(G + 0.1, 1.2, 150, 600, 0.2); mix.pop(G + 1.4, 0.9); mix.add(G + 1.6, S.whistle_slide(700, 200, 0.5)); mix.thud(G + 2.1, 0.7)
        mix.add(G + 2.2, S.squeak(0.5)); mix.add(G + 3.2, papa_ho(2), 0.8, mouth="papa")
    if g == "cocoa": mix.add(G + 0.6, achoo(), 1.0, mouth="papa"); mix.poof(G + 1.3, 0.8)
    if g == "frog": mix.pop(G + 0.6, 0.7); mix.add(G + 0.7, B.word_hey(), 1.0, mouth="frog"); mix.boing(G + 0.7, 0.4)
    if g == "splat": mix.add(G + 0.3, S.whistle_slide(500, 1000, 0.5)); mix.add(G + 0.9, S.splat(0.8)); mix.add(G + 1.1, whoa(), 0.9, mouth="papa")
    if g == "call": mix.chime(G + 0.3, (1046.5, 1318.5, 1568.0, 2093.0), 0.1)
    if g == "sprinkles":
        for k in range(14): mix.tone(G + 0.3 + k * 0.12, K.NOTE[["C6", "E6", "G6", "A6"][k % 4]], 0.1, 0.06, "glock")
    if g == "slow": mix.add(G + 0.8, S.snore(1.8, 80, 0.5, 2)); mix.boing(G + 3.0, 0.2)
    if g == "fast":
        for k in range(12): mix.pop(G + 0.1 + k * 0.12, 0.25)
        mix.add(G + 1.8, B.word_wow(), 0.8, mouth="kid")
    if g == "ssfast":
        for k in range(10): mix.thud(G + 0.1 + k * 0.1, 0.2)
        mix.poof(G + 1.2, 1.0); mix.gong(G + 1.25, 0.25); mix.add(G + 1.6, papa_ho(2), 0.8, mouth="papa")
    if g == "twist":
        mix.pop(G + 0.9, 0.9); mix.add(G + 1.0, B.word_hey(), 1.0, mouth="frog"); mix.add(G + 1.15, whoa(), 1.0, mouth="papa")
        mix.add(G + 1.5, S.whistle_slide(900, 250, 0.5)); mix.add(G + 2.0, S.splash(1.0, 0.8)); mix.add(G + 2.0, S.splat(0.6))

def build_audio(path):
    mix = B.Mixer(TOTAL)
    # hook: chocolate cream SPLAT in Papa's face
    K.groove(mix, 0.0, 1.0, 0.5, ["C"], gain=0.6); ding(mix, 0.3); mix.add(0.6, S.whistle_slide(500, 1000, 0.4)); mix.add(1.1, S.splat(0.8))
    mix.add(1.3, whoa(), 0.9, mouth="papa"); mix.add(2.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, 2.4, SUB0, 0.5, ["C", "G"], gain=0.7); mix.add(HOOK + 0.6, B.word_hey(), 0.9, mouth="kid"); mix.add(HOOK + 2.6, papa_ho(3), 0.7, mouth="papa")
    K.groove(mix, SUB0, SUB0 + S.SUB_LEN, 0.5, ["F", "G"], "bouncy", 0.55); S.sub_sfx(mix, SUB0)
    for vi, VV in enumerate(V):
        v0, v1, v2 = VT[vi]; beat = 60 / VV["bpm"]; ls, DG, G = vinfo(vi)
        if VV["banner"]: S.banner_sfx(mix, v0, beat)
        for L in ls: K.groove(mix, L["t0"], L["t1"], beat, CH[L["li"]], "soft" if VV["bpm"] < 100 else "bouncy", 0.8)
        S.sing_verse(mix, dict(voice=VV["voice"]), ls[:4], seed=vi * 37)
        S.sing_verse(mix, dict(voice=VV["ans"]), ls[4:], seed=vi * 37 + 5)
        ding(mix, DG)
        gag_sfx(mix, VV["gag"], G)
        if VV["gag"] not in ("slow",): mix.add(v1 + 0.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        K.groove(mix, v1, v2 - (3.1 if vi == BONK_VI else 0), beat, ["C", "G"], "soft" if VV["bpm"] < 100 else "bouncy", 0.5)
    S.sub_bonk_sfx(mix, BONK0)
    K.groove(mix, OUTRO, TOTAL, 0.5, ["C", "F", "G", "C"])
    mix.add(OUTRO + 0.3, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(OUTRO + 0.6, papa_ho(3), 0.8, mouth="papa")
    S.sub_outro_sfx(mix, OUTRO + 3.0)
    return mix.save(path)

MOUTH = {}

# ---------------- drawing ----------------
def make_bg():
    img = B.gradient(W, H, (255, 236, 200), (255, 220, 170)); d = ImageDraw.Draw(img)
    for x in range(0, W, 80):
        for y in range(380, 640, 80): d.rectangle([x + 3, y + 3, x + 77, y + 77], fill=(255, 250, 240), outline=(240, 220, 190), width=3)
    d.rectangle([0, 60, 900, 330], fill=(170, 120, 80), outline=OUTL, width=6)   # top cabinets
    for k in range(4): d.rectangle([20 + k * 220, 80, 210 + k * 220, 310], fill=(200, 150, 100), outline=OUTL, width=5); d.ellipse([180 + k * 220, 185, 196 + k * 220, 201], fill=OUTL)
    d.rectangle([980, 120, 1300, 340], fill=(170, 220, 255), outline=OUTL, width=8); d.line([(1140, 120), (1140, 340)], fill=OUTL, width=6)
    K.sun(d, 1060, 200, 40, 0.0)
    d.rectangle([0, 640, 960, 700], fill=(150, 105, 70), outline=OUTL, width=6)   # back counter
    d.rectangle([0, 700, 960, 900], fill=(200, 150, 100), outline=OUTL, width=6)
    d.rectangle([0, 900, W, H], fill=(230, 200, 160))
    for x in range(0, W, 120): d.line([(x, 900), (x - 40, H)], fill=(215, 180, 140), width=4)
    d.line([(0, 900), (W, 900)], fill=OUTL, width=5)
    for k, (x, c) in enumerate([(120, (255, 120, 140)), (300, (120, 180, 255)), (480, (255, 210, 80)), (660, (150, 220, 120))]):
        d.ellipse([x - 50, 560, x + 50, 640], fill=c, outline=OUTL, width=5)        # jars
        d.rectangle([x - 40, 545, x + 40, 575], fill=(220, 220, 230), outline=OUTL, width=4)
    return img
BG = make_bg()

def oven(d, t, open_k=0.0, shake=0.0, smoke=0.0, glow=False):
    sx = shake * 10 * math.sin(t * 60)
    x0, x1 = OX0 + sx, OX1 + sx
    d.rectangle([x0, OY, x1, FL], fill=(235, 235, 245), outline=OUTL, width=8)
    d.rectangle([x0, OY, x1, OY + 80], fill=(200, 205, 220), outline=OUTL, width=6)
    for k in range(4): d.ellipse([x0 + 40 + k * 70, OY + 20, x0 + 80 + k * 70, OY + 60], fill=(60, 60, 70), outline=OUTL, width=4)
    dy0, dy1 = OY + 120, FL - 60
    if open_k < 0.5:
        d.rounded_rectangle([x0 + 30, dy0, x1 - 30, dy1], radius=20, fill=(190, 195, 210), outline=OUTL, width=6)
        d.rounded_rectangle([x0 + 70, dy0 + 60, x1 - 70, dy1 - 90], radius=16, fill=(255, 170, 60) if glow else (90, 70, 60), outline=OUTL, width=5)
        d.rectangle([x0 + 80, dy0 + 20, x1 - 80, dy0 + 36], fill=(120, 120, 130), outline=OUTL, width=3)
    else:
        d.rectangle([x0 + 30, dy0, x1 - 30, dy1], fill=(60, 40, 35), outline=OUTL, width=6)
        d.rectangle([x0 + 50, dy0 + 30, x1 - 50, dy1 - 20], fill=(255, 150, 60))
        d.polygon([(x0 + 30, dy1), (x1 - 30, dy1), (x1 - 10, dy1 + 50), (x0 + 10, dy1 + 50)], fill=(190, 195, 210), outline=OUTL)
    if smoke > 0:
        for k in range(6):
            r = (60 + 30 * k) * smoke; cx = (x0 + x1) / 2 + 80 * math.sin(k * 2.1); cy = OY - 40 - 60 * k * smoke
            d.ellipse([cx - r, cy - r * 0.7, cx + r, cy + r * 0.7], fill=(110, 110, 120), outline=OUTL, width=4)

def table(d):
    d.rectangle([TX0, TY, TX1, TY + 30], fill=(170, 110, 70), outline=OUTL, width=6)
    for x in (TX0 + 20, TX1 - 50): d.rectangle([x, TY + 30, x + 30, FL], fill=(150, 95, 60), outline=OUTL, width=5)

def muffin(d, x, y, s=1.0, top=(205, 150, 90), cup=(255, 140, 170), berries=True, frost=None, face=False):
    """y = bottom of the cup."""
    d.polygon([(x - 52 * s, y - 60 * s), (x + 52 * s, y - 60 * s), (x + 38 * s, y), (x - 38 * s, y)], fill=cup, outline=OUTL)
    for k in range(-2, 3): d.line([(x + k * 18 * s, y - 58 * s), (x + k * 13 * s, y - 2 * s)], fill=(255, 255, 255), width=max(1, int(3 * s)))
    d.line([(x - 52 * s, y - 60 * s), (x + 52 * s, y - 60 * s), (x + 38 * s, y), (x - 38 * s, y), (x - 52 * s, y - 60 * s)], fill=OUTL, width=max(2, int(5 * s)))
    d.ellipse([x - 64 * s, y - 130 * s, x + 64 * s, y - 40 * s], fill=top, outline=OUTL, width=max(2, int(5 * s)))
    if frost: d.ellipse([x - 48 * s, y - 135 * s, x + 48 * s, y - 85 * s], fill=frost, outline=OUTL, width=max(2, int(4 * s)))
    if berries:
        for (bx, by) in ((-30, -95), (10, -110), (30, -80), (-5, -70)):
            d.ellipse([x + (bx - 9) * s, y + (by - 9) * s, x + (bx + 9) * s, y + (by + 9) * s], fill=(90, 60, 160))
    if face:
        for ex in (-20, 20): d.ellipse([x + (ex - 7) * s, y - 98 * s, x + (ex + 7) * s, y - 84 * s], fill=OUTL)
        d.arc([x - 16 * s, y - 88 * s, x + 16 * s, y - 66 * s], 20, 160, fill=OUTL, width=max(2, int(4 * s)))

def chef_hat(d, x, y, s=1.0, rot=0.0):
    d.rectangle([x - 70 * s, y - 40 * s, x + 70 * s, y + 10 * s], fill=(255, 255, 255), outline=OUTL, width=5)
    for cx_, cy_, r in ((-50, -70, 50), (0, -95, 60), (50, -70, 50)):
        d.ellipse([x + (cx_ - r) * s, y + (cy_ - r) * s, x + (cx_ + r) * s, y + (cy_ + r) * s], fill=(255, 255, 255), outline=OUTL, width=5)
    d.rectangle([x - 66 * s, y - 45 * s, x + 66 * s, y + 6 * s], fill=(255, 255, 255))

def blobs(d, x, y, col, n=6, seed=3, s=1.0):
    rnd = random.Random(seed)
    for k in range(n):
        bx, by, r = x + rnd.uniform(-80, 80) * s, y + rnd.uniform(-60, 60) * s, rnd.uniform(18, 34) * s
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=col)

def bowl(d, x, y, s=1.0, front=False):
    if front: d.chord([x - 210 * s, y - 120 * s, x + 210 * s, y + 120 * s], 0, 180, fill=(120, 190, 240), outline=OUTL, width=7); return
    d.ellipse([x - 210 * s, y - 40 * s, x + 210 * s, y + 40 * s], fill=(240, 215, 160), outline=OUTL, width=6)

# ---------------- state + frame ----------------
def gag_state(g, u, t):
    """u = time since gag start. Returns dict of what happens."""
    st = dict(papa_y=0.0, papa_tilt=0.0, papa_mouth=None, papa_brows=0, papa_eyes="normal", papa_laugh=False, papa_hide=False,
              head_muffin=False, face=None, flyers=[], oven_open=0.0, smoke=0.0, shake=0.0, frog=(FX, FY, 0.0), text=None, frog_hide=False, sleep=False)
    if g == "hop":
        st["oven_open"] = 1.0
        if u > 0.2:
            k = clamp((u - 0.2) / 1.4)
            hx = OX0 + 40 + (PX - OX0 - 40) * k; hops = abs(math.sin(math.pi * 3 * k)) * 140
            ty = TY - 10 + (B.head_y(PS, FL) - 110 - TY + 10) * k
            if k < 1: st["flyers"].append(("m", hx, ty - hops, 0.9, None))
            else: st["head_muffin"] = True; st["papa_brows"] = 1 if u < 2.4 else 0; st["papa_laugh"] = u > 2.4
            if u > 1.7: st["text"] = ("HOP HOP HOP!", (255, 140, 40))
    if g == "bouncy":
        st["oven_open"] = 1.0
        for j in range(5):
            ph = u * 2.2 + j * 0.9
            x = OX0 - 100 - ((u * 420 + j * 300) % 1500); y = FL - 40 - abs(math.sin(ph * 2.4)) * (360 - j * 30)
            if u > 0.1: st["flyers"].append(("m", x, y, 0.7, None))
        if 1.1 < u < 1.6 or 1.9 < u < 2.4: st["papa_brows"] = 1; st["papa_mouth"] = 0.9; st["stars"] = True
        if u > 1.2: st["text"] = ("BOING BOING!", (60, 180, 70))
    if g == "giant":
        st["oven_open"] = 1.0
        r = 0.6 + 2.6 * clamp(u / 1.4)
        if u < 1.4: st["flyers"].append(("m", (OX0 + OX1) / 2, FL - 80, r, None))
        else:
            k = clamp((u - 1.4) / 0.7); x = (OX0 + OX1) / 2 + (PX - (OX0 + OX1) / 2) * ease(k)
            yy = FL - 20 - 120 * math.sin(math.pi * k)
            st["flyers"].append(("m", x, yy, 3.2, None, 1))
            if k >= 1: st["papa_hide"] = u < 3.0
            if u >= 3.0: st["papa_brows"] = 1; st["papa_mouth"] = 0.8; st["face"] = ((205, 150, 90), 8)
            if u > 2.1: st["text"] = ("SQUISH!", (232, 52, 52))
    if g == "cocoa":
        if u < 0.6: st["papa_eyes"] = "half"; st["papa_mouth"] = 0.5
        if u > 1.25:
            st["face"] = ((120, 70, 40), 9)
            st["poof"] = (u - 1.25, (130, 80, 50))
            st["text"] = ("ACHOO!", (150, 90, 50))
    if g == "frog":
        st["frog_hide"] = u < 0.6
        if u >= 0.6:
            k = clamp((u - 0.6) / 0.3); st["frog"] = (TRAY + 60, TY - 60 - 160 * math.sin(math.pi * min(1, k)) - abs(math.sin((u - 0.9) * 7)) * 40 * (k >= 1), 0.0)
            st["frog_hat"] = True; st["text"] = ("RIBBIT!", (60, 180, 70))
    if g == "splat":
        k = clamp((u - 0.3) / 0.6)
        if u < 0.9: st["flyers"].append(("m", OX0 + 60 + (PX - OX0 - 60) * k, TY - 60 - 260 * math.sin(math.pi * k), 0.8, (255, 170, 200)))
        else: st["face"] = ((255, 190, 215), 10); st["papa_brows"] = 1 if u < 2.2 else 0; st["papa_laugh"] = u >= 2.2; st["text"] = ("SPLAT!", (232, 52, 52))
    if g == "call":
        if u > 0.2: st["confetti"] = u - 0.2; st["papa_laugh"] = True; st["text"] = ("YES WE DO!", (232, 52, 52))
    if g == "sprinkles":
        st["sprinkles"] = u; st["papa_laugh"] = u > 0.8
        if u > 0.5: st["text"] = ("SPRINKLES!", (200, 80, 200))
    if g == "slow":
        st["sleep"] = u > 0.6
        for j in range(4):
            x = OX0 - 100 - j * 220 - u * 40; y = TY - 80 - u * 70 - j * 30 + 20 * math.sin(u * 2 + j)
            st["flyers"].append(("m", x, y, 0.7, None))
        if u > 2.8: st["head_muffin"] = True
    if g == "fast":
        st["oven_open"] = 1.0; st["juggle"] = u
        if u > 1.6: st["text"] = ("WOW!", (45, 110, 230))
        st["papa_laugh"] = u > 1.6
    if g == "ssfast":
        st["shake"] = 1.0 if u < 1.2 else 0.0
        if u > 1.2: st["smoke"] = clamp((u - 1.2) / 0.5); st["face"] = ((80, 80, 90), 11); st["papa_brows"] = 1; st["text"] = ("OOPS!", (80, 80, 90))
    if g == "twist":
        st["giant_cake"] = True; st["frog_hide"] = u < 0.9
        if u < 0.9: st["papa_mouth"] = 1.0; st["papa_x"] = TX0 - 60
        else:
            st["frog"] = (TRAY + 40, TY - 330 - abs(math.sin((u - 0.9) * 6)) * 60, 0.0)
            if u < 1.5: st["papa_x"] = TX0 - 60; st["papa_brows"] = 1; st["papa_mouth"] = 1.0; st["text"] = ("BOO!", (60, 180, 70))
            else:
                k = clamp((u - 1.5) / 0.5); st["papa_x"] = TX0 - 60 - (TX0 - 60 - 640) * k; st["papa_y"] = -220 * math.sin(math.pi * k) + 150 * k
                st["papa_tilt"] = 20 * k; st["in_bowl"] = k >= 1; st["face"] = ((240, 215, 160), 12) if k >= 1 else None
                st["papa_laugh"] = u > 3.0; st["papa_brows"] = 1 if u < 3.0 else 0; st["text"] = ("SPLASH!", (45, 110, 230))
    return st

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t); fm = B.mouth_at(MOUTH.get("frog"), t)
    if t < HOOK: sub = "hook"; vi = 5
    elif t < SUB0 + S.SUB_LEN + 0.3: sub = "meet"; vi = 0
    elif t >= OUTRO: sub = "outro"; vi = len(V) - 1
    else: sub = "verse"; vi = S.verse_near(VT, t)
    VV = V[vi]; g = VV["gag"]; v0, v1, v2 = VT[vi]; ls, DG, G = vinfo(vi)
    if sub == "hook": g = "splat"; u = t - 0.3 + 0.0
    elif sub == "verse": u = t - G
    else: u = -1
    st = gag_state(g, u, t) if u >= 0 else gag_state("none", -1, t)
    if sub == "outro": st = gag_state("none", -1, t); st["papa_laugh"] = True
    L = K.line_at(ls, t) if sub == "verse" else None
    img = BG.copy(); d = ImageDraw.Draw(img)
    ding_k = sub == "verse" and 0 <= t - DG < 1.0
    oven(d, t, st["oven_open"] if u >= 0 else (1.0 if sub == "verse" and t > DG else 0.0), st["shake"], st["smoke"], glow=True)
    table(d)
    if g in ("twist",) and st.get("giant_cake") and sub == "verse":
        cx = TRAY + 40
        d.rectangle([cx - 170, TY - 220, cx + 170, TY], fill=(255, 200, 220), outline=OUTL, width=7)
        d.rectangle([cx - 170, TY - 120, cx + 170, TY - 100], fill=(255, 255, 255))
        if st["frog_hide"]: d.ellipse([cx - 180, TY - 300, cx + 180, TY - 170], fill=(255, 160, 200), outline=OUTL, width=7)
        else:
            d.ellipse([cx - 180, TY - 250, cx + 180, TY - 190], fill=(90, 50, 40), outline=OUTL, width=6)
            for k in range(8): a = k * 0.8; B.star(d, cx + 230 * math.cos(a), TY - 330 + 120 * math.sin(a), 22, B.RAINBOW[k % 6])
    elif sub != "hook":
        for k in range(3): muffin(d, TRAY - 70 + k * 70, TY, 0.55, frost=[(255, 180, 210), None, (190, 220, 255)][k])
    # bowl of batter on the floor (twist)
    if g == "twist" and sub == "verse": bowl(d, 640, FL - 40)
    # Froggy
    fx, fy, frot = st["frog"]
    if not st["frog_hide"]:
        K.frog(img, fx, fy - (abs(math.sin(t * 6)) * 30 if st["papa_laugh"] else 0), 0.5, frot); d = ImageDraw.Draw(img)
        if st.get("frog_hat"): muffin(d, fx, fy - 120, 0.7, frost=(190, 220, 255), berries=False)
    elif g == "frog" and sub == "verse":
        muffin(d, TRAY + 60, TY, 1.1, frost=(190, 220, 255), berries=False)
        d = ImageDraw.Draw(img)
        if u > 0.0: d.line([(TRAY + 60 - 40, TY - 140), (TRAY + 60 + 40, TY - 140)], fill=OUTL, width=4)
    # Papa
    px = st.get("papa_x", PX); py = FL + st["papa_y"]
    juggle = st.get("juggle")
    if not st["papa_hide"]:
        pmo = st["papa_mouth"] if st["papa_mouth"] is not None else pm
        arm, arm_l = (150, -150) if (st["papa_laugh"] or juggle is not None) else (60 + 30 * math.sin(t * 3), -40)
        if sub == "verse" and t < G and L is not None and L["li"] >= 4: arm, arm_l = 150, -60
        B.put(img, "papa", PS, px, py, arm=arm, arm_l=arm_l, mouth=max(pmo, 0.0), laugh=st["papa_laugh"] and pm < 0.2, brows=st["papa_brows"],
              eyes=st["papa_eyes"], blink=st["sleep"], tilt=st["papa_tilt"], look=(10, -4)); d = ImageDraw.Draw(img)
        hx, hy = px, B.head_y(PS, py)
        chef_hat(d, hx + 10, hy - 140, 0.85)
        if st["face"]: blobs(d, hx, hy + 10, st["face"][0], 7, st["face"][1], 1.0)
        if st["head_muffin"]: muffin(d, hx + 10, hy - 230, 0.8, face=True)
        if st.get("stars"):
            for j in range(5): a = t * 6 + j * 1.26; B.star(d, hx + 120 * math.cos(a), hy - 160 + 26 * math.sin(a), 16, (255, 220, 60))
        if st["sleep"]: S.zzz(d, hx + 120, hy - 200, t)
        if st.get("in_bowl"): bowl(d, 640, FL - 40, front=True); S.drops(d, 640, FL - 120, u - 2.0, 24, col=(240, 215, 160))
        if juggle is not None:
            for j in range(3):
                a = juggle * 9 + j * 2.09; muffin(d, hx + 150 * math.cos(a), hy - 260 + 110 * math.sin(a), 0.55, frost=B.RAINBOW[j * 2])
    # flying things
    for f in st["flyers"]:
        muffin(d, f[1], f[2], f[3], frost=f[4], face=len(f) > 5)
    if st.get("poof"):
        pt, col = st["poof"]
        if pt < 1.2:
            for k in range(7):
                a = k * 0.9; r = 60 + 160 * pt
                cx, cy = px + r * math.cos(a), B.head_y(PS, py) + r * 0.6 * math.sin(a)
                rr = 70 * (1 - pt / 1.2); d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=col)
    if st.get("sprinkles") is not None:
        rnd = random.Random(5)
        for k in range(90):
            x = rnd.uniform(100, W - 100); y = (rnd.uniform(-600, 0) + st["sprinkles"] * 500) % 1000
            a = rnd.uniform(0, 3); c = B.RAINBOW[k % 6]
            d.line([(x, y), (x + 20 * math.cos(a), y + 20 * math.sin(a))], fill=c, width=8)
    if st.get("confetti") is not None: K.confetti(d, W / 2, 300, st["confetti"], 60, seed=4, spread=2.0)
    # Barsy
    cheer = (sub == "verse" and v1 < t) or sub == "outro" or st["papa_laugh"]
    jy = abs(math.sin(t * 7)) * 30 if cheer else 0
    B.put(img, "kid", KS, BX, FL - jy, mirror=True, arm=150 if cheer else (110 if (L is not None and L["li"] < 4) else 60), arm_l=-150 if cheer else -30,
          mouth=km, laugh=cheer and km < 0.2, look=(12, -6)); d = ImageDraw.Draw(img)
    # texts
    if ding_k: B.big_text(d, ((OX0 + OX1) / 2, OY - 70), "DING!", 110, (255, 140, 40), pop(t - DG, 0.15))
    if st["text"] and u >= 0 and (sub != "verse" or t < v2 - 0.4) and not (BONK0 - 0.2 <= t < BONK0 + 3.0): B.big_text(d, (W / 2, 330), st["text"][0], 130, st["text"][1], pop(u - 0.9 if g not in ("call", "sprinkles") else u, 0.2))
    if sub == "verse" and g == "call" and L is not None and L["li"] in (4, 5, 6, 7):
        B.big_text(d, (W / 2, 250), "Say: YES WE DO!", 110, (232, 52, 52), 1 + 0.05 * math.sin(t * 8))
    if sub == "hook":
        B.rainbow_text(d, W / 2, 110, "MUFFIN TIME!", 130, max(0.92, pop(t, 0.3)))
    elif sub == "meet":
        tl = t - HOOK
        if t < SUB0 - 0.1: B.rainbow_text(d, W / 2, 110, "Do You Know the Muffin Man?", 110, pop(tl - 0.2, 0.4))
        if 0.5 < tl < 6.2: B.bubble(d, 560, 380, "Let's bake with Papa!", (45, 110, 230), pop(tl - 0.6, 0.3) * 0.85)
    elif sub == "verse" and t < v0: S.banner(d, W, VV["banner"], t - (v0 - 3.0), BCOL[vi], y=250)
    if L is not None: K.karaoke(d, L, t, W, 1030, size=60)
    if sub == "verse": S.dots(d, len(V), vi)
    if sub == "meet" and t >= SUB0: img = S.sub_moment(img, t - SUB0)
    if sub == "verse" and BONK0 <= t < BONK0 + 3.0: img = S.sub_bonk(img, t - BONK0, PX + 10, B.head_y(PS, FL) - 250)
    if sub == "outro": d = ImageDraw.Draw(img); S.sub_outro(img, d, W, H, t - OUTRO - 3.0) if t - OUTRO > 3.0 else B.rainbow_text(d, W / 2, 200, "Great singing!", 120, pop(t - OUTRO, 0.35))
    return B.cinematic(img, vignette=0.08)

# ---------------- thumbnails (2 versions; the better one is kept) ----------------
def thumb_a(path):
    """giant muffin BURSTS out of the oven, Froggy on top, Papa's huge shocked face, red arrow to Froggy."""
    img = S.burst(W, H, (255, 200, 40), (255, 140, 30), 1300, 420).convert("RGB"); d = ImageDraw.Draw(img)
    muffin(d, 1420, 1040, 3.6, frost=(255, 150, 200), face=True); d = ImageDraw.Draw(img)
    for k in range(10): a = k * 0.63; B.star(d, 1420 + 420 * math.cos(a), 600 + 260 * math.sin(a), 26, B.RAINBOW[k % 6])
    S.frog_sticker(img, 1420, 560, 1.0); d = ImageDraw.Draw(img)
    S.sticker(img, "papa", 1.25, 560, 1500, arm=160, arm_l=-160, mouth=1.0, brows=1, look=(18, -8)); d = ImageDraw.Draw(img)
    hx, hy = 560, B.head_y(1.25, 1500); chef_hat(d, hx + 10, hy - 240, 1.4); blobs(d, hx + 40, hy + 30, (255, 190, 215), 5, 2, 1.6)
    S.thumb_words(d, ["MUFFIN", "SURPRISE!"], 560, 40, [150, 130], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1600, 170, "BOO!", (60, 180, 70), 1.4)
    S.arrow(d, 1100, 170, 1300, 430)
    return S.thumb_save(img, path)

def thumb_b(path):
    """creamy muffin flying at Papa's face (a split second before SPLAT), Barsy laughing big."""
    img = S.burst(W, H, (120, 200, 255), (60, 140, 240), 1250, 540).convert("RGB"); d = ImageDraw.Draw(img)
    S.sticker(img, "papa", 1.3, 1330, 1560, arm=160, arm_l=-160, mouth=1.0, brows=1, look=(-20, -4)); d = ImageDraw.Draw(img)
    hx, hy = 1330, B.head_y(1.3, 1560); chef_hat(d, hx + 10, hy - 250, 1.45)
    muffin(d, 900, 620, 1.9, frost=(255, 160, 210)); d = ImageDraw.Draw(img)
    for k in range(4): d.line([(620 - k * 40, 470 + k * 50), (760 - k * 40, 500 + k * 50)], fill=(255, 255, 255), width=14)
    S.sticker(img, "kid", 1.05, 330, 1300, mirror=True, arm=160, arm_l=-160, laugh=True); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SPLAT"], 470, 30, [190], [(255, 230, 60)])
    B.bubble(d, 1500, 140, "YUMMY?!", (232, 52, 52), 1.3)
    S.ring(d, 900, 540, 210)
    return S.thumb_save(img, path)

def thumbnail(path):
    thumb_a(path.replace(".jpg", "_A.jpg")); thumb_b(path.replace(".jpg", "_B.jpg"))
    return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), [(round(a, 1), round(c, 1)) for a, b, c in VT])
    K.main(sys.modules[__name__], "do_you_know_the_muffin_man", (W, H))
