class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict_counts = {}
        list_counts = [[] for _ in range(len(nums) + 1)]

        for num in nums:
            dict_counts[num] = dict_counts.get(num, 0) + 1

        for key, value in dict_counts.items():
            list_counts[value].append(key)

        result = []
        for i in range(len(list_counts) - 1, 0, -1):
            for el in list_counts[i]:
                result.append(el)
            if len(result) == k:
                return result
            

        
