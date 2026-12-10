---
title: "Backtracking: algorithm, pattern, and use cases"
status: draft
created: 2026-12-10
last_updated: 2026-12-10
icon: algolia
source: CodingDSA/data-structure-algorithm/alg/Backtracking.ipynb
tags: [interview-prep, generated]
---

# Backtracking: algorithm, pattern, and use cases

Backtracking is a depth-first search strategy for exploring a search space of choices. It builds candidates incrementally, abandons a path as soon as it cannot possibly lead to a valid solution (pruning), and then “backs up” to try other choices.

- Core idea: choose → explore → un-choose
- It’s DFS over an implicit decision tree with pruning by constraints.
- Great for generating/composing objects that satisfy constraints (combinatorial search).

## When to use
- Generate all subsets, permutations, combinations
- Arrange/assign with constraints (N-Queens, Sudoku, graph coloring)
- Find paths with constraints (word search, maze, knight’s tour)
- Partitioning and grouping with constraints (palindrome partitioning)
- Satisfiability with small search spaces (equation ops, IP restoration)

## Pattern (template)
Typical structure for a recursive backtracking solver:

1. If the current partial state is a complete solution, record it.
2. For each available choice at this state:
   - If taking the choice violates a constraint, continue (prune)
   - Take the choice (mutate state)
   - Recurse to explore deeper
   - Undo the choice (restore state)

Complexities are typically exponential in the size of the input, e.g.:
- Subsets: O(2^n)
- Permutations: O(n·n!) outputs, O(n!) solutions
- N-Queens: exponential; with good pruning it’s feasible for moderate n

Key pruning techniques:
- Maintain constraint sets/maps (e.g., used columns/diagonals in N-Queens)
- Early checks (prefix feasibility, partial sum bounds)
- Order choices to fail fast (heuristics)

Design checklist (each item is one hook of the `backtrack` template below):
- State representation (path/partial solution, plus whatever makes checks O(1): `used[]`, constraint sets, running sums)
- Choices at each step → `choices()`
- Validity/constraints check against the state, before taking the choice → `is_valid_choice(choice)`
- Take the choice / undo it → `step_forward(choice)` / `step_backward(choice)`, the only hooks that mutate state
- Goal condition (when to record) → `is_solution()` + `on_solution()`
- Stop condition (no deeper exploration) → `is_complete()`

```python
# Reusable backtracking template
from typing import Callable, Iterable, TypeVar

C = TypeVar("C")  # a choice: an index, a column, a candidate value, ...

def backtrack(choices: Callable[[], Iterable[C]],
              is_valid_choice: Callable[[C], bool],
              step_forward: Callable[[C], None],
              step_backward: Callable[[C], None],
              is_solution: Callable[[], bool],
              is_complete: Callable[[], bool],
              on_solution: Callable[[], None]) -> None:
    # All state lives in the caller's closures. Every hook reads it, but only
    # step_forward / step_backward mutate it, so each check can be O(1).
    # choices() is evaluated once per node, so return a range/list rather than a
    # lazy generator that reads state step_forward is about to change.

    def dfs() -> None:
        if is_solution():
            on_solution()

        if is_complete():
            return

        for choice in choices():
            if is_valid_choice(choice):  # prune before stepping in
                step_forward(choice)     # choose
                dfs()                    # explore
                step_backward(choice)    # un-choose

    dfs()
```

## Example

### 1 - Subsets (power set)

```python
from typing import List

def subsets(nums: List[int]) -> List[List[int]]:
    res: List[List[int]] = []
    path: List[int] = []
    n = len(nums)

    def dfs(i: int) -> None:
        if i == n:
            res.append(path.copy())
            return
        # choice: include nums[i]
        path.append(nums[i])
        dfs(i + 1)
        path.pop()
        # choice: exclude nums[i]
        dfs(i + 1)

    dfs(0)
    return res

print("Subsets of [1,2,3]:", subsets([1, 2, 3]))
```

Output:

```text
Subsets of [1,2,3]: [[1, 2, 3], [1, 2], [1, 3], [1], [2, 3], [2], [3], []]
```

The following cell shows the same problem solved using the reusable backtracking template.

```python
from typing import List

def subsets_with_template(nums: List[int]) -> List[List[int]]:
    res: List[List[int]] = []
    path: List[int] = []
    picked: List[int] = []  # indices behind path; the last one bounds the next choice

    def choices() -> range:
        # Only indices after the last pick, so each subset is generated once
        start = picked[-1] + 1 if picked else 0
        return range(start, len(nums))

    def is_valid_choice(i: int) -> bool:
        return True  # any extension of a subset is still a subset

    def step_forward(i: int) -> None:
        picked.append(i)
        path.append(nums[i])

    def step_backward(i: int) -> None:
        path.pop()
        picked.pop()

    def is_solution() -> bool:
        return True  # every node in the tree is a subset, whatever its length

    def is_complete() -> bool:
        return len(path) == len(nums)

    def on_solution() -> None:
        res.append(path.copy())

    backtrack(choices, is_valid_choice, step_forward, step_backward,
              is_solution, is_complete, on_solution)
    return res

print("Subsets with template of [1,2,3]:", subsets_with_template([1, 2, 3]))
```

Output:

```text
Subsets with template of [1,2,3]: [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
```

### 2 - Permutations

**Problem**: Given an array nums of distinct integers, return all possible permutations. Return the permutations in any order.

```python
from typing import List

def permute(nums: List[int]) -> List[List[int]]:
    res: List[List[int]] = []
    path: List[int] = []
    used = [False] * len(nums)

    def dfs():
        if len(path) == len(nums):
            res.append(path.copy())
            return
        for i, val in enumerate(nums):
            if used[i]:
                continue
            used[i] = True
            path.append(val)
            dfs()
            path.pop()
            used[i] = False

    dfs()
    return res

print("Permutations of [1,2,3] (first 3):", permute([1, 2, 3])[:3])
```

