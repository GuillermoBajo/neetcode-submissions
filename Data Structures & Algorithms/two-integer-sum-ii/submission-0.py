class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left, right = 0, len(numbers) - 1

        while left < right:
            currAns = numbers[left] + numbers[right]
            if currAns == target:
                return [left + 1, right + 1]
            elif currAns > target:
                right -= 1
            else:
                left +=1
            
        