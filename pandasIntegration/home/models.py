from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class allUsers(models.Manager):
    def create_user(self,name,email,password):
        WebsiteUser = self.create(name=name, email=email, password=password)
        return WebsiteUser

class WebsiteUser(models.Model):
    name = models.CharField(max_length=16)
    email = models.CharField(max_length=100)
    password = models.CharField(max_length=16)
    objects = allUsers()


# Film Model
class Film(models.Model):
    title = models.CharField(max_length=200)
    api_id = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.title



#Song Model
class Song(models.Model):
    name = models.CharField(max_length=200)
    artist = models.CharField(max_length=200)
    films = models.ManyToManyField(Film, related_name="songs")

    def __str__(self):
        return f"{self.name} - {self.artist}"



#User Library
class UserSongLibrary(models.Model):
    user = models.ForeignKey(WebsiteUser, on_delete=models.CASCADE)
    song = models.ForeignKey(Song, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'song')

    def __str__(self):
        return f"{self.user.name} - {self.song.name}"