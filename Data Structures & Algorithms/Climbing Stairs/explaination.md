# Climbing Stairs — Dynamic Programming

## Problem

You are climbing a staircase with `n` steps.

At each move, you can climb either:
- **1 step**
- **2 steps**

Return the number of distinct ways to reach the top.

The order matters: `1 + 2` and `2 + 1` are two different ways to climb three stairs.

## 1. Understand the Problem

Start with small examples and list all possible combinations.

| Stairs (`n`) | Possible combinations | Number of ways |
|---|---|---:|
| 1 | `1` | 1 |
| 2 | `1+1`, `2` | 2 |
| 3 | `1+1+1`, `1+2`, `2+1` | 3 |
| 4 | `1+1+1+1`, `1+1+2`, `1+2+1`, `2+1+1`, `2+2` | 5 |
| 5 |  | 8 |

Notice the pattern:

`1, 2, 3, 5, 8, 13, ...`

Each result is the sum of the previous two results.

## 2. Derive the Recurrence Relation

Think about the last move needed to reach stair `n`.

There are only two possibilities:

1. You came from stair `n - 1` by taking **1 step**.
2. You came from stair `n - 2` by taking **2 steps**.

Therefore, the total number of ways to reach stair `n` is:

\[
f(n) = f(n-1) + f(n-2)
\]

### Base cases

- `f(0) = 1`: There is one way to stay at the starting position (take no steps).
- `f(1) = 1`: There is only one way to climb one stair.

Therefore:

`f(2) = f(1) + f(0) = 2`

## 3. Recursive Solution

A direct implementation of the recurrence relation:

```python
def total_ways(n):
    if n <= 1:
        return 1

    return total_ways(n - 1) + total_ways(n - 2)
```

This solution is mathematically correct, but inefficient for large inputs.

### Why is it inefficient?

The same subproblems are calculated repeatedly.

For example, calculating `total_ways(5)` requires `total_ways(4)` and `total_ways(3)`, and both branches calculate `total_ways(2)` again.

**Complexity:**
- Time: `O(2^n)` — exponential.
- Space: `O(n)` — recursion call-stack depth.

## 4. Optimized Solution — Dynamic Programming

We don't need to store every result. To calculate the next result, we only need the previous two.

```python
def total_ways(n):
    if n <= 1:
        return 1

    prev2, prev1 = 1, 1

    for i in range(2, n + 1):
        current = prev1 + prev2
        prev2 = prev1
        prev1 = current

    return prev1
```

### Step-by-step example: `n = 5`

Initially:

- `prev2 = 1` represents `f(0)`.
- `prev1 = 1` represents `f(1)`.

Then we calculate each next result:

| `i` | Calculation | `current` | `prev2` | `prev1` |
|---:|---|---:|---:|---:|
| 2 | `1 + 1` | 2 | 1 | 2 |
| 3 | `2 + 1` | 3 | 2 | 3 |
| 4 | `3 + 2` | 5 | 3 | 5 |
| 5 | `5 + 3` | 8 | 5 | 8 |

The final answer is **8**.

### Understanding the variable updates

```python
current = prev1 + prev2
prev2 = prev1
prev1 = current
```

1. Calculate the new result using the previous two results.
2. Move `prev1` into `prev2`.
3. Move `current` into `prev1`.

We only keep two previous values, so we don't need an array.

## 5. Complexity Analysis

| Approach | Time Complexity | Space Complexity |
|---|---|---|
| Basic recursion | `O(2^n)` | `O(n)` |
| Optimized Dynamic Programming | `O(n)` | `O(1)` |

The optimized solution performs one loop from `2` to `n` and stores only two previous values.

## 6. Problem-Solving Takeaways

When encountering a problem like this:

1. **Start small:** Calculate answers manually for the smallest inputs.
2. **Look for patterns:** Compare consecutive answers.
3. **Think about the final move:** Ask how you could arrive at the destination.
4. **Write a recurrence:** Express the current answer using smaller subproblems.
5. **Start with a simple solution:** Recursion can help reveal the relationship.
6. **Look for repeated work:** If the same subproblems are recalculated, consider memoization or Dynamic Programming.
7. **Optimize space:** If you only need the previous two results, you don't need an entire array.

### Key Concept

**Dynamic Programming** is useful when a problem can be divided into smaller, overlapping subproblems whose results can be reused instead of recalculated.

The key insight in this problem is:

\[
\boxed{f(n) = f(n-1) + f(n-2)}
\]
