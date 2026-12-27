class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        # -4, -1, -1, 0, 1, 2
        res = []
        for i in range(len(nums)):
            target = -nums[i]
            if i >= 1 and nums[i] == nums[i-1]:
                continue
            left = i + 1
            right = len(nums) - 1

            while left < right:
                if nums[left] + nums[right] < target and left < right:
                    left += 1
                elif nums[left] + nums[right] > target and left < right: 
                    right -= 1
                elif nums[left] + nums[right] == target and left < right:
                    res.append([-target, nums[left], nums[right]])
                    left += 1
                    while nums[left] == nums[left-1] and left < right:
                        left += 1

        return res

                



                
        