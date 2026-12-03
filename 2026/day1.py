with open('input1.txt') as f:
    l = [int(i) for i in f.readlines()]
    freqs = {(i, l.count(i)) for i in set(l)}
    sorted_freqs = sorted(freqs, key=lambda x: x[1], reverse=True)
    count = sorted_freqs[0][0] * sorted_freqs[1][0] * sorted_freqs[2][0]
    count2 = sorted_freqs[-1][0] * sorted_freqs[-2][0] * sorted_freqs[-3][0]

print(count)
print(count2)
