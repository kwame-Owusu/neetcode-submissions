from collections import deque

class MRUQueue:
    def __init__(self, n: int):
        self.nums = [i for i in range(1, n + 1)]

    def fetch(self, k: int) -> int:
        val = self.nums.pop(k - 1)
        self.nums.append(val)
        return val
       