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
        def partition(left: int, right: int, pivot: int) -> int:
            # Move pivot to end
            nums[pivot], nums[right] = nums[right], nums[pivot]
            store_idx = left

            for i in range(left, right):
                if nums[i] < nums[right]:
                    nums[store_idx], nums[i] = nums[i], nums[store_idx]
                    store_idx += 1

            # Move pivot to its final place
            nums[store_idx], nums[right] = nums[right], nums[store_idx]
            return store_idx

        def quick_sort(left: int, right: int):
            if left < right:
                # Randomized pivot to avoid worst case on sorted inputs
                pivot = random.randint(left, right)
                pi = partition(left, right, pivot)
                quick_sort(left, pi - 1)
                quick_sort(pi + 1, right)

        quick_sort(0, len(nums) - 1)
        return nums


    # ═══════════════════════════════════════════════════════════════════
    # Approach 2: Heap Sort (in-place max-heap)
    # ═══════════════════════════════════════════════════════════════════
    def sortArray_heap(self, nums: List[int]) -> List[int]:
        n = len(nums)

        def sift_down(start: int, end: int):
            """Sift down node at index start until it satisfies max-heap property."""
            while start * 2 + 1 <= end:
                left_child = start * 2 + 1
                right_child = start * 2 + 2
                largest = start

                if nums[left_child] > nums[largest]:
                    largest = left_child
                if right_child <= end and nums[right_child] > nums[largest]:
                    largest = right_child

                if largest != start:
                    nums[start], nums[largest] = nums[largest], nums[start]
                    start = largest
                else:
                    break

        # Build max-heap (first build phase: sift down from last non-leaf node)
        for i in range(n // 2 - 1, -1, -1):
            sift_down(i, n - 1)

        # Extract elements from heap one by one
        for end in range(n - 1, 0, -1):
            nums[0], nums[end] = nums[end], nums[0]  # Move max to end
            sift_down(0, end - 1)

        return nums


    # ═══════════════════════════════════════════════════════════════════
    # Approach 3: Merge Sort (top-down, O(n) space)
    # ═══════════════════════════════════════════════════════════════════
    def sortArray_merge(self, nums: List[int]) -> List[int]:
        if len(nums) <= 1:
            return nums

        mid = len(nums) // 2
        left = self.sortArray_merge(nums[:mid])
        right = self.sortArray_merge(nums[mid:])

        return self._merge_arrays(left, right)

    def _merge_arrays(self, a: List[int], b: List[int]) -> List[int]:
        i = j = 0
        result = []
        while i < len(a) and j < len(b):
            if a[i] <= b[j]:
                result.append(a[i])
                i += 1
            else:
                result.append(b[j])
                j += 1
        result.extend(a[i:])
        result.extend(b[j:])
        return result

    # Primary entry point
    def sortArray(self, nums: List[int]) -> List[int]:
        # Using Quick Sort by default (fastest in practice, O(1) space)
        return self.sortArray_quick(nums)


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