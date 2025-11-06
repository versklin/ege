f = open('27A_18677.txt').read().split('\n')[1:]
def centr(k):
    mc = 10 ** 20
    xc, yc = 0, 0
    for i in range(len(k)):
        x1, y1 = k[i]
        s = 0
        for j in range(len(k)):
            x2, y2 = k[j]
            d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
            s += d
        if s < mc:
            mc = s
            xc, yc = x1, y1
    return xc, yc

k1, k2, k3, k4 = [], [], [], []
for s in f[:-1:]:
    x, y = map(float, s.replace(',', '.').split())
    if (2 < x < 4 and -0.5 < y < 2) or (4 < x < 5 and 0 < y < 4) or (4 < x < 6 and 2 < y < 4):
        k1.append((x, y))
    elif (3 < x < 5 and -1 < y < -3) or (5 < x < 7 and -2 < y < 1) or (6 < x < 8 and -1 < y < 4):
        k2.append((x, y))
x1, y1 = centr(k1)
x2, y2 = centr(k2)
print((x1 + x2) / 2 * 1000000, (y1 + y2) / 2 * 100000 0)