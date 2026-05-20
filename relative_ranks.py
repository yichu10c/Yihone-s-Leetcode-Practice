"""
LeetCode 506: Relative Ranks
Difficulty: Easy
Topic: Heap (Sorting/Ranking)

Problem:
You are given an integer array score of size n, where score[i] is the score of 
the ith athlete in a competition. All the scores are guaranteed to be unique.

The athletes are placed based on their scores, where the 1st place athlete has 
the highest score, the 2nd place athlete has the 2nd highest score, and so on. 
The placement of each athlete determines their rank:

- The 1st place athlete's rank is "Gold Medal".
- The 2nd place athlete's rank is "Silver Medal".
- The 3rd place athlete's rank is "Bronze Medal".
- For the 4th place to the nth place athlete, their rank is their placement 
  number (i.e., the xth place athlete's rank is "x").

Return an array answer of size n where answer[i] is the rank of the ith athlete.

Examples:
    Input: score = [5,4,3,2,1]
    Output: ["Gold Medal","Silver Medal","Bronze Medal","4","5"]
    Explanation: The placements are [1st, 2nd, 3rd, 4th, 5th].
    
    Input: score = [10,3,8,9,4]
    Output: ["Gold Medal","5","Bronze Medal","Silver Medal","4"]
    Explanation: The placements are [1st, 5th, 3rd, 2nd, 4th].

Constraints:
    - n == score.length
    - 1 <= n <= 10^4
    - 0 <= score[i] <= 10^6
    - All the values in score are unique
"""

from typing import List
import heapq


class Solution:
    def findRelativeRanks(self, score: List[int]) -> List[str]:
        heap = []

        for i in range(len(score)):
            heapq.heappush(heap, (-score[i], i))

        result = ["x"] * len(score)
        medals = ["Gold Medal", "Silver Medal", "Bronze Medal"]

        i=1
        while heap:
            thisScore,thisIndex = heapq.heappop(heap)
            if i<=3:
                result[thisIndex] = medals[i-1]
            else:
                result[thisIndex] = str(i)
            i+=1

        return result


def test_solution():
    solution = Solution()
    
    # Test case 1
    score1 = [5, 4, 3, 2, 1]
    result1 = solution.findRelativeRanks(score1)
    expected1 = ["Gold Medal", "Silver Medal", "Bronze Medal", "4", "5"]
    print(f"Test 1: {result1}")
    print(f"Expected: {expected1}")
    print(f"Pass: {result1 == expected1}\n")
    
    # Test case 2
    score2 = [10, 3, 8, 9, 4]
    result2 = solution.findRelativeRanks(score2)
    expected2 = ["Gold Medal", "5", "Bronze Medal", "Silver Medal", "4"]
    print(f"Test 2: {result2}")
    print(f"Expected: {expected2}")
    print(f"Pass: {result2 == expected2}\n")
    
    # Test case 3 - single athlete
    score3 = [100]
    result3 = solution.findRelativeRanks(score3)
    expected3 = ["Gold Medal"]
    print(f"Test 3: {result3}")
    print(f"Expected: {expected3}")
    print(f"Pass: {result3 == expected3}\n")
    
    # Test case 4 - two athletes
    score4 = [50, 100]
    result4 = solution.findRelativeRanks(score4)
    expected4 = ["Silver Medal", "Gold Medal"]
    print(f"Test 4: {result4}")
    print(f"Expected: {expected4}")
    print(f"Pass: {result4 == expected4}\n")


if __name__ == "__main__":
    test_solution()
