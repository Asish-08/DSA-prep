# Last updated: 12/21/2026, 5:39:38 PM
1class Solution:
2    def arrangeCoins(self, n: int) -> int:
3        dum_n=1
4
5        while dum_n*(dum_n+1)//2 <=n:
6            dum_n+=1
7        return dum_n-1
8