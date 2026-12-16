class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = [[] for _ in range(len(nums) + 1)]
        counts = {}
        res = []

        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        
        for key, value in counts.items():
            freqs[value].append(key)


        for i in range(len(nums), -1, -1):
            for elem in freqs[i]:
                if len(res) < k:
                    res.append(elem)
        
        return res

        
        