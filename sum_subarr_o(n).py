def maxi(a,sub_size):
    if sub_size>len(a):
        return -1
    sum_of_array=0
    l=0 #Slow Pointer
    maximum=0
    
    for r in range(len(a)):
        sum_of_array+=a[r]
        
        if r-l==sub_size:
            sum_of_array-=a[l]
            l+=1
        
        if r-l+1==sub_size:
            maximum=max(sum_of_array,maximum)
    return maximum
a=[4,3,6,8,3,2]
k=4
obj=maxi(a,k)
print(obj)