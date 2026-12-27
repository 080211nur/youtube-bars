import sys, importlib
m = importlib.import_module(sys.argv[1])
D = m.DLGT; out=[]
for i,a in enumerate(D):
    for b in D[i+1:]:
        if b[0] < a[1] and a[4]==b[4] and a[2]!=b[2]:
            out.append((round(b[0]+0.3,2), a[2], a[3], b[2], b[3]))
for o in out: print(o)
print(len(out))
