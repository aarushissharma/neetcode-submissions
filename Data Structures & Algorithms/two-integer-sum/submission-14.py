class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        finds = {} #needed: index
        for i, n in enumerate(nums):
            if n in finds:
                return[finds[n], i]
            finds[target - n] = i
        print(finds)
            