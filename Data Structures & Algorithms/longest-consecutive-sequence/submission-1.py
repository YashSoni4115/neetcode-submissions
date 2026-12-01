class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)

        result = 0

        for num in nums:
            if num-1 in numset:
                continue

            streak, cur = 0, num
            
            while cur in numset:
                streak += 1
                cur += 1
            
            result = max(result, streak)

        return result