class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)

        result = []

        for i in range(n):
            j, k = i+1, n-1
            while j < k:
                s = nums[i] + nums[j] + nums[k]

                if s == 0:
                    if [nums[i], nums[j], nums[k]] not in result:
                        result.append([nums[i], nums[j], nums[k]])
                    k -= 1
                    j += 1
                
                if s > 0:
                    k -= 1
                
                if s < 0:
                    j += 1
        
        return result