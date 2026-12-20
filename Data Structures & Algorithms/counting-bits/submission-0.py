class Solution:
    def countBits(self, n: int) -> List[int]:
        ans = []
        for i in range(n + 1):
            res = 0
            num = i
            while num > 0:
                if num & 1:
                    res += 1
                num = num >> 1
            ans.append(res)
        return ans
        