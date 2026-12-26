class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        max_area = 0

        visited = set()

        def bfs(r, c):
            q = collections.deque([(r, c)])
            area = 0
            visited.add((r, c))
            directions = [[0, 1], [0, -1], [-1, 0], [1, 0]]

            while q:
                r, c = q.popleft()
                area += 1

                for dr, dc in directions:
                    row, col = r + dr, c + dc
                    if 0 <= row < rows and 0 <= col < cols and grid[row][col] and (row, col) not in visited:
                        q.append((row, col))
                        visited.add((row, col))
            return area


        for r in range(rows):
            for c in range(cols):
                if grid[r][c] and (r, c) not in visited:
                    visited.add((r, c))
                    max_area = max(max_area, bfs(r, c))
        
        return max_area
        

                