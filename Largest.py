def max(arr):
    lar=arr[0]
    for i in arr:
        if(i>lar):
            lar=i
    return lar
s=[2,5,98,6,7.84,2.01,1.99]
print(max(s))
            