def solve(k):
    k = k.split()
    karr = list(map(int, k))
    mn = karr[0]*karr[1]

    return int(mn//2)

k = input()
print(solve(k))
