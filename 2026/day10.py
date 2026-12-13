from collections import deque
import heapq
#from os import system

with open('input10.txt') as f:
    m = [i.split('\n') for i in f.read().split('\n\n')]
    count = 1
    count2 = 1
    for M in m:
        robots = set()
        shelters = set()
        w = len(M[0])
        h = len(M)
        for c, i in enumerate(M):
            for d, j in enumerate(i):
                if j == '@': robots.add((d, c))
                if j == 'S': shelters.add((d, c))
        R = sorted(robots)
        S = sorted(shelters)
        targs = {R[i]: S[i] for i in range(len(R))}
        totalinstr = 0
        for r in robots:
            s = targs[r]
            opn = deque([r + (0,)])
            closed = set()
            while opn:
                x, y, d = opn.pop()
                closed.add((x, y))
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx = x + dx
                    ny = y + dy
                    if M[ny][nx] == '#' or (nx, ny) in closed: continue
                    if (nx, ny) == s: totalinstr += d+1; opn = deque(); break
                    opn.appendleft((nx, ny, d+1))
        count *= totalinstr

        dists = {}
        for r in robots:
            s = targs[r]
            opn = deque([s + (0,)])
            while opn:
                x, y, d = opn.pop()
                dists[(x, y)] = d
                for dx, dy in ((0, -1), (-1, 0), (0, 1), (1, 0)):
                    nx = x + dx
                    ny = y + dy
                    if M[ny][nx] == '#' or (nx, ny) in dists: continue
                    opn.appendleft((nx, ny, d+1))

        totalinstr = 0
        score = lambda x: max(dists[i] for i in x)
        opn = []
        heapq.heappush(opn, ((0 + score(R)), tuple(R), 0))
        closed = {}
        while opn:
            scr, rr, d = heapq.heappop(opn)
            if rr in closed and closed[rr] < d: continue
            closed[rr] = d
            toadd = set()
            for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                np = tuple((x, y) if M[ny:=y+dy][nx:=x+dx] == '#' else (nx, ny) for x, y in rr)
                if np in toadd: continue
                if np in closed and closed[np] <= d+1: continue
                else: closed[np] = d+1
                if (ns:=score(np)) == 0: totalinstr += d+1; opn = []; break
                if ns >= scr+len(R): continue # not sure if this always works
                heapq.heappush(opn, ((d+1 + ns), np, d+1))
                toadd.add(np)
            #system('cls')
            #print('\n'.join(''.join('.@'[(d, c) in rr] if j in '.@' else 'S$'[(d, c) in rr] if j == 'S' else j for d, j in enumerate(i)) for c, i in enumerate(M)))
        count2 *= totalinstr

print(count)
print(count2)