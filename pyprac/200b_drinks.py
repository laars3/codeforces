def solve(p):
    t=list(map(int, p.split()))
    return sum(t)

n = int(input())
p = input()

print(solve(p)/n)