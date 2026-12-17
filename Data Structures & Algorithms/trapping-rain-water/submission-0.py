class Solution:
    def trap(self, height: List[int]) -> int:

        max_l = [0] * len(height)
        max_r = [0] * len(height)
        curr_max, tot_water = 0, 0
        
        for i in range(len(height)):
            if height[i] > curr_max:
                curr_max = height[i]
            max_l[i] = curr_max

        curr_max = 0
        for i in range(len(height) - 1, -1, -1):
            if height[i] > curr_max:
                curr_max = height[i]
            max_r[i] = curr_max
        
        for i in range(len(height)):
            tot_water += min(max_r[i], max_l[i]) - height[i]
        return tot_water


