class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mp={}
        for old,new in mappings:
            mp.setdefault(old,set()).add(new)

        def check(i):
            for j in range(1,len(sub)):
                if s[i+j]!=sub[j] and s[i+j] not in mp.get(sub[j],set()):
                    return False
            return True

        for i in range(len(s)):
            if i> len(s)-len(sub):
                break
            if s[i]==sub[0] or s[i] in mp.get(sub[0],set()):
                if check(i):
                    return True
        
        return False
