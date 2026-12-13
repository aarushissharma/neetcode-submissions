class Solution:
    def decodeString(self, s: str) -> str:
        # once you hit the outter bracket, that means you're able to solve the inner part of the stack
        # stack: 2a3b - INNER HIT
        # then it's bbb
        # ANOTHER INNER HIT
        # then it's 2(abbb)
        # then it's abbbabbbc
        stack = []
        number = 0
        ret = ""
        add = ""
        for i, c in enumerate(s):
            if c != "]":
                stack.append(c)
            else:
                substr = ""
                while stack[-1] != "[":
                    substr = stack.pop() + substr
                stack.pop()
                k = ""
                while stack and stack[-1].isdigit():
                    k = stack.pop() + k
                stack.append(int(k) * substr)
        return "".join(stack)
#then go through the stack BACKWARDS and keep track of everything that needs to be counted as a repeat
# but how do i do this in an optimized way?
    # when the # = 0, that means we are done with the decoded part and we can add it that many times to the string

            

                 
            