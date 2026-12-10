---
title: "Prefix Sum Primer: What, When, Patterns, and Problems"
status: draft
created: 2026-12-10
last_updated: 2026-12-10
icon: sigma
source: CodingDSA/data-structure-algorithm/alg/PrefixSum-DiffArray.ipynb
tags: [interview-prep, generated]
---
# Prefix Sum Primer: What, When, Patterns, and Problems

## What is Prefix Sum?

- For an array 

  $$
  a$$ of length
  $$

  n
  $$
  , define a prefix sum array
  $$

  P
  $$
  of length
  $$

  n+1$$:-  $$
    P[0] = 0
    $$
  - $$
    P[i] = \sum_{k=0}^{i-1} a[k]$$ for $$i \in [1, n]
    $$
- Any subarray sum from 

  $$
  i$$ to
  $$

  j$$ (0-based, inclusive) is:-  $$
    \text{sum}(i, j) = P[j+1] - P[i]
    $$
- Build once in 

  $$
  O(n)
  $$

  , then range-sum queries become 
  $$
  O(1)
  $$

  .

Minimal Python template:

```python
def prefix_sum(a):
    P = [0] * (len(a) + 1)
    for i, x in enumerate(a, 1):
        P[i] = P[i-1] + x
    return P

def range_sum(P, i, j):  # inclusive
    return P[j+1] - P[i]
```

The same construction works for any cumulative property over the first `x` elements, not just raw sums. Common variants include:

- Prefix parity counts (number of even vs. odd elements).
- Prefix sums taken modulo `k`.
- Prefix counts of a predicate (e.g., number of vowels seen so far).
  Analogously, a range query can ask for any property that can be expressed as the “difference” between two prefix states.

In many problems we check whether the range between indices `i` and `j` satisfies a condition. Typically `j` is the current position in a loop, and `i` is some earlier position. Rather than re-iterating over every prior `i`, we store prefix information in an auxiliary data structure such as a hashmap keyed by prefix value (or prefix modulo, parity, etc.).

The reusable `prefix_scan` template (first code cell under *Core patterns implementation*) runs this scan once. A problem supplies:

- `initial` and `next_prefix(prefix, value)`: the property being accumulated (running sum, sum mod `k`, parity, a predicate count).
- `record(j, prefix)`: add the current prefix to the tracker (a frequency map, a first-seen-index map, or a plain list).
- `query(j, prefix)`: compare the current prefix against earlier ones in the tracker, e.g. look up `prefix - target`.

The driver records the empty prefix at index `-1` before the loop. That replaces seeding the tracker by hand: `freq[0] = 1` for counting problems, or `first_index[0] = -1` for longest-subarray variants.

Updating the tracker after querying is crucial: the goal is to compare the current prefix against past prefixes only. Adding it beforehand would allow the range `[j, j]` to match itself and corrupt the count. The driver always calls `query` before `record` for that reason.

## When to use it

- Many range-sum queries after one precompute.
- Count subarrays with a given property by mapping prefix values.
- Replace nested loops and reduce complexity from 

  $$
  O(n^2)
  $$

   to 
  $$
  O(n)
  $$

  .
- 2D grids for rectangle sums via inclusion–exclusion.
- Efficient range updates via a difference array (inverse of prefixing).

## Pitfalls and tips

- Off-by-one: Using length 

  $$
  n+1
  $$

   with 
  $$
  P[0]=0
  $$

   simplifies queries.
- Negatives: Sliding window breaks; prefix+hashmap works.
- Modulo with negatives: Normalize where languages have negative remainders.
- 2D borders: 

  $$
  (m+1)\times(n+1)
  $$

   prefix avoids conditional edges.

## Core patterns implementation

- 1D template and O(1) range queries
- Counting subarrays with target sum (hashmap)
- Subarrays with sum divisible by K (mod trick)
- 2D prefix sums for fast rectangle queries
- Difference array for efficient range updates