Output:

```text
Permutations of [1,2,3] (first 3): [[1, 2, 3], [1, 3, 2], [2, 1, 3]]
```

```python
from typing import List

def permute_with_template(nums: List[int]) -> List[List[int]]:
    res: List[List[int]] = []
    path: List[int] = []
    used = [False] * len(nums)  # used[i] is True while nums[i] is in path

    def choices() -> range:
        return range(len(nums))  # any index; is_valid_choice filters the used ones

    def is_valid_choice(i: int) -> bool:
        # O(1): check the candidate against maintained state instead of rescanning path
        return not used[i]

    def step_forward(i: int) -> None:
        used[i] = True
        path.append(nums[i])

    def step_backward(i: int) -> None:
        path.pop()
        used[i] = False

    def is_solution() -> bool:
        return len(path) == len(nums)

    def is_complete() -> bool:
        return len(path) == len(nums)

    def on_solution() -> None:
        res.append(path.copy())

    backtrack(choices, is_valid_choice, step_forward, step_backward,
              is_solution, is_complete, on_solution)
    return res

print("Permutations with template of [1,2,3] (first 3):", permute_with_template([1, 2, 3])[:3])
```

Output:

```text
Permutations with template of [1,2,3] (first 3): [[1, 2, 3], [1, 3, 2], [2, 1, 3]]
```

```python
# 3) N-Queens

# Problem: Place n queens on an n×n chessboard such that no two queens attack each other.
# A queen attacks any piece in the same row, column, or diagonal.
# Return all distinct solutions as a list of board representations.

from typing import List

def solve_n_queens(n: int) -> List[List[str]]:
    res: List[List[str]] = []
    queens: List[int] = []  # queens[r] = column of the queen in row r; len(queens) is the next row
    cols = set()
    diag = set()  # r - c
    adiag = set()  # r + c
    board = [["."] * n for _ in range(n)]

    def choices() -> range:
        return range(n)  # any column of the next row

    def is_valid_choice(c: int) -> bool:
        # O(1): no queen already on this column or either diagonal
        r = len(queens)
        return not (c in cols or (r - c) in diag or (r + c) in adiag)

    def step_forward(c: int) -> None:
        r = len(queens)
        queens.append(c)
        cols.add(c)
        diag.add(r - c)
        adiag.add(r + c)
        board[r][c] = "♛"

    def step_backward(c: int) -> None:
        queens.pop()
        r = len(queens)
        board[r][c] = "."
        cols.remove(c)
        diag.remove(r - c)
        adiag.remove(r + c)

    def is_solution() -> bool:
        return len(queens) == n

    def is_complete() -> bool:
        return len(queens) == n

    def on_solution() -> None:
        res.append(["".join(row) for row in board])

    backtrack(choices, is_valid_choice, step_forward, step_backward,
              is_solution, is_complete, on_solution)
    return res

print("N-Queens n=4 solutions:")
for sol in solve_n_queens(4):
    for row in sol:
        print(row)
    print()
```

Output:

```text
N-Queens n=4 solutions:
.♛..
...♛
♛...
..♛.

..♛.
♛...
...♛
.♛..
```

```python
# 4) Combination Sum (repetition allowed)

# Problem: Given an array of distinct integers (candidates) and a target integer,
# return every unique combination where the chosen numbers sum to the target.
# The same number may be chosen from candidates an unlimited number of times.
# Two combinations are unique if at least one chosen number has a different frequency.

from bisect import bisect_right
from typing import List

def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    candidates.sort()
    res: List[List[int]] = []
    path: List[int] = []

    def dfs(start: int, remain: int) -> None:
        if remain == 0:
            res.append(path.copy())
            return
        for i in range(start, len(candidates)):
            c = candidates[i]
            if c > remain:
                break
            path.append(c)
            dfs(i, remain - c)  # i again allows reuse
            path.pop()

    dfs(0, target)
    return res

print("Combination Sum for [2,3,6,7], target=7:", combination_sum([2,3,6,7], 7))


def combination_sum_with_template(candidates: List[int], target: int) -> List[List[int]]:
    candidates = sorted(candidates)  # sorted copy, so the caller's list is left alone
    res: List[List[int]] = []
    path: List[int] = []
    picked: List[int] = []  # indices behind path; the last one bounds the next choice
    remain = target

    def choices() -> range:
        # Start at the last pick, not after it, so the same number can be reused.
        # Stop at the last candidate that still fits: the list is sorted, so every
        # candidate past it is too big (the template's version of `break`).
        start = picked[-1] if picked else 0
        return range(start, bisect_right(candidates, remain))

    def is_valid_choice(i: int) -> bool:
        return True  # choices() already cut off every candidate larger than remain

    def step_forward(i: int) -> None:
        nonlocal remain
        picked.append(i)
        path.append(candidates[i])
        remain -= candidates[i]

    def step_backward(i: int) -> None:
        nonlocal remain
        remain += candidates[i]
        path.pop()
        picked.pop()

    def is_solution() -> bool:
        return remain == 0

    def is_complete() -> bool:
        return remain == 0

    def on_solution() -> None:
        res.append(path.copy())

    backtrack(choices, is_valid_choice, step_forward, step_backward,
              is_solution, is_complete, on_solution)
    return res

print("Combination Sum with template for [2,3,6,7], target=7:", combination_sum_with_template([2,3,6,7], 7))
```

Output:

```text
Combination Sum for [2,3,6,7], target=7: [[2, 2, 3], [7]]
Combination Sum with template for [2,3,6,7], target=7: [[2, 2, 3], [7]]
```
