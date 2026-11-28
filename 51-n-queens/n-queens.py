class Solution:
    @staticmethod
    def isSafe(cols,rows,board,n):
        tempRows = rows
        tempCols = cols

        while rows>=0 and cols>=0:
            if board[rows][cols] == 'Q':
                return False
            rows -=1
            cols-=1
        
        rows= tempRows
        cols = tempCols

        while cols >=0:
            if board[rows][cols] == 'Q':
                return False
            cols-=1
        
        rows = tempRows
        cols = tempCols

        while rows < n and cols>=0:
            if board[rows][cols] == 'Q':
                return False
            cols -=1
            rows +=1

        return True

        

        
        
    @staticmethod
    def solve(col,board,ans,n):
        if col == n:
            ans.append([''.join(row) for row in board])
            return
        
        for row in range(0,n):
            if Solution.isSafe(col,row,board,n):
                board[row][col] = 'Q'
                Solution.solve(col+1,board,ans,n)
                board[row][col] = '.'
        

    def solveNQueens(self, n: int) -> list[list[str]]:
        ans = []
        board = [['.' for _ in range(n)] for _ in range(n)]      
        
        Solution.solve(0,board,ans,n)
        return ans
        
        