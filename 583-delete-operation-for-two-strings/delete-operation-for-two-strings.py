from functools import lru_cache
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        t1= len(word1)
        t2 = len(word2)
        @lru_cache(maxsize = None)
        def fun(i,j):
            if i<0 or j<0 :
                return 0
            
            #match 
            if word1[i] == word2[j]:
                return 1+ fun(i-1, j-1)
            
            #not match

            left = fun(i-1, j)
            right=fun(i,j-1)

            return max(left,right)

        LCS =  fun(t1-1, t2-1)

        return len(word1+word2) - 2* LCS
        