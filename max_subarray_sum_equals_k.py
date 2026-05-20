from typing import List


class Solution:
    def maxSubArrayLen(self, nums: List[int], k: int) -> int:
        result=0
        prefix=list()
        prefix.append(0)

        for n in nums:
            prefix.append(prefix[-1]+n)
        
        previousPrefixes={0: 0}
        for i in range(1,len(prefix)):
            current = prefix[i]
            target = current - k

            if target in previousPrefixes:
                result = max(result, i - previousPrefixes[target])

            if current not in previousPrefixes:
                previousPrefixes[current] = i

        return result