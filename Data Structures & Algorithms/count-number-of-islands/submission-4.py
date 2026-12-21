class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if len(grid) == 0:
            return 0
        rows, cols = len(grid), len(grid[0])
        output = 0

        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        def bfs(row, col):
            q = collections.deque()
            q.append((row, col))
            while q:
                row, col = q.popleft()

                for r, c in directions:
                    dr, dc = row + r, col + c

                    if (dr in range(rows) and
                       dc in range(cols) and
                       grid[dr][dc] == "1"):
                       q.append((dr, dc))
                       grid[dr][dc] = "0"
                
                
                        
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == "1":
                    grid[row][col] = "0"
                    bfs(row, col)
                    output += 1
        
        return output
                

