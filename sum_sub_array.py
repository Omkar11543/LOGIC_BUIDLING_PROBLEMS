arr=[5,9,1,8,7]
n,max_sum=len(arr),0
size=3
for i in range(n-1):
    for j in range(i,n):
        temp=[]
        for k in range(i,j+1):
            temp.append(arr[k])
        if len(temp)==size:
            temp_sum=0
            for x in temp:
                temp_sum+=x
            if temp_sum>max_sum:
                max_sum=temp_sum
print(max_sum)