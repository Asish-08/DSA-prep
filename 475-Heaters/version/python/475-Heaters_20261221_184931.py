# Last updated: 12/21/2026, 6:49:31 PM
1class Solution:
2    def findRadius(self, houses: list[int], heaters: list[int]) -> int:
3        houses.sort()
4        heaters.sort()
5
6        j,radius=0,0
7
8        for house in houses:
9            while j< len(heaters)-1 and heaters[j+1]<=house:
10                j+=1
11        
12            left=abs(house-heaters[j])
13
14            if j<len(heaters)-1:
15                right = abs(house - heaters[j + 1])
16                left = min(left, right)
17
18            radius = max(radius, left)
19
20        return radius