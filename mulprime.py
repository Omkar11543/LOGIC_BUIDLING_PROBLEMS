import math
def is_prime(n):
    for i in range(2,math.isqrt(n)+1):
        if n%i==0:
            return False
    return True
def mul(m,n):
    c=1
    f=False
    for i in range(m,n):
        if is_prime(i):
            c=c*i
            f=True
    return c if f else -1
m=10;n=20
print("The Multiplication of prime number is:",mul(m,n))