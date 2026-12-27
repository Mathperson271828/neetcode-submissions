class Twitter:

    def __init__(self):
        self.feed = []
        self.following = {}
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time -= 1
        heapq.heappush(self.feed, (self.time, (userId, tweetId)))

    def getNewsFeed(self, userId: int) -> List[int]:
        i = 0
        tem_feed = self.feed.copy()
        ans = []
        while i < 10 and tem_feed:
            curr = heapq.heappop(tem_feed)
            if userId == curr[1][0] or (userId in self.following and curr[1][0] in self.following[userId]):
                ans.append(curr[1][1])
                i += 1
        return ans
        
    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.following:
            self.following[followerId] = [followeeId]
        else:
            if followeeId not in self.following[followerId]:
                self.following[followerId].append(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.following[followerId]:
            self.following[followerId].remove(followeeId)
