class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_w = 0
        l = 0
        r = len(heights) - 1
        while l < r:
            length = r - l
            bredth = min(heights[l], heights[r])
            max_w = max(max_w, length * bredth)
            if heights[l] < heights[r]:
                l+= 1
            else:
                r-=1
        return max_w
        