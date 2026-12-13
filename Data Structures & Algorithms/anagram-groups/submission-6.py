class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # hashmap of array chars: words with matching arrays

        matches = {}
        for s in strs:
            lets = [0] * (26)
            
            for c in range(len(s)):
                lets[ord(s[c]) - ord("a")] += 1
            if str(lets) not in matches:
                matches[str(lets)] = []
            matches[str(lets)].append(s)
        return list(matches.values())