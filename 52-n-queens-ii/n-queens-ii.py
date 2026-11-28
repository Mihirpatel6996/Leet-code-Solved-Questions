class Solution:
    @staticmethod
    def solve(col,board,ans,n,leftRow,upperDiagonal,lowerDiagonal):
        if col == n:
            ans.append([''.join(row) for row in board])
            return
        
        for row in range(0,n):
            if leftRow[row] == 0 and lowerDiagonal[row+col] == 0 and upperDiagonal[(n-1)+col-row] ==0:
                board[row][col] = 'Q'
                leftRow[row] =1
                lowerDiagonal[row+col] =1
                upperDiagonal[(n-1)+col-row] =1
                Solution.solve(col+1,board,ans,n,leftRow,upperDiagonal,lowerDiagonal)
                board[row][col] = '.'
                leftRow[row] =0
                lowerDiagonal[row+col] =0
                upperDiagonal[n-1+col-row] =0

    def totalNQueens(self, n: int) -> int:
        ans = []
        board = [['.']*n for _ in range(n)]   
        leftRow = [0]*n
        upperDiagonal = [0]*(2 *n -1)
        lowerDiagonal = [0]*(2*n-1)
        Solution.solve(0,board,ans,n,leftRow,upperDiagonal,lowerDiagonal)   
        return len(ans)
        