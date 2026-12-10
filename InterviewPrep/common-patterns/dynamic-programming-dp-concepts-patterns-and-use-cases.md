---
title: "Dynamic Programming (DP): concepts, patterns, and use cases"
status: draft
created: 2026-12-10
last_updated: 2026-12-10
icon: magnifying-glass-arrows-rotate
source: CodingDSA/data-structure-algorithm/alg/DynamicProgramming.ipynb
tags: [interview-prep, generated]
---

# Dynamic Programming (DP): concepts, patterns, and use cases

Dynamic Programming is about solving complex problems by breaking them into overlapping subproblems, solving each subproblem once, and reusing those solutions. The two classic strategies are:
- Top-down (memoization): recursion + cache
- Bottom-up (tabulation): iterative DP table

Key signs DP applies:
- Optimal substructure: optimal solution can be composed of optimal subsolutions
- Overlapping subproblems: the same subproblem arises multiple times

Typical time/space: Often O(states × transitions). Space can be optimized using rolling arrays or storing only what’s needed.

## Workflow to design a DP
1) Define state: parameters that uniquely identify a subproblem
2) Recurrence: how to compute a state from smaller states
3) Base cases: trivial answers
4) Order of evaluation: top-down or bottom-up and iteration order
5) Space optimization: reduce table dimensions if possible

The reusable template below maps steps 1–4 onto hooks:
- State → any hashable value (`n`, `(i, j)`, `(i, capacity)`); `goal` is the state whose value you want.
- Recurrence → `recurrence(state, dp)`, which computes a state's value by calling `dp(smaller_state)`.
- Base cases → `is_base(state)` and `base_value(state)`.
- Order of evaluation → the driver. `dp_top_down` memoizes recursive calls; `dp_bottom_up` fills a table in the `order` you pass. The recurrence is identical under both, so you write it once and switch drivers.

Step 5 sits outside the template: once the recurrence is right, hand-optimize the table into rolling variables (two variables for Fibonacci, one reversed 1D row for 0/1 knapsack), as the original solutions below do.

## Common DP patterns
- 1D DP sequences: fib, climbing stairs, minimum cost to reach i
- Knapsack/Subset sum: boolean or min/max cost with capacity
- Interval DP: merging intervals, burst balloons, palindrome partitioning
- Grid DP: unique paths, minimum path sum, obstacle grids
- String DP: edit distance, LCS/LCSubstring, regex/DP on two strings
- Tree DP: paths, diameter, robbing houses on tree
- Bitmask DP: TSP variants, assign tasks, subsets over bitmasks
- Digit DP: count numbers with constraints

We’ll add a compact template and examples for both top-down and bottom-up styles.

```python
# Reusable DP template: one recurrence, two evaluation orders
from typing import Callable, Dict, Hashable, Iterable, TypeVar

S = TypeVar("S", bound=Hashable)  # a state: an int, or a tuple like (i, j)
V = TypeVar("V")                  # the value stored for a state

def dp_top_down(goal: S,
                is_base: Callable[[S], bool],
                base_value: Callable[[S], V],
                recurrence: Callable[[S, Callable[[S], V]], V]) -> V:
    # recurrence(state, dp) computes a state's value by calling dp(smaller_state).
    # Only states reachable from goal are computed. Recursion depth grows with the
    # longest chain of states, so prefer dp_bottom_up for large inputs.
    memo: Dict[S, V] = {}

    def dp(state: S) -> V:
        if state not in memo:
            memo[state] = base_value(state) if is_base(state) else recurrence(state, dp)
        return memo[state]

    return dp(goal)

def dp_bottom_up(goal: S,
                 order: Iterable[S],
                 is_base: Callable[[S], bool],
                 base_value: Callable[[S], V],
                 recurrence: Callable[[S, Callable[[S], V]], V]) -> V:
    # order must list every state after the states its recurrence reads.
    # Reading a state too early raises KeyError, which flags a wrong order.
    table: Dict[S, V] = {}
    for state in order:
        table[state] = base_value(state) if is_base(state) else recurrence(state, table.__getitem__)
    return table[goal]
```

## Examples

### 1 Fibonacci (top-down and bottom-up)

```python
# Fibonacci (top-down and bottom-up)
from functools import lru_cache

@lru_cache(maxsize=None)
def fib_td(n: int) -> int:
    if n <= 1:
        return n
    return fib_td(n - 1) + fib_td(n - 2)

def fib_bu(n: int) -> int:
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

print("fib_td(10)=", fib_td(10), ", fib_bu(10)=", fib_bu(10))
```

Output:

```text
fib_td(10)= 55 , fib_bu(10)= 55
```

### Intuition behind Fibonacci DP and mapping to the DP workflow

- Problem: compute the nth Fibonacci number where F(0)=0, F(1)=1, and F(n)=F(n−1)+F(n−2).
- Naive recursion recomputes the same subproblems many times (overlapping subproblems). DP avoids this by caching results (top-down) or building from smaller to larger (bottom-up).

