def f(n, m):
    a = []
    c = 0
    while n > 0:
        a.append(n % m)
        if n % m == 0:
            c += 1
        n //= m
    if c == 60:
        return True
    else:
        return False


for x in range(1, 3001):
    a1 = 9 * 11**210 + 8 * 11**150 - x
    if f(a1, 11):
        print(x)
