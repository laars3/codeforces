def solve(w,s):
    w = str.lower(w)
    s = str.lower(s)
    if w< s:
        return -1
    elif w>s:
        return 1
    else:
        return 0

w = input()
s = input()

print(solve(w,s))