"""
1622. Fancy Sequence (Hard)

Write an API that generates fancy sequences using the append, addAll, and multAll operations.

Implement the Fancy class:
- Fancy()          Initializes the object with an empty sequence.
- append(val)      Appends an integer val to the end of the sequence.
- addAll(inc)      Increments all existing values in the sequence by an integer inc.
- multAll(m)       Multiplies all existing values in the sequence by an integer m.
- getIndex(idx)    Gets the current value at index idx (0-indexed) of the sequence
                   modulo 10^9 + 7. If the index >= length of the sequence, return -1.

Constraints:
- 1 <= val, inc, m <= 100
- 0 <= idx <= 10^5
- At most 10^5 calls total will be made to append, addAll, multAll, and getIndex.
"""

MOD = 10**9 + 7


class Fancy:

    def __init__(self):
        self.seq = []          # stores "base" values (normalized at append time)
        self.mult = 1          # cumulative multiply
        self.add = 0           # cumulative add
        # The global transformation is: actual_value = base * mult + add

    def append(self, val: int) -> None:
        # Convert val to a "base" value by undoing the current transformation:
        #   base * mult + add = val  →  base = (val - add) / mult
        # Division mod prime = multiply by modular inverse
        base = (val - self.add) * pow(self.mult, MOD - 2, MOD) % MOD
        self.seq.append(base)

    def addAll(self, inc: int) -> None:
        # Adding inc to every element = shifting the cumulative add
        self.add = (self.add + inc) % MOD

    def multAll(self, m: int) -> None:
        # Multiplying every element by m scales both mult and add
        # Because: (base * mult + add) * m = base * (mult*m) + (add*m)
        self.mult = self.mult * m % MOD
        self.add = self.add * m % MOD

    def getIndex(self, idx: int) -> int:
        if idx >= len(self.seq):
            return -1
        # Recover actual value: base * mult + add
        return (self.seq[idx] * self.mult + self.add) % MOD


# --- Tests ---
if __name__ == "__main__":
    fancy = Fancy()
    fancy.append(2)        # sequence: [2]
    fancy.addAll(3)        # sequence: [5]
    fancy.append(7)        # sequence: [5, 7]
    fancy.multAll(2)       # sequence: [10, 14]
    assert fancy.getIndex(0) == 10, f"Expected 10, got {fancy.getIndex(0)}"
    fancy.addAll(3)        # sequence: [13, 17]
    fancy.append(10)       # sequence: [13, 17, 10]
    fancy.multAll(2)       # sequence: [26, 34, 20]
    assert fancy.getIndex(0) == 26, f"Expected 26, got {fancy.getIndex(0)}"
    assert fancy.getIndex(1) == 34, f"Expected 34, got {fancy.getIndex(1)}"
    assert fancy.getIndex(2) == 20, f"Expected 20, got {fancy.getIndex(2)}"

    # Out of bounds
    assert fancy.getIndex(3) == -1, f"Expected -1, got {fancy.getIndex(3)}"

    print("All tests passed!")
