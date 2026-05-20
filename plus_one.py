from typing import List
import copy

class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        carry = 1  # start with the +1
        for i in range(len(digits)-1, -1, -1):
            digits[i] += carry
            carry = digits[i] // 10  # 1 if overflow, 0 otherwise
            digits[i] %= 10          # keep only the last digit

        if carry:  # if there is still a carry, add at the front
            digits.insert(0, 1)

        return digits


# Test cases
if __name__ == "__main__":
    solution = Solution()
    
    # Test 1: [1,2,3] -> [1,2,4]
    test1 = [1, 2, 3]
    print(f"Input: {test1}")
    result1 = solution.plusOne(test1)
    print(f"Output: {result1}\n")
    
    # Test 2: [9,9,9] -> [1,0,0,0]
    test2 = [9, 9, 9]
    print(f"Input: {test2}")
    result2 = solution.plusOne(test2)
    print(f"Output: {result2}")
