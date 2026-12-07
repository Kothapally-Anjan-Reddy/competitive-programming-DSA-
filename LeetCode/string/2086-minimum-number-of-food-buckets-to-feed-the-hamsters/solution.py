class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n=len(hamsters)
        food=0
        hamsters=list(hamsters)

        def check(i):
            if i>0 and hamsters[i-1]=='D':
                return True
            if i<n-1 and hamsters[i+1]=='D':
                return True
            return False
        
        def keep(i):
            if i<n-1 and hamsters[i+1]=='.':
                hamsters[i+1]='D'
                return True
            elif i>0 and hamsters[i-1]=='.':
                hamsters[i-1]='D'
                return True
            return False

        for i in range(n):
            if hamsters[i]=='H' and not check(i):
                food+=1
                if not keep(i):
                    return -1

        return food
