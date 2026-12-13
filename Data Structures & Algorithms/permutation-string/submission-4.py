class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1arr = [0] * 26
        s2arr = [0] * 26 

        for s in range(len(s1)):
            s1arr[ord(s1[s]) - ord("a")] += 1
            s2arr[ord(s2[s]) - ord("a")] += 1
        
        if s2arr == s1arr:
            return True
        
        for c in range(len(s1), len(s2)):
            s2arr[ord(s2[c]) - ord("a")] += 1
            s2arr[ord(s2[c - len(s1)]) - ord("a")] -= 1

            if s2arr == s1arr:
                return True
        return False
