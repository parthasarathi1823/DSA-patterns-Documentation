class Solution:
    def xorOperation(self, n: int, start: int) -> int:
        ans = start
        for i in range(1,n):
            ele = start + 2*i
            ans^=ele

        return ans