All the 1D patterns run on the `prefix_scan` template below. A difference array uses it too: after scattering the deltas, rebuilding the array is a plain prefix build. 2D prefix sums keep their own builder, because each cell combines its row's running sum with the cell above (inclusion–exclusion), which is not a single left-to-right scan.

```python
# Reusable prefix scan template
from typing import Callable, Iterable, TypeVar

P = TypeVar("P")  # a prefix state: running sum, sum mod k, parity, counts, ...
T = TypeVar("T")  # an input element

def prefix_scan(values: Iterable[T],
                initial: P,
                next_prefix: Callable[[P, T], P],
                record: Callable[[int, P], None],
                query: Callable[[int, P], None] = lambda j, prefix: None) -> None:
    # The tracker of earlier prefixes and the answer live in the caller's closures.
    # A range (i, j] matches when query finds a suitable earlier prefix i for prefix j.
    prefix = initial
    record(-1, prefix)  # the empty prefix sits at index -1, before any element

    for j, value in enumerate(values):
        prefix = next_prefix(prefix, value)
        query(j, prefix)   # compare against earlier prefixes only...
        record(j, prefix)  # ...then make this one available to later positions
```

### Range query

```python
# Range Sum with Prefix Sums
# Problem: Given an array, answer multiple range sum queries efficiently.
# Naive approach: O(k*n) for k queries on array of size n.
# Prefix sum approach: O(n) preprocessing + O(1) per query = O(n+k) total.

from typing import List, Tuple

def build_prefix(nums: List[int]) -> List[int]:
    """Return prefix sums array prefix_sums where prefix_sums[i] = sum(nums[:i]).
    Length is len(nums)+1 and prefix_sums[0] = 0 for convenient O(1) range queries.
    """
    prefix_sums: List[int] = [0] * (len(nums) + 1)

    for idx, value in enumerate(nums, start=1):
        prefix_sums[idx] = prefix_sums[idx - 1] + value
    return prefix_sums

def range_sum(prefix_sums: List[int], left: int, right: int) -> int:
    """Return sum of nums[left..right] inclusive using precomputed prefix_sums."""
    return prefix_sums[right + 1] - prefix_sums[left]

# quick smoke test
sample_array = [2, -1, 3, 4]
prefix_sums = build_prefix(sample_array)
assert range_sum(prefix_sums, 0, 2) == 4  # 2-1+3
assert range_sum(prefix_sums, 1, 3) == 6  # -1+3+4
prefix_sums, range_sum(prefix_sums, 1, 3)
```

Output:

```text
([0, 2, 1, 4, 8], 6)
```

```python
from typing import List

def build_prefix_with_template(nums: List[int]) -> List[int]:
    prefix_sums: List[int] = []

    def next_prefix(prefix: int, value: int) -> int:
        return prefix + value

    def record(j: int, prefix: int) -> None:
        prefix_sums.append(prefix)  # j == -1 appends the leading 0

    # No query: building only; range_sum answers queries afterwards in O(1)
    prefix_scan(nums, 0, next_prefix, record)
    return prefix_sums

# quick smoke test
assert build_prefix_with_template(sample_array) == build_prefix(sample_array)
build_prefix_with_template(sample_array)
```

Output:

```text
[0, 2, 1, 4, 8]
```

### 1) Subarray sum equals K (hashmap on prefix)

Use the identity: if 

$$
P[j] - P[i] = K
$$

, then 
$$
P[i] = P[j] - K
$$

.

