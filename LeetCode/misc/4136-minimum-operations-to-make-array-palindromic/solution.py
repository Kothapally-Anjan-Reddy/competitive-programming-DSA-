class DSU:
    def __init__(self):
        self.parent={}
        self.size={}
    
    def find(self,x):
        if x not in self.parent:
            self.parent[x]=x
            self.size[x]=1
        
        if self.parent[x]!=x:
            self.parent[x]=self.find(self.parent[x])
        
        return self.parent[x]
    
    def union(self,a,b):
        root_a=self.find(a)
        root_b=self.find(b)

        if root_a==root_b: return

        if self.size[root_a]<self.size[root_b]:
            root_a,root_b=root_b,root_a
        
        self.parent[root_b]=root_a
        self.size[root_a]+=self.size[root_b]
    
    def connected(self,a,b):
        return self.find(a)==self.find(b)

class Solution:
    def minOperations(self, nums: list[int]) -> int:
        obj=DSU()
        steps=0
        n=len(nums)
        l,r=0,n-1

        while l<r:
            a=nums[l]
            b=nums[r]
            if not obj.connected(a,b):
                obj.union(a,b)
                steps+=1
            l+=1
            r-=1
        
        return steps
