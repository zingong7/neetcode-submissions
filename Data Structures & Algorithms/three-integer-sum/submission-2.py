class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums=sorted(nums)
        ans=[]
        for i in range(len(nums)):
            if i > 0 and nums[i - 1] == nums[i]:
                continue
            l=i+1
            e=len(nums)-1
            while(l<e):
                currsum=nums[i]+nums[l]+nums[e]
                if currsum==0:
                    ans.append([nums[i],nums[l],nums[e]])
                    l += 1
                    e -= 1
                    while l < e and nums[l] == nums[l - 1]:
                        l += 1       # skip duplicate left values
                    while l < e and nums[e] == nums[e + 1]:
                        e -= 1   
                elif currsum > 0 :
                    e -= 1
                else:
                    l += 1
        return ans
