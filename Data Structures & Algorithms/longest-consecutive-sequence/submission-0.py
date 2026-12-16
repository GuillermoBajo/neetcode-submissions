class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set()
        for num in nums:
            seen.add(num)
        
        maxCount = 0
        for num in seen:
            currCount = 0
            if num-1 not in seen:
                currCount += 1
                while num+1 in seen:
                    currCount += 1
                    num += 1
                if currCount > maxCount:
                    maxCount = currCount
        return maxCount



            