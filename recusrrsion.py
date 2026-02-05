def num(n):
    if n==1:
        return 1 
    else:
        print(n,end=" ")
        return num(n-1)
print(num(5))