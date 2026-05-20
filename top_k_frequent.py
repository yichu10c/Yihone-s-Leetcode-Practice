"""
LeetCode 347: Top K Frequent Elements
Difficulty: Medium
Topic: Heap (Core Pattern - Frequency Counting + Heap)

Problem:
Given an integer array nums and an integer k, return the k most frequent 
elements. You may return the answer in any order.

Follow up: Your algorithm's time complexity must be better than O(n log n), 
where n is the array's size.

Examples:
    Input: nums = [1,1,1,2,2,3], k = 2
    Output: [1,2]
    Explanation: 1 appears 3 times, 2 appears 2 times, 3 appears 1 time.
    
    Input: nums = [1], k = 1
    Output: [1]
    
    Input: nums = [1,2,1,2,1,2,3,1,3,2], k = 2
    Output: [1,2]
    Explanation: 1 appears 4 times, 2 appears 4 times, 3 appears 2 times.

Constraints:
    - 1 <= nums.length <= 10^5
    - -10^4 <= nums[i] <= 10^4
    - k is in the range [1, the number of unique elements in the array]
    - It is guaranteed that the answer is unique
"""

from typing import List
import heapq
from collections import Counter


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result=list()
        numOcc = dict()
        for n in nums:
            if n not in numOcc:
                numOcc[n]=-1
            else:
                numOcc[n]-=1

        numOcc = sorted(numOcc.items(), key=lambda x: x[1])

        i=1
        for number,occ in numOcc:
            if i >k:
                return result

            result.append(number)
            i+=1

        return result


def test_solution():
    solution = Solution()
    
    # Test case 1
    nums1 = [1, 1, 1, 2, 2, 3]
    k1 = 2
    result1 = solution.topKFrequent(nums1, k1)
    expected1 = [1, 2]
    print(f"Test 1: {sorted(result1)}")
    print(f"Expected: {sorted(expected1)}")
    print(f"Pass: {sorted(result1) == sorted(expected1)}\n")
    
    # Test case 2
    nums2 = [1]
    k2 = 1
    result2 = solution.topKFrequent(nums2, k2)
    expected2 = [1]
    print(f"Test 2: {result2}")
    print(f"Expected: {expected2}")
    print(f"Pass: {result2 == expected2}\n")
    
    # Test case 3
    nums3 = [1, 2, 1, 2, 1, 2, 3, 1, 3, 2]
    k3 = 2
    result3 = solution.topKFrequent(nums3, k3)
    expected3 = [1, 2]
    print(f"Test 3: {sorted(result3)}")
    print(f"Expected: {sorted(expected3)}")
    print(f"Pass: {sorted(result3) == sorted(expected3)}\n")
    
    # Test case 4 - all same frequency
    nums4 = [1, 2, 3]
    k4 = 2
    result4 = solution.topKFrequent(nums4, k4)
    print(f"Test 4: {sorted(result4)}")
    print(f"Expected: any 2 elements")
    print(f"Pass: {len(result4) == 2}\n")
    
    # Test case 5 - negative numbers
    nums5 = [-1, -1, 2, 2, 2, 3]
    k5 = 2
    result5 = solution.topKFrequent(nums5, k5)
    expected5 = [2, -1]
    print(f"Test 5: {sorted(result5)}")
    print(f"Expected: {sorted(expected5)}")
    print(f"Pass: {sorted(result5) == sorted(expected5)}\n")


if __name__ == "__main__":
    test_solution()
