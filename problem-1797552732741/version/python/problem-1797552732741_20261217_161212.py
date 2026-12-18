# Last updated: 12/17/2026, 4:12:12 PM
1class HitCounter:
2
3    def __init__(self):
4        self.hits=[]
5
6    def hit(self, timestamp: int) -> None:
7        self.hits.append(timestamp)
8        
9
10    def getHits(self, timestamp: int) -> int:
11        left,right=0,len(self.hits)-1
12        target=timestamp-300
13
14        while left <= right:
15            mid=(left+right)//2
16
17            if self.hits[mid]<=target:
18                left=mid+1
19            else:
20                right=mid-1
21        return len(self.hits)-left
22
23        
24
25
26# Your HitCounter object will be instantiated and called as such:
27# obj = HitCounter()
28# obj.hit(timestamp)
29# param_2 = obj.getHits(timestamp)