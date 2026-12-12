from math import sqrt, floor

with open('input8.txt') as f:
    n = [i.strip().split() for i in f.readlines()]
    seed = n[0][1]
    ps = int(n[1][2])
    pl = int(n[2][2])
    srcidx = lambda x: (w:=floor(.5+sqrt(2*x + .25 - 2*len(seed))))-1 + w-1-int(x - (.5*w*w - .5*w + len(seed)))
    def getat(x):
        while x >= len(seed): x = srcidx(x)
        return seed[x]
    count = ''.join(getat(i) for i in range(ps-1, ps-1+pl))
    count2 = ''.join(getat(i + 100000000000000) for i in range(ps-1, ps-1+pl))

print(count)
print(count2)
