class Solution:
    def replaceDigits(self, s: str) -> str:
        ans=""
        def shift(c,x):
            return chr(ord(c)+x)

        for i in range(len(s)):
            if i%2!=0:
                ans+=shift(s[i-1],int(s[i]))
            else:
                ans+=s[i]

        return ans
