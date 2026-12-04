class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        left=0
        n=len(s)
        for right in range(n-1,n-2-(n//2),-1):
            if s[left]==s[right]:
                return left
            left+=1
        return -1
