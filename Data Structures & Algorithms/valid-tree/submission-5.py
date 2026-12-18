class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        num_edges = len(edges)
        if n - 1 != num_edges:
            return False
        graph = collections.defaultdict(set)
        for a , b in edges:
            graph[a].add(b)
            graph[b].add(a)
        visited = set()
        def dfs(parent , node):
            ans = True
            for nei in graph[node]:
                if nei != parent and nei in visited:
                    return False
                if nei == parent:
                    continue
                visited.add(nei)
                ans = ans and dfs(node , nei)
            return ans
        res = True
        for i in range(n):
            if i in visited:
                continue
            visited.add(i)
            res = res and dfs(-1 , i)
        return res