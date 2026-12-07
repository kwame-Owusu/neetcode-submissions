class Solution:
    def sumOfDigits(self, nums: List[int]) -> int:
        min_num = str(min(nums))
        res = sum(int(ch) for ch in min_num)
        return 1 if res % 2 == 0 else 0 

