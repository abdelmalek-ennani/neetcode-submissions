class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max = 0
        for i in range(len(prices)):
            for j in prices[i:]:
                if j - prices[i] > max:
                    max = j - prices[i]
        
        return max
