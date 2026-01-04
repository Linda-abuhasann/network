from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone


class User(AbstractUser):
    pass



#posts 

class Post(models.Model):
    user = models.ForeignKey("User", on_delete=models.CASCADE, related_name="posts")
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True) 
    likes = models.ManyToManyField(User, related_name="liked_posts",blank=True)


#followers
class Follow(models.Model):
    follower = models.ForeignKey("User",on_delete=models.CASCADE,related_name="following")
    following = models.ForeignKey("User", on_delete=models.CASCADE, related_name="followers")