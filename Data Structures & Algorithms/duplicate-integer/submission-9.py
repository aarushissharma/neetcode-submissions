class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        times = {}

        for n in range(len(nums)):
            times[nums[n]] = times.get(nums[n], 0) + 1
            if times[nums[n]] > 1:
                return True
        return False