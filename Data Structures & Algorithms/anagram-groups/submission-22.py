class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # keep a list of size 26 as the hash table key
        count = defaultdict(list)
        for string in strs:
            freq = [0] * 26
            for ch in string:
                freq[ord(ch) - ord('a')] += 1
            count[tuple(freq)].append(string)
        return list(count.values())