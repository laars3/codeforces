def solve(k):
    m,n = map(int, k.split())
    mn = m*n

    return mn//2

k = input()
print(solve(k))
