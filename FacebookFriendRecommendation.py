class Facebook_friend_recommendiation:
    def __init__(self):
        self.friendship_graph={}
        
    def add_user(self,user):
        self.friendship_graph[user] = []
        
    def friendship(self, a, b):
        self.friendship_graph[a].append(b)
        self.friendship_graph[b].append(a)
        
    def recommend_friend(self,user):
        recommend = []
        friends = self.friendship_graph[user]
        for friend in friends:
            for i in self.friendship_graph[friend]:
                if i != user and i not in friends :
                    recommend.append(i)
        print(recommend)