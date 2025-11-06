p = [i for i in range(25, 65)]
q = [i for i in range(40, 116)]
for a in range(1, 1001):
    s = []
    for x in range(1, 1001):
        if (x in p) <= (((x in q) and (not (x in a))) <= (not (x in p))):
            s.append(1)
        else:
            s.append(0)
    if all(i == 1 for i in s):
        print(a)