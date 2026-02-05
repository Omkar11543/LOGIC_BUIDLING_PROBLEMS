num=int(input("Enter the integers"))
arr=[]
for i in range (0,num):
    i=int(input())
    arr.append(i)
freq={}
max=0;max_ele=None
for i in arr:
    freq[i]=freq.get(i,0)+1
    if freq[i]>max:
        max=freq[i]
        max_ele=i
print("The most repeated elemnt is ",max_ele)