class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums = sorted(nums)
        print(nums)
        seq, longest = 1, 1
        for n in range(len(nums)-1):
            if nums[n+1] == nums[n] + 1:
                seq += 1
            elif nums[n] != nums[n+1]:
                seq = 1
            longest = max(longest, seq)
        return longest
