class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [] # (temp, i)
        res = [0] * len(temperatures)
        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                nt, ni = stack.pop()
                res[ni] = i - ni
                
            stack.append((t, i))
        return res
