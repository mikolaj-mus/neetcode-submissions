class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacSet, atlSet = set(), set()
        res = []

        def dfs(r, c, val, oceanSet):
            if r >= len(heights) or r < 0 or c >= len(heights[r]) or c < 0 or (r, c) in oceanSet or heights[r][c] < val:
                return
            
            oceanSet.add((r, c))
            dfs(r + 1, c, heights[r][c], oceanSet)
            dfs(r, c + 1, heights[r][c], oceanSet)
            dfs(r - 1, c, heights[r][c], oceanSet)
            dfs(r, c - 1, heights[r][c], oceanSet)

        for i in range(len(heights[0])):
            dfs(0, i, heights[0][i], pacSet)
            dfs(len(heights) - 1, i, heights[len(heights) - 1][i], atlSet)

        for i in range(len(heights)):
            dfs(i, 0, heights[i][0], pacSet)
            dfs(i, len(heights[i]) - 1, heights[i][len(heights[i]) - 1], atlSet)

        for i in range(len(heights)):
            for j in range(len(heights[i])):
                if (i, j) in pacSet and (i, j) in atlSet:
                    res.append([i, j])

        return res