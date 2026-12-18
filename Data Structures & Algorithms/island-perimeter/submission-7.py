class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        row = len(grid)
        col = len(grid[0])
        visited = set()
        def dfs(i , j):
            if (i , j) in visited:
                return 0
            if i < 0 or j < 0 or i >= row or j >= col:
                return 1
            if grid[i][j] == 0:
                return 1
            visited.add((i , j))
            return dfs(i + 1 , j) + dfs(i , j + 1) + dfs(i - 1 , j) + dfs(i , j - 1)
        for i in range(row):
            for j in range(col):
                if grid[i][j] == 1:
                    return dfs(i , j)