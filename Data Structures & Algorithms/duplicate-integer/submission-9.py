from collections import defaultdict

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        d = defaultdict(int)
        for el in nums:
            d[el] += 1
        
        for val, count in d.items():
            if count > 1:
                return True 
        return False


