nums=[1,2,3,0,-1,-2]
triplet_sum=set()
for i in range(0,len(nums)-2):
    for j in range(i+1,len(nums)-1):
        for k in range(j+1,len(nums)):
            if(nums[i]+nums[j]+nums[k]==0):
                temp=[nums[i],nums[j],nums[k]]
                temp.sort()
                triplet_sum.add(tuple(temp))
            
ans=[]
for triplet in triplet_sum:
    ans.append(list(triplet))
print(ans)