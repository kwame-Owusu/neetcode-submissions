from collections import deque

class MRUQueue:
    def __init__(self, n: int):
        self.nums = [i for i in range(1, n + 1)]
        self.dq = deque(self.nums)

    def fetch(self, k: int) -> int:
        if k - 1 == len(self.dq):
            return self.dq[-1]
        
        val = self.dq[k - 1]
        del self.dq[k - 1]
        self.dq.append(val)
        return val
       