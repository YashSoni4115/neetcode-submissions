class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()

        def dfs(start, subtarg, curr):
            if subtarg == 0:
                res.append(curr)
                return
            
            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i-1]:
                    continue
                
                num = candidates[i]
                if num > subtarg:
                    break
                dfs(i+1, subtarg-num, curr + [num])
        
        dfs(0, target, [])
        return res