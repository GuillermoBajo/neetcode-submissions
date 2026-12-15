class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        leftMul = [1] * len(nums)
        rightMul = [1] * len(nums)
        accMulL = accMulR = 1
        res = [0] * len(nums)
        for i in range(1, len(nums)):
            accMulL *= nums[i-1]
            leftMul[i] = accMulL
        
        for j in range(len(nums)-2, -1, -1):
            accMulR *= nums[j+1]
            rightMul[j] = accMulR
        
        for i in range(len(nums)):
            res[i] = leftMul[i] * rightMul[i]
        return res

