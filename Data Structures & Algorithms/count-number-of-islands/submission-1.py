class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        q = deque()
        res = 0

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == "1" and (i,j) not in visited:
                    q.append((i,j))
                    visited.add((i,j))
                    while q:
                        r, c = q.popleft()
                        if r + 1 < len(grid) and grid[r + 1][c] == "1" and (r + 1, c) not in visited:
                            visited.add((r + 1, c))
                            q.append((r + 1, c))
                        if c + 1 < len(grid[i]) and grid[r][c + 1] == "1" and (r, c + 1) not in visited:
                            visited.add((r, c + 1))
                            q.append((r, c + 1))
                        if r - 1 >= 0 and grid[r - 1][c] == "1" and (r - 1, c) not in visited:
                            visited.add((r - 1, c))
                            q.append((r - 1, c))
                        if c - 1 >= 0 and grid[r][c - 1] == "1" and (r, c - 1) not in visited:
                            visited.add((r, c - 1))
                            q.append((r, c - 1))

                    res += 1

        return res



        