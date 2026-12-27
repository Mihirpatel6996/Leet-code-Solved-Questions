class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row = len(grid)
        col = len(grid[0])
        islands = 0
        graphq = []

        is_visited = [[0]*col for _ in range(row)]

        for r in range(row):
            for c in range(col):

                if is_visited[r][c] == 1 or  grid[r][c] == "0":
                    continue

                islands+=1
                is_visited[r][c] = 1
                graphq.append((r,c))

                while graphq:
                    current_row,current_col = graphq.pop(0)
                    for delrow,delcol  in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                            nrow = current_row + delrow
                            ncol = current_col + delcol
                            if (nrow >=0 and  nrow < row and ncol>=0 and ncol<col and grid[nrow][ncol] == "1" and not is_visited[nrow][ncol]):
                                is_visited[nrow][ncol] = 1
                                graphq.append((nrow,ncol))
        
        return islands



                


        