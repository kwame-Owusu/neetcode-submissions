from dataclasses import dataclass
import heapq

@dataclass
class Player:
    player_id: int
    score: int

class Leaderboard:
    def __init__(self):
        # key: Player.player_id -> value: Player(player_id, score)
        self.leaderboard = {}

    def addScore(self, playerId: int, score: int) -> None:
        if playerId not in self.leaderboard:
            new_player = Player(playerId, score)
            self.leaderboard[new_player.player_id] = new_player
            return
        
        player = self.leaderboard[playerId]
        player.score += score
        
        return

    def top(self, K: int) -> int:
        if K <= 0:
            return 0

        min_heap = []

        for val in self.leaderboard.values():
            if len(min_heap) < K:
                heapq.heappush(min_heap,val.score)
            elif val.score > min_heap[0]:
                heapq.heappushpop(min_heap, val.score)
        
        return sum(min_heap)


    def reset(self, playerId: int) -> None:
        player = self.leaderboard[playerId]
        player.score = 0
        return


# Your Leaderboard object will be instantiated and called as such:
# obj = Leaderboard()
# obj.addScore(playerId,score)
# param_2 = obj.top(K)
# obj.reset(playerId)
