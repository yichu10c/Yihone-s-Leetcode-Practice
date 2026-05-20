"""
346. Moving Average from Data Stream
Easy

Given a stream of integers and a window size, calculate the moving average of all 
integers in the sliding window.

Implement the MovingAverage class:

- MovingAverage(int size): Initializes the object with the size of the window size
- double next(int val): Returns the moving average of the last size values of the stream

Example 1:
Input
["MovingAverage", "next", "next", "next", "next"]
[[3], [1], [10], [3], [5]]

Output
[null, 1.0, 5.5, 4.66667, 6.0]

Explanation
MovingAverage movingAverage = new MovingAverage(3);
movingAverage.next(1);  // return 1.0 = 1 / 1
movingAverage.next(10); // return 5.5 = (1 + 10) / 2
movingAverage.next(3);  // return 4.66667 = (1 + 10 + 3) / 3
movingAverage.next(5);  // return 6.0 = (10 + 3 + 5) / 3

Constraints:
- 1 <= size <= 1000
- -10^5 <= val <= 10^5
- At most 10^4 calls will be made to next
"""


# Test cases
if __name__ == "__main__":
    print("Test Case 1:")
    print("-" * 50)
    
    movingAverage = MovingAverage(3)
    
    operations = [
        ("next(1)", lambda: movingAverage.next(1), 1.0),
        ("next(10)", lambda: movingAverage.next(10), 5.5),
        ("next(3)", lambda: movingAverage.next(3), 4.66667),
        ("next(5)", lambda: movingAverage.next(5), 6.0),
    ]
    
    for op_name, op_func, expected in operations:
        result = op_func()
        print(f"{op_name}: {result} (expected: {expected})")
    
    print("\n" + "=" * 50)
    print("\nTest Case 2:")
    print("-" * 50)
    
    ma2 = MovingAverage(2)
    print(f"next(5): {ma2.next(5)} (expected: 5.0)")
    print(f"next(10): {ma2.next(10)} (expected: 7.5)")
    print(f"next(20): {ma2.next(20)} (expected: 15.0)")
    print(f"next(30): {ma2.next(30)} (expected: 25.0)")
