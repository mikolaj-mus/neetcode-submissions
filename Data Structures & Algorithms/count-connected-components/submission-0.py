class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = {i : [] for i in range(n)}

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        visited = set()
        res = 0

        def dfs(root):
            if root in visited:
                return

            visited.add(root)
            
            for nei in adj[root]:
                dfs(nei)   
            
        for i in range(n):
            if i not in visited:
                dfs(i)
                res += 1
        
        return res
