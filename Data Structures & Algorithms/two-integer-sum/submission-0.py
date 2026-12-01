class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_dict = {}

        for i, num in enumerate(nums):
            if target - num in nums_dict.keys():
                return [nums_dict[target - num], i]
            else:
                nums_dict[num] = i