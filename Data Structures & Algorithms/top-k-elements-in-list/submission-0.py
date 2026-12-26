class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        arr = Counter(nums).most_common(k)
        result = []
        for tup in arr:
            result.append(tup[0])
        return result