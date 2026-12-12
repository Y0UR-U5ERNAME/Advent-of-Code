with open('input11.txt') as f:
    acc = 2026
    n = [i.strip() for i in f.readlines()]
    for i in n:
        s = i.split(' ')
        ok = True
        if len(s) > 5:
            if s[-2] == '<': ok = acc < int(s[-1])
            else: ok = acc > int(s[-1])
        if not ok: continue
        if s[3] == '+': acc += int(s[4])
        else: acc = int(s[2]) - acc
    count = acc

    poss = [(2026, 2026)] # inclusive range
    for i in n[::-1]:
        newposs = set()
        s = i.split(' ')
        if s[3] == '+': is4 = int(s[4])
        else: is2 = int(s[2])
        if len(s) > 5: isn1 = int(s[-1])
        for l, r in poss:
            newaccr = (l - is4, r - is4) if s[3] == '+' else (is2 - r, is2 - l)
            nl, nr = newaccr
            oldaccr = ()
            if len(s) > 5:
                if s[-2] == '<':
                    newaccr = (nl, min(isn1-1, nr)) if nl < isn1 else ()
                    oldaccr = (max(isn1, l), r) if r >= isn1 else ()
                else:
                    newaccr = (max(isn1+1, nl), nr) if nr > isn1 else ()
                    oldaccr = (l, min(isn1, r)) if l <= isn1 else ()
            if newaccr: newposs.add(newaccr)
            if oldaccr: newposs.add(oldaccr)
        snewposs = sorted(newposs)
        poss = [snewposs[0]]
        for l, r in snewposs[1:]:
            pl, pr = poss[-1]
            if l <= pr + 1: poss[-1] = (pl, max(pr, r))
            else: poss.append((l, r))
    count2 = sum(r-l+1 for l, r in poss)

print(count)
print(count2)
