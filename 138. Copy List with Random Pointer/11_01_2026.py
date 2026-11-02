# submission: https://leetcode.com/problems/copy-list-with-random-pointer/submissions/2187395458/
# runtime: 52 ms (beats 28.76%), memory: 20.06 MB (48.84%)
# 29 min
# solved using a hash table (almost similar to the REAME.md's Hash Table Approach, but the README.md's is more straightforward)

# time and space complexity the same as the 


# took a while to solve this. the key point is to map the original nodes to new (copied) nodes.

# a difference form a README.md's Hash Table Approach is that it only create nodes and hash table to map the old nodes to the new nodes in the first pass, then connect both "next" and "random" pointers in the second pass, whereas the code below performs copying new nodes and connecting "next" pointers altogether in the first pass, and only wires the "random" pointer in the second pass.


"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head is None:
            return None

        mapper = {}
        curr = head
        dummy = curr2 = Node(-1)
        while curr:
            curr2.next = Node(curr.val)
            curr2 = curr2.next
            mapper[curr] = curr2

            curr = curr.next

        curr = head
        curr2 = dummy.next
        while curr:
            rand_node = curr.random
            rand_node_cp = mapper.get(rand_node, None)
            curr2.random = rand_node_cp

            curr = curr.next
            curr2 = curr2.next

        return dummy.next
