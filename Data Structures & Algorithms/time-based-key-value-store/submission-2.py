from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.seen = defaultdict(list)
        
    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.seen:
            k = self.seen[key][-1][2]
            self.seen[key].append([value,timestamp,k + 1])
        else:
            self.seen[key].append([value,timestamp,0])

    def get(self, key: str, timestamp: int) -> str:
        state = ""
        if key not in self.seen:
            return ""

        l,r = 0 , self.seen[key][-1][2]
        ans = ""
        while l <= r:
            mid = l + (r-l)//2
            if self.seen[key][mid][1] <= timestamp:
                ans =  self.seen[key][mid][0]
                l = mid + 1
            elif self.seen[key][mid][1] > timestamp:
                r = mid -1
            else:
                l = mid + 1
        return ans



