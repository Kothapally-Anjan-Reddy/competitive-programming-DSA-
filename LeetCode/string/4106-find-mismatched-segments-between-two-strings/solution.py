class Solution:
    def findMismatchedSegments(self, s1: str, s2: str) -> list[list[str]]:
        result=[]
        m1,m2="",""
        for i in range(len(s1)):
            if s1[i]!=s2[i]:
                m1+=s1[i]
                m2+=s2[i]
            else:
                if len(m1)>0:
                    result.append([m1,m2])
                    m1,m2="",""
        if s1[-1]!=s2[-1]:
            result.append([m1,m2])

        return result
