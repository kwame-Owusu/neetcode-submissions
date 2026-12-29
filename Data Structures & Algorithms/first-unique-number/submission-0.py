from collections import deque, Counter

class FirstUnique:

    def __init__(self, nums: List[int]):
        self.queue = deque(nums)

    def showFirstUnique(self) -> int:
        count = Counter(self.queue)
        res = -1

        for key, val in count.items():
            if val > 1:
                continue
            else:
                res = key
                break
        
        return res if res != -1 else -1


    def add(self, value: int) -> None:
        self.queue.append(value)

# Your FirstUnique object will be instantiated and called as such:
# obj = FirstUnique(nums)
# param_1 = obj.showFirstUnique()
# obj.add(value)
