from typing import List


class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        result=list()

        carry = True
        for i in range(len(digits)-1,-1,-1):
            if carry == True:
                toAdd = digits[i]+1
                toAdd = toAdd%10
                result.append(toAdd)

                if toAdd ==0:
                    carry = True
                else:
                    carry = False
            elif carry == False:
                result.append(digits[i])

        if carry == True:
            result.append(1)
        
        return result[::-1]


# Test cases
if __name__ == "__main__":
    solution = Solution()
    
   
    # Test 2: Carry at end
    test2 = [1, 2, 9]
    print(f"Input: {test2}")
    result2 = solution.plusOne(test2)
    print(f"Output: {result2}, Expected: [1, 3, 0]\n")
    
    # Test 3: All 9s - carry propagates
    test3 = [9, 9, 9]
    print(f"Input: {test3}")
    result3 = solution.plusOne(test3)
    print(f"Output: {result3}, Expected: [1, 0, 0, 0]\n")
    
    # Test 4: Single digit
    test4 = [0]
    print(f"Input: {test4}")
    result4 = solution.plusOne(test4)
    print(f"Output: {result4}, Expected: [1]\n")
    
    # Test 5: Single 9
    test5 = [9]
    print(f"Input: {test5}")
    result5 = solution.plusOne(test5)
    print(f"Output: {result5}, Expected: [1, 0]\n")
    
    # Test 6: Multiple carries
    test6 = [8, 9, 9, 9]
    print(f"Input: {test6}")
    result6 = solution.plusOne(test6)
    print(f"Output: {result6}, Expected: [9, 0, 0, 0]\n")
        