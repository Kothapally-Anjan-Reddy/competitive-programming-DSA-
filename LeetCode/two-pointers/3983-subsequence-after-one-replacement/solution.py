class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        if len(s)>len(t):
            return False
        
        prefix=[-1]* len(s)
        suffix=[-1]* len(s)
        j=0
        for i in range(len(s)):
            while j<len(t):
                if s[i]==t[j]:
                    prefix[i]=j
                    j+=1
                    break
                j+=1
        if prefix[-1]!=-1: return True

        j=len(t)-1
        for i in range(len(s)-1,-1,-1):
            while j>=0:
                if s[i]==t[j]:
                    suffix[i]=j
                    j-=1
                    break
                j-=1
        if suffix[0]!=-1: return True


        for i in range(len(s)):
            left= -1 if i==0 else prefix[i-1]
            right= len(t) if i==len(s)-1 else suffix[i+1]
            if (i==0 or left!=-1) and (i==len(s)-1 or right!=-1) and (right-left>1):
                return True
        
        return False
