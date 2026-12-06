def solve(w):
    s = w.split()
    c =0

    for i in s:
        if int(i) == 1:
            c +=1

    if c >=2:
        return 1
    else:
        return 0

n = int(input())
t=0
for _ in range(n):
    w = input()
    t += solve(w)

print(t)
