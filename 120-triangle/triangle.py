class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n= len(triangle)
        

        @lru_cache(maxsize=None)
        def fun(i,j):
            if i == n-1:
                return triangle[n-1][j]
                    
            down = triangle[i][j]+fun(i+1,j)
            diagonal= triangle[i][j]+fun(i+1, j+1)

            return min(down,diagonal)
        
        return fun(0,0)
        