class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total = 1
        zeroes = []
        for i in range(len(nums)):
            if nums[i] == 0:
                if len(zeroes) == 1:
                    return [0 for num in nums]
                else:
                    zeroes.append(i)
            else:
                total *= nums[i]
        
        result = []
        for i in range(len(nums)):
            if len(zeroes) >= 1:
                if nums[i] == 0:
                    result.append(total)
                else:
                    result.append(0)
            else:   
                result.append(int(total / nums[i]))

        return result