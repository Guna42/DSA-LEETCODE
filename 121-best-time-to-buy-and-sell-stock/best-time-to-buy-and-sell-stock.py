class Solution:
    def maxProfit(self, prices):
        b=prices[0]
        profit=0
        for i in range(len(prices)):
            if prices[i]<b:
                b=prices[i]
            elif prices[i]- b > profit:
                profit=prices[i]-b
        return profit