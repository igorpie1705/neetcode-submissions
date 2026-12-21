class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if len(grid) == 0:
            return 0
        rows, cols = len(grid), len(grid[0])
        output = 0

        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        def dfs(row, col):
            for r, c in directions:
                dr, dc = row + r, col + c
                if 0 <= dr < rows and 0 <= dc < cols and grid[dr][dc] == "1":
                    grid[dr][dc] = "0"
                    dfs(dr, dc)
                        

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == "1":
                    grid[row][col] = "0"
                    dfs(row, col)
                    output += 1
        
        return output
                

