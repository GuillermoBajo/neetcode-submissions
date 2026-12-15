class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        totMul = 1
        result = [0] * len(nums)
        contZeros = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                totMul *= nums[i]
            else:
                contZeros += 1
        
        for i in range(len(nums)):
            if contZeros > 0:
                if nums[i] != 0:
                        result[i] = 0
                else: 
                    result[i] = totMul
                if contZeros > 1:
                    result[i] = 0
            else:
                result[i] = int(totMul / nums[i])
        return result
