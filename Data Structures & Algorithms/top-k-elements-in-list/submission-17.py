class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        
        return [key for key, value in sorted(counts.items(), key=lambda p: p[1], reverse=True)[:k]]