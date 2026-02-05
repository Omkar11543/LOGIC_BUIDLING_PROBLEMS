def hash(arr,t):
    find={}
    for i in arr:
        find[i]=True
    if t in find:
        print(f"{t} is in the array")
    else:
        print(f"{t} is not in the array")
arr=[1,2,3,4,3,1]
t=9
hash(arr,t)