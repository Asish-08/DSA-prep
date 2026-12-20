# Last updated: 12/20/2026, 3:51:56 PM
1class Solution:
2    def findBuildings(self, heights: list[int]) -> list[int]:
3        stack=[]
4        n=len(heights)
5        answer=[]
6
7        for curr in reversed(range(n)):
8            while stack and heights[stack[-1]] < heights[curr]:
9                stack.pop()
10            
11            if not stack:
12                answer.append(curr)
13            
14            stack.append(curr)
15        
16        answer.reverse()
17        return answer