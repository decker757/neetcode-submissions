class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        buyPrice = prices[0]

        for p in prices[1:]:
            if p > buyPrice:
                profit = p - buyPrice
                res = max(res, profit)
            else:
                buyPrice = p
        
        return res