Mapping to the DP workflow (see workflow above):
1) State: the subproblem is identified by a single parameter n ("what is F(n)?").
2) Recurrence: F(n) = F(n−1) + F(n−2).
3) Base cases: F(0) = 0, F(1) = 1.
4) Order of evaluation:
   - Top-down: recursively compute F(n−1) and F(n−2), memoize results to avoid recomputation.
   - Bottom-up: iterate i from 2 to n and compute using already-built values for i−1 and i−2.
5) Space optimization: for Fibonacci, we only need the last two values, so we can store two variables (O(1) space) instead of an array.

How the code above reflects this:
- top-down (memoized): fib_td uses a cache (via @lru_cache) with the recurrence and base cases.
- bottom-up (tabulated): fib_bu iterates from 2..n, maintaining two rolling variables (a for F(i−2), b for F(i−1)).

Complexity:
- Time: O(n) for both approaches (after memoization), vs exponential without DP.
- Space: top-down uses O(n) for the memo and recursion stack; bottom-up uses O(1) extra space.

```python
from typing import Callable

def fib_with_template(n: int, top_down: bool = True) -> int:
    def is_base(k: int) -> bool:
        return k <= 1

    def base_value(k: int) -> int:
        return k  # F(0) = 0, F(1) = 1

    def recurrence(k: int, dp: Callable[[int], int]) -> int:
        return dp(k - 1) + dp(k - 2)

    if top_down:
        return dp_top_down(n, is_base, base_value, recurrence)
    return dp_bottom_up(n, range(n + 1), is_base, base_value, recurrence)

print("fib_with_template(10): top-down =", fib_with_template(10),
      ", bottom-up =", fib_with_template(10, top_down=False))
```

### Coin Change (min coins to make amount)

```python
from typing import List

def coin_change_min(coins: List[int], amount: int) -> int:
    INF = 10**9
    dp = [INF] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for c in coins:
            if a - c >= 0 and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1
    return dp[amount] if dp[amount] < INF else -1

print("coin_change_min([1,2,5], 11)=", coin_change_min([1,2,5], 11))
```

Output:

```text
coin_change_min([1,2,5], 11)= 3
```

### Intuition behind Coin Change (min coins) and mapping to the DP workflow

- Problem: given unlimited coins with given denominations, find the minimum number of coins needed to make up a target amount (or return −1 if impossible).
- Why DP: we have overlapping subproblems (to solve amount a we reuse solutions for a−c for many coins c) and optimal substructure (the optimal way to form a uses optimal ways to form smaller amounts).

Mapping to the DP workflow:
1) State: a = current amount. dp[a] = minimum coins to form amount a.
2) Recurrence: dp[a] = min_{c in coins, a≥c} (dp[a−c] + 1).
3) Base cases: dp[0] = 0. Use INF sentinel for unreachable; result is −1 if dp[amount] stays INF.
4) Order of evaluation: bottom-up iterate a from 1..amount; for each coin c, relax from dp[a−c]. Top-down with memo is also possible.
5) Space optimization: a single 1D array of size amount+1 is sufficient; no further reduction beyond 1D for this formulation.

Complexity:
- Time: O(amount × number_of_coins)
- Space: O(amount)

Edge cases: amount = 0 → 0; coins not covering gcd/amount leads to unreachable (return −1).

```python
from typing import Callable, List

def coin_change_min_with_template(coins: List[int], amount: int, top_down: bool = True) -> int:
    INF = float("inf")  # unreachable; INF + 1 stays INF

    def is_base(a: int) -> bool:
        return a == 0

    def base_value(a: int) -> float:
        return 0

    def recurrence(a: int, dp: Callable[[int], float]) -> float:
        # The last coin c leaves amount a - c, which must itself be made optimally
        return min((dp(a - c) + 1 for c in coins if c <= a), default=INF)

    if top_down:
        best = dp_top_down(amount, is_base, base_value, recurrence)
    else:
        best = dp_bottom_up(amount, range(amount + 1), is_base, base_value, recurrence)
    return -1 if best == INF else int(best)

print("coin_change_min_with_template([1,2,5], 11): top-down =", coin_change_min_with_template([1,2,5], 11),
      ", bottom-up =", coin_change_min_with_template([1,2,5], 11, top_down=False))
```

### Longest Common Subsequence (LCS)

```python
from typing import List

def lcs(a: str, b: str) -> int:
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]

print("lcs('abcde', 'ace')=", lcs('abcde', 'ace'))
```

Output:

```text
lcs('abcde', 'ace')= 3
```

### Intuition behind LCS and mapping to the DP workflow

- Problem: find the length of the longest sequence appearing in both strings in the same order (not necessarily contiguous).
- Why DP: subproblems overlap when aligning prefixes of both strings; optimal substructure via considering last characters match or not.

