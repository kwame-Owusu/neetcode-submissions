from collections import Counter
class TwoSum:
    def __init__(self):
        self.numbers = []

    def add(self, number: int) -> None:
        self.numbers.append(number)

    def find(self, value: int) -> bool:
        hashmap = {}
        
        for i, num in enumerate(self.numbers):
            diff = value - num
            if diff in hashmap:
                return True
            hashmap[num] = i

        return False