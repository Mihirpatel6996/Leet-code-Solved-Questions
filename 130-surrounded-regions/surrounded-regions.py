class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        m = len(board)
        n = len(board[0])
        visited = [[0]*n for _ in range(m)]

        def dfs(row, col):
            visited[row][col] =1
            for delrow,delcol in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nrow = row+delrow
                ncol = col+delcol

                if (0<= nrow < m and 0<= ncol < n and visited[nrow][ncol] != 1 and board[nrow][ncol] == "O"):
                    dfs(nrow,ncol)
        
        # for edges - top and bottom rows
        for col_index in range (n):
            if board[0][col_index] == "O" and not visited[0][col_index] :
                dfs(0,col_index)
            if board[m-1][col_index] == "O" and not visited[m-1][col_index]:
                dfs(m-1,col_index)        

        # for edges - left and right cols
        for row_index in range (m):
            if board[row_index][0] == "O" and not visited[row_index][0]:
                dfs(row_index,0)
            if board[row_index][n-1] == "O" and not visited[row_index][n-1]:
                dfs(row_index, n-1)

        
                
        for row in range (m):
            for col in range (n):
                if board[row][col] == "O" and not visited[row][col]:
                    board[row][col] = "X"






