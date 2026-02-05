def plusone(list):
    s=len(list)
    for i in range(s-1,-1,-1):
        if list[i]<9:
            list[i]+=1
            return list
        else:
            list[i]=0
    return [1]+list
n=[1,2,3,9,9]
print(plusone(n))