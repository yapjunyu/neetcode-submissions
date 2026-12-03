class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # use a hashmap with tuple of frequency as key, list cannot be key
        hmap = defaultdict(list)
        for i in range(len(strs)):
            freq = [0] * 26
            for ch in strs[i]:
                freq[ord(ch) - ord('a')] += 1
            hmap[tuple(freq)].append(strs[i])
        return list(hmap.values())
