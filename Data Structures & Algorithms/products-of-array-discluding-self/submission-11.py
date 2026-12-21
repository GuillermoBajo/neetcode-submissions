class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left, right = 1, 1
        mul_left, mul_right, res = ([1] * len(nums) for _ in range(3))

        for i in range(1, len(nums)):
            left *= nums[i-1]
            mul_left[i] = left
        
        for i in range(len(nums)-2, -1, -1):
            right *= nums[i+1]
            mul_right[i] = right

        for i in range(len(nums)):
            res[i] = mul_left[i] * mul_right[i]

        return res




        