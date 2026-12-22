class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)
        self.counter = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append([tweetId, self.counter])
        self.counter -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        res, heap = [], []

        self.following[userId].add(userId)
        for followeeId in self.following[userId]:
            if followeeId in self.tweets:
                idx = len(self.tweets[followeeId]) - 1
                tweetId, counter = self.tweets[followeeId][idx]
                heapq.heappush(heap, [counter, tweetId, followeeId, idx - 1])
        while heap and len(res) < 10:
            counter, tweetId, followeeId, index = heapq.heappop(heap)
            res.append(tweetId)

            if index >= 0:
                tweetId, counter = self.tweets[followeeId][index]
                heapq.heappush(heap, [counter, tweetId, followeeId, index - 1])
        
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
