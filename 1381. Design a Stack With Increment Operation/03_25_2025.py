# submission: https://leetcode.com/problems/design-a-stack-with-increment-operation/submissions/1585915799/
# runtime: 39 ms (beats 43.68%), memory: 18.84 MB (100.00%)
# 11 min
# stack-related problem


# TC: push - O(1), pop - O(1), increment - O(min(n, k)^2) (since deque is used)
# - indexing for deque takes longer towards the middle, so O(k) worst case (indexing for list takes O(1) time)
# SC: O(maxSize)


# improvements may be reducing increment(...) to O(1) time, and use LBYL (Look Before You Leap) style instead of EAFP (Easier to Ask for Forgiveness than Permission) in pop(...)


from collections import deque

class CustomStack:

    def __init__(self, maxSize: int):
        self.stack = deque()
        self.max_len = maxSize

    def push(self, x: int) -> None:
        if len(self.stack) >= self.max_len:
            return

        self.stack.append(x)


    def pop(self) -> int:
        try:
            return self.stack.pop()
        except IndexError:
            return -1


    def increment(self, k: int, val: int) -> None:
        for i in range(min(len(self.stack), k)):
            self.stack[i] += val




# Your CustomStack object will be instantiated and called as such:
# obj = CustomStack(maxSize)
# obj.push(x)
# param_2 = obj.pop()
# obj.increment(k,val)
