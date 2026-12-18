class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_num = prices[0]
        max_profit = 0
        for price in prices:
            if price < min_num:
                min_num = price

            profit = price - min_num

            if profit > max_profit:
                max_profit = profit

        return max_profit


print(Solution().maxProfit([2, 4, 1]))
