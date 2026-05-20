"""
LeetCode 950: Reveal Cards In Increasing Order
Difficulty: Medium
Topic: Queue

Problem:
You are given an integer array deck. There is a deck of cards where every card 
has a unique integer. The integer on the ith card is deck[i].

You can order the deck in any order you want. Initially, all the cards start 
face down (unrevealed) in one deck.

You will do the following steps repeatedly until all cards are revealed:
1. Take the top card of the deck, reveal it, and take it out of the deck.
2. If there are still cards in the deck then put the next top card of the deck 
   at the bottom of the deck.
3. If there are still unrevealed cards, go back to step 1. Otherwise, stop.

Return an ordering of the deck that would reveal the cards in increasing order.
Note that the first entry in the answer is considered to be the top of the deck.

Examples:
    Input: deck = [17,13,11,2,3,5,7]
    Output: [2,13,3,11,5,17,7]
    
    Input: deck = [1,1000]
    Output: [1,1000]

Constraints:
    - 1 <= deck.length <= 1000
    - 1 <= deck[i] <= 10^6
    - All the values of deck are unique
"""

import heapq
from typing import List
from collections import deque

class Solution:
    def deckRevealedIncreasing(self, deck: List[int]) -> List[int]:
        N = len(deck)
        queue = deque()

        # Create a queue of indexes
        for i in range(N):
            queue.append(i)
        
        deck.sort()

        # Put cards at correct index in result
        result = [0] * N
        for card in deck:
            # Reveal Card
            result[queue.popleft()] = card

            # Move next card to bottom
            if queue:
                queue.append(queue.popleft())
                
        return result


def test_solution():
    solution = Solution()
    
    # Test case 1
    deck1 = [17, 13, 11, 2, 3, 5, 7]
    result1 = solution.deckRevealedIncreasing(deck1)
    expected1 = [2, 13, 3, 11, 5, 17, 7]
    print(f"Test 1: {result1}")
    print(f"Expected: {expected1}")
    print(f"Pass: {result1 == expected1}\n")
    
    # Test case 2
    deck2 = [1, 1000]
    result2 = solution.deckRevealedIncreasing(deck2)
    expected2 = [1, 1000]
    print(f"Test 2: {result2}")
    print(f"Expected: {expected2}")
    print(f"Pass: {result2 == expected2}\n")
    
    # Test case 3 - single card
    deck3 = [5]
    result3 = solution.deckRevealedIncreasing(deck3)
    expected3 = [5]
    print(f"Test 3: {result3}")
    print(f"Expected: {expected3}")
    print(f"Pass: {result3 == expected3}\n")


if __name__ == "__main__":
    test_solution()
