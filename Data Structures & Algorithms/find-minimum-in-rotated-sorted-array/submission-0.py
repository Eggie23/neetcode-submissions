class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        smallest = float('inf')
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] > nums[len(nums) - 1]:
                left = mid + 1
                smallest = min(smallest, nums[len(nums) - 1])
            else:
                right = mid - 1
                smallest = min(smallest, nums[mid])
                
        
        return smallest
            
        
                
            