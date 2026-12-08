with open('input7.txt') as f:
    count = 0
    count2 = 0
    n = [i.strip() for i in f.readlines()]
    rpos = {}
    pos = {}
    upos = {}
    for i in n:
        p = i.split(' ')
        if p[0] not in rpos: rpos[p[0]] = ()
        if 'at' in p:
            P = tuple(map(int, p[-1].split(',')))
            pos[p[0]] = P[0] + P[1]*1j
            rpos[p[0]] += ('a', pos[p[0]], None)
        elif 'from' in p:
            P = tuple(map(int, p[2].split(',')))
            rpos[p[0]] += ('f', P[0] + P[1]*1j, p[-1])
        else: rpos[p[0]] += ('b', p[3], p[-1])

    def getpos(i):
        if i in pos: return pos[i]
        if i not in rpos: return None
        for os in range(0, len(rpos[i]), 3):
            if rpos[i][os+0] == 'f':
                P = getpos(rpos[i][os+2])
                if P == None: continue
                pos[i] = P + rpos[i][os+1]
                return pos[i]
            elif rpos[i][os+0] == 'b':
                P1 = getpos(rpos[i][os+1])
                P2 = getpos(rpos[i][os+2])
                if P1 == None or P2 == None: continue
                pos[i] = (P1 + P2) / 2
                return pos[i]
        return None

    getpos('SHOVEL')
    count = ','.join([str(int(pos['SHOVEL'].real)), str(int(pos['SHOVEL'].imag))])

    def getupos(i):
        if i in upos: return upos[i]
        if i not in rpos: return (0.0, {i: 1.0})
        upos[i] = (pos[i], {}) if getpos(i) else ()
        for os in range(0, len(rpos[i]), 3):
            if rpos[i][os+0] == 'f':
                if not getpos(rpos[i][os+2]): upos[i] += (rpos[i][os+1], {rpos[i][os+2]: 1})
            elif rpos[i][os+0] == 'b':
                if not getpos(rpos[i][os+1]) or not getpos(rpos[i][os+2]): upos[i] += (0.0, {rpos[i][os+1]: .5, rpos[i][os+2]: .5})
        return upos[i]

    for i in rpos: getupos(i)
    ukeqh = {'X'}
    added = set()
    eqs = []
    changed = True
    while changed:
        changed = False
        for i in upos:
            if i in added: continue
            if i in ukeqh or any(upos[i][os+1].keys() & ukeqh for os in range(0, len(upos[i]), 2)):
                for os in range(0, len(upos[i]), 2):
                    eqs.append((upos[i][os+1] | {i: -1.0}, -upos[i][os]))
                    if upos[i][os+1].keys() - ukeqh: ukeqh |= upos[i][os+1].keys(); changed = True
                ukeqh.add(i)
                added.add(i)

    alp = sorted(ukeqh)
    conv = {i: alp.index(i) for i in ukeqh}
    mat = [[0 for _ in range(len(ukeqh))] for _ in eqs]
    for c, i in enumerate(eqs):
        for j in i[0]: mat[c][conv[j]] = i[0][j]

    import numpy as np
    A = np.array(mat)
    b = np.array([i[1] for i in eqs])
    res, _, _, _ = np.linalg.lstsq(A, b, rcond=None)

    px = res[conv['X']]
    count2 = ','.join([str(round(px.real)), str(round(px.imag))])

print(count)
print(count2)
