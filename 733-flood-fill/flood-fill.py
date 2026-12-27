import copy
class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        result = copy.deepcopy(image)
        curr_color = image[sr][sc]
        n = len(image)
        m = len(image[0])
    
        def dfs(row,col):
            result[row][col] = color
            for delrow,delcol in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                cur_row = row + delrow
                cur_col = col + delcol

                if (0 <= cur_row <n and 0<= cur_col <m and image[cur_row][cur_col] == curr_color and result[cur_row][cur_col] != color ):
                    dfs(cur_row,cur_col)
        
        dfs(sr,sc)
        return result

        