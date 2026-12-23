class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i=0
        j=1
        n=len(prices)
        max_p=0
        while j<n:
            profit=prices[j]-prices[i]
            if profit<0:
                i=j
            else:
                max_p=max(profit,max_p)
            j+=1
        return max_p
