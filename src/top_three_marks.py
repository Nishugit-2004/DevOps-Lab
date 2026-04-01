"""
Find the top 3 highest unique student marks using two approaches:
1) Sorting-based approach
2) Optimized approach without full sorting (single pass)

The script prints results as Python lists, and includes a short complexity
comparison for both methods.
"""

from typing import List


def top_three_unique_sorting(marks: List[int]) -> List[int]:
    """
    Approach 1 (sorting):
    - Remove duplicates using a set.
    - Sort unique marks in descending order.
    - Return first 3 values (or fewer if not available).

    Time Complexity: O(N + U log U), where U is number of unique marks.
    Space Complexity: O(U)
    """
    unique_marks = set(marks)
    sorted_desc = sorted(unique_marks, reverse=True)
    return sorted_desc[:3]


def top_three_unique_optimized(marks: List[int]) -> List[int]:
    """
    Approach 2 (optimized, no full sorting):
    - Traverse once, tracking the top three distinct values.
    - Ignore duplicates with a 'seen' set.

    Time Complexity: O(N)
    Space Complexity: O(U) for deduplication set (or O(1) extra without explicit set,
                     but duplicate handling becomes less direct).
    """
    seen = set()
    first = second = third = None

    for mark in marks:
        # Skip duplicates so we only consider each unique mark once.
        if mark in seen:
            continue
        seen.add(mark)

        # Update top-3 slots in descending order.
        if first is None or mark > first:
            third = second
            second = first
            first = mark
        elif second is None or mark > second:
            third = second
            second = mark
        elif third is None or mark > third:
            third = mark

    result = [value for value in (first, second, third) if value is not None]
    return result


def print_comparison() -> None:
    """Print a brief comparison of both approaches."""
    print("\nComparison:")
    print("1) Sorting approach")
    print("   - Time: O(N + U log U)")
    print("   - Space: O(U)")
    print("   - Prefer when readability is primary and sorting cost is acceptable.")

    print("2) Optimized single-pass approach")
    print("   - Time: O(N)")
    print("   - Space: O(U)")
    print("   - Prefer for large inputs when avoiding full sort matters.")


def solve() -> None:
    """
    Input format:
    - Line 1: integer N (number of students)
    - Line 2: N space-separated integers (marks)

    Output format:
    - Prints top marks list for each approach as Python lists.
    """
    n = int(input().strip())
    marks = list(map(int, input().split()))

    # Respect N even if extra values are provided.
    marks = marks[:n]

    sorting_result = top_three_unique_sorting(marks)
    optimized_result = top_three_unique_optimized(marks)

    print(sorting_result)
    print(optimized_result)

    # Optional explanatory section.
    print_comparison()


if __name__ == "__main__":
    solve()