```python
# Subarray Sum Equals K

# Problem: Count the number of continuous subarrays whose sum equals the target.
# Example: nums = [1,1,1], k = 2 → answer is 2 (subarrays [1,1] at indices [0,1] and [1,2])
# Uses prefix sum + hashmap: if prefix[j] - prefix[i] = k, then prefix[i] = prefix[j] - k

from collections import defaultdict
from typing import List

def subarray_sum_equals_k(nums: List[int], target_sum: int) -> int:
    prefix_sum_frequency = defaultdict(int)  # prefix sum value -> frequency
    total_subarrays = 0

    def next_prefix(prefix: int, value: int) -> int:
        return prefix + value

    def record(j: int, prefix: int) -> None:
        prefix_sum_frequency[prefix] += 1  # j == -1 seeds the empty prefix (sum 0) once

    def query(j: int, prefix: int) -> None:
        nonlocal total_subarrays
        total_subarrays += prefix_sum_frequency[prefix - target_sum]  # earlier i with P[i] = P[j] - k

    prefix_scan(nums, 0, next_prefix, record, query)
    return total_subarrays

# smoke tests
assert subarray_sum_equals_k([1,1,1], 2) == 2
assert subarray_sum_equals_k([1,-1,0], 0) == 3
subarray_sum_equals_k([3,4,7,2,-3,1,4,2], 7)
```

Output:

```text
4
```

Notes:

- Works with negatives (where sliding window fails).
- Time 

  $$
  O(n)
  $$

  , Space 
  $$
  O(n)
  $$

  .

### 2) Subarray sums divisible by K (mod trick)

If 

$$
P[i] \bmod K = P[j] \bmod K
$$

, then 
$$
\sum_{t=i}^{j-1} a[t]
$$

 is divisible by $$K$$.

```python
# Subarrays Divisible by K

# Problem: Count the number of continuous subarrays whose sum is divisible by k.
# Example: nums = [4,5,0,-2,-3,1], k = 5 → answer is 7
# Uses prefix sum modulo + hashmap: if prefix[i] % k == prefix[j] % k, then sum(nums[i:j]) % k == 0

from collections import defaultdict
from typing import List

def subarrays_divisible_by_k(nums: List[int], k: int) -> int:
    modulo_frequency = defaultdict(int)  # prefix sum mod k -> frequency
    total_subarrays = 0

    def next_prefix(prefix: int, value: int) -> int:
        return (prefix + value) % k  # Python's % is never negative, so no normalizing needed

    def record(j: int, prefix: int) -> None:
        modulo_frequency[prefix] += 1  # j == -1 seeds the empty prefix (mod 0) once

    def query(j: int, prefix: int) -> None:
        nonlocal total_subarrays
        total_subarrays += modulo_frequency[prefix]  # earlier i with the same remainder

    prefix_scan(nums, 0, next_prefix, record, query)
    return total_subarrays

# smoke tests
assert subarrays_divisible_by_k([4,5,0,-2,-3,1], 5) == 7
subarrays_divisible_by_k([1,2,3,4,5], 3)
```

### 3) 2D prefix sums (matrix region sums)

The prefix-sum idea extends cleanly to multiple dimensions. In 2D we precompute a matrix of cumulative sums so any axis-aligned rectangle can be answered in O(1).

Define an 

$$
(m+1)\times(n+1)
$$

 matrix $$S$$ with zeros on row 0 and column 0:

- $$
  S[i][j] = \sum_{r=0}^{i-1} \sum_{c=0}^{j-1} M[r][c]
  $$
- For rectangle rows 

  $$
  [r_1..r_2]
  $$

   and columns 
  $$
  [c_1..c_2]
  $$

   (inclusive):-  $$
    \text{sum} = S[r_2+1][c_2+1] - S[r_1][c_2+1] - S[r_2+1][c_1] + S[r_1][c_1]
    $$

```ditaa
         c1       c2
   -2    |   -1    |
         |         |
r1-------+---------+
         |*********|
   -1    |*********|
         |*********|
r2-------+---------+
```

