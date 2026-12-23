class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adjList = defaultdict(list)

        for u, v in edges:
            adjList[u].append(v)
            adjList[v].append(u)

        visited = set()
        def dfs(node):
            visited.add(node)

            for nei in adjList[node]:
                if nei not in visited:
                    dfs(nei)
        res = 0
        for i in range(n):
            if i not in visited:
                dfs(i)
                res += 1
        
        return res
            