import sys; sys.path.insert(0, "/home/user/barsy-kids-videos/examples")
import bike as M
from PIL import ImageDraw
img = M.PARK.copy(); d = ImageDraw.Draw(img)
for i,(kind, s, bs, off) in enumerate((("kid",0.62,0.95,140),("kid",0.62,0.95,200),("papa",0.74,1.25,160),("papa",0.74,1.25,230))):
    x = 260 + i*460; base = M.FL + 10; R = 110*bs; seat = (x - 80*bs, base - R - 210*bs)
    L = M.B.char_layer(kind, s, mirror=True, arm=95, arm_l=-95, laugh=True)
    img.paste(L, (int(seat[0]+30*bs - L.width/2), int(seat[1]+off - L.height)), L); d = ImageDraw.Draw(img)
    M.bike(d, x, base, bs, 0.3, M.RED if kind=="kid" else M.BLUE, basket=(kind=="kid"), tw=False)
img.resize((960,540)).save(sys.argv[1])
