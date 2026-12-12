class Solution:
    # O(n) time, O(1)
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights)-1
        max_water = 0
        while left<right:
            width = right-left
            height = min(heights[left], heights[right])
            water = height*width
            max_water = max(max_water, water)
            if heights[left]>heights[right]:
                right -= 1
            else:
                left += 1
        return max_water