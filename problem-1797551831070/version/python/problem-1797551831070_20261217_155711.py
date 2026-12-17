# Last updated: 12/17/2026, 3:57:11 PM
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def closestValue(self, root: TreeNode | None, target: float) -> int:
9        closest=root.val
10
11        while root:
12            if (abs(closest-target),closest) > (abs(root.val-target),root.val):
13                closest=root.val
14            if root.val > target:
15                root=root.left
16            elif root.val < target:
17                root=root.right
18            else:
19                return root.val
20        return closest