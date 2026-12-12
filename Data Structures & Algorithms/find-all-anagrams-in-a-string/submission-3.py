class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        
        if len(s) < len(p):
            return []

        stack = []
        oldstack = []
        ret = []

        for i in p:
            oldstack.append(i)
            stack.append(i)
        
        for n in range(len(s)-len(p)+1):
            stack = list(p)
            for c in range(len(p)):
                if s[n+c] not in stack:
                    break
                stack.remove(s[n+c])
            if not stack:
                ret.append(n)
        return ret
        # the p has to be a stack.
        # when you see something that's in the stack you pop it.
        # if something is not able to be popped then you have to restart the substring & set the p back to normal
        #  once the entire p is popped consecutively, append the value of s that is ending pos -len(p)