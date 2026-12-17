class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = {}
        for num in nums:
            result[num] = result.get(num,0) + 1
        return sorted(result, key=result.get, reverse=True)[:k]