class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeros = []
        for i,num in enumerate(nums):
            if num == 0: zeros.append(i)

        if len(zeros) > 1:
            return [0] * len(nums)
        elif len(zeros) == 1:
            prod = 1
            for num in nums:
                if num != 0:
                    prod *= num
            result = [0] * len(nums)
            result[zeros[0]] = prod
            return result
        
        prod = 1
        for num in nums:
            prod *= num
        
        result = [prod] * len(nums)

        for i, num in enumerate(nums):
            result[i] /= num
            result[i] = int(result[i])
        
        return result