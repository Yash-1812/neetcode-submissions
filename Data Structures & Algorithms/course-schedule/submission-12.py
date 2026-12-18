class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = collections.defaultdict(set)
        order_idx = [0] * numCourses
        for a , b in prerequisites:
            graph[b].add(a)
            order_idx[a] += 1
        queue = deque([i for i in range(numCourses) if order_idx[i] == 0])
        count = 0
        while queue:
            course = queue.popleft()
            count += 1
            for nei in graph[course]:
                order_idx[nei] -= 1
                if order_idx[nei] == 0:
                    queue.append(nei)
        return True if count == numCourses else False