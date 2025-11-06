f = open('9_2099.csv').read().split('\n')[:-1]
c = 0
for i in f:
    s = list(map(int, i.split(';')))
    print(s)
    if s[0] + s[1] + s[2] == 180:
        if (s[0] == s[1] and s[0] != s[2]) or s[2] == s[1] or s[0] == s[2] or s[0] == s[1] == s[2]:
            c += 1
print((c/len(f))*100)
