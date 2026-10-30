# submission: https://leetcode.com/problems/is-subsequence/submissions/1582682551/
# runtime: 1 ms (beats 35.18%), memory: 17.65 MB (beats 100.00%)
# 4 min
# 1) array and 2) two-pointer

# TC: O(|t|), where |t| is the length of 't'
# SC: O(1)


# This can be seen as the two-pointer algorithm, where each pointer is 'pos' and 'c'.

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if s == "":
            return True

        pos = 0
        for c in t:
            if s[pos] == c:
                pos += 1

            if pos >= len(s):
                return True

        return False
