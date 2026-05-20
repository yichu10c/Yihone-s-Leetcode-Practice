from typing import List

class Solution:
    """
    LeetCode 179: Largest Number
    https://leetcode.com/problems/largest-number/

    Core Concept: Custom Comparator
    Why it matters: Sort numbers based on how they concatenate, not their value.
                   e.g., compare "330" vs "303" for 3 and 30. Tests transitive sorting.

    Key Insights:
    - Convert all numbers to strings
    - Sort with custom comparator: a comes before b if "ab" > "ba" (descending)
    - Corner case: if largest concatenation is "0...", return "0" (all zeros)
    - Python: use functools.cmp_to_key for custom comparator

    Complexity:
    - Time:  O(n log n) where n = number of integers
    - Space: O(n) for string conversion + sorted result
    """
    def largestNumber(self, nums: List[int]) -> str:
        from functools import cmp_to_key

        # Convert all to strings for concatenation comparison
        strs = list(map(str, nums))

        # Custom comparator: a before b if "ab" is larger than "ba"
        def compare(a: str, b: str) -> int:
            if a + b > b + a:
                return -1   # a should come before b
            elif a + b < b + a:
                return 1    # b should come before a
            else:
                return 0

        # Sort strings using custom comparator
        strs.sort(key=cmp_to_key(compare))

        # Edge case: all zeros — avoid leading zeros like "00..."
        if strs[0] == "0":
            return "0"

        return "".join(strs)


# ── Helper functions for testing ──────────────────────────────────────────────

if __name__ == "__main__":
    sol = Solution()

    # Example: [10,2] → "210" (2+10=210 is larger than 10+2=102)
    print(sol.largestNumber([10, 2]))

    # Example: [3,30,34,5,9] → "9534330"
    print(sol.largestNumber([3, 30, 34, 5, 9]))

    # All same
    print(sol.largestNumber([1, 1, 1]))  # → "111"

    # Single element
    print(sol.largestNumber([0]))  # → "0"
    print(sol.largestNumber([0, 0, 0]))  # → "0"

    # Tricky: [3, 30, 34, 5, 9] — 9 is largest first digit, so it goes front