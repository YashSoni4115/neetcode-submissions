class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        difference = {}

        for i, num in enumerate(nums):
            if (target - num) in difference.keys():
                return [difference[(target - num)], i]
            else:
                difference[num] = i
        