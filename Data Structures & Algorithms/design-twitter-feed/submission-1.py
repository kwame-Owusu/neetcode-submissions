from dataclasses import dataclass, field
from collections import defaultdict

@dataclass(order=True, frozen=True)
class Tweet:
    timestamp: int
    tweet_id: int = field(compare=False)
    user_id: int = field(compare=False)

class Twitter:

    def __init__(self):
        self.time = 0
        # key: userId -> value: list[Tweet, ....]
        self.tweets = defaultdict(list)
        # key: userId -> value: set(followeeId, .....)
        self.follows = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        new_tweet = Tweet(self.time, tweetId, userId)
        self.tweets[userId].append(new_tweet)

    def getNewsFeed(self, userId: int) -> List[int]:
        tweets = []

        # user's tweets
        for tweet in self.tweets[userId]:
            tweets.append(tweet)
        
        # user followers tweets
        following = self.follows[userId]

        for follow in following:
            tweets.extend(self.tweets[follow])
        

        # from most recent -> oldest
        tweets.sort(key=lambda t: t.timestamp, reverse=True)
        return [t.tweet_id for t in tweets[:10]]


    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)
        return


    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId not in self.follows[followerId]:
            return

        self.follows[followerId].remove(followeeId)
        return

