class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_area = 0
        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        def dfs(i , j):
            if i < 0 or i >= rows or j < 0 or j >= cols:
                return 0
            if (i , j) in visited or grid[i][j] == 0:
                return 0
            visited.add((i , j))
            area = 1
            area += dfs(i + 1 , j)
            area += dfs(i , j + 1)
            area += dfs(i - 1 , j)
            area += dfs(i , j - 1)
            return area

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1 and (i , j) not in visited:
                    area = dfs(i , j)
                    max_area = max(max_area , area)
        return max_area