class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq={}
        for i in range(len(bulbs)):
            freq[bulbs[i]]=freq.get(bulbs[i],0)+1
        res=[]
        for key,val in freq.items():
            if val%2!=0:
                res.append(key)
        
        res.sort()
        return res
