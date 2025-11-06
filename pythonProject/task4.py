k=0
from itertools import *
for i in product('абиколун', repeat=8):
    s = ''.join(i)
    if s[0] != 'к' and 'рок' not in s and all(s.count(i) == 1 for i in s):
        k+=1
print(k)