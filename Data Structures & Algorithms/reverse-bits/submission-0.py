class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        counter = 0
        while n > 0:
            bit = n & 1
            res = res | (bit << (31 - counter))
            n = n >> 1
            counter += 1
        return res
        