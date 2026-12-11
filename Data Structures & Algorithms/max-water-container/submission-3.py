class Solution:
    def maxArea(self, heights: List[int]) -> int:
        highest = 0
        # 2 pointers, one at each end
        l, r = 0, len(heights)-1
        area, highest = 0, 0
        while l <= r:
            area = int((r-l) * min(heights[r], heights[l]))
            highest = max(highest, area)
            # moving the 2 pointer:
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return highest