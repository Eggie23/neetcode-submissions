class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = 1000000000
        prev = 0
        time = 0

        while left <= right:
            mid = (left + right) // 2
            time = 0
            for pile in piles:
                time += math.ceil(pile / mid)
            if time > h:
                left = mid + 1
            else:
                prev = mid
                right = mid - 1

        return prev