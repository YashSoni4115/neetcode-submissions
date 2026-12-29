class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        curr = ["." * n for _ in range(n)]
        
        def safe(r, c):
            if any(curr[i][c] == 'Q' for i in range(r)):
                return False
            if any(curr[r - i][c - i] == 'Q' for i in range(1, min(r, c) + 1)):
                return False
            if any(curr[r - i][c + i] == 'Q' for i in range(1, min(r, n - 1 - c) + 1)):
                return False
            return True
        
        def dfs(r, count):
            if count == n:
                res.append(curr[:])
            if r == n:
                return

            for c in range(n):
                if safe(r, c):
                    curr[r] = '.' * c + 'Q' + '.' * (n - c - 1)
                    dfs(r+1, count+1)
                    curr[r] = '.' * n
            
        dfs(0, 0)
        return res