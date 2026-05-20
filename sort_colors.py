from typing import List

class Solution:
    """
    LeetCode 75: Sort Colors
    https://leetcode.com/problems/sort-colors/

    Core Concept: Two-Pointer Partitioning (Dutch National Flag Problem)
    Why it matters: Single-pass O(n) solution with O(1) space, not O(n log n).
                   Maintains three pointer boundaries: low, mid, high.

    Key Insights:
    - Three-way partition: [0..low-1] = 0s, [low..mid-1] = 1s, [high+1..end] = 2s
    - mid pointer explores the array; swap with low or high accordingly
    - When we swap mid with low, we know the element is 0, so increment both
    - When we swap mid with high, element could be 0/1/2, so only decrement high
      (mid stays put to re-examine the swapped element)
    - Do NOT use sort() — the constraint is single-pass linear time!

    Complexity:
    - Time:  O(n) — single pass
    - Space: O(1) — in-place
    """
    def sortColors(self, nums: List[int]) -> None:
        low, mid, high = 0, 0, len(nums) - 1

        while mid <= high:
            if nums[mid] == 0:
                # Swap with low; both low and mid move forward
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1
            elif nums[mid] == 1:
                # Just move mid forward (1 is in the middle section)
                mid += 1
            else:  # nums[mid] == 2
                # Swap with high; mid stays put to re-examine swapped element
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1


# ── Helper functions for testing ──────────────────────────────────────────────

def print_state(nums: List[int], low: int, mid: int, high: int, label: str = ""):
    if label:
        print(f"  {label}: ", end="")
    else:
        print(f"  [{low},{mid},{high}]: ", end="")
    print(nums)

if __name__ == "__main__":
    sol = Solution()

    # Test 1: [2,0,2,1,1,0] → [0,0,1,1,2,2]
    a = [2,0,2,1,1,0]
    print(f"Before: {a}")
    sol.sortColors(a)
    print(f"After:  {a}")
    print()

    # Test 2: [2,0,1] → [0,1,2]
    b = [2, 0, 1]
    sol.sortColors(b)
    print(f"[2,0,1] → {b}")

    # Test 3: All same
    c = [0, 0, 0]
    sol.sortColors(c)
    print(f"[0,0,0] → {c}")

    # Test 4: Reverse sorted (worst case for naive)
    d = [2, 2, 2, 1, 1, 1, 0, 0, 0]
    sol.sortColors(d)
    print(f"[2,2,2,1,1,1,0,0,0] → {d}")