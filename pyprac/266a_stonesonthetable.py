def solve(n,s):

    c=1
    for i in range(1,n):
        if s[i-1] != s[i]:
            c+=1
    return n-c

n=int(input())
s=str(input())

print(solve(n,s))