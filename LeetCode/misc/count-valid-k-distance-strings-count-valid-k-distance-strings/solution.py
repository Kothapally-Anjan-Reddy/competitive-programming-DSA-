class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        prev=-1
        res=1
        MOD=((10**9)+7)

        for i in range(n):
            if i<k:
                res=(res*26)%MOD
            else:
                res=(res*25)%MOD
        return res
