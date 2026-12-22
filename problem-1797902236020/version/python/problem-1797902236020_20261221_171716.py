# Last updated: 12/21/2026, 5:17:16 PM
1class Solution:
2    def findNthDigit(self, n: int) -> int:
3        length=1
4        count=9
5        start=1
6
7        while n > length*count:
8                 #to skip the numbers and find the right range
9            n-=length*count
10            length+=1
11            count*=10
12            start*=10
13        
14        number=start+(n-1)//length
15        idx=(n-1)%length
16
17        return int(str(number)[idx])
18
19
20
21