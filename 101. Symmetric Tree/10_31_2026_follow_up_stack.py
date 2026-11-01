# submission: https://leetcode.com/problems/symmetric-tree/submissions/2186596987/
# runtime: 0 ms (beats 100.00%), memory: 19.17 MB (94.34 MB)
# 10 min
# iterative approach with a stack (DFS)

# TC: O(n), where n is the number of nodes
# SC: O(n)


# i first implemented recursively (10_31_2026.py), then coded up below. used a recursive method's code as a blueprint.


# cf.) submissoin for using BFS (with a queue) by mirrored node pairs: https://leetcode.com/problems/symmetric-tree/submissions/2186597427/. from the code below, we can simply change stack to queue, and use popleft() method instead of pop().


from collections import deque


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        stack = deque([(root.left, root.right)])

        while stack:
            r1, r2 = stack.pop()
            if r1 is None and r2 is None:
                continue
                
            if r1 is None or r2 is None:
                return False
            
            if r1.val != r2.val:
                return False
            
            stack.append((r1.left, r2.right))
            stack.append((r1.right, r2.left))
        
        return True
