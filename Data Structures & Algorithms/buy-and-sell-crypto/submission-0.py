class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minbuyprice = prices[0]
        profit = float('-inf')
        for i in range(1,len(prices)):
            if prices[i] > minbuyprice:
                profit = max(profit,prices[i] - minbuyprice)
            minbuyprice = min(minbuyprice,prices[i])
        
        return 0 if profit == float('-inf') else profit

        