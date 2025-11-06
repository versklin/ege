def f(n, m):
    s = ''
    while n > 0:
        s = str(n % m) + s
        n //= m
    return s


def sumochka(n):
    c = 0
    while n > 0:
        c += n % 10
        n //= 10
    return c

d = []
for n in range(1, 100):
    c = ''
    r = f(n, 3)
    for i in r:
        if i == '2':
            c += '0' * 2
        elif i == '1':
            c += '2' * 2
        elif i == '0':
            c += '1' * 2
    k = int(c, 3)
    b = f(k, 3)
    a = b[::-1] + f(sumochka(int(b)), 3)
    if int(a, 3) > 10000:
        d.append(int(a, 3))
print(min(d))
