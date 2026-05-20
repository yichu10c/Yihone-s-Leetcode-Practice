from typing import List

class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        toInsert = 0
        unique = set()
        for n in nums:
            if n not in unique:
                nums[toInsert] = n
                toInsert += 1
            unique.add(n)
        return toInsert


# Test case
if __name__ == "__main__":
    solution = Solution()
    test_nums = [1, 1, 2, 2, 3, 4, 4, 5]
    result = solution.removeDuplicates(test_nums)
    print(f"Length of unique elements: {result}")
    print(f"Modified array: {test_nums[:result]}")
