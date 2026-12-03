with open('input3.txt') as f:
    count = 0
    count2 = 0
    n = [i.strip() for i in f.readlines()]
    for c, i in enumerate(n):
        for j in range(len(i)-1):
            for k in range(j+1, len(i)):
                if i[j] == i[k] == '#' and c+k-j < len(n) and n[c+k-j][j] == n[c+k-j][k] == '#':
                    count += 1

    positions = [i*1j + j for i in range(len(n)) for j in range(len(n[i])) if n[i][j] == '#']
    pset = set(positions)
    count2 = count
    for i in range(len(positions)-1):
        for j in range(i+1, len(positions)):
            I = positions[i]
            J = positions[j]
            if J.real == I.real or J.imag == I.imag: continue # skip regular square
            if J.real < I.real: continue
            if I + (J-I)*-1j not in pset or J + (J-I)*-1j not in pset: continue
            count2 += 1

print(count)
print(count2)
