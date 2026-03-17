from django.contrib import admin
from .models import WebsiteUser, Film, Song, UserSongLibrary

#register models here
admin.site.register(WebsiteUser)
admin.site.register(Film)
admin.site.register(Song)
admin.site.register(UserSongLibrary)
