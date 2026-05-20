from typing import List
import random

class Solution:
    """
    LeetCode 912: Sort an Array
    https://leetcode.com/problems/sort-an-array/

    Core Concept: Implementation of Classic Sorting Algorithms from Scratch
    Why it matters: The ultimate playground to implement Quick Sort, Heap Sort, etc.
                   No built-in sort() allowed — master the mechanics under the hood.

    We implement:
    1. Quick Sort (with handling for duplicates via median-of-three pivot)
    2. Heap Sort (in-place max-heap)
    3. Merge Sort (top-down, O(n) extra space)

    Complexity:
    - Quick Sort:  O(n log n) average, O(n^2) worst (mitigated with random pivot)
    - Heap Sort:   O(n log n) guaranteed, O(1) space
    - Merge Sort:  O(n log n) guaranteed, O(n) space
    """

    # ═══════════════════════════════════════════════════════════════════
    # Approach 1: Quick Sort (randomized, handles duplicates well)
    # ═══════════════════════════════════════════════════════════════════
    def sortArray_quick(self, nums: List[int]) -> List[int]:
        # TODO: Implement quick sort here
        pass


    # ═══════════════════════════════════════════════════════════════════
    # Approach 2: Heap Sort (in-place max-heap)
    # ═══════════════════════════════════════════════════════════════════
    def sortArray_heap(self, nums: List[int]) -> List[int]:
        # TODO: Implement heap sort here
        pass


    # ═══════════════════════════════════════════════════════════════════
    # Approach 3: Merge Sort (top-down, O(n) space)
    # ═══════════════════════════════════════════════════════════════════
    def sortArray_merge(self, nums: List[int]) -> List[int]:
        # TODO: Implement merge sort here
        pass

    # Primary entry point
    def sortArray(self, nums: List[int]) -> List[int]:
        # Choose your implementation: sortArray_quick / sortArray_heap / sortArray_merge
        pass


# ── Helper functions for testing ──────────────────────────────────────────────

if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        [5, 2, 9, 1, 5, 6],
        [1, 2, 3, 4, 5],        # Already sorted
        [5, 4, 3, 2, 1],        # Reverse sorted
        [3, 3, 3, 3],           # All duplicates
        [1],                    # Single element
        [],                    # Empty
        [0, 0, 1, 0, 0, 0],    # Many zeros
        [2, 0, 2, 1, 1, 0],    # Sort Colors pattern
    ]

    for tc in test_cases:
        original = tc.copy()
        print(f"Input:  {original}")
        print(f"Output: {sol.sortArray(tc)}")
        print()