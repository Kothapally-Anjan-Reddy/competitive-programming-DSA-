class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq={}
        for i in s:
            freq[i]=freq.get(i,0)+1
        freq=sorted(freq.items(),key=lambda x:x[1])
        total=len(freq)
        res=0
        for i in range(total-k):
            res+=freq[i][1]
        return res
