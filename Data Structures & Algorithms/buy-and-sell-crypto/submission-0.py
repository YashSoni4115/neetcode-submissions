class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        result = float('-inf')
        min_price = prices[0]

        for price in prices:
            min_price = min(price, min_price)
            result = max(result, price - min_price)
        
        return result