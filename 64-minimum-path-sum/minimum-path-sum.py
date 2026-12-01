from functools import lru_cache
class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:

        m= len(grid)
        n = len(grid[0])

        @lru_cache(maxsize=None)
        def fun(i,j):
            if i == 0 and j ==0:
                return grid[0][0]
            if i < 0 or j <0:
                return float('inf')
            
            up = grid[i][j]+fun(i-1,j)
            left= grid[i][j]+fun(i, j-1)

            return min(up,left)
        
        return fun(m-1,n-1)
        