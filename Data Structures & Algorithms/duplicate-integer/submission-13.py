class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        counts = {}
        for number in nums:
            counts[number] = counts.get(number, 0) + 1
            if counts[number] > 1:
                return True
        return False