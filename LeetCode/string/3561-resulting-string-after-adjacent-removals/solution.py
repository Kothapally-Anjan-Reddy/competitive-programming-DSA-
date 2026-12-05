class Solution:
    def resultingString(self, s: str) -> str:
        stack=[]
        for chr in s:
            if stack:
                curr=ord(chr)-97
                prev=ord(stack[-1])-97
                if prev==(curr+1)%26 or prev==(curr-1)%26:
                    stack.pop()
                    continue
                
            stack.append(chr)

        return "".join(stack)
