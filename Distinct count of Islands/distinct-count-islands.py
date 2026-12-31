class Solution:
    def dfs(self,row,col,visited,grid,vec,baserow, basecol):
        m = len(grid)
        n = len(grid[0])
        
        visited[row][col] =1
        vec.append((row-baserow, col-basecol))
        
        for delrow,delcol in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nrow = row+delrow
            ncol = col+delcol
            
            if (0<= nrow< m and 0<= ncol< n and not visited[nrow][ncol] and grid[nrow][ncol] == 'L'):
                self.dfs(nrow,ncol, visited,grid,vec,baserow,basecol)

    def distinctIslands(self, grid):
        m = len(grid)
        n = len(grid[0])
        
        visited = [[0]*n for _ in range(m)]
        st = set()
        
        for i in range(m):
            for j in range(n):
                if not visited[i][j] and grid[i][j]=='L':
                    vec =[]
                    self.dfs(i,j,visited,grid,vec,i,j)
                    st.add(tuple(vec))
                    
        
        return len(st)
        
