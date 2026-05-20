from typing import List


class Solution:
    def validMountainArray(self, arr: List[int]) -> bool:
        if len(arr) < 3:
            return False
        
        if max(arr) == arr[0] or max(arr) == arr[-1]:
            return False

        reached_summit = False
        for i in range(1, len(arr)):
            current = arr[i]
            previous = arr[i - 1]

            if not reached_summit and current <= previous:
                reached_summit = True

            if reached_summit and current >= previous:
                return False

        return True


# Test cases
if __name__ == "__main__":
    solution = Solution()
    
    # Test 1: Valid mountain
    test1 = [0, 3, 2, 1]
    print(f"Input: {test1}")
    result1 = solution.validMountainArray(test1)
    print(f"Output: {result1}, Expected: True\n")
    
    # Test 2: Not a mountain - no descent
    test2 = [0, 1, 2, 3]
    print(f"Input: {test2}")
    result2 = solution.validMountainArray(test2)
    print(f"Output: {result2}, Expected: False\n")
    
    # Test 3: Not a mountain - no ascent
    test3 = [3, 2, 1, 0]
    print(f"Input: {test3}")
    result3 = solution.validMountainArray(test3)
    print(f"Output: {result3}, Expected: False\n")
    
    # Test 4: Valid mountain
    test4 = [0, 1, 2, 3, 2, 1, 0]
    print(f"Input: {test4}")
    result4 = solution.validMountainArray(test4)
    print(f"Output: {result4}, Expected: True\n")
    
    # Test 5: Not a mountain - plateau at top
    test5 = [0, 1, 2, 2, 1]
    print(f"Input: {test5}")
    result5 = solution.validMountainArray(test5)
    print(f"Output: {result5}, Expected: False\n")
    
    # Test 6: Too short
    test6 = [0, 1]
    print(f"Input: {test6}")
    result6 = solution.validMountainArray(test6)
    print(f"Output: {result6}, Expected: False\n")
    
    # Test 7: Not a mountain - goes up then down then up
    test7 = [0, 2, 1, 2]
    print(f"Input: {test7}")
    result7 = solution.validMountainArray(test7)
    print(f"Output: {result7}, Expected: False\n")
