class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSub = nums[0]
        p, s = 1, 0
        soFar = nums[0]
        while p < len(nums):
            if soFar < 0 and nums[p] > soFar:
                maxSub = nums[p]
                soFar = nums[p]
            else: 
                soFar += nums[p]
            if soFar > maxSub:
                maxSub = soFar
            p+=1
        return maxSub
            
