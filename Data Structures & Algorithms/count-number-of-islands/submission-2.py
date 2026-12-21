class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if len(grid) == 0:
            return 0
        rows, cols = len(grid), len(grid[0])

        visited = set()
        output = 0

        row_cols = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        def bfs(row, col):
            for r, c in row_cols:
                dr, dc = row + r, col + c
                if 0 <= dr < rows and 0 <= dc < cols and grid[dr][dc] == "1" and (dr, dc) not in visited:
                    visited.add((dr, dc))
                    bfs(dr, dc)
                        

        for row in range(rows):
            for col in range(cols):
                if (row, col) not in visited and grid[row][col] == "1":
                    visited.add((row, col))
                    bfs(row, col)
                    output += 1
        
        return output
                

