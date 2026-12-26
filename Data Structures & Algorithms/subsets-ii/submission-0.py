class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        n = len(nums)

        def dfs(start, curr):
            res.append(curr)

            for i in range(start, n):
                if i > start and nums[i] == nums[i-1]:
                    continue
                else:
                    dfs(i+1, curr + [nums[i]])
        
        dfs(0, [])
        return res