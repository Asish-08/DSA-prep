# Last updated: 12/21/2026, 5:43:10 PM
1class Solution:
2    def arrangeCoins(self, n: int) -> int:
3        left,right=1,n
4
5        while left<=right:
6            mid=(left+right)//2
7
8            coins=(mid+1)*mid//2
9
10            if coins==n:
11                return mid
12            elif coins <n:
13                left=mid+1
14            else:
15                right=mid-1
16        return right