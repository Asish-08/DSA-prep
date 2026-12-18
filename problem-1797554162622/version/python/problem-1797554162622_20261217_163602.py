# Last updated: 12/17/2026, 4:36:02 PM
1class Solution:
2    def isPerfectSquare(self, num: int) -> bool:
3        if num==1:
4            return True
5        left,right=2,num//2
6        while left<=right:
7            mid=(left+right)//2
8
9            if mid*mid > num:
10                right=mid-1
11            elif mid*mid <num:
12                left=mid+1
13            else:
14                return True
15        return False