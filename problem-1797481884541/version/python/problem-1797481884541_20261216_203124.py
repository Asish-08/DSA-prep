# Last updated: 12/16/2026, 8:31:24 PM
1class Solution:
2    def binary_search(self,matrix,target,start,vertical):
3        lo=start
4        hi=len(matrix[0])-1 if vertical else len(matrix)-1
5        while lo<=hi:
6            mid=(lo+hi)//2
7            if vertical:
8                if matrix[start][mid]<target:
9                    lo=mid+1
10                elif matrix[start][mid]>target:
11                    hi=mid-1
12                else:
13                    return True
14            else:
15                if matrix[mid][start]<target:
16                    lo=mid+1
17                elif matrix[mid][start]>target:
18                    hi=mid-1
19                else:
20                    return True
21        return False
22    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
23        if not matrix:
24            return False
25        
26        for i in range(min(len(matrix),len(matrix[0]))):
27            vertical_found=self.binary_search(matrix,target,i,True)
28            horizontal_found=self.binary_search(matrix,target,i,False)
29            if vertical_found or horizontal_found:
30                return True
31        return False
32        