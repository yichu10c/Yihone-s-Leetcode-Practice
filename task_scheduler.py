"""
621. Task Scheduler (Medium)

You are given an array of CPU tasks, each labeled with a letter from A to Z, and
a number n. Each CPU interval can be idle or allow the completion of one task.
Tasks can be completed in any order, but there's a constraint: there has to be a
gap of at least n intervals between two tasks with the same label.

Return the minimum number of CPU intervals required to complete all tasks.

Example 1:
Input: tasks = ["A","A","A","B","B","B"], n = 2
Output: 8
Explanation: A possible sequence is: A -> B -> idle -> A -> B -> idle -> A -> B.
After completing task A, you must wait two intervals before doing A again. The
same applies to task B. In the 3rd interval, neither A nor B can be done, so you
idle. By the 4th interval, you can do A again as 2 intervals have passed.

Example 2:
Input: tasks = ["A","C","A","B","D","B"], n = 1
Output: 6
Explanation: A possible sequence is: A -> B -> C -> D -> A -> B.
With a cooling interval of 1, you can repeat a task after just one other task.

Example 3:
Input: tasks = ["A","A","A", "B","B","B"], n = 3
Output: 10
Explanation: A possible sequence is: A -> B -> idle -> idle -> A -> B -> idle -> idle -> A -> B.
There are only two types of tasks, A and B, which need to be separated by 3
intervals. This leads to idling twice between repetitions of these tasks.

Constraints:
- 1 <= tasks.length <= 10^4
- tasks[i] is an uppercase English letter
- 0 <= n <= 100
"""

from collections import Counter
from typing import List
import heapq


class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        
        # Convert to max heap (negate for max heap)
        max_heap = [-cnt for cnt in count.values()]
        heapq.heapify(max_heap)
        
        time = 0
        
        while max_heap:
            temp = []  # Hold tasks processed in this cycle
            cycle_time = 0
            
            # Process up to n+1 tasks in this cycle
            for _ in range(n + 1):
                if max_heap:
                    cnt = -heapq.heappop(max_heap)
                    cnt -= 1  # Do one instance of this task
                    cycle_time += 1
                    
                    if cnt > 0:  # Still has remaining instances
                        temp.append(cnt)
            
            # Push remaining tasks back to heap
            for cnt in temp:
                heapq.heappush(max_heap, -cnt)
            
            # If heap still has tasks, this cycle took n+1 time
            # Otherwise, just the tasks we processed
            time += (n + 1) if max_heap else cycle_time
        
        return time


# --- Tests ---
if __name__ == "__main__":
    sol = Solution()

    # Example 1: A -> B -> idle -> A -> B -> idle -> A -> B
    assert sol.leastInterval(["A","A","A","B","B","B"], 2) == 8

    # Example 2: A -> B -> C -> D -> A -> B
    assert sol.leastInterval(["A","C","A","B","D","B"], 1) == 6

    # Example 3: A -> B -> idle -> idle -> A -> B -> idle -> idle -> A -> B
    assert sol.leastInterval(["A","A","A","B","B","B"], 3) == 10

    print("All tests passed!")
