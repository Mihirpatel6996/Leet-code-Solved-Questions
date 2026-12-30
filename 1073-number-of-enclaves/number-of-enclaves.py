class Solution:
    def numEnclaves(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        visited = [[0]*n for _ in range (m)]

        def dfs(row,col):
            visited[row][col] =1

            for delrow,delcol in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nrow = row +delrow
                ncol = col +delcol
                if (0<= nrow < m and 0<= ncol < n and not visited[nrow][ncol] and grid[nrow][ncol] == 1):
                    dfs(nrow,ncol)

        for i in range(n):
            if grid[0][i] == 1:
                dfs(0,i)
            if grid[m-1][i] ==1:
                dfs(m-1,i)
        
        for  j in range(m):
            if grid[j][0] == 1:
                dfs(j,0)
            if grid[j][n-1]==1:
                dfs(j,n-1)

        count =0
        for row in range(m):
            for col in range(n):
                if (grid[row][col] == 1 and not visited[row][col]):
                    count +=1
        
        return count

        

        