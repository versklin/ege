a = {}
b = input().split('\t')
while b[0] != '':
    a[b[0]] = b[1]
    b = input().split('\t')
s = input()
d = []
while s != '':
    d.append(s)
    s = input()
r = []
for i in d:
    try:
        r.append(a[i])
    except KeyError:
        r.append('Делай, что должен, и будь, что будет.')
for i in r:
    print(i)