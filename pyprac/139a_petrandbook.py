def solve(n,p):

    ppd = list(map(int, p.split()))

    i=0
    while n>0:
       n=n-ppd[i]
       i+=1

       if i==7:
           i=0

    if i==0:
        return 7
    else:
        return i

n=int(input())
p=input()

print(solve(n,p))


