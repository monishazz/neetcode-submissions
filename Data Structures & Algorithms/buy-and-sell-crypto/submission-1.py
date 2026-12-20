class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        best_buy = prices[0]
        for price in prices:
            best_buy = min(best_buy, price)
            profit = max(profit , price - best_buy)
        return profit
        