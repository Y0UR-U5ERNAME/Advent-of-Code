from collections import deque

with open('input9.txt') as f:
    count = 0
    count2 = 0
    m = [list(i.strip()) for i in f.readlines()]
    w = len(m[0])
    h = len(m)
    U = -1 # unknown
    C = 1 # connected
    D = 0 # disconnected
    conn = [[[U, U, U, U] for _ in i] for i in m] # l r u d
    tochr = {
        (D, D, D, D): '#',
        (D, D, C, C): '|',
        (C, C, D, D): '-',
        (D, C, D, C): 'F',
        (C, D, D, C): '7',
        (D, C, C, D): 'L',
        (C, D, C, D): 'J'
    }
    toconn = {tochr[i]: i for i in tochr}
    ms = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
    }
    dirs = ((-1, 0), (1, 0), (0, -1), (0, 1))

    known = set()
    def solve(uc=False, uk=False):
        global count
        toprocess = deque((c, d) for c in range(w) for d in range(h) if (c, d) not in known)
        tpset = set(toprocess)
        changed = False
        while toprocess:
            c, d = toprocess.pop()
            tpset.remove((c, d))
            j = m[d]
            i = j[c]
            if c == 0: conn[d][c][0] = D
            if c == w-1: conn[d][c][1] = D
            if d == 0: conn[d][c][2] = D
            if d == h-1: conn[d][c][3] = D

            if i == '.':
                if (a:=conn[d][c].count(C) == 2) or conn[d][c].count(D) == 2:
                    conn[d][c] = [((D if a else C) if k == U else k) for k in conn[d][c]]
                    i = m[d][c] = tochr[tuple(conn[d][c])]
                    changed = True
            if i != '.':
                conn[d][c] = list(toconn[i])
                if i != '#' and uc: count += ms[i] * (1 + d + 1000*c)
                for k in range(4):
                    ox, oy = dirs[k]
                    nx = c + ox
                    ny = d + oy
                    if nx < 0 or nx >= w or ny < 0 or ny >= h: continue
                    if m[ny][nx] != '.': continue
                    conn[ny][nx][(1, 0, 3, 2)[k]] = conn[d][c][k]
                    if (nx, ny) not in tpset:
                        toprocess.append((nx, ny))
                        tpset.add((nx, ny))
                if uk: known.add((c, d))
        return changed
    solve(True, True)

    from sys import setrecursionlimit
    setrecursionlimit(2147483647)
    #from os import system
    numobstacles = sum(j == '#' for i in m for j in i)
    def findpath(x, y, v, src):
        v.add((x, y))
        #if m[y][x] == '.':
        #   system('cls')
        #   print((x, y))
        #   print('\n'.join([''.join(['#' if (j, i) in v else '.' for j in range(h)]) for i in range(w)]))
        for k in range(4):
            if conn[y][x][k] != C: continue
            ox, oy = dirs[k]
            nx = x + ox
            ny = y + oy
            if (nx, ny) == src and len(v) == w*h-numobstacles: return True
            if nx < 0 or nx >= w or ny < 0 or ny >= h or (nx, ny) in v: continue
            if findpath(nx, ny, v, src): return True
            v.remove((x, y))
            return False
        for k in range(4):
            if conn[y][x][k] != U: continue
            ox, oy = dirs[k]
            nx = x + ox
            ny = y + oy
            if (nx, ny) == src and len(v) == w*h-numobstacles: return True
            if nx < 0 or nx >= w or ny < 0 or ny >= h or (nx, ny) in v: continue
            conn[y][x][k] = conn[ny][nx][(1, 0, 3, 2)[k]] = C
            fp = findpath(nx, ny, v, src)
            if fp: return True
            conn[y][x][k] = conn[ny][nx][(1, 0, 3, 2)[k]] = U
        v.remove((x, y))
        return False

    changed = True
    exits = []
    tocompi = {}
    while changed:
        changed = False
        exits = []
        tocompi = {}
        for x in range(w):
            for y in range(h):
                if m[y][x] in '.#': continue
                if (x, y) in tocompi: continue
                opn = deque([(x, y)])
                closed = set()
                exts = []
                while opn:
                    X, Y = opn.pop()
                    closed.add((X, Y))
                    tocompi[(X, Y)] = len(exits)
                    for k in range(4):
                        if conn[Y][X][k] != C: continue
                        ox, oy = dirs[k]
                        nx = X + ox
                        ny = Y + oy
                        if nx < 0 or nx >= w or ny < 0 or ny >= h or (nx, ny) in closed: continue
                        if m[ny][nx] == '.': exts.append((nx, ny)); continue
                        opn.append((nx, ny))
                if exts: exits.append(exts)
        #system('cls')
        #print('\n'.join([''.join([('' if (d, c) not in tocompi else f'\x1b[38;5;{(tocompi[(d, c)])%14+1}m') + {'.':' . ','#':' # ','|':' │ ','-':'───','F':' ┌─','7':'─┐ ','L':' └─','J':'─┘ '}[j] + '\x1b[0m' for d, j in enumerate(i)]) for c, i in enumerate(m)]))
        for i, j in exits:
            o = (j[0] - i[0], j[1] - i[1])
            if o in dirs:
                k = dirs.index(o)
                conn[i[1]][i[0]][k] = conn[j[1]][j[0]][(1, 0, 3, 2)[k]] = D if len(exits) > 1 else C
        changed = solve(uk=True)

    if exits: # findpath is only needed as a fallback, but is not needed for the samples or the actual input
        seed = next((i, j) for i in range(w) for j in range(h) if m[j][i] != '#')
        findpath(*seed, set(), seed)
        solve()

    count2 = sum(ms[i] * (1 + d + 1000*c) for d, j in enumerate(m) for c, i in enumerate(j) if i != '#')

print(count)
print(count2)