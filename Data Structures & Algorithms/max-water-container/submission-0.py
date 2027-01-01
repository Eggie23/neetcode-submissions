class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        best = 0
        best_pos = [left, right]

        while left < right:
            curr = min(heights[left], heights[right]) * (right - left)
            if curr > best:
                best = curr
                best_pos = [left, right]
            else:
                if heights[left] <= heights[right]:
                    left += 1
                elif heights[left] > heights[right]:
                    right -= 1
        
        return best 
        