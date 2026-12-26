class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m, n = len(board), len(board[0])
        wordl = len(word) - 1

        def dfs(i, j, wordi, seen):
            res = False
            if wordi == (wordl):
                return True
            char = word[wordi + 1]

            directions = [(0,1), (1, 0), (0,-1), (-1, 0)]

            for di, dj in directions:
                ni, nj = i + di, j + dj
                if 0 <= ni < m and 0 <= nj < n and (ni, nj) not in seen:
                    if board[ni][nj] == char:
                        seen.add((ni, nj))
                        res = res or dfs(ni, nj, wordi + 1, seen)
                        seen.remove((ni, nj))
            
            return res
        
        res = False
        for i in range(m):
            for j in range(n):
                if board[i][j] == word[0]:
                    res = res or dfs(i, j, 0, set([(i, j)]))
        
        return res