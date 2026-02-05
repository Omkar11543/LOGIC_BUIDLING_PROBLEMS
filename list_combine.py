def com(l1,l2):
    l1.sort();l2.sort()
    l3=l1+l2
    l3.sort()
    return l3
l1=[1,2,3]
l2=[2,3,4,5]
print(com(l1,l2))