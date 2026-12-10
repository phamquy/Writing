---
title: "Two Pointers and Sliding Window"
status: draft
created: 2026-12-10
last_updated: 2026-12-10
icon: hand-point-right
source: CodingDSA/data-structure-algorithm/alg/TwoPointers-SlidingWindows.ipynb
tags: [interview-prep, generated]
---

# Two Pointers and Sliding Window

## Two Pointers
**What**: Use two indices that move through a sequence (or two sequences) in a coordinated way to eliminate search space in linear time.

**When to use**:
- Array or string problems where *comparing items at different positions helps decide which side to move* (often requires sorted input).
- Typical tasks: find pair/triple with target property, merging sorted lists, in-place partitioning, palindrome checks.

**Common forms**:
- Opposite ends: left at start, right at end; move inward based on a condition (e.g., sum too small/large).
- Same direction: fast/slow pointers for cycle detection or skipping duplicates.

**Complexity**: 
- Usually O(n) time, O(1) extra space.

**Edge cases**: 
- Empty/one-element input, duplicates, negative numbers, integer overflow (rare in Python), off-by-one when moving pointers.

**Template**: `two_pointers(n, decide)` below runs the opposite-ends loop. The only problem-specific step is `decide(left, right)`, which inspects both ends and returns which pointer moves inward (`Move.LEFT`, `Move.RIGHT`, `Move.BOTH`) or `Move.STOP` once the answer is known. Every step discards at least one position, which is where the O(n) bound comes from. Same-direction pointers that bound a range are covered by the sliding window template further down.

```python
# Reusable two-pointer (opposite ends) template
from enum import Enum
from typing import Callable

class Move(Enum):
    LEFT = "left pointer moves inward"    # left += 1
    RIGHT = "right pointer moves inward"  # right -= 1
    BOTH = "both pointers move inward"
    STOP = "answer known, stop"

def two_pointers(n: int, decide: Callable[[int, int], Move]) -> None:
    # decide(left, right) is the only problem-specific step: it inspects both ends and
    # says which side can be discarded. Answer state lives in the caller's closures.
    left, right = 0, n - 1
    while left < right:
        move = decide(left, right)
        if move is Move.STOP:
            return
        if move in (Move.LEFT, Move.BOTH):
            left += 1
        if move in (Move.RIGHT, Move.BOTH):
            right -= 1
```

```python
# 1) two-sum in sorted array using two pointers

def two_sum_sorted(nums, target):
    """Return 0-based indices (i, j) such that nums[i] + nums[j] == target, or (-1, -1).
    Requires nums to be sorted non-decreasing."""
    i, j = 0, len(nums) - 1
    while i < j:
        s = nums[i] + nums[j]
        if s == target:
            return i, j
        if s < target:
            i += 1
        else:
            j -= 1
    return -1, -1

# Quick sanity checks
print(two_sum_sorted([1, 2, 3, 4, 6, 8], 10))  # (1, 5) -> 2 + 8
print(two_sum_sorted([2, 5, 9, 11], 11))       # (0, 2) -> 2 + 9
print(two_sum_sorted([1, 3, 5], 100))          # (-1, -1)
```

Output:

```text
(1, 5)
(0, 2)
(-1, -1)
```

```python
def two_sum_sorted_with_template(nums, target):
    """Return 0-based indices (i, j) such that nums[i] + nums[j] == target, or (-1, -1).
    Requires nums to be sorted non-decreasing."""
    answer = (-1, -1)

    def decide(i: int, j: int) -> Move:
        nonlocal answer
        s = nums[i] + nums[j]
        if s == target:
            answer = (i, j)
            return Move.STOP
        # Too small: nums[i] can't reach target even with the largest partner left, so drop it.
        # Too large: nums[j] overshoots even with the smallest partner left, so drop it.
        return Move.LEFT if s < target else Move.RIGHT

    two_pointers(len(nums), decide)
    return answer

# Quick sanity checks
print(two_sum_sorted_with_template([1, 2, 3, 4, 6, 8], 10))  # (1, 5) -> 2 + 8
print(two_sum_sorted_with_template([2, 5, 9, 11], 11))       # (0, 2) -> 2 + 9
print(two_sum_sorted_with_template([1, 3, 5], 100))          # (-1, -1)
```

Output:

```text
(1, 5)
(0, 2)
(-1, -1)
```

```python
# 2) Check if a string is a palindrome using two pointers
def is_palindrome(s: str) -> bool:
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True
```

