import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def mineating(k,h):
            hours = 0
            for i in piles:
                if i < k:
                    hours += 1
                else:
                    hours += math.ceil(i / k)
            if hours <= h:
                return True
            else:
                return False
        ans = sum(piles)
        l = 1 
        r = ans

        while l <= r:
            mid = l - (l - r)//2
            if mineating(mid,h):
                ans = mid
                r = mid - 1
            else:
                l = mid + 1
        
        return ans
            
