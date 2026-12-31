class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        running = 0
        accum = {0:1}
        res = 0

        for num in nums:
            running += num

            res += accum.get(running - k, 0)
            accum[running] = accum.get(running, 0) + 1

        return res

