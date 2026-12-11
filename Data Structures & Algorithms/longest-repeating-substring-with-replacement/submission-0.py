class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        ans = 0
        seen = {}
        max_frequency = 0
        for r in range(len(s)):
            seen[s[r]] = seen.get(s[r],0) + 1
            max_frequency = max(max_frequency, seen[s[r]])
            while (r-l+1) - max_frequency > k:
                seen[s[l]] -= 1
                if seen[s[l]] == 0:
                    del seen[s[l]]
                l += 1
            ans = max(ans,r-l+1)
        
        return ans


            



        