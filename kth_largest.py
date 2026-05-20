"""
LeetCode 215: Kth Largest Element in an Array
Difficulty: Medium
Topic: Heap (Core Pattern - Finding Kth Largest)

Problem:
Given an integer array nums and an integer k, return the kth largest element 
in the array.

Note that it is the kth largest element in the sorted order, not the kth 
distinct element.

Can you solve it without sorting?

Examples:
    Input: nums = [3,2,1,5,6,4], k = 2
    Output: 5
    Explanation: In sorted order: [1,2,3,4,5,6]. 2nd largest is 5.
    
    Input: nums = [3,2,3,1,2,4,5,5,6], k = 4
    Output: 4
    Explanation: In sorted order: [1,2,2,3,3,4,5,5,6]. 4th largest is 4.

Constraints:
    - 1 <= k <= nums.length <= 10^5
    - -10^4 <= nums[i] <= 10^4
"""

from typing import List
import heapq


class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap=[]
        for n in nums:
                heapq.heappush(heap,-n)
        i=1
        while i<k:
            heapq.heappop(heap)
            i+=1

        return heapq.heappop(heap)*-1


def test_solution():
    solution = Solution()
    

    # Test case 2
    nums2 = [3, 2, 3, 1, 2, 4, 5, 5, 6]
    k2 = 4
    result2 = solution.findKthLargest(nums2, k2)
    expected2 = 4
    print(f"Test 2: {result2}")
    print(f"Expected: {expected2}")
    print(f"Pass: {result2 == expected2}\n")
    
    # Test case 3 - k = 1 (largest)
    nums3 = [1, 2, 3, 4, 5]
    k3 = 1
    result3 = solution.findKthLargest(nums3, k3)
    expected3 = 5
    print(f"Test 3: {result3}")
    print(f"Expected: {expected3}")
    print(f"Pass: {result3 == expected3}\n")
    
    # Test case 4 - k = n (smallest)
    nums4 = [1, 2, 3, 4, 5]
    k4 = 5
    result4 = solution.findKthLargest(nums4, k4)
    expected4 = 1
    print(f"Test 4: {result4}")
    print(f"Expected: {expected4}")
    print(f"Pass: {result4 == expected4}\n")
    
    # Test case 5 - negative numbers
    nums5 = [-1, -5, 3, 2, 0]
    k5 = 2
    result5 = solution.findKthLargest(nums5, k5)
    expected5 = 2
    print(f"Test 5: {result5}")
    print(f"Expected: {expected5}")
    print(f"Pass: {result5 == expected5}\n")


if __name__ == "__main__":
    test_solution()
