class Solution:
    def calculateTime(self, keyboard: str, word: str) -> int:
        letter_dict = {char: i for i, char in enumerate(keyboard)}
        time = 0
        curr_pos = 0
        
        for i in range(len(word)):
            next_pos = letter_dict[word[i]]
            time += abs(curr_pos - next_pos)
            curr_pos = next_pos
        
        return time
