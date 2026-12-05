from functools import lru_cache
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n= len(prices)

        @lru_cache(maxsize=None)
        def fun (i, buy):
            if i == n : 
                return 0
            
            if buy == 1:
                take = -prices[i] + fun(i+1, 0)
                skip = 0+ fun(i+1,1)
                profit =  max(take,skip)
            
            elif buy ==0 :
                sell = prices[i] + fun(i+1, 1)
                skip = 0 + fun(i+1,0)
                profit =  max(sell,skip)
            
            return profit
            
        return fun(0,1)
            

        