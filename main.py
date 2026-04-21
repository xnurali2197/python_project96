class LikeDislikeSystem:
    def __init__(self):
        self.likes = 0
        self.dislikes = 0
        self.users = []

    def like(self, user_id):
        if user_id not in self.users:
            self.users.append(user_id)
            self.likes += 1
        else:
            self.dislikes -= 1
            self.likes += 1
            self.users.remove(user_id)

    def dislike(self, user_id):
        if user_id not in self.users:
            self.users.append(user_id)
            self.dislikes += 1
        else:
            self.likes -= 1
            self.dislikes += 1
            self.users.remove(user_id)

    def get_likes(self):
        return self.likes

    def get_dislikes(self):
        return self.dislikes

    def get_ratio(self):
        if self.dislikes == 0:
            return self.likes
        return self.likes / self.dislikes

    def remove_user(self, user_id):
        if user_id in self.users:
            self.users.remove(user_id)
            if self.likes > 0:
                self.likes -= 1
            if self.dislikes > 0:
                self.dislikes -= 1

class Video:
    def __init__(self, title):
        self.title = title
        self.like_dislike_system = LikeDislikeSystem()

    def like(self, user_id):
        self.like_dislike_system.like(user_id)

    def dislike(self, user_id):
        self.like_dislike_system.dislike(user_id)

    def get_likes(self):
        return self.like_dislike_system.get_likes()

    def get_dislikes(self):
        return self.like_dislike_system.get_dislikes()

    def get_ratio(self):
        return self.like_dislike_system.get_ratio()

class YouTube:
    def __init__(self):
        self.videos = {}

    def add_video(self, title):
        self.videos[title] = Video(title)

    def like(self, title, user_id):
        if title in self.videos:
            self.videos[title].like(user_id)

    def dislike(self, title, user_id):
        if title in self.videos:
            self.videos[title].dislike(user_id)

    def get_likes(self, title):
        if title in self.videos:
            return self.videos[title].get_likes()

    def get_dislikes(self, title):
        if title in self.videos:
            return self.videos[title].get_dislikes()

    def get_ratio(self, title):
        if title in self.videos:
            return self.videos[title].get_ratio()

youtube = YouTube()
youtube.add_video("Python Tutorial")
youtube.like("Python Tutorial", 1)
youtube.like("Python Tutorial", 2)
youtube.dislike("Python Tutorial", 3)
print(youtube.get_likes("Python Tutorial"))
print(youtube.get_dislikes("Python Tutorial"))
print(youtube.get_ratio("Python Tutorial"))