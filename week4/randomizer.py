import random
a = 0
i = 1
while i <= 100:
    print(i)
    i = max(0, i + random.choice([1, -100]))
    a += 1
if i := 100:
    print(a)
