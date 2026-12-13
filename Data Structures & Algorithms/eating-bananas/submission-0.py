class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        hours = len(piles)
        # FORMULA  
        # at the very least, it will take the len of piles 
        # upper bound of k is max size of piles 

        kupper = max(piles)
        klower = 1
        res = klower

        # go through all the possible vals of k and then see what the min is
        while klower <= kupper:
            mid = (kupper + klower)//2
            totalTime = 0
            for p in piles:
                totalTime += math.ceil(float(p) / mid)
            if totalTime <= h:
                res = mid
                kupper = mid - 1
            else:
                klower = mid + 1
        return res
        