"""
LeetCode 973: K Closest Points to Origin
Difficulty: Medium
Topic: Heap (Core Pattern - Distance Calculation + Heap)

Problem:
Given an array of points where points[i] = [xi, yi] represents a point on the 
X-Y plane and an integer k, return the k closest points to the origin (0, 0).

The distance between two points on the X-Y plane is the Euclidean distance 
(i.e., √(x1 - x2)² + (y1 - y2)²).

You may return the answer in any order. The answer is guaranteed to be unique 
(except for the order that it is in).

Examples:
    Input: points = [[1,3],[-2,2]], k = 1
    Output: [[-2,2]]
    Explanation:
    The distance between (1, 3) and the origin is sqrt(10).
    The distance between (-2, 2) and the origin is sqrt(8).
    Since sqrt(8) < sqrt(10), (-2, 2) is closer to the origin.
    We only want the closest k = 1 points from the origin, so the answer is just [[-2,2]].
    
    Input: points = [[3,3],[5,-1],[-2,4]], k = 2
    Output: [[3,3],[-2,4]]
    Explanation: The answer [[-2,4],[3,3]] would also be accepted.

Constraints:
    - 1 <= k <= points.length <= 10^4
    - -10^4 <= xi, yi <= 10^4
"""

import math
from typing import List
import heapq


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []

        for coordinate in points:
            x = coordinate[0]
            y = coordinate[1]

            distance = x**2 + y**2  # Squared distance (no sqrt needed)
            heapq.heappush(heap, (distance, coordinate))

        result = []
        for _ in range(k):
            distance, coordinate = heapq.heappop(heap)
            result.append(coordinate)
        
        return result



def test_solution():
    solution = Solution()
    
    # Test case 1
    points1 = [[1, 3], [-2, 2]]
    k1 = 1
    result1 = solution.kClosest(points1, k1)
    expected1 = [[-2, 2]]
    print(f"Test 1: {result1}")
    print(f"Expected: {expected1}")
    print(f"Pass: {result1 == expected1}\n")
    
    # Test case 2
    points2 = [[3, 3], [5, -1], [-2, 4]]
    k2 = 2
    result2 = solution.kClosest(points2, k2)
    expected2 = [[3, 3], [-2, 4]]
    # Sort for comparison since order doesn't matter
    result2_sorted = sorted(result2)
    expected2_sorted = sorted(expected2)
    print(f"Test 2: {result2_sorted}")
    print(f"Expected: {expected2_sorted}")
    print(f"Pass: {result2_sorted == expected2_sorted}\n")
    
    # Test case 3 - k equals all points
    points3 = [[1, 1], [2, 2], [3, 3]]
    k3 = 3
    result3 = solution.kClosest(points3, k3)
    print(f"Test 3: {sorted(result3)}")
    print(f"Expected: all points")
    print(f"Pass: {len(result3) == 3}\n")
    
    # Test case 4 - single point
    points4 = [[0, 1]]
    k4 = 1
    result4 = solution.kClosest(points4, k4)
    expected4 = [[0, 1]]
    print(f"Test 4: {result4}")
    print(f"Expected: {expected4}")
    print(f"Pass: {result4 == expected4}\n")
    
    # Test case 5 - negative coordinates
    points5 = [[-5, 4], [-3, 2], [-6, 7], [0, 2]]
    k5 = 2
    result5 = solution.kClosest(points5, k5)
    # Distances: (-5,4)=41, (-3,2)=13, (-6,7)=85, (0,2)=4
    # Closest 2: (0,2) and (-3,2)
    expected5_set = {(0, 2), (-3, 2)}
    result5_set = {tuple(p) for p in result5}
    print(f"Test 5: {sorted(result5)}")
    print(f"Expected: [[0,2], [-3,2]] in any order")
    print(f"Pass: {result5_set == expected5_set}\n")


if __name__ == "__main__":
    test_solution()
