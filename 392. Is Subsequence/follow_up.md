This document explains the solution for the follow-up question of the LeetCode [392. Is Subsequence](https://leetcode.com/problems/is-subsequence/).


A core idea of all the solutions below is preprocessing `t` once and reusing that information (in a hash table or a DP table) for multiple queries.


## Hash Table + Search

### With Linear Search (Brute Force for Mulitple Queries)
The original code (`03_22_2025.py`), which uses two-pointer algorithm is inefficient when there are many query strings — that is, $s_1, s_2, \cdots, s_k$, where $k \geq 10^9$. The time complexity becomes $O(k * |t|)$. This means for each and every query, we have to scan the target string.

To optimize this, I coded up like below:

[submission](https://leetcode.com/problems/is-subsequence/submissions/2185753228/)—Runtime: 0 ms (Beats 100.00%), Memory: 19.52 MB (Beats 7.13%)

- TC: $O(k * |s| * |t|)$ (preprocessing: $O(|t|)$)
- SC: $O(|t|)$, for the `t_char_to_index` hash table.

```python
# took 29 min

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        # preprocess 't'
        if not hasattr(self, "t_char_to_index"):
            self.t_char_to_index = {}
            
            for i, c in enumerate(t):
                if c in self.t_char_to_index:
                    self.t_char_to_index[c].append(i)
                else:
                    self.t_char_to_index[c] = [i]

        # linear search
        pos = -1
        for c in s:
            try:
                t_indicies_of_c = self.t_char_to_index[c]
                
                new_pos = -1
                for t_idx in t_indicies_of_c:
                    if t_idx > pos:
                        new_pos = t_idx
                        break
                
                if new_pos < pos:
                    return False

                pos = new_pos
            except: # when 'c' keyError for 't_char_to_index' dict
                return False
        
        return True

# notes while solving this problem
# abcb
# aaabbcbb
```

The code itself is correct, but but it doesn't meet the follow-up question's implicit requirements of TC being $ \leq O(k*|t|)$ excluding the preprocessing time. The approach is on the right track in that it —

1. uses **hash table**
2. searches index of current source string's character in a target string **greedily**.

**Time complexity** for this code is $O(k * |s| * |t|)$, where $O(|s| * |t|)$ `is_subsequence()` call for each $k$ queries (preprocessing time for building a hash table `t_char_to_index` is $O(|t|)$). It got worsen than the two-pointer algorithm since the $|s|$ is additionally introduced. There are two scenarios:

1. **average case**: characters of target string are well distributed over the hash map keys (length of each list in a hasp map is similar)
2. **worst case**: hasp map's lists are skewed (target string has many (or all) repeated characters)


### With Binary Search (Optimized)

For the worst case, two-pointer algorithm ($O(k * |t|)$) performs better. Therefore, we have to optimize the worst case scenario. How can we do this? since each list in the hash map is sorted, we can use **binary search** instead of **linear search**. This will reduce the time complexity to $O(k * |s| * log |t|)$.

This is more efficient than the two-pointer algorithm when there are many queries $s_1, s_2, \cdots, s_k$.

It seems like there exists a case where two-pointer algorithm still performs better — that is, when $|s| \gt |t|$. This can be prevented using the length-based early return.

Optimized code is as follows:

[Submission](https://leetcode.com/problems/is-subsequence/submissions/2185756764/)—Runtime: 1 ms (Beats 35.18%), Memory: 19.41 MB (Beats 7.13%)

- TC: $O(k * |s| * log |t|)$ (preprocessing: $O(|t|)$)
- SC: $O(|t|)$


```python
import bisect
from collections import defaultdict


class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)

        # preprocess 't'
        if not hasattr(self, "t_positions"):
            self.t_positions = defaultdict(list)

            for i, c in enumerate(t):
                self.t_positions[c].append(i)
        
        # binary search
        prev = -1
        for c in s:
            indices = self.t_positions[c]
            i = bisect.bisect_right(indices, prev)

            if i >= len(indices):
                return False
            
            prev = indices[i]
        
        return True

```

cf.) This algorithm is the same as the approach shown in the `Editorial` section's **Approach 3: Greedy Match with Character Indices Hashmap**. Further details can be found there as well.




## DP-style Preprocessing

We can build `next_pos` 2D DP array. `next_pos[i][c_idx]` represents the next (first) index of character `c` at or after position `i` in `t`, where `c_idx` is the index of the character `c`, i.e, `c_idx = ord(c) - ord('a')`.

This solution has a better asymptotic time complexity for entire queries compared to the [Hash Table + Binary Search](#with-binary-search-optimized) solution.

[Submission](https://leetcode.com/problems/is-subsequence/submissions/2185769212/)—Runtime: 10 ms (beats 3.01%), Memory: 22.11 MB (7.13%)


- TC: $O(k*|s|)$ (preprocessing: $O(26 * |t|)$)
- SC: $O(26*|t|)$


```python
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)

        # preprocess 't'
        if not hasattr(self, "next_pos"):
            self.next_pos = [[-1] * 26 for _ in range(n + 1)]

            for i in range(n - 1, -1, -1):
                self.next_pos[i] = self.next_pos[i + 1].copy()

                c_idx = ord(t[i]) - ord('a')
                self.next_pos[i][c_idx] = i

        pos = 0
        for c in s:
            # all below commented `if` statements work
            # if pos >= len(self.next_pos):
            # if pos >= n + 1:
            if pos >= n:
                return False

            c_idx = ord(c) - ord('a')
            next_idx = self.next_pos[pos][c_idx]

            if next_idx == -1:
                return False

            pos = next_idx + 1

        return True

```