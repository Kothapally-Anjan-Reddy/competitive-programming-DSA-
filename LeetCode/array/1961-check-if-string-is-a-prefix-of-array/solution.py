class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        t=""
        p=0
        while len(t)<len(s):
            if p==len(words):
                return False
            t+=words[p]
            p+=1
        return t==s
