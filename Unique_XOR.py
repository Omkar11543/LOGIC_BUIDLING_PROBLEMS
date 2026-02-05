def xor(arr):
    un=0
    for i in arr:
        un^=i
    return un
arr=[1,2,3,1,2]
print(xor(arr))