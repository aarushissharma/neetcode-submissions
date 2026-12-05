class Solution:
    def myPow(self, x: float, n: int) -> float:
        def helper(x, n):
            if x == 0:
                return 0
            if x == 1:
                return 1
            if n == 0:
                return 1
            # n = 2; n =2
            # n //2; n =2
            # if its an odd # then mult one more time
            res = helper(x, n//2)
            res = res * res
            if n % 2:
                return x * res
            return res

        res = helper(x, abs(n))
        if n > 0:
            return res
        else:
            return 1/res