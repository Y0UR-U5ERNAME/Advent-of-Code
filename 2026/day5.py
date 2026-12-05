with open('input5.txt') as f:
    count = 0
    count2 = 0
    n = f.read().split()
    n = [i[1:-1] for i in n]
    n = [(int(i),) if i.isdigit() else \
         (i[0], int(i[1])) if i[0] in '*/' else \
         ('r',) + tuple(map(int, i.split('->'))) if '->' in i else \
         (i[0],) for i in n]
    poss = {0}
    fposs = {0}
    i = 0
    while True:
        newfposs = set()
        for j in fposs:
            for k in n:
                x = j
                if k[0] == 'r':
                    newx = 0
                    val = 1
                    if x == 0 and k[1] == 0: newx = k[2]
                    else:
                        while x > 0:
                            newx += (k[2] if x % 10 == k[1] else x % 10) * val
                            x //= 10
                            val *= 10
                    x = newx
                elif k[0] == '*': x *= k[1]
                elif k[0] == '/': x //= k[1]
                elif k[0] == 'o':
                    newx = 0
                    val = 1
                    while x > 0:
                        newx += (x % 8) * val
                        x //= 8
                        val *= 10
                    x = newx
                elif k[0] == 'b': x //= 10
                else: x = x*10 + k[0]
                if x <= 9999 and x not in poss:
                    poss.add(x)
                    newfposs.add(x)
                    if i < 3: count += x
                    count2 += x
        fposs = newfposs
        if not fposs: break
        i += 1

print(count)
print(count2)
