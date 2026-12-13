from collections import deque
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        if len(grid) == 0:
            return 0
        q = deque()
        ans = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                area = 0
                if grid[i][j] == 0:
                    continue
                q.append([i,j])
                grid[i][j] = 0
                area += 1
                while q:
                    r,c = q.popleft()

                    dist = ((1,0),(-1,0),(0,1),(0,-1))
                    for dr,dc in dist:
                        ndr = r + dr
                        ndc = c + dc
                        if 0 <= ndr < m and 0 <= ndc < n and grid[ndr][ndc] == 1:
                            q.append([ndr,ndc])
                            grid[ndr][ndc] = 0
                            area += 1
                ans = max(ans,area)
            
        return ans

        
        