Mapping to the DP workflow:
1) State: `i, j` represent prefixes `a[:i], b[:j]. dp[i][j] = LCS length of these prefixes`.
2) Recurrence:
   - If `a[i−1] == b[j−1]: dp[i][j] = dp[i−1][j−1] + 1`
   - Else: `dp[i][j] = max(dp[i−1][j], dp[i][j−1])`
3) Base cases: `dp[0][*] = 0 and dp[*][0] = 0`
4) Order of evaluation: bottom-up `i from 1..m`, `j from 1..n`; or top-down memo with `(i, j)`.
5) Space optimization: two-row rolling array `(O(min(m, n)))` since each state depends only on previous row and current row’s left cell.

Complexity:
- Time: O(m × n)
- Space: O(m × n), or O(min(m, n)) with rolling array.

Note: For reconstruction of the sequence, store parent pointers or redo a guided pass after computing dp.

```python
from typing import Callable, Tuple

def lcs_with_template(a: str, b: str, top_down: bool = True) -> int:
    m, n = len(a), len(b)
    # state (i, j): LCS length of the prefixes a[:i] and b[:j]

    def is_base(state: Tuple[int, int]) -> bool:
        i, j = state
        return i == 0 or j == 0

    def base_value(state: Tuple[int, int]) -> int:
        return 0  # an empty prefix shares nothing

    def recurrence(state: Tuple[int, int], dp: Callable[[Tuple[int, int]], int]) -> int:
        i, j = state
        if a[i - 1] == b[j - 1]:
            return dp((i - 1, j - 1)) + 1
        return max(dp((i - 1, j)), dp((i, j - 1)))

    if top_down:
        return dp_top_down((m, n), is_base, base_value, recurrence)
    order = ((i, j) for i in range(m + 1) for j in range(n + 1))  # row by row: up and left are ready
    return dp_bottom_up((m, n), order, is_base, base_value, recurrence)

print("lcs_with_template('abcde', 'ace'): top-down =", lcs_with_template('abcde', 'ace'),
      ", bottom-up =", lcs_with_template('abcde', 'ace', top_down=False))
```

### 0/1 Knapsack (max value under capacity)

```python
from typing import List, Tuple

def knapsack_01(weights: List[int], values: List[int], capacity: int) -> int:
    n = len(weights)
    dp = [0] * (capacity + 1)
    for i in range(n):
        w, v = weights[i], values[i]
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]

print("knapsack_01([2,3,4], [4,5,6], 5)=", knapsack_01([2,3,4], [4,5,6], 5))
```

Output:

```text
knapsack_01([2,3,4], [4,5,6], 5)= 9
```

### Intuition behind 0/1 Knapsack and mapping to the DP workflow

- Problem: choose a subset of items with weights and values to maximize value without exceeding capacity; each item can be taken at most once.
- Why DP: subproblems overlap across capacities and item prefixes; optimal substructure via choice per item (take or skip) using optimal results for smaller capacities.

Mapping to the DP workflow:
1) State: c = current capacity after considering first i items. A 1D optimization stores dp[c] = best value using processed items up to current i.
2) Recurrence: dp[c] = max(dp[c], dp[c − w_i] + v_i) when c ≥ w_i.
3) Base cases: dp[0..capacity] initialized to 0; with 2D dp[i][c], base row/column are 0.
4) Order of evaluation: iterate items i, and for each, loop c from capacity down to w_i (reverse is critical to avoid reusing the same item more than once).
5) Space optimization: 1D array of size capacity+1, updated in reverse order per item.

Complexity:
- Time: O(n × capacity)
- Space: O(capacity) with 1D optimization (or O(n × capacity) with 2D).

Variants: Unbounded knapsack uses forward capacity iteration (c from w to capacity) since items can be reused.

```python
from typing import Callable, List, Tuple

def knapsack_01_with_template(weights: List[int], values: List[int], capacity: int,
                              top_down: bool = True) -> int:
    n = len(weights)
    # state (i, c): best value using only the first i items with capacity c.
    # The original's reversed 1D loop is the space-optimized form of this 2D table.

    def is_base(state: Tuple[int, int]) -> bool:
        return state[0] == 0  # no items left to consider

    def base_value(state: Tuple[int, int]) -> int:
        return 0

    def recurrence(state: Tuple[int, int], dp: Callable[[Tuple[int, int]], int]) -> int:
        i, c = state
        w, v = weights[i - 1], values[i - 1]
        skip = dp((i - 1, c))
        if w > c:
            return skip
        # Both branches recurse on the first i - 1 items, so item i - 1 is taken at most once
        return max(skip, dp((i - 1, c - w)) + v)

    if top_down:
        return dp_top_down((n, capacity), is_base, base_value, recurrence)
    order = ((i, c) for i in range(n + 1) for c in range(capacity + 1))
    return dp_bottom_up((n, capacity), order, is_base, base_value, recurrence)

print("knapsack_01_with_template([2,3,4], [4,5,6], 5): top-down =", knapsack_01_with_template([2,3,4], [4,5,6], 5),
      ", bottom-up =", knapsack_01_with_template([2,3,4], [4,5,6], 5, top_down=False))
```
