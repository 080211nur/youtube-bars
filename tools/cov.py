import sys, importlib
sys.path.insert(0, "/home/user/barsy-kids-videos/examples")
from PIL import Image
ims = []
for mod in sys.argv[1].split(","):
    m = importlib.import_module(mod)
    print(mod, "TOTAL", round(m.TOTAL, 1))
    for n in ("a", "b"):
        p = f"cv_{mod}_{n}.jpg"; getattr(m, "cover_" + n)(p); ims.append(Image.open(p).convert("RGB"))
g = Image.new("RGB", (len(ims) * 400, 711 + 330), (255, 255, 255))
for i, im in enumerate(ims):
    g.paste(im.resize((400, 711)), (i * 400, 0)); g.paste(im.resize((180, 320)), (i * 400, 716))
g.save("cv_grid.jpg", quality=88)
