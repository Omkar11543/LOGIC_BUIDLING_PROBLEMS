def small(arr):
    small=arr[0]
    for i in range(0,len(arr)):
        if(small>arr[i]):
            small=arr[i]
    return small
a=[45,21,47,86,45,7,-4]
print(small(a))