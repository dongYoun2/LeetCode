# submission: https://leetcode.com/problems/symmetric-tree/submissions/2186584694/
# runtime: 0 ms (beats 100.00%), memory: 19.27 MB (80.40%)
# 9 min
# recursive approach (same method as the "05_08_2025.py" and "10_15_2025.py")

# complexity the same as the "05_08_2025.py"


# a recursive function has to take two parameters; r1 and r2.


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        def is_mirrored(r1, r2):
            if r1 is None and r2 is None:
                return True

            if r1 is None or r2 is None:
                return False

            return (r1.val == r2.val) and is_mirrored(r1.left, r2.right) and is_mirrored(r1.right, r2.left)
        
        return is_mirrored(root.left, root.right)
    