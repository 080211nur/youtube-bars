import sys, importlib
sys.path.insert(0, "/home/user/barsy-kids-videos/examples")
from PIL import Image
m = importlib.import_module(sys.argv[1])
names = sys.argv[2].split(",")
ims = []
for n in names:
    p = f"th_{sys.argv[1]}_{n}.jpg"; getattr(m, "thumb_" + n)(p); ims.append(Image.open(p).convert("RGB"))
W = 960; H = 540
g = Image.new("RGB", (W * len(ims), H + 180), (255, 255, 255))
for i, im in enumerate(ims):
    g.paste(im.resize((W, H)), (i * W, 0)); g.paste(im.resize((320, 180)), (i * W, H))
g.save(f"th_{sys.argv[1]}_grid.jpg", quality=88)
