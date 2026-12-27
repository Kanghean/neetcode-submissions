class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        best_profit = 0

        for i in range(1,len(prices)):
            if prices[i] > prices[i - 1]:
                if min_price > prices[i - 1]:
                    min_price = prices[i - 1]
                if (prices[i] - min_price) > best_profit:
                    best_profit = prices[i] - min_price

        return best_profit    