class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dupcheck = set()
        l = 0
        ans = 0
        for r in range(len(s)):
            while s[r] in dupcheck:
                dupcheck.remove(s[l])
                l += 1
            dupcheck.add(s[r])
            ans = max(ans, r - l + 1)

        return ans

        