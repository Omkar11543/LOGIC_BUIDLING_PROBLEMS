
from collections import Counter
def amount(x):
    li=list(map(int,input().split()))
    cus=int(input())
    sum=0
    size,price=[],[]
    for x in range(cus):
        li1,li2=map(int,input().split())
        size.append(li1)
        price.append(li2)
    dict=Counter(li)
    for i in range(len(size)):
            if size[i] in dict.keys():
                if(dict[size[i]]!=0):
                    sum+=price[i]
                    dict[size[i]]-=1
    return sum
x=int(input())
print(amount(x))