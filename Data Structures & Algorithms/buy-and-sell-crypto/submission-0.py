class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_seen = float("inf")
        best = 0
        for price in prices:
            if price < min_seen:
                min_seen = price
            best = max(best, price-min_seen)
        return best
