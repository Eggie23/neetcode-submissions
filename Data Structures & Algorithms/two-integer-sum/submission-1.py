class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        indices = {}

        for i, n in enumerate(nums):
            indices[n] = i

        for i, n in enumerate(indices):
            diff = target - n
            if diff not in indices or indices[diff] == i:
                pass
            else:
                return [i, indices[diff]]
                
    