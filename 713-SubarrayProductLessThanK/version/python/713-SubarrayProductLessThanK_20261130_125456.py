# Last updated: 11/30/2026, 12:54:56 PM
1class Solution:
2    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
3        if k<=1:
4            return 0
5        totalCount=0
6        product=1
7        left=0
8
9        for right,num in enumerate(nums):
10            product*=num
11            while product>=k:
12                product=product//nums[left]
13                left+=1
14
15            totalCount=totalCount+(right-left+1)
16        return totalCount
17
18