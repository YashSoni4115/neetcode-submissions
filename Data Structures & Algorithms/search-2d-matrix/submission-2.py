class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top, bottom = 0, len(matrix) - 1

        while bottom >= top:
            mid = (top + bottom) // 2

            if matrix[mid][0] > target:
                bottom = mid - 1
            elif matrix[mid][-1] < target:
                top = mid + 1
            else:
                break
        
        row = matrix[mid]

        print(row)

        l, r = 0, len(row) - 1

        while l <= r:
            mid = l + ((r - l) // 2)

            if row[mid] < target:
                l = mid + 1
            elif row[mid] > target:
                r = mid - 1
            else:
                return True
        
        return False
