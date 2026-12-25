class Solution:
    def combinationSum(self, nums: List[int], target: int, curr = []) -> List[List[int]]:
        res = []

        def dfs(start, target, curr):
            if target == 0:
                res.append(curr)
                return

            for i in range(start, len(nums)):
                if nums[i] <= target:
                    dfs(i, target - nums[i], curr + [nums[i]])

        dfs(0, target, [])
        return res