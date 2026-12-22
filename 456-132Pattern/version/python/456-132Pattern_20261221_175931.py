# Last updated: 12/21/2026, 5:59:31 PM
1class Solution:
2    def find132pattern(self, nums: list[int]) -> bool:
3        #monotonic stack
4
5        stack=[]
6        second=float('-inf')
7
8        for i in range(len(nums)-1,-1,-1):
9            if nums[i] < second:
10                return True
11            while stack and stack[-1]<nums[i]:
12                second=stack.pop()
13            stack.append(nums[i])
14        return False