def num(arr):
    uniq={}
    for i in arr:
        uniq[i]=uniq.get(i,0)+1
    for i in uniq:
        if uniq[i]==1:
            return i
    return None
n=int(input("Enter the size of array:"))
arr=list(map(int,input("Enter the Numbers:").split()))
print(num(arr))
