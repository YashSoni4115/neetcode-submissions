class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        res = 0
        stack = []

        for i, height in enumerate(heights):
            start = i

            while stack and height < stack[-1][1]:
                start, old_h = stack.pop()
                res = max(res, (i - start) * old_h)
            
            stack.append((start, height))

        n = len(heights)
        for start, h in stack:
            res = max(res, (n - start) * h)

        return res