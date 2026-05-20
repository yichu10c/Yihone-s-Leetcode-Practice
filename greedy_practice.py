"""
Greedy Algorithm Problems - Practice List
Progress from easier to harder concepts
"""

# ============= BASIC GREEDY =============

# Easy - Greedy Foundations
"""
1. Best Time to Buy and Sell Stock (LC 121)
   - Learn: Single pass greedy, track minimum
   
2. Merge Strings Alternately (LC 1768)
   - Learn: Two pointer greedy
   
3. Maximum Subarray (LC 53)
   - Learn: Kadane's algorithm (greedy DP)
   
4. Assign Cookies (LC 455)
   - Learn: Greedy matching with sorting
"""

# Easy - Greedy with Arrays
"""
5. Remove Duplicates from Sorted Array (LC 26)
   - Learn: Two pointer greedy modification
   
6. Majority Element (LC 169)
   - Learn: Boyer-Moore voting (greedy)
   
7. Can Place Flowers (LC 605)
   - Learn: Local greedy decision
   
8. Lemonade Change (LC 860)
   - Learn: Greedy change-making
"""


# ============= INTERMEDIATE GREEDY =============

# Medium - Greedy with Sorting
"""
9. Non-overlapping Intervals (LC 435)
   - Learn: Interval greedy, sort by end time
   
10. Minimum Number of Arrows to Burst Balloons (LC 452)
    - Learn: Interval merging greedy
    
11. Meeting Rooms II (LC 253)
    - Learn: Greedy scheduling with heap
    
12. Two City Scheduling (LC 1029)
    - Learn: Greedy cost optimization
"""

# Medium - Greedy String/Array
"""
13. Jump Game (LC 55)
    - Learn: Greedy reachability
    
14. Jump Game II (LC 45)
    - Learn: Greedy minimum jumps
    
15. Gas Station (LC 134)
    - Learn: Greedy circular array
    
16. Partition Labels (LC 763)
    - Learn: Greedy string partitioning
"""

# Medium - Greedy Construction
"""
17. Queue Reconstruction by Height (LC 406)
    - Learn: Greedy insertion with sorting
    
18. Reorganize String (LC 767)
    - Learn: Greedy + heap for arrangement
    
19. Task Scheduler (LC 621)
    - Learn: Greedy scheduling with idle time
    
20. Wiggle Subsequence (LC 376)
    - Learn: Greedy sequence building
"""


# ============= ADVANCED GREEDY =============

# Medium/Hard - Stock Problems
"""
21. Best Time to Buy and Sell Stock II (LC 122)
    - Learn: Multiple transactions greedy
    
22. Best Time to Buy and Sell Stock with Transaction Fee (LC 714)
    - Learn: Greedy with constraints
    
23. Best Time to Buy and Sell Stock with Cooldown (LC 309)
    - Learn: Greedy state machine
"""

# Hard - Complex Greedy
"""
24. Candy (LC 135)
    - Learn: Two-pass greedy
    
25. Minimum Number of Taps to Open to Water a Garden (LC 1326)
    - Learn: Greedy interval coverage
    
26. Minimum Number of Refueling Stops (LC 871)
    - Learn: Greedy + heap optimization
    
27. Maximum Performance of a Team (LC 1383)
    - Learn: Greedy selection with heap
"""

# Hard - Greedy Construction
"""
28. Create Maximum Number (LC 321)
    - Learn: Greedy digit selection
    
29. Remove K Digits (LC 402)
    - Learn: Greedy stack monotonic
    
30. Patching Array (LC 330)
    - Learn: Greedy range building
"""


# ============= RECOMMENDED PROGRESSION =============
"""
Week 1: Problems 1-8 (Basic greedy foundations)
Week 2: Problems 9-12 (Interval problems - IMPORTANT)
Week 3: Problems 13-16 (Array/String greedy)
Week 4: Problems 17-20 (Construction problems)
Week 5: Problems 21-23 (Stock series - common pattern)
Week 6: Problems 24-27 (Advanced greedy)
Week 7: Problems 28-30 (Hard construction)

Key Greedy Patterns:
1. Sort + Greedy: Most interval/scheduling problems
2. Two Pointers: Array modification problems
3. Greedy + Heap: Resource allocation/scheduling
4. Greedy + Stack: Sequence building/removal
5. Local Optimum → Global: Many greedy proofs

Greedy Strategy Tips:
- Always ask: "Can I prove this greedy choice is safe?"
- Common proof techniques:
  * Exchange argument (swap analysis)
  * Staying ahead (induction)
  * Optimal substructure
- When stuck: Try sorting first!
- Red flags for greedy not working:
  * Need to consider all future possibilities
  * Local choice might block better global solution
"""

if __name__ == "__main__":
    print("Greedy Algorithm Practice Progression")
    print("=" * 50)
    print("\nStart with Basic Greedy (1-8)")
    print("Master Interval Problems (9-12) - Very Common!")
    print("Then Array/String Greedy (13-16)")
    print("\nFocus on problems 9-12 and 13-16 - these")
    print("cover the most common greedy interview patterns!")
