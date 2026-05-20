from typing import List

class Solution:
    """
    LeetCode 56: Merge Intervals
    https://leetcode.com/problems/merge-intervals/

    Core Concept: Greedy & Sorting Coordinates
    Why it matters: A classic interview favorite. Sort intervals by start time,
                   then iterate linearly to merge overlapping ones.

    Key Insights:
    - Sorting by start time is the critical step — reduces O(n^2) to O(n log n)
    - When intervals overlap (current.start <= last.end), extend the last.end
    - When they don't overlap, append a new interval

    Complexity:
    - Time:  O(n log n) due to sorting
    - Space: O(n) for the result array (or O(1) if modifying in-place)
    """
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []

        # Sort by start coordinate
        intervals.sort(key=lambda x: x[0])

        merged = [intervals[0]]

        for start, end in intervals[1:]:
            last_end = merged[-1][1]

            if start <= last_end:
                # Overlapping — extend the last interval
                merged[-1][1] = max(last_end, end)
            else:
                # No overlap — append new interval
                merged.append([start, end])

        return merged


# ── Helper functions for testing ──────────────────────────────────────────────

if __name__ == "__main__":
    sol = Solution()

    # Example 1: [[1,3],[2,6],[8,10],[15,18]] → [[1,6],[8,10],[15,18]]
    print(sol.merge([[1,3],[2,6],[8,10],[15,18]]))

    # Example 2: [[1,4],[4,5]] → [[1,5]]
    print(sol.merge([[1,4],[4,5]]))

    # Edge case: single interval
    print(sol.merge([[5,10]]))

    # Edge case: fully overlapping
    print(sol.merge([[1,10],[2,3],[4,5]]))  # → [[1,10]]