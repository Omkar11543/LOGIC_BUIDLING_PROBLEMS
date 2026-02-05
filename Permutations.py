def code(nums):
    if len(nums)==1:
        return [nums[:]]
    result=[]
    for i in range(len(nums)):
        cur=nums[i]
        rem=nums[:i]+nums[i+1:]
        for p in code(rem):
            result.append([cur]+p)
    return result
nums=[1,2,3]
p=code(nums)
for i in p:
    print(i)