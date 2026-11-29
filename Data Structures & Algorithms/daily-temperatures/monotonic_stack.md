# Monotonic Stack

## 1. Definition

A **Monotonic Stack** is a stack that maintains elements in a specific order (increasing or decreasing).

It helps solve problems involving:
- Next Greater Element
- Next Smaller Element
- Previous Greater Element
- Previous Smaller Element
- Daily Temperatures
- Largest Rectangle in Histogram

## 2. Types

**Increasing Stack:** Elements increase from bottom to top.

```python
[1, 3, 5, 8]
```

**Decreasing Stack:** Elements decrease from bottom to top.

```python
[9, 7, 5, 3]
```

When a new element violates the order, remove elements from the top until the order is restored.

## 3. Python Templates

### Increasing Stack

```python
stack = []

for i in range(len(nums)):
    while stack and nums[stack[-1]] > nums[i]:
        stack.pop()

    stack.append(i)
```

### Decreasing Stack

```python
stack = []

for i in range(len(nums)):
    while stack and nums[stack[-1]] < nums[i]:
        stack.pop()

    stack.append(i)
```

**Note:** Store indices instead of values when you need to calculate distances or access original elements.

## 4. Example: Daily Temperatures

Given:

```python
temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
```

Find the number of days until a warmer temperature.

```python
def dailyTemperatures(temperatures):
    result = [0] * len(temperatures)
    stack = []

    for i in range(len(temperatures)):
        while stack and temperatures[i] > temperatures[stack[-1]]:
            prev = stack.pop()
            result[prev] = i - prev

        stack.append(i)

    return result
```

Output:

```python
[1, 1, 4, 2, 1, 1, 0, 0]
```

**Why decreasing?** We maintain unresolved temperatures in decreasing order. When a warmer temperature arrives, it resolves previous indices.

## 5. Complexity

| Complexity | Value |
|---|---|
| Time | O(n) |
| Space | O(n) |

Each element is pushed and popped at most once.

## 6. When to Use It?

Look for:
- Next/previous greater or smaller element.
- Finding the nearest element satisfying a condition.
- Problems involving waiting for a larger or smaller value.

## 7. NeetCode Practice

1. [Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/) — Easy
2. [Daily Temperatures](https://neetcode.io/problems/daily-temperatures) — Medium
3. [Largest Rectangle in Histogram](https://neetcode.io/problems/largest-rectangle-in-histogram) — Hard
4. [Trapping Rain Water](https://neetcode.io/problems/trapping-rain-water) — Hard

**Key takeaway:** Maintain an order, pop elements that violate it, and push the current element. This avoids repeatedly searching through the array.
