from typing import List

class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        result = 0

        # We need to initiate a prefix array that has the number of 0's and 1's before an index
        prefix = [(0, 0)]

        for n in nums:
            numZero, numOne = prefix[-1]
            if n == 0:
                prefix.append((numZero + 1, numOne))
            else:
                prefix.append((numZero, numOne + 1))

        diffIndex = {}
        for i, (zeros, ones) in enumerate(prefix):
            diff = zeros - ones
            if diff in diffIndex:
                result = max(result, i - diffIndex[diff])
            else:
                diffIndex[diff] = i

        return result