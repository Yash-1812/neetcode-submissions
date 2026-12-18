class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        m = len(heights)
        n = len(heights[0])
        min_heap = [(0 , (0 , 0))]
        directions = [(1,0),(0,1),(-1,0),(0,-1)]
        visited = set()
        while min_heap:
            curr_diff , (i , j) = heapq.heappop(min_heap)
            if (i , j) in visited:
                continue
            visited.add((i , j))
            if (i , j) == (m - 1 , n - 1):
                return curr_diff
            for dr , dc in directions:
                nr , nc = i + dr , j + dc
                if nr < 0 or nr >= m or nc < 0 or nc >= n:
                    continue
                if (nr , nc) in visited:
                    continue
                max_diff = max(curr_diff , abs(heights[nr][nc] - heights[i][j]))
                heapq.heappush(min_heap , (max_diff , (nr , nc)))