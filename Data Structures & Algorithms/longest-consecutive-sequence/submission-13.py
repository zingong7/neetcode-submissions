class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        ans = 0
        for i in s:
            if i - 1 not in s:
                curr_num = i
                count = 1
                while curr_num + 1 in s:
                    count += 1
                    curr_num += 1

                ans = max(ans,count)


        return ans
