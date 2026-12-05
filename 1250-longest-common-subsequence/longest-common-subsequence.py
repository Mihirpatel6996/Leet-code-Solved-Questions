from functools import lru_cache
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        t1 = len(text1)
        t2 = len(text2)
        @lru_cache(maxsize = None)
        def fun(i,j):
            if i<0 or j<0 :
                return 0
            
            #match 
            if text1[i] == text2[j]:
                return 1+ fun(i-1, j-1)
            
            #not match

            left = fun(i-1, j)
            right=fun(i,j-1)

            return max(left,right)

        return fun(t1-1, t2-1) 
        