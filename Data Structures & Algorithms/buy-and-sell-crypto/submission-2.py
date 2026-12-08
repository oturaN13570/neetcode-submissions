class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        profit = 0

        for i in range(1, len(prices)):
            price = prices[i]
            profit = max(profit, price - min_price)
            min_price = min(min_price, price)


        if profit <= 0 :
            return 0
        else:
            return profit