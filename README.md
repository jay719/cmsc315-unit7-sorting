# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort. I implemented both
algorithms in Python and tested them using different datasets, including
network latency measurements.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Implemented and tested Bubble Sort and Merge Sort.
2. Used two different datasets to compare sorting results.
3. Tested empty, sorted, reverse-sorted, duplicate, and single-item lists.
4. Compared both algorithms' time complexity and memory requirements.
5. Used network latency measurements as a real-world sorting example.

## Discussion Board Reflection

Implementing Bubble Sort and Merge Sort helped me see how two algorithms
can produce the same results while taking completely different approaches.
Bubble Sort was easier to follow because it compares neighboring values
and swaps them until everything is ordered. I especially liked seeing
how the early-exit condition could prevent unnecessary passes.

Merge Sort was more challenging because of the recursion and keeping
track of the indexes when combining the sorted halves. I had to make
sure that any remaining values were added after one half was exhausted.
Testing different edge cases helped me check that both algorithms
worked correctly, even with empty lists and duplicate values.

The biggest difference between them is scalability. Bubble Sort has
O(n²) average and worst-case time complexity, while Merge Sort
maintains O(n log n). Bubble Sort uses less additional memory and can
be efficient for very small or already sorted lists, but Merge Sort
is a better choice for larger datasets. For my network latency example,
I would prefer Merge Sort when sorting thousands of measurements,
even with the additional memory it requires.