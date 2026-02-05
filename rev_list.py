def rev(arr):
    arr2=[]
    n=len(arr)
    for i in range(n-1,-1,-1):
        arr2.append(arr[i])
    return arr2
arr=[1,2,3,4,5,6]
print(rev(arr))