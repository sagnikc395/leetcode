class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        right = 1 # index 1 as keeping it at same index wont help 
        profit = 0

        while right < len(prices):
            if prices[right] > prices[left]:
                profit = max(profit, prices[right] - prices[left])
                # right has to be increase nonetheless as we move forward
                # the only condition that is variant is whether we pull left to the right or not
            else:
                # this is the most imp part , move it directly to right 
                left = right
            right += 1 

        return profit 

        