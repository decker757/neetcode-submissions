class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.follows = defaultdict(set)
        self.counter = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append([self.counter, tweetId])
        self.counter -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        res, heap = [], []
        self.follows[userId].add(userId)

        for followee_id in self.follows[userId]:
            if followee_id in self.tweets:
                idx = len(self.tweets[followee_id]) - 1
                counter, tweetId = self.tweets[followee_id][idx]
                heapq.heappush(heap, [counter, tweetId, followee_id, idx - 1])
        
        while heap and len(res) < 10:
            counter, tweetId, followee_id, idx = heapq.heappop(heap)
            res.append(tweetId)

            if idx >= 0:
                counter, tweetId = self.tweets[followee_id][idx]
                heapq.heappush(heap, [counter, tweetId, followee_id, idx - 1])
        
        return res


    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].discard(followeeId)
