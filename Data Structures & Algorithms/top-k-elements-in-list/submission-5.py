from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        bucket_sort = [[] for _ in range(len(nums) + 1)]

        for num,freq in count.items():
            bucket_sort[freq].append(num)
        res = []
        for i in range(len(bucket_sort) - 1,-1,-1):
            for j in bucket_sort[i]:
                res.append(j)
                if len(res) == k:
                    return res
            




        