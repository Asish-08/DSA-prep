# Last updated: 12/8/2026, 9:41:00 AM
1class Solution:
2    def calculate(self, s: str) -> int:
3        stack=[]
4        num=0
5        sign="+"
6
7        for i in range(len(s)):
8            c=s[i]
9
10            if c.isdigit():
11                num=num*10+int(c)
12
13            if (not c.isdigit() and c!=' ') or i==len(s)-1:
14                if sign =='+':
15                    stack.append(num)
16                elif sign=='-':
17                    stack.append(-num)
18                elif sign=='*':
19                    top=stack.pop()
20                    stack.append(top*num)
21                elif sign=='/':
22                    top=stack.pop()
23                    stack.append(int(top/num))
24                sign=c
25                num=0
26        return sum(stack)