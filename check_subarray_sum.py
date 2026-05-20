from typing import List

class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        # Special case for k == 0: we need two consecutive zeros
        if k == 0:
            for i in range(len(nums) - 1):
                if nums[i] == 0 and nums[i + 1] == 0:
                    return True
            return False

        prefix = [0]
        for n in nums:
            prefix.append(prefix[-1] + n)

        seenBefore = {0: 0}
        for i in range(len(nums)):
            remainder = prefix[i + 1] % k
            if remainder in seenBefore:
                if i + 1 - seenBefore[remainder] >= 2:
                    return True
            else:
                seenBefore[remainder] = i + 1

        return False
