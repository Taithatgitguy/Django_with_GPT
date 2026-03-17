from django.shortcuts import *
import json
from .models import Film, Song, UserSongLibrary, WebsiteUser
import openai
from django.shortcuts import render

def homepage(request):
    return render(request, "homepage.html")


# Create your views here.
def login(request):
    error = ""

    if request.method == "POST":
        action = request.POST.get("action")

        email = request.POST.get("email")
        password = request.POST.get("password")

        #login
        if action == "login":
            try:
                user = WebsiteUser.objects.get(email=email)

                if user.password == password:
                    request.session['user_id'] = user.id
                    request.session['user_name'] = user.name
                    return redirect('homepage')
                else:
                    error = "Invalid password"

            except WebsiteUser.DoesNotExist:
                error = "User does not exist"


        #register
        elif action == "register":
            if WebsiteUser.objects.filter(email=email).exists():
                error = "Email already exists"
            else:
                WebsiteUser.objects.create_user(
                    name=request.POST.get("name"),
                    email=email,
                    password=password
                )
                return redirect('login')

    return render(request, "login.html", {"error": error})

def logout(request):
    request.session.flush()  # clears session
    return redirect('login')

openai.api_key = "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"

def chatGPT(request):
    songs = []


    if request.method == "POST":
        action = request.POST.get("action")

        # -------------------
        # GET SONGS
        # -------------------
        if action == "get_songs":
            film_name = request.POST.get("film_name")

            prompt = f"""
            Give me a list of songs from the film "{film_name}".

            Return ONLY valid JSON in this format:
            [
              {{"song": "Song Name", "artist": "Artist Name"}},
              {{"song": "Song Name", "artist": "Artist Name"}}
            ]
            Do not include any extra text.
            """

            response = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}]
            )

            text = response['choices'][0]['message']['content']

            try:
                songs = json.loads(text)  # ✅ convert JSON → Python list
            except:
                songs = []

            # Save film
            film, _ = Film.objects.get_or_create(title=film_name, api_id=film_name)

            # Save songs + relationships
            for item in songs:
                song_obj, _ = Song.objects.get_or_create(
                    name=item["song"],
                    artist=item["artist"]
                )
                song_obj.films.add(film)

        # -------------------
        # CREATE PLAYLIST (SAVE TO USER)
        # -------------------
        elif action == "create_playlist":
            selected_songs = request.POST.getlist("selected_songs")

            user_id = request.session.get('user_id')
            user = WebsiteUser.objects.get(id=user_id)

            for song_name in selected_songs:
                song = Song.objects.get(name=song_name)

                UserSongLibrary.objects.get_or_create(
                    user=user,
                    song=song
                )

    return render(request, "chatGPT.html", {"songs": songs})
