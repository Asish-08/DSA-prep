# Last updated: 12/7/2026, 1:26:56 PM
1class Solution:
2    def resultingString(self, s: str) -> str:
3        stack=[]
4        for c in s:
5            if stack and ( abs(ord(stack[-1])-ord(c)) ==1 or abs(ord(stack[-1])-ord(c)) ==25):
6                stack.pop()
7            else:
8                stack.append(c)
9        return "".join(stack)