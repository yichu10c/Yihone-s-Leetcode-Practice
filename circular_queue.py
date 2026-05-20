"""
622. Design Circular Queue
Medium

Design your implementation of the circular queue. The circular queue is a linear 
data structure in which the operations are performed based on FIFO (First In First Out) 
principle, and the last position is connected back to the first position to make a circle.

One of the benefits of the circular queue is that we can make use of the spaces in front 
of the queue. In a normal queue, once the queue becomes full, we cannot insert the next 
element even if there is a space in front of the queue. But using the circular queue, 
we can use the space to store new values.

Implement the MyCircularQueue class:
- MyCircularQueue(k): Initializes the object with the size of the queue to be k
- int Front(): Gets the front item from the queue. If the queue is empty, return -1
- int Rear(): Gets the last item from the queue. If the queue is empty, return -1
- boolean enQueue(int value): Inserts an element into the circular queue. Return true if successful
- boolean deQueue(): Deletes an element from the circular queue. Return true if successful
- boolean isEmpty(): Checks whether the circular queue is empty or not
- boolean isFull(): Checks whether the circular queue is full or not

Constraints:
- 1 <= k <= 1000
- 0 <= value <= 1000
- At most 3000 calls will be made to enQueue, deQueue, Front, Rear, isEmpty, and isFull
"""


class MyCircularQueue:

    def __init__(self, k: int):
        self.k = k
        self.queue = [0] * k
        self.head = 0
        self.tail = 0
        self.empty = True
        self.full = False

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False
        
        self.queue[self.tail] = value
        self.tail = (self.tail + 1) % self.k
        self.empty = False
        
        if self.tail == self.head:
            self.full = True
        
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False
        
        self.head = (self.head + 1) % self.k
        self.full = False
        
        if self.head == self.tail:
            self.empty = True
        
        return True

    def Front(self) -> int:
        if self.isEmpty():
            return -1
        return self.queue[self.head]

    def Rear(self) -> int:
        if self.isEmpty():
            return -1
        # Tail points to next empty position, so rear is tail - 1
        return self.queue[(self.tail - 1) % self.k]

    def isEmpty(self) -> bool:
        return self.empty

    def isFull(self) -> bool:
        return self.full


# Test cases
if __name__ == "__main__":
    print("Test Case 1:")
    print("-" * 50)
    
    myCircularQueue = MyCircularQueue(3)
    
    operations = [
        ("enQueue(1)", lambda: myCircularQueue.enQueue(1), True),
        ("enQueue(2)", lambda: myCircularQueue.enQueue(2), True),
        ("enQueue(3)", lambda: myCircularQueue.enQueue(3), True),
        ("enQueue(4)", lambda: myCircularQueue.enQueue(4), False),
        ("Rear()", lambda: myCircularQueue.Rear(), 3),
        ("isFull()", lambda: myCircularQueue.isFull(), True),
        ("deQueue()", lambda: myCircularQueue.deQueue(), True),
        ("enQueue(4)", lambda: myCircularQueue.enQueue(4), True),
        ("Rear()", lambda: myCircularQueue.Rear(), 4),
    ]
    
    for op_name, op_func, expected in operations:
        result = op_func()
        status = "✓" if result == expected else "✗"
        print(f"{status} {op_name}: {result} (expected: {expected})")
    
    print("\n" + "=" * 50)
    print("\nTest Case 2 - Edge Cases:")
    print("-" * 50)
    
    q2 = MyCircularQueue(2)
    print(f"isEmpty(): {q2.isEmpty()} (expected: True)")
    print(f"Front(): {q2.Front()} (expected: -1)")
    print(f"Rear(): {q2.Rear()} (expected: -1)")
    print(f"enQueue(5): {q2.enQueue(5)} (expected: True)")
    print(f"Front(): {q2.Front()} (expected: 5)")
    print(f"Rear(): {q2.Rear()} (expected: 5)")
    print(f"enQueue(10): {q2.enQueue(10)} (expected: True)")
    print(f"isFull(): {q2.isFull()} (expected: True)")
    print(f"Front(): {q2.Front()} (expected: 5)")
    print(f"Rear(): {q2.Rear()} (expected: 10)")
