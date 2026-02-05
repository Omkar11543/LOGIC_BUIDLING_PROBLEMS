def bubble(arr):
    for i in range(0,len(arr)):
        swap=False
        for j in range(0,len(arr)-i-1):
            if(arr[j]>arr[j+1]):
                arr[j],arr[j+1]=arr[j+1],arr[j]
                swap=True
        if swap==False:
            break
a=[9,2,3,4,5,1,0,5,4]
bubble(a)
print(a)