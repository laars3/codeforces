def solve(w):

    if len(w) <= 10:
        return w

    return w[0] + str(len(w)-2) + w[-1]


n = int(input())

for _ in range(n):
    w = input()
    print(solve(w))