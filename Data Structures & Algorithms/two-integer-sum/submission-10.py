class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        for i in range(len(nums)):
            for j in range(len(nums)):
                if i != j:
                    if nums[i] + nums[j] == target:
                        if i < j:
                            return [i, j]
                        else:
                            return [j,i]
        """
        missingVal = {}
        for i in range(len(nums)):
            neededVal = target - nums[i]
            if neededVal in missingVal:
                if missingVal[neededVal] < i:
                    return [missingVal[neededVal], i]
                else:
                    return [i, missingVal[neededVal]]
            elif nums[i] in missingVal:
                if i < missingVal[nums[i]]:
                    return [i, missingVal[nums[i]]]
                else:
                    return [missingVal[nums[i]], i]

            else:
                missingVal[neededVal] = i

    
                
            
        
            
        