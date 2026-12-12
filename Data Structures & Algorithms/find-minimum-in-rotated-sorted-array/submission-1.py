class Solution:
    def findMin(self, nums: List[int]) -> int:
        l,r = 0,len(nums) - 1
        res = nums[0]

        while l <= r:
            if nums[l] <= nums[r]:
                res = min(res,nums[l])
                return res
            
            mid = l - (l - r)//2
            res = min(res,nums[mid])
            if nums[l] <= nums[mid]:
                res = min(res,nums[l])
                l = mid + 1
            else:
                res = min(res,nums[mid])
                r = mid - 1
        
        return res
        

        