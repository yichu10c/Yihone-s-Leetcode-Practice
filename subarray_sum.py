from typing import List

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        result = 0
        numSumOcc = dict()

        # We need to create a prefix array that tracks the current prefix sum
        prefix = list()
        prefix.append(0)
        numSumOcc[0] = 1

        for n in nums:
            # Add current number to prefix first
            prefix.append(prefix[-1] + n)
            # Check if (current prefix - k) exists in map
            lookingFor = prefix[-1] - k
            if lookingFor in numSumOcc:
                result += numSumOcc[lookingFor]
            # Add current prefix to map
            numSumOcc[prefix[-1]] = numSumOcc.get(prefix[-1], 0) + 1

        return result
