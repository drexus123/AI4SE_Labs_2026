# MergeSort code documentation

This document describes [`MergeSort.java`](../Task_4/MergeSort.java), a standalone Java implementation of recursive merge sort for integer arrays.

## How it works

`sort(int[] values)` rejects `null`, returns immediately for arrays with fewer than two elements, then allocates one temporary buffer and starts the recursive sort. The helper divides each range in half until it reaches single-element ranges, which are already sorted. It then merges the two sorted halves back into the original array.

During merging, the current range is copied to the buffer. Two indices track the left and right halves, and the smaller next value is written back. Remaining values from either half are copied afterward. Choosing the left value when values are equal preserves merge stability.

## Complexity and behavior

- Time: `O(n log n)` for best, average, and worst cases.
- Extra space: `O(n)` for the buffer, plus `O(log n)` recursive call stack.
- `sort` rearranges the supplied array in place; it does not return a new array.
- Passing `null` throws `NullPointerException`.
