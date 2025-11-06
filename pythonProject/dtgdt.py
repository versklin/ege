a = list(map(str, input().split(" -> ")))
print(a)
for j in range(int(input())):
    b = input()
    for i in range(len(a)):
        if b == a[i]:
            if i == 0:
                print("->".join(a[i], a[i + 1]))
            elif i == len(a) - 1:
                print("->".join(a[i - 1], a[i]))
            else:
                print("->".join(a[i - 1], a[i], a[i + 1]))
