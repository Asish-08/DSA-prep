# Last updated: 12/17/2026, 4:59:45 PM
1class Solution:
2    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
3        n=len(matrix)
4        left,right=matrix[0][0],matrix[n-1][n-1]
5
6        while left < right:
7            mid=(left+right)//2
8            count=0
9
10            row,col=n-1,0
11
12            while row>=0 and col<n:
13                if matrix[row][col]<=mid:
14                    count+=(row+1)
15                    col+=1
16                else:
17                    row-=1
18            
19            if count<k:
20                left=mid+1
21            else:
22                right=mid
23        return left
24                    