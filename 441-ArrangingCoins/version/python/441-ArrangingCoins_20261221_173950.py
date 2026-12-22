# Last updated: 12/21/2026, 5:39:50 PM
class Solution:
    def arrangeCoins(self, n: int) -> int:
        return int((-1 + ((1 + (n * 8)) ** 0.5)) / 2)