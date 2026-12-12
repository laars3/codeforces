def solve(s):
    res = set("")

    for c in s:
        res.add(c)

    if len(res)%2 != 0:
        return "IGNORE HIM!"
    else:
        return "CHAT WITH HER!"


s=input()

print(solve(s))
