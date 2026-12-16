class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums = sorted(nums)

        for i in range(len(nums)):
            # Regla 1: mismo ancla que el anterior, ya está cubierto
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left, right = i + 1, len(nums) - 1
            target = -nums[i]

            while left < right:
                curr = nums[left] + nums[right]
                if curr == target:
                    res.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    # Regla 2: no repetir el mismo valor en left
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                elif curr < target:
                    left += 1
                else:
                    right -= 1

        return res