from collections import deque

with open('input12.txt') as f:
    L = (-1, 0)
    R = (1, 0)
    U = (0, -1)
    D = (0, 1)
    dirs = (L, R, U, D)

    inp = [i.split('\n\n') for i in f.read().split('\n\n\n')]
    w = 0
    h = 0
    names = set()
    recs = {}
    muns = {}
    allconns = {}
    for name, rec, mun in inp:
        n = name[6]
        r = rec.split('\n')
        m = mun.split('\n')
        w = len(r[0])
        h = len(r)
        names.add(n)
        recs[n] = r
        muns[n] = m
    midp = w//2
    ents = EL, ER, EU, ED = ((0, midp), (w-1, midp), (midp, 0), (midp, h-1))
    d2e = {L: EL, R: ER, U: EU, D: ED}
    inv = {EL: ER, ER: EL, EU: ED, ED: EU}
    fs = frozenset
    ELR, ELU, ELD, ERU, ERD, EUD = fs({EL, ER}), fs({EL, EU}), fs({EL, ED}), fs({ER, EU}), fs({ER, ED}), fs({EU, ED})
    CLR, CLU, CLD, CRU, CRD, CUD = fs({ELR}), fs({ELU}), fs({ELD}), fs({ERU}), fs({ERD}), fs({EUD})
    CRUD, CLUD, CLRD, CLRU = fs({ERU, ERD, EUD}), fs({ELU, ELD, EUD}), fs({ELR, ELD, ERD}), fs({ELR, ELU, ERU})
    CLRUD = fs({ELR, ELU, ELD, ERU, ERD, EUD})
    c2s = {
        fs(): " ",
        CLR: "─",
        CLU: "┘",
        CLD: "┐",
        CRU: "└",
        CRD: "┌",
        CUD: "│",
        CRUD: "├",
        CLUD: "┤",
        CLRD: "┬",
        CLRU: "┴",
        CLRUD: "┼"
    }

    for mn in muns:
        m = muns[mn]
        conns = {}
        for e in ents:
            opn = deque([e + (0,)])
            closed = set()
            while opn:
                x, y, d = opn.pop()
                closed.add((x, y))
                for dx, dy in dirs:
                    nx, ny = x + dx, y + dy
                    if nx < 0 or nx >= w or ny < 0 or ny >= h or (nx, ny) in closed or m[ny][nx] == '#': continue
                    if (nx, ny) in ents: conns[fs({e, (nx, ny)})] = d+1
                    opn.appendleft((nx, ny, d+1))
        allconns[mn] = conns

    for i in range(9): # 8 + 1
        rallconns = {}
        for rn in (('T',) if i == 8 else recs):
            r = recs[rn]
            #for y, i in enumerate(r):
            #    for x, j in enumerate(i):
            #        print(c2s[fs(allconns[j].keys())], end='')
            #    print()
            #print()
            rconns = {}
            for e in ents:
                opn = deque([e + (0, e)]) # x, y, dist, starting edge
                closed = set()
                while opn:
                    x, y, d, se = opn.pop()
                    closed.add((x, y))
                    acryx = allconns[r[y][x]]
                    if (x, y) in ents and (x, y) != e: rconns[fs({e, (x, y)})] = d + acryx[fs({se, (x, y)})]
                    for dx, dy in dirs:
                        nx, ny = x + dx, y + dy
                        if nx < 0 or nx >= w or ny < 0 or ny >= h or (nx, ny) in closed: continue
                        nse = inv[te:=d2e[(dx, dy)]]
                        if not any(nse in i for i in allconns[r[ny][nx]]): continue
                        opn.appendleft((nx, ny, d + acryx[fs({se, te})] + 1, nse))
            rallconns[rn] = rconns
        allconns = rallconns
    
    count = allconns['T'][ELR]

print(count)
