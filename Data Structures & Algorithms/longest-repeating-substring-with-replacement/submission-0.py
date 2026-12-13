class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # find what the max amt of letters are in the string
        # window can be the max # + k
        # increase the window ad it continues and then see if its valid

        l, r = 0, 0
        high, curr = 0, 0
        pres = [0] * 26

        while r < len(s):
            pres[ord(s[r]) - ord("A")] += 1
            if (r-l+1) - max(pres) > k:
                pres[ord(s[l])- ord("A")] -= 1
                l += 1
                curr = r - l + 1
            else:
                curr = r - l + 1
            high = max(curr, high)
            r += 1

        return high