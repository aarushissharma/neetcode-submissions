class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSub, soFar = nums[0], nums[0]
        p = 1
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
            
