def solve(n,a):
    a=list(map(int, a.split(" ")))
    c=0
    best=0
    for i in range(n):
        if len(a) > n:
            return "ERROR"
        if a[i]==0:
            c+=1
        else:
            c=0
        best=max(best,c)
    return best

t=int(input())
for i in range(t):
    n=int(input())
    a=input()
    print(solve(n,a))