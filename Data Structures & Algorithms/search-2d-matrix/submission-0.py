class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        rows = len(matrix)
        cols = len(matrix[0])
        start = 0
        end = (rows * cols) - 1

        while start <= end :

            mid = start + (end - start)//2
            row = mid//cols
            col = mid%cols

            if matrix[row][col] < target:
                start = mid + 1
            elif matrix[row][col] > target:
                end = mid -1
            else:
                return True
        return False
