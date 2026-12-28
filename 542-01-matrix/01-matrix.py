class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        n = len(mat)
        m = len(mat[0])

        graphq = []
        visited = [[0]*m for i in range (n)]
        ans = [[0]*m for i in range (n)]

        for i in range(n):
            for j in range(m):
                if mat[i][j] == 0:
                    graphq.append(((i,j),0))
                    visited[i][j] =1

        
        while graphq:
            (cur_row,cur_col),distance = graphq.pop(0)
            ans[cur_row][cur_col] = distance

            for delrow,delcol in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nrow = delrow+cur_row
                ncol = delcol+cur_col

                if (0<= nrow < n and 0<= ncol < m and not visited[nrow][ncol]):
                    graphq.append(((nrow,ncol),distance+1))
                    visited[nrow][ncol] = 1

        return ans

            
            
        