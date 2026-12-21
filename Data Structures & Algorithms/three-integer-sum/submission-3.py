class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i in range(len(nums)):
            anchor = i
            if i > 0:
                if nums[anchor] == nums[anchor-1]:
                    continue
            left = i+1
            right = len(nums) - 1
            target = -nums[anchor]

            while left < right:
                if nums[left] + nums[right] > target:
                    right -= 1
                elif nums[left] + nums[right] < target:
                    left += 1
                elif nums[left] + nums[right] == target:
                    res.append([nums[anchor], nums[left], nums[right]])
                    left += 1
                    while nums[left] == nums[left-1] and left < right:
                        left += 1
                    right -= 1
                    while nums[right] == nums[right+1] and left < right:
                        right -= 1
        return res



            


        