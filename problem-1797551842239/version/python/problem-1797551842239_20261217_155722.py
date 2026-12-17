# Last updated: 12/17/2026, 3:57:22 PM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def closestValue(self, root: TreeNode | None, target: float) -> int:
        if not root:
            return inf
        if target < root.val:
            nxt = self.closestValue(root.left, target)
        else:
            nxt = self.closestValue(root.right, target)
        if abs(nxt - target) == abs(root.val - target):
            return min(nxt, root.val)
        elif abs(nxt - target) < abs(root.val - target):
            return nxt
        return root.val