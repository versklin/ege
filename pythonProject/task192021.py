def f(n, p):
    if n >= 2163:
        return p%2==0
    if p == 0:
        return 0
    h = [f(n +1, p -1), f(n *3, p -1)]
    return any(h) if p%2==1 else all(h)

print([i for i in range(1, 2163) if f(i,2)])
print([i for i in range(1, 2163) if f(i,3) and not f(i,1)])
print([i for i in range(1, 2163) if f(i,4) and not f(i,2)])