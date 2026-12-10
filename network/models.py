from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    pass

class Post(models.Model):
    user = models.ForeignKey("User", default="Default", on_delete=models.SET_DEFAULT, related_name="posts")
    body = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    @property
    def likes(self):
        return Like.objects.filter(
            post=self.id
        ).count()


class Like(models.Model):
    user = models.ForeignKey("User", on_delete=models.CASCADE, related_name="liked_posts")
    post = models.ForeignKey("Post", on_delete=models.CASCADE, related_name="liked_post")

class Comment(models.Model):
    user = models.ForeignKey("User", on_delete=models.CASCADE)
    post = models.ForeignKey("Post", on_delete=models.CASCADE)
    body = models.TextField(blank=True)
    comment_time = models.DateTimeField(auto_now_add=True)
