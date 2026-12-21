class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        
        l, r = 0, n-1

        while l < r:
            m = l + (r - l)//2

            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m
        
        pivot = l

        def binsearch(l, r):
            while l <= r:
                m = l + (r - l) // 2

                if nums[m] == target:
                    return m
                elif nums[m] < target:
                    l = m + 1
                else:
                    r = m - 1
            
            return -1
        
        res = binsearch(0, pivot - 1)

        if res != -1:
            return res
        
        return binsearch(pivot, n-1)