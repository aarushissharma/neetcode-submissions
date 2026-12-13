class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        highest = 0
        n = 0
        count = 0
        numSet = set(nums)
        while n < len(nums):
            count = 1
            if nums[n]-1 not in numSet:
                this = nums[n]+1
                while this in numSet:
                    count += 1
                    this += 1
            n += 1
            highest = max(highest, count)
        return highest
            