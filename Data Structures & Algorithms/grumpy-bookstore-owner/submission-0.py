class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        # start with the starting values with no edits!
        # go through the amt of time the owner can be not grumpy consecutively
        # if it's alr the highest, leave it
        # if not, iterate
        stot = 0
        for g in range(len(grumpy)):
            if grumpy[g] == 0:
                stot += customers[g]
        if sum(grumpy) == 0 or minutes == 0:
            return stot
        #starting total
        

        highest, curr = 0, 0
        # r-l+1 = minutes
        # keep track of what's happening consecutively 
        l = 0
        for r in range(len(grumpy)):
            if grumpy[r]:
                curr += customers[r]

            if r - l + 1 > minutes:
                if grumpy[l]:
                    curr -= customers[l]
                l += 1
            highest = max(highest, curr)
        return stot + highest 
