class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        
        buy = 0

        maxprofit = 0


        for sell in range(1, len(prices)):
            
            profit = prices[sell] - prices[buy]
            
            if profit > maxprofit:
                maxprofit = profit

            if prices[sell] < prices[buy]:
                buy = sell

        return maxprofit