# problem: https://leetcode.com/problems/remove-duplicate-letters/description/
# 29 min
# tried with a linked list (but wrong approach; failed on test cases)


# could not come up with an idea. i first thought of using character to index mapping, but notice it won't work on some cases. then, thought of using linked list since it has the advantage of removing element in the middle of the list (or array). however, it's still wrong. easy to note why below code fails—when we encounter the value already seen, it only checks the already seen characater's right next character in the built answer string (linked list) so far. after spending around 30 min, i gave up.


class Node:
    def __init__(self, char, nxt=None):
        self.char = char
        self.next = nxt


class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        c_to_prev = {}
        dummy = curr = Node('#')
        for c in s:
            node = Node(c)
            if c not in c_to_prev:
                c_to_prev[c] = curr
                curr.next = node

                curr = curr.next

            else:
                found = c_to_prev[c]
                c_node = found.next
                assert c_node is not None

                if c_node.char > c_node.next.char:
                    found.next = c_node.next
                    del c_node

                    c_to_prev[c] = curr
                    curr.next = node
                    curr = curr.next
        
        ptr = dummy.next
        ans = []
        while ptr:
            ans.append(ptr.char)
            ptr = ptr.next
        
        return "".join(ans)
