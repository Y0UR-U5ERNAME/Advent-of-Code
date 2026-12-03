from itertools import permutations

with open('input2.txt') as f:
    count = 0
    count2 = 0
    n = f.read()
    curr = 0
    for i in n:
        pos = 'roygbv'.index(i)
        count += 6 if pos == curr else (pos - curr) % 6
        curr = pos
    c = set(n)
    counts = {i: n.count(i) for i in c}
    for p in permutations(c):
        score = ' oygbvr'.index(p[0])
        for i in range(len(p)-1): score += (('roygbv'.index(p[i+1]) - 'roygbv'.index(p[i])) % 6)
        for i in range(len(p)): score += (counts[p[i]] - 1) * 6
        if score > count2: count2 = score

print(count)
print(count2)
