from typing import List
import copy


class Solution:
    def minSwaps(self, grid: List[List[int]]) -> int:
        self.previousGrids = set()
        self.minimumSwaps = float('inf')
        result = self.backtrack(grid, 0)
        return result if result != float('inf') else -1

    def backtrack(self, grid: List[List[int]], currentSwaps: int) -> int:
        if self.validateGrid(grid) == True:
            self.minimumSwaps = min(self.minimumSwaps, currentSwaps)
            return self.minimumSwaps

        # Convert grid to hashable tuple representation
        grid_tuple = tuple(tuple(row) for row in grid)
        
        if grid_tuple not in self.previousGrids:
            self.previousGrids.add(grid_tuple)
            for i in range(0, len(grid) - 1):
                self.backtrack(self.swap(grid, i, i + 1), currentSwaps + 1)
        
        return self.minimumSwaps

    def swap(self, grid: List[List[int]], j: int, k: int) -> List[List[int]]:
        result = copy.deepcopy(grid)

        temp = result[j]
        result[j] = result[k]
        result[k] = temp

        return result

    def validateGrid(self, grid: List[List[int]]) -> bool:
        result = True

        for n in range(0, len(grid)):
            thisRow = grid[n]
            # Check that all elements after position n are zeros
            trailing_elements = thisRow[n+1:]
            if trailing_elements:  # Only check if there are trailing elements
                result = result and all(x == 0 for x in trailing_elements)
        
        return result


# Test cases
if __name__ == "__main__":
    solution = Solution()
    
    # Test case
    test_grid = [[0,0,1], [1,1,0], [1,0,0]]
    print(f"Input: {test_grid}")
    result = solution.minSwaps(test_grid)
    print(f"Output: {result}")
