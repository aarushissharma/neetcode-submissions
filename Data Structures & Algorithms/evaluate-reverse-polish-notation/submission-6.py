class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # make a diff list for the operations and a diff one for the numbers then do the operations in order 
        nums = []
        opps = []
        eq = 0

        for t in tokens:
            if t == "+":
                nums[-2] = nums[-2] + nums[-1]
                nums.pop()
            elif t == "-":
                nums[-2] = nums[-2] - nums[-1]
                nums.pop()
            elif t == "*":
                nums[-2] = nums[-2] * nums[-1]
                nums.pop()
            elif t == "/":
                nums[-2] = int(nums[-2] / nums[-1])
                nums.pop()
            else:
                nums.append(int(t))

        return nums[-1]