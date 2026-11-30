"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    result = lst.copy()

    for i in range(len(result) - 1):
        swapped = False

        # Compare neighboring values and swap if they're out of order.
        for j in range(len(result) - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True

        # Stop if no swaps were needed.
        if not swapped:
            break

    return result


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Lists with zero or one item are already sorted.
    if len(lst) <= 1:
        return lst.copy()

    middle = len(lst) // 2

    # Split the list and sort each half.
    left = merge_sort(lst[:middle])
    right = merge_sort(lst[middle:])

    return merge(left, right)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    result = []
    i = 0
    j = 0

    # Compare both halves and add the smaller value.
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add any values left over.
    result.extend(left[i:])
    result.extend(right[j:])

    return result


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")

    numbers = [42, 17, 63, 9, 35, 28, 51, 12]

    print("Original:", numbers)
    print("Bubble Sort:", bubble_sort(numbers))
    print("Merge Sort:", merge_sort(numbers))

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")

    latency_ms = [105, 74, 92, 116, 88, 74, 130, 101]

    bubble_result = bubble_sort(latency_ms)
    merge_result = merge_sort(latency_ms)

    print("Original latency values:", latency_ms)
    print("Bubble Sort:", bubble_result)
    print("Merge Sort:", merge_result)
    print("Results match:", bubble_result == merge_result)

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    edge_cases = [
        ("Empty list", []),
        ("Already sorted", [1, 2, 3, 4]),
        ("Reverse sorted", [9, 7, 5, 3]),
        ("Duplicate values", [5, 2, 5, 1, 2]),
        ("Single element", [10])
    ]

    for name, values in edge_cases:
        bubble_result = bubble_sort(values)
        merge_result = merge_sort(values)

        print(f"\n{name}:")
        print("Original:", values)
        print("Bubble Sort:", bubble_result)
        print("Merge Sort:", merge_result)
        print("Results correct:", bubble_result == merge_result == sorted(values))

    # Both algorithms handle empty and single-item lists without changes.
    # Bubble Sort exits early for sorted lists.
    # Both algorithms correctly handle duplicates and reversed lists.


if __name__ == "__main__":
    main()