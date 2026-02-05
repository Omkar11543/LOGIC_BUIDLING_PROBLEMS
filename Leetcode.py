def count():
    op={'m' :1, 'M':1,'n':2 ,'N':2}
    s="Manania"
    count=0
    for i in s:
        if i in op:
            count+=op[i]
    return count
print(count())