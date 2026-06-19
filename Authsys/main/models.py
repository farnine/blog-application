from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Catagory(models.Model):
    
    name=models.CharField(max_length=100)
    
    def __str__(self):
        return self.name

    
class Post(models.Model):
    choice=[
        ("DRAFT","draft"),
        ("PUBLISH","publish")
    ]
    title=models.CharField(max_length=50)
    content=models.TextField()
    author=models.ForeignKey(User, on_delete= models.CASCADE, related_name="posts")
    create_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    status=models.CharField(max_length=20, choices=choice, default="DRAFT")
    catagories=models.ManyToManyField(Catagory, related_name="posts")

class Comment(models.Model):
    post=models.ForeignKey(Post, on_delete= models.CASCADE, related_name="comments")
    user=models.ForeignKey(User,on_delete= models.CASCADE, related_name="cons")
    text=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)



class Profile(models.Model):
    user=models.OneToOneField(User, on_delete= models.CASCADE, related_name="profile")
    bio=models.TextField(blank=True)
    profile_pic=models.ImageField(upload_to='profile/', blank=True)


    def __str__(self):
        return self.user.username