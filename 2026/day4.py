def solve(i):
    best = len(i)
    known = None
    for j in range(1, len(i)):
        known = ['?' for _ in range(j)]
        ok = True
        for k in range(0, len(i), j):
            for l in range(k, min(k+j, len(i))):
                if known[l-k] != '?' and i[l] != '?' and known[l-k] != i[l]: ok = False; break
                if i[l] != '?': known[l-k] = i[l]
            if not ok: break
        if ok: best = j; break
    return best

with open('input4.txt') as f:
    count = 0
    count2 = 0
    n = [i.strip() for i in f.readlines()]
    for i in n: count += solve(i)
    count2 = solve(''.join(n))

print(count)
print(count2)
