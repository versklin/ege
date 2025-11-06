def f(n, m):
    s = ''
    while n > 0:
        s = str(n % m) + s
        n//=m
    return s
for x in range(2, 36):
    a = f(68, x)
    if a.endswith('2') and len(a)==4:
        print(x)