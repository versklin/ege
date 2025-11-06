f = open('24_8510.txt').read()
c = 0
maxi = 0
for i in range(0,len(f)-1):
    if f[i] + f[i+1] != 'NP' or f[i] + f[i+1] != 'NO' or f[i] + f[i+1] != 'OP' or f[i] + f[i+1] != 'PN' or f[i] + f[i+1] != 'ON' or f[i] + f[i+1] != 'PO':
        c += 1
    else:
        maxi = max(maxi, c)
        c = 0
    if c > maxi:
        maxi = c
print(maxi)