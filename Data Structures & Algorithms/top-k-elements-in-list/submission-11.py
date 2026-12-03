class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # init a list of list of size len(nums)
        arr = [[] for _ in range(len(nums) + 1)]
        freq = Counter(nums)
        for key, v in freq.items():
            arr[v].append(key)
        res = []
        for i in range(len(arr) - 1, -1, -1):
            for el in arr[i]:
                res.append(el)
                if len(res) == k:
                    return res
        