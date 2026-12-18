class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        fresh = 0
        queue = deque([])
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    fresh += 1
                if grid[i][j] == 2:
                    queue.append((i , j))
        minutes = -1
        if fresh == 0:
            return 0
        directions = [(1,0),(0,1),(-1,0),(0,-1)]
        while queue:
            for _ in range(len(queue)):
                r , c = queue.popleft()
                for dr , dc in directions:
                    nr , nc = dr + r , dc + c
                    if nr < 0 or nr >= m or nc < 0 or nc >= n:
                        continue
                    if grid[nr][nc] == 1:
                        queue.append((nr , nc))
                        fresh -= 1
                        grid[nr][nc] = 2
            minutes += 1
        return minutes if fresh == 0 else -1