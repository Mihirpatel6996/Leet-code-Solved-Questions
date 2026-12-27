class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        visited = [[0] * m for _ in range(n)]

        graphq=[]
        
        # fnd the rotten oranges and add it in the q with t=0
        for i in range (n):
            for j in range(m):
                if grid[i][j] == 2:
                    graphq.append(((i,j),0))
                    visited[i][j] = 2

        # perform bfs for top/bottom/left/right
        tm =0 
        while graphq:
            (curr_r,curr_c),t = graphq.pop(0)
            tm = max(tm,t)
            for delrow,delcol in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nrow = curr_r + delrow
                ncol = curr_c + delcol

                if (0<= nrow < n and 0<= ncol < m and visited[nrow][ncol] != 2 and grid[nrow][ncol] == 1):
                    graphq.append(((nrow,ncol),t+1))
                    visited[nrow][ncol] = 2
                
        for i in range (n):
            for j in range (m):
                if visited[i][j] !=2 and grid[i][j] ==1:
                    return -1 
            
        return tm 



        