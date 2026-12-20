class Solution:
    def reverse(self, x: int) -> int:
        res = 0
        sign = -1 if x < 0 else 1
        y = abs(x)
        limit = 2**31 - 1 if sign == 1 else 2**31
        while y:
            frnt = y % 10
            y //= 10
            if res > limit // 10 or (res == limit // 10 and frnt > limit % 10):
                return 0
            res = res * 10 + frnt
        return res * sign


        