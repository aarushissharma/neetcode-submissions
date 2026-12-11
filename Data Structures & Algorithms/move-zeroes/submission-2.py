class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        r, l = 0, 0
        while r <= len(nums)-1:
            if nums[r] != 0:
                nums[l], nums[r] = nums[r], nums[l]
                r = l
                l += 1
            r += 1
        return nums


        