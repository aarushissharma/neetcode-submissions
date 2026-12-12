class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        
        if len(s) < len(p):
            return []

        remaining = []
        ret = []
        
        for n in range(len(s)-len(p)+1):
            remaining = list(p)
            for c in range(len(p)):
                if s[n+c] not in remaining:
                    break
                remaining.remove(s[n+c])
            if not remaining:
                ret.append(n)
        return ret
    