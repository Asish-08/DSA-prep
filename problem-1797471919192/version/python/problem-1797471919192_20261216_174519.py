# Last updated: 12/16/2026, 5:45:19 PM
1# """
2# This is MountainArray's API interface.
3# You should not implement it, or speculate about its implementation
4# """
5#class MountainArray:
6#    def get(self, index: int) -> int:
7#    def length(self) -> int:
8
9class Solution:
10    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
11        length=mountainArr.length()
12        l,r=1,length-2
13
14        #Finding the peak
15        while l<r:
16            mid=(l+r)//2
17            if mountainArr.get(mid)<mountainArr.get(mid+1):
18                l=mid+1
19            else:
20                r=mid-1
21        peak=l
22        
23        # finding the target in the left order increasing
24        left,right=0,peak
25
26        while left<=right:
27            m=(left+right)//2
28            val=mountainArr.get(m)
29
30            if val < target:
31                left=m+1
32            elif val > target:
33                right=m-1
34            else:
35                return m
36        # finding the target in the right order decreasing
37        left,right=peak+1,length-1
38
39        while left<=right:
40            m=(left+right)//2
41            val=mountainArr.get(m)
42
43            if val < target:
44                right=m-1
45            elif val > target:
46                left=m+1
47            else:
48                return m
49
50        return -1
51
52            
53