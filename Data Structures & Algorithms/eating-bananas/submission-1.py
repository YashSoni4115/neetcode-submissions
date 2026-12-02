from math import ceil

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)

        while l <= r:
            k = l + ((r - l) // 2)

            count = 0

            for pile in piles:
                count += ceil(pile/k)
            
            if count <= h:
                result = k
                r = k - 1

            else:
                l = k + 1
        
        return result