class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # max = 0
        # for i in range(len(prices)):
        #     for j in prices[i:]:
        #         if j - prices[i] > max:
        #             max = j - prices[i]
        
        # return max

        # for i in range(len(prices) - 1, 0, -1):
        #     res = prices[i] - min(prices[:i])
        #     if res > max:
        #         max = res
        # return max

        max_profit = 0
        min_price = float('inf')

        for price in prices:
            min_price = min(min_price, price)
            profit = price - min_price
            max_profit = max(max_profit, profit)

        return max_profit


