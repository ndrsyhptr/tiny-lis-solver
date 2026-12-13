import os
from bisect import bisect_left as b

p = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
q = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
f = os.listdir(p)[0]
s = open(p + "/" + f, "rb").read().split()
k = 1
r = []
for _ in range(int(s[0])):
    m = int(s[k])
    k += 1
    t = []
    for x in s[k:k + m]:
        x = int(x)
        j = b(t, x)
        if j == len(t):
            t.append(x)
        else:
            t[j] = x
    k += m
    r.append(str(len(t)))
os.makedirs(q, exist_ok=True)
open(q + "/" + f[:-3] + ".out", "w").write("\n".join(r) + "\n")
