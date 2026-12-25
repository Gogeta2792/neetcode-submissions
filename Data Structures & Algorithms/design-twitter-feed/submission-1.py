class Twitter:

    def __init__(self):
        self.followlist = defaultdict(set)
        self.postlist = defaultdict(list)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        heapq.heappush(self.postlist[userId], (self.time, tweetId))

        if len(self.postlist[userId]) > 10:
            heapq.heappop(self.postlist[userId])

        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        followees = list(self.followlist[userId])
        posts = []

        for followee in followees:
            posts.extend([post for post in self.postlist[followee]])
        
        posts.extend([post for post in self.postlist[userId]])
        
        newsfeed = []
        posts.sort(key = lambda i:i[0], reverse = True)

        for i in range(10):
            if i >= len(posts):
                break
            else:
                newsfeed.append(posts[i])
        
        return [post for time, post in newsfeed]


    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return
            #raise ValueError("user cannot follow themselves")
        
        self.followlist[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId not in self.followlist[followerId]:
            return
            #raise KeyError("User does not follow that person")
        else:
            self.followlist[followerId].remove(followeeId)