```python
def is_palindrome_with_template(s: str) -> bool:
    result = True

    def decide(left: int, right: int) -> Move:
        nonlocal result
        if s[left] != s[right]:
            result = False
            return Move.STOP
        return Move.BOTH  # this pair matches; check the next pair inward

    two_pointers(len(s), decide)
    return result

# Quick sanity checks
print(is_palindrome_with_template('racecar'))  # True
print(is_palindrome_with_template('abca'))     # False
print(is_palindrome_with_template(''))         # True
```

Output:

```text
True
False
True
```

## Sliding Window
What: Maintain a contiguous subarray/subsequence window with two indices (start/end). Expand or shrink the window to satisfy a constraint while scanning once.

When to use:
- Problems asking for min/max/first/number of subarrays that satisfy certain properties (sum/unique chars/at most k distinct, etc.).
- Streaming/online constraints when you want O(n) time with O(1) or O(k) extra space.

Common forms:
- Fixed-size window: move end forward and slide start by one each step.
- Variable-size window: expand end; while constraint violated, shrink start until valid again.

Complexity: O(n) time; each index moves at most n steps. Space depends on what you track (often O(1) or O(k)).

Edge cases: Empty input, negative numbers (for sum-based problems, may invalidate simple shrink logic), windows that never expand to validity.

Template: `sliding_window(n, add, remove, is_invalid, on_window)` below runs the variable-size loop. `add(right)` and `remove(left)` are the only hooks that change window state, like `step_forward` / `step_backward` in backtracking. `is_invalid(left, right)` says when to shrink, and `on_window(left, right)` sees the longest valid window ending at `right`. That last guarantee needs shrinking to keep a valid window valid, which holds for "at most" constraints.
- A fixed-size window is the special case `is_invalid = right - left + 1 > k`, with `on_window` recording only once the window is full.
- Problems that want the *shortest* valid window need a different shape: record inside the shrink loop while the window is still valid, then remove.

```python
# Reusable sliding window (variable size) template
from typing import Callable

def sliding_window(n: int,
                   add: Callable[[int], None],
                   remove: Callable[[int], None],
                   is_invalid: Callable[[int, int], bool],
                   on_window: Callable[[int, int], None]) -> None:
    # Window state (counts, sums) and the answer live in the caller's closures.
    # add/remove are the only hooks that change window state.
    left = 0
    for right in range(n):
        add(right)                       # expand: right enters the window
        while is_invalid(left, right):
            remove(left)                 # shrink: left leaves the window
            left += 1
        on_window(left, right)           # [left, right] is valid again
```

```python
# Example: length of the longest substring with at most k distinct characters
def longest_substr_at_most_k_distinct(s, k):
    if k <= 0:
        return 0
    count = {}  # char -> freq in window
    left = 0
    best = 0
    for right, ch in enumerate(s):
        count[ch] = count.get(ch, 0) + 1
        # shrink while too many distinct
        while len(count) > k:
            left_ch = s[left]
            count[left_ch] -= 1
            if count[left_ch] == 0:
                del count[left_ch]
            left += 1
        best = max(best, right - left + 1)
    return best

# Quick sanity checks
print(longest_substr_at_most_k_distinct('eceba', 2))   # 3 -> 'ece'
print(longest_substr_at_most_k_distinct('aa', 1))      # 2 -> 'aa'
print(longest_substr_at_most_k_distinct('', 2))        # 0
```

Output:

```text
3
2
0
```

```python
def longest_substr_at_most_k_distinct_with_template(s, k):
    if k <= 0:
        return 0
    count = {}  # char -> freq in window
    best = 0

    def add(right: int) -> None:
        count[s[right]] = count.get(s[right], 0) + 1

    def remove(left: int) -> None:
        left_ch = s[left]
        count[left_ch] -= 1
        if count[left_ch] == 0:
            del count[left_ch]

    def is_invalid(left: int, right: int) -> bool:
        return len(count) > k  # too many distinct characters

    def on_window(left: int, right: int) -> None:
        nonlocal best
        best = max(best, right - left + 1)

    sliding_window(len(s), add, remove, is_invalid, on_window)
    return best

# Quick sanity checks
print(longest_substr_at_most_k_distinct_with_template('eceba', 2))   # 3 -> 'ece'
print(longest_substr_at_most_k_distinct_with_template('aa', 1))      # 2 -> 'aa'
print(longest_substr_at_most_k_distinct_with_template('', 2))        # 0
```

Output:

```text
3
2
0
```
