class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        totMul = 1
        result = [0] * len(nums)
        zerosInds = set()
        for i in range(len(nums)):
            if nums[i] != 0:
                totMul *= nums[i]
            else:
                zerosInds.add(i)
        
        for i in range(len(nums)):
            if len(zerosInds) > 0:
                if nums[i] != 0:
                        result[i] = 0
                else: 
                    result[i] = totMul
                if len(zerosInds) > 1:
                    result[i] = 0
            else:
                result[i] = int(totMul / nums[i])
        return result
