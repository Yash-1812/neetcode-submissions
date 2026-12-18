class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = collections.defaultdict(set)
        for a , b in edges:
            graph[a].add(b)
            graph[b].add(a)
        res = 0
        visited = set()

        def dfs(parent , node):
            for nei in graph[node]:
                if nei == parent or nei in visited:
                    continue
                visited.add(nei)
                dfs(node , nei)
        
        for i in range(n):
            if i not in visited:
                res += 1
                visited.add(i)
                dfs(-1 , i)
        return res