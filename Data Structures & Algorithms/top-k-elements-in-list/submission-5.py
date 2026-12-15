class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for number in nums:
            counts[number] = 1 + counts.get(number, 0)

        sortedCounts = sorted(counts.items(), key=lambda p : p[1], reverse=True)
        return [key for key, value in sortedCounts][:k]

