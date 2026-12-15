class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            if nums[i] in seen:
                #if seen.value < i:
                #return [seen.value, i]
                return [seen[nums[i]], i]
            
            needs = target - nums[i]
            seen[needs] = i
            #(4, 1)

