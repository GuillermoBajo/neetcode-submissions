class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right, maxSpace = 0, len(heights)-1, 0
        while left < right:
            distance = right - left
            currSpace = distance * min(heights[left], heights[right])
            if currSpace > maxSpace:
                maxSpace = currSpace
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        return maxSpace
