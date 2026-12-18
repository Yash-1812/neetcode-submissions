class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        m = len(grid)
        n = len(grid[0])
        queue = deque([])
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    queue.append((i , j))
        directions = [(1,0) , (0,1) , (-1,0) , (0,-1)]
        curr = 0
        while queue:
            for _ in range(len(queue)):
                r , c = queue.popleft()
                for dr , dc in directions:
                    nr , nc = dr + r , dc + c
                    if nr < 0 or nr >= m or nc < 0 or nc >= n:
                        continue
                    if grid[nr][nc] == 2 ** 31 - 1:
                        queue.append((nr , nc))
                        grid[nr][nc] = curr + 1
            curr += 1