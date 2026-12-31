class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        purchase_price = float("inf")
        for i in range(len(prices)):
            profit = max(profit, prices[i] - purchase_price)
            purchase_price = min(purchase_price, prices[i]) 
        return profit
