# 4a watermelon
def solve(w):

    k= w-2
    if k%2 == 0 and k>0:
        return "YES"
    else:
        return "NO"

w = int(input())
print(solve(w))