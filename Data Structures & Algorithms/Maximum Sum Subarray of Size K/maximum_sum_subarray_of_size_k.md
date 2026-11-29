# Maximum Sum Subarray of Size K

**Pattern:** Sliding Window (Fixed Size)  
**Difficulty:** Easy

## Problem Statement

Given an array of integers `nums` and an integer `k`, find the maximum sum of any contiguous subarray of size `k`.

Return the maximum sum.

### Examples

**Example 1:**
```python
Input:
nums = [1, 2, 1, 0, 4, 2, 6]
k = 3

Output:
12
```

**Explanation:**

The contiguous subarrays of size 3 are:
- `[1, 2, 1]` → 4
- `[2, 1, 0]` → 3
- `[1, 0, 4]` → 5
- `[0, 4, 2]` → 6
- `[4, 2, 6]` → 12

The maximum sum is **12**.

**Example 2:**
```python
Input:
nums = [4, 2, 7, 1, 8, 3, 6]
k = 3

Output:
17
```

## Solution

```python
def maxSumSubarray(nums, k):
    # Calculate the sum of the first window
    window_sum = sum(nums[:k])
    best = window_sum

    # Slide the window across the array
    for i in range(k, len(nums)):
        # Remove the element leaving the window
        window_sum -= nums[i - k]

        # Add the new element entering the window
        window_sum += nums[i]

        # Update the maximum sum
        best = max(best, window_sum)

    return best


nums = [1, 2, 1, 0, 4, 2, 6]
k = 3

print(maxSumSubarray(nums, k))  # Output: 12
```

## Approach: Fixed-Size Sliding Window

Instead of calculating the sum of every subarray from scratch, maintain a running sum of the current window.

1. Calculate the sum of the first `k` elements.
2. Initialize `best` with the initial window sum.
3. Move the window one position to the right:
   - Subtract the element leaving the window.
   - Add the element entering the window.
4. Update the maximum sum.
5. Return the maximum sum found.

## Complexity Analysis

- **Time Complexity:** O(n) — Each element is processed at most once.
- **Space Complexity:** O(1) — Only a few variables are used.

## Key Takeaway

The Fixed-Size Sliding Window technique avoids redundant calculations by updating the current window instead of recomputing its sum.

**Remember:**
```python
window_sum = window_sum - outgoing_element + incoming_element
```

This pattern is useful for problems involving contiguous subarrays or substrings of a fixed length.
