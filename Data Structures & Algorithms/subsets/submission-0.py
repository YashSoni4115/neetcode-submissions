class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return [[]]
        
        curr = nums[0]
        prev = self.subsets(nums[1:])
        added = [subset + [curr] for subset in prev]
        return prev + added