```python
# 2D Prefix Sum (descriptive variable names)
from typing import List

def build_2d_prefix(matrix: List[List[int]]):
    row_count = len(matrix)
    col_count = len(matrix[0]) if matrix else 0
    prefix2d = [[0] * (col_count + 1) for _ in range(row_count + 1)]
    for r in range(1, row_count + 1):
        row_running_sum = 0
        for c in range(1, col_count + 1):
            row_running_sum += matrix[r - 1][c - 1]
            prefix2d[r][c] = prefix2d[r - 1][c] + row_running_sum
    return prefix2d

def sum_region(prefix2d, top_row: int, left_col: int, bottom_row: int, right_col: int):
    return (
        prefix2d[bottom_row + 1][right_col + 1]
        - prefix2d[top_row][right_col + 1]
        - prefix2d[bottom_row + 1][left_col]
        + prefix2d[top_row][left_col]
    )

# smoke test
matrix_example = [
    [3, 0, 1, 4, 2],
    [5, 6, 3, 2, 1],
    [1, 2, 0, 1, 5],
    [4, 1, 0, 1, 7],
    [1, 0, 3, 0, 5],
]
prefix2d = build_2d_prefix(matrix_example)
assert sum_region(prefix2d, 2, 1, 4, 3) == 8
sum_region(prefix2d, 1, 1, 2, 2)
```

Output:

```text
11
```

### 4) Difference array (range updates)

A difference array stores how the value changes at each index. It is the discrete analogue of a derivative: once you know the change at every point, a prefix sum reconstructs the original sequence.

Example:

```ditta
p': 0 0 1 1  1 0 2  3 2
y': 0 1 0 0 -1 2 1 -1
y : 0 1 1 1  0 2 3  2
p : 0 0 1 2  3 3 5  8 10
```

To add 

$$
v$$ to every
$$

a[l..r]
$$
, maintain an auxiliary array
$$

D$$ of deltas:

- $$
  D[l] \mathrel{+}= v
  $$
- $$
  D[r+1] \mathrel{-}= v$$ if $$r+1 < n
  $$
- The final values come from the prefix sum of 

  $$
  D$$.
  This turns
  $$

  m
  $$
  range updates into
  $$

  O(m + n)
  $$
  time instead of
  $$

  O(mn)$$.

```python
# Apply Range Updates (Difference Array with descriptive names)
from typing import List, Tuple

def apply_range_updates(length: int, updates: List[Tuple[int, int, int]]) -> List[int]:
    """Apply inclusive range updates (start, end, delta) using a difference array.
    Returns the final array after all updates.
    """
    difference = [0] * (length + 1)
    for start_idx, end_idx, delta in updates:
        difference[start_idx] += delta
        if end_idx + 1 < length:
            difference[end_idx + 1] -= delta
    result = [0] * length
    running_total = 0
    for i in range(length):
        running_total += difference[i]
        result[i] = running_total
    return result

# smoke tests
assert apply_range_updates(5, [(1,3,2)]) == [0,2,2,2,0]
assert apply_range_updates(5, [(0,4,1), (2,4,3)]) == [1,1,4,4,4]
apply_range_updates(10, [(0,0,5), (5,9,1), (3,7,2)])
```

Output:

```text
[5, 0, 0, 2, 2, 3, 3, 3, 1, 1]
```

```python
from typing import List, Tuple

def apply_range_updates_with_template(length: int, updates: List[Tuple[int, int, int]]) -> List[int]:
    difference = [0] * (length + 1)
    for start_idx, end_idx, delta in updates:
        difference[start_idx] += delta
        if end_idx + 1 < length:
            difference[end_idx + 1] -= delta

    # Rebuilding is a plain prefix build of the deltas; drop its leading 0
    return build_prefix_with_template(difference[:length])[1:]

# smoke tests
assert apply_range_updates_with_template(5, [(1,3,2)]) == [0,2,2,2,0]
assert apply_range_updates_with_template(5, [(0,4,1), (2,4,3)]) == [1,1,4,4,4]
apply_range_updates_with_template(10, [(0,0,5), (5,9,1), (3,7,2)])
```
