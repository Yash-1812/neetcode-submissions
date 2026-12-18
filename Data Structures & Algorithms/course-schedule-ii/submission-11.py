class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = collections.defaultdict(set)
        order_idx = [0] * numCourses
        for a , b in prerequisites:
            graph[b].add(a)
            order_idx[a] += 1
        res = []
        queue = deque([i for i in range(numCourses) if order_idx[i] == 0])
        while queue:
            node = queue.popleft()
            res.append(node)
            for nei in graph[node]:
                order_idx[nei] -= 1
                if order_idx[nei] == 0:
                    queue.append(nei)
        return res if len(res) == numCourses else []