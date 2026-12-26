class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def dfs(open, close, curr):
            if close == n:
                res.append(curr)
            if open > close:
                dfs(open, close + 1, curr + ")")
            if open < n:
                dfs(open + 1, close, curr + "(")
        
        dfs(1, 0, "(")
        return res