from collections import defaultdict

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        d = defaultdict(int)
        for el in nums:
            d[el] += 1
            if d[el] > 1:
                return True
        
        return False


