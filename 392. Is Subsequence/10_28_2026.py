# submission: https://leetcode.com/problems/is-subsequence/submissions/2184292340/
# runtime: 0 ms (beats 100.00%), memory: 18.97% (beats 99.03%)
# 12 min
# 1) array and 2) two-pointer

# time and space complexity the same as the "03_22_2025.py".


# haven't been solving leetcode for a while. restarting from this problem!

# cf.) code below is using while loop (typical two-pointer approach), whereas the submission: https://leetcode.com/problems/is-subsequence/submissions/2184292579/ is the for loop version of this solution. actually, '03_22_2025.py' and '09_30_2025.py' all uses for lopp too.


class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        if m == 0:
            return True

        i=j=0
        while i < m and j < n:
            if s[i] == t[j]:
                i += 1
            j += 1
        
        return i >= m
