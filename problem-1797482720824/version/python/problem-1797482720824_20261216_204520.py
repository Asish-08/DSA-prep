# Last updated: 12/16/2026, 8:45:20 PM
1class Solution:
2    def threeSumSmaller(self, nums: list[int], target: int) -> int:
3        nums.sort()
4        count=0
5
6        for i in range(len(nums)-2):
7            l,r=i+1,len(nums)-1
8
9            while l<r:
10                total=nums[i]+nums[l]+nums[r]
11
12                if total<target:
13                    count+=(r-l)
14                    l+=1
15                else:
16                    r-=1
17        return count
18
19