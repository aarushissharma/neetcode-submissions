class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        high, curr, s = 0, 0, 0

        while curr < len(nums):
            if nums[curr] == 0:
                s = 0
            else: 
                s += 1 
            high = max(high, s)
            curr += 1
        return high