def swap(arr,k):
    n=len(arr)
    rot_arr=[0]*n
    for i in range(0,n):
        rot_arr[(i+k)%n]=arr[i]
    arr[:]=rot_arr[:] #Ikkada loop em use cheyyakund manam cheptunna arr[:](: idhi slicing ki vadutham so ikkada start:end )Mottham arr loki pamputunnam 
    return arr #Dhini valla use enti ante leetcode lo ichina paina function marchakunda use avtadi ad inko loop lekunda
arr,k=[1,2,3,4,5,6,7],3
print(swap(arr,k))