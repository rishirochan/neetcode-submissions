class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        slow, fast = 0, 1
        profit = 0

        while fast < len(prices):
            if prices[slow] > prices[fast]:
                slow = fast
                fast += 1
            else:
                profit = max(profit, prices[fast] - prices[slow])
                fast += 1
        return profit