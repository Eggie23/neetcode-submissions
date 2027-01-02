class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        last_column = []

        for row in matrix:
            last_column.append(row[-1])
        
        left = 0
        right = len(last_column) - 1

        #Binary search on last column
        while left <= right:
            mid = (left + right) // 2
            if last_column[mid] > target:
                right = mid - 1
            if last_column[mid] < target:
                left = mid + 1
            if last_column[mid] == target:
                return True
        
        if left > len(last_column) - 1:
            return False

        selected_row = matrix[left]

        left2 = 0
        right2 = len(selected_row) - 1

        while left2 <= right2:
            mid2 = (left2 + right2) // 2
            if selected_row[mid2] > target:
                right2 = mid2 - 1
            if selected_row[mid2] < target:
                left2 = mid2 + 1
            if selected_row[mid2] == target:
                return True
        
        return False