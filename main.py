class User:
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.friends = []

class FriendRecommendationSystem:
    def __init__(self):
        self.users = {}

    def add_user(self, id, name):
        self.users[id] = User(id, name)

    def add_friendship(self, user1_id, user2_id):
        if user1_id in self.users and user2_id in self.users:
            self.users[user1_id].friends.append(self.users[user2_id])
            self.users[user2_id].friends.append(self.users[user1_id])

    def recommend_friends(self, user_id):
        if user_id not in self.users:
            return []
        user = self.users[user_id]
        recommended_friends = []
        for friend in user.friends:
            for friend_of_friend in friend.friends:
                if friend_of_friend not in user.friends and friend_of_friend.id != user_id:
                    recommended_friends.append(friend_of_friend)
        return recommended_friends

    def print_user_friends(self, user_id):
        if user_id not in self.users:
            return
        user = self.users[user_id]
        print(f"User {user.name} friends:")
        for friend in user.friends:
            print(friend.name)

    def print_recommended_friends(self, user_id):
        if user_id not in self.users:
            return
        user = self.users[user_id]
        recommended_friends = self.recommend_friends(user_id)
        print(f"Recommended friends for user {user.name}:")
        for friend in recommended_friends:
            print(friend.name)

system = FriendRecommendationSystem()
system.add_user(1, "John")
system.add_user(2, "Alice")
system.add_user(3, "Bob")
system.add_user(4, "Charlie")
system.add_friendship(1, 2)
system.add_friendship(1, 3)
system.add_friendship(2, 4)
system.print_user_friends(1)
system.print_recommended_friends(1)