import sys, importlib
sys.path.insert(0, "/home/user/barsy-kids-videos/examples"); name = sys.argv[1]; sys.argv = [sys.argv[0]]
m = importlib.import_module(name); import batch_kit as K
from PIL import Image
D = "/tmp/claude-0/-home-user/573ee4ed-8874-5d4d-ada3-44effbd58985/scratchpad/sh/"
T = m.TOTAL; ts = [0.4, 1.5, 3.5, 6, 9, 12, 15, 18, 21, 24, T - 3, T - 1.2]
print(name, round(T, 1)); K.grid(m.frame, ts, D + f"g_{name}.jpg", 270, 6)
ims = []
for c in ("a", "b"):
    p = D + f"cover_{c}_{name}.jpg"; getattr(m, "cover_" + c)(p); ims.append(Image.open(p).convert("RGB"))
w = sum(i.width for i in ims) // 3; h = ims[0].height // 3
out = Image.new("RGB", (w + 20, h), (255, 255, 255)); x = 0
for i in ims: out.paste(i.resize((i.width // 3, i.height // 3)), (x, 0)); x += i.width // 3 + 20
out.save(D + f"cv_{name}.jpg")
