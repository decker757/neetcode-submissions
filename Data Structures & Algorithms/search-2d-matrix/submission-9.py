class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS, COLS = len(matrix), len(matrix[0])

        l, r = 0, ROWS - 1

        while l <= r:
            m = (l + r) // 2
            
            if matrix[m][0] <= target <= matrix[m][COLS - 1]:
                left, right = 0, COLS - 1
                while left <= right:
                    mid = (left + right) // 2
                    if matrix[m][mid] == target:
                        return True
                    elif target > matrix[m][mid]:
                        left = mid + 1
                    else:
                        right = mid - 1
                return False
            elif target > matrix[m][0]:
                l = m + 1
            else:
                r = m - 1
        
        return False
