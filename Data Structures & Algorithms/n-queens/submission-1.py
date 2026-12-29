class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        curr = ["." * n for _ in range(n)]

        col = set()
        diag = set()
        ant_diag = set()
        
        def dfs(r, count):
            if count == n:
                res.append(curr[:])
            if r == n:
                return

            for c in range(n):
                if c in col or (r-c) in diag or (r+c) in ant_diag:
                    continue
                col.add(c)
                diag.add(r-c)
                ant_diag.add(r+c)
                curr[r] = '.' * c + 'Q' + '.' * (n - c - 1)
                dfs(r+1, count+1)
                curr[r] = '.' * n
                col.remove(c)
                diag.remove(r-c)
                ant_diag.remove(r+c)
            
        dfs(0, 0)
        return res