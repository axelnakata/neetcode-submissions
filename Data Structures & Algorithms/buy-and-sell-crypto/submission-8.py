class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        profit = 0
        curr = 0
        left = 0

        for i in range(len(prices)):
            curr = prices[i] - prices[left]

            if curr < 0:
                left = i
            
            profit = max(profit, curr)
        
        return profit


                

