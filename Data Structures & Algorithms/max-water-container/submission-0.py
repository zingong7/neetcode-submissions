class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area = float('-inf')
        l = 0
        e = len(heights) - 1
        while l < e:
            height = min(heights[l],heights[e])
            length = e - l
            area = max(area, height * length)

            if heights[l] > heights[e]:
                e -= 1
            else:
                l += 1
        
        return area
        