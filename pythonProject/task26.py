f = open('26_225.txt').read().split('\n')
f.sort(reverse=True)
c = 0
k = 0
mini = []
for i in range(10000):
    c += int(f[i])
    if c <= 1000000:
        k += 1
        mini.append(int(f[i]))
    else:
        c -= int(f[i])
print(k)
print(c)
print(min(mini))