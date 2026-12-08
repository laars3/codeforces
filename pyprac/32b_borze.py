def solve(s):
    fin=[]
    i=0
    while i < len(s):
        if s[i]==".":
            fin.append(0)
            i+=1
        else:
            if s[i+1]==".":
                fin.append(1)
                i+=2
            else:
                fin.append(2)
                i+=2

    return ''.join(map(str,fin))



s=input()
print(solve(s))