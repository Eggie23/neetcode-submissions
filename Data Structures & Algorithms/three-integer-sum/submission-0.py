class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        seen = set()
        unique = []
        for i in range(len(nums)):
            left = i + 1
            right = len(nums) - 1
            while left < right:
                total = nums[left] + nums[right] + nums[i]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                elif total == 0:
                    if (nums[left], nums[right], nums[i]) not in seen:
                        seen.add((nums[left], nums[right], nums[i]))
                        unique.append([nums[left], nums[right], nums[i]])
                    left += 1
                    right -= 1

        return unique
                