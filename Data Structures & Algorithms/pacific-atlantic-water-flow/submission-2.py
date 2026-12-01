class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        n, m = len(heights), len(heights[0])

        atlantic_seen = set()
        pacific_seen = set()

        def dfs(x, y, seen):
            if (x, y) in seen:
                return
            seen.add((x, y))
            directions = [(0,1), (0,-1), (1,0), (-1,0)]
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx < m and 0 <= ny < n:
                    if heights[ny][nx] >= heights[y][x]:
                        dfs(nx, ny, seen)

        for x in range(m):
            dfs(x, 0, pacific_seen)
            dfs(x, n - 1, atlantic_seen)
        for y in range(n):
            dfs(0, y, pacific_seen)
            dfs(m - 1, y, atlantic_seen)

        ans = []
        for x in range(m):
            for y in range(n):
                if (x, y) in pacific_seen and (x, y) in atlantic_seen:
                    ans.append([y, x])

        return ans