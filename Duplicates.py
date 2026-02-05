def dup(arr):
    hash={}
    for i in arr:
        hash[i]=hash.get(i,0)+1
    for i in hash:
       if hash[i]>1:
           print(i,"->",hash[i])
arr=[4,25,4,3,56,4,4,24,5,6,84,57,84,648]
dup(arr)
        