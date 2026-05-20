"""
Queue and Heap (Priority Queue) Problems - Practice List
Progress from easier to harder concepts
"""

# ============= QUEUE PROBLEMS =============

# Easy - Queue Basics
"""
1. Implement Queue using Stacks (LC 232)
   - Learn: Basic queue operations using stacks
   
2. Number of Recent Calls (LC 933)
   - Learn: Sliding window with queue
   
3. Time Needed to Buy Tickets (LC 2073)
   - Learn: Queue simulation
"""

# Medium - Queue Applications
"""
4. Design Circular Queue (LC 622)
   - Learn: Fixed-size queue implementation
   
5. Moving Average from Data Stream (LC 346)
   - Learn: Queue for running averages
   
6. Reveal Cards In Increasing Order (LC 950)
   - Learn: Queue manipulation
"""


# ============= HEAP PROBLEMS =============

# Easy - Heap Basics
"""
7. Kth Largest Element in a Stream (LC 703)
   - Learn: Min heap basics, maintaining k largest
   
8. Last Stone Weight (LC 1046)
   - Learn: Max heap operations
   
9. Relative Ranks (LC 506)
   - Learn: Heap for sorting/ranking
"""

# Medium - Heap Core Patterns
"""
10. Kth Largest Element in an Array (LC 215)
    - Learn: Quick select vs heap, finding kth largest
    
11. Top K Frequent Elements (LC 347)
    - Learn: Frequency counting + heap
    
12. K Closest Points to Origin (LC 973)
    - Learn: Distance calculation + heap
    
13. Reorganize String (LC 767)
    - Learn: Greedy + heap for arrangement
"""

# Medium - Advanced Heap
"""
14. Task Scheduler (LC 621)
    - Learn: Greedy scheduling with heap
    
15. Kth Smallest Element in a Sorted Matrix (LC 378)
    - Learn: Min heap with matrix navigation
    
16. Meeting Rooms II (LC 253)
    - Learn: Interval scheduling with heap
"""

# Hard - Multi-Heap Patterns
"""
17. Find Median from Data Stream (LC 295)
    - Learn: Two heaps (max + min) pattern
    
18. Sliding Window Median (LC 480)
    - Learn: Two heaps + lazy deletion
    
19. Merge K Sorted Lists (LC 23)
    - Learn: Heap for k-way merge
"""


# ============= RECOMMENDED PROGRESSION =============
"""
Week 1: Problems 1-6 (Queue basics and applications)
Week 2: Problems 7-9 (Heap basics)
Week 3: Problems 10-13 (Core heap patterns - MOST IMPORTANT)
Week 4: Problems 14-16 (Advanced single heap)
Week 5: Problems 17-19 (Multi-heap patterns)

Key Python Tools:
- Queue: from collections import deque
- Min Heap: import heapq (default in Python)
- Max Heap: Use negative values with heapq
"""

if __name__ == "__main__":
    print("Queue & Heap Practice Progression")
    print("=" * 50)
    print("\nStart with Queue basics (1-6)")
    print("Then master Heap patterns (7-19)")
    print("\nFocus on problems 10-13 - these cover")
    print("the most common heap interview patterns!")
