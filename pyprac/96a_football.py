def solve(n):
    d = [int(d) for d in str(n)]
    c=0

    for i in range(len(d)):
        if i==0:
            c =1
        elif d[i] == d[i-1]:
            c+=1
        elif d[i] != d[i-1]:
            c = 1

        if c>=7:
            return "YES"

    return "NO"

n = input()
print(solve(n))