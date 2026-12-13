import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        time = [float('inf')] * (n + 1)
        pq = []
        heapq.heappush(pq,(0,k))
        time[k] = 0
        while pq:
            t,u = heapq.heappop(pq)
            if time[u] < t:
                continue
            for src,v,dt in times:
                if src == u:
                    if time[v] > time[u] + dt:
                        time[v] = time[u] + dt
                        heapq.heappush(pq,(time[v],v))
        ans = 0
        for i in range(1, (n + 1)):
            if time[i] == float('inf'):
                return -1
            else:
                ans = max(ans,time[i])
        return ans



        
        