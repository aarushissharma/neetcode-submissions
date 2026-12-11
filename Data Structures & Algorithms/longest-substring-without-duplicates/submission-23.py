class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 1
        first = 0
        c = 1
        if not s:
            return 0
        seen = {s[0]: 0}
        while c < len(s):
            if s[c] in seen:
                old_first = first
                first = seen[s[c]] +1
                for i in range(old_first, first):
                    seen.pop(s[i])
            seen[s[c]] = c
            longest = max(longest, len(seen))
            c += 1
        return longest            