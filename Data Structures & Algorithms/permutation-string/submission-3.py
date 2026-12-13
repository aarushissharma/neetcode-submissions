class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # fixed sliding window of size s1

        # go through s2 with the size of s1, and within that check if all the chars that are in s1 match that of the subwindow of s2, that means it's a substring
        #maybe by using a fixed sliding winodw & hash maps
        #honestly, we can also do the arrays trick with the size 26 

        # the value that our substring needs to match
        s1arr = [0] * 26
        print(s1arr)
        for s in s1: 
            s1arr[ord(s) - ord("a")] += 1

        # make sure that it abides by the sliding window size
        l, r = 0, len(s1)
        s2arr = [0] * (26)
        while r <= len(s2):
            for c in s2[l:r]:
                s2arr[ord(c) - ord("a")] += 1
            if s2arr == s1arr:
                return True
            s2arr = [0] * (26)
            r += 1
            l += 1
        return False

        

