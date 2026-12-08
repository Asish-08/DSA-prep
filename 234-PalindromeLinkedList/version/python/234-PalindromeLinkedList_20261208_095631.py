# Last updated: 12/8/2026, 9:56:31 AM
1# Definition for singly-linked list.
2# class ListNode:
3#     def __init__(self, val=0, next=None):
4#         self.val = val
5#         self.next = next
6class Solution:
7    def isPalindrome(self, head: ListNode | None) -> bool:
8        n,node=0,head
9        while node:
10            n+=1
11            node=node.next
12        
13        stack=[]
14        node=head
15
16        for _ in range(n//2):
17            stack.append(node.val)
18            node=node.next
19
20        if n%2:
21            node=node.next
22        
23        while node:
24            if node.val != stack.pop():
25                return False
26            node=node.next
27        return True