class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def dfs(nums, curr):
            if not nums:
                res.append(curr)
                return
            
            for i, num in enumerate(nums):
                dfs(nums[:i] + nums[i+1:], curr + [num])
        
        dfs(nums, [])
        return res
