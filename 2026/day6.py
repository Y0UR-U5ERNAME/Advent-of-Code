with open('input6.txt') as f:
    n = [i.strip() for i in f.readlines()]
    m = {}
    for i in n:
        a, b = i.split('-')
        a = int(a)
        b = set(map(int, b.split(',')))
        if a not in m: m[a] = set()
        m[a] |= b
        for j in b:
            if j not in m: m[j] = set()
            m[j].add(a)
    corners = [i for i in m if len(m[i]) == 2]

    dpos = {i: [-1, -1, -1, -1] for i in m}
    for I, c in enumerate(corners):
        dpos[c][I] = 0
        opn = {c}
        closed = set()
        last = None
        while opn:
            new = set()
            for i in opn:
                for j in m[i]:
                    if j not in opn and j not in closed and j not in new:
                        new.add(j)
                        dpos[j][I] = dpos[i][I] + 1
                        if all(k == dpos[j][0] for k in dpos[j]): count = j
            closed |= opn
            opn = new
    piv1 = 0
    piv2 = 1 if dpos[corners[0]][1] < max(dpos[corners[0]]) else 2
    rd = lambda x: [(x[0] - x[1]) / 2, (x[0] + x[1]) / 2]
    l1 = dpos[1]
    l2 = dpos[2]
    l2026 = dpos[2026]
    rdd = rd([l2[piv1] - l1[piv1], l2[piv2] - l1[piv2]])
    p1 = (47, 30)
    p2 = (29, 59)
    d = (p2[0] - p1[0], p2[1] - p1[1])
    assert abs(d[0]) != abs(d[1]) and set(map(abs, rdd)) == set(map(abs, d))
    conv = [(rdd[0]/d[i], 0) if abs(d[i]) == abs(rdd[0]) else (0, rdd[1]/d[i]) for i in range(2)]
    rdt = rd([l2026[piv1] - l1[piv1], l2026[piv2] - l1[piv2]])
    dt = [i[0]*rdt[0] + i[1]*rdt[1] for i in conv]
    count2 = ','.join(str(int(i)) for i in (p1[0] + dt[0], p1[1] + dt[1]))

print(count)
print(count2)
