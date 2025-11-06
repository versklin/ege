for x in '123456789ABCDEFGHIJKLMNOPQRS':
    a = int('923' + x +'874', 29) + int('524' + x +'6152', 29)
    if a % 28 == 0:
        a //= 28
        print(a)
