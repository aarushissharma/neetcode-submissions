class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        minSize = len(nums)
        r, l = 0, 0
        gotit = False

        while r < len(nums):
            target -= nums[r]
            while target <= 0 and l<=r:
                gotit = True
                minSize = min(minSize, r-l+1)
                target += nums[l]
                l += 1
            else:
                r += 1
        if not gotit:
            return 0
        return minSize





        