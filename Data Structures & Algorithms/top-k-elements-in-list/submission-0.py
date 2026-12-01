from collections import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for num in nums:
            if num in freq.keys():
                freq[num] += 1
            else:
                freq[num] = 1
            
        count = []

        for num, frequency in freq.items():
            count.append((frequency, num))
        
        count.sort(key = lambda x : -x[0])

        return [x[1] for x in count[:k]]