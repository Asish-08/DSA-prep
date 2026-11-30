# Last updated: 11/30/2026, 1:54:03 PM
1class Solution:
2    def minOperations(self, nums: list[int], x: int) -> int:
3        mini=inf
4        left=0
5        n=len(nums)
6        current=sum(nums)
7
8        for right in range(n):
9            current-=nums[right]
10            while current<x and left<=right:
11                current+=nums[left]
12                left+=1
13            
14            if current==x:
15                mini=min(mini,(n-1-right)+left)
16        return mini if mini!=inf else -1
17