
import os
import requests
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("TMDB_TOKEN")

url = "https://api.themoviedb.org/3/search/movie"

headers = {
    "Authorization": f"Bearer {token}",
    "accept": "application/json"
}

params = {
    "query": "Godzilla",
    "language": "es-ES"
}

response = requests.get(url, headers=headers, params=params)

print("Estado:", response.status_code)

data = response.json()

for movie in data.get("results", []):
    print(
        f"ID: {movie['id']}\n"
        f"Título: {movie['title']}\n"
        f"Título original: {movie['original_title']}\n"
        f"Estreno: {movie['release_date']}\n"
        "------------------------"
    )


movie_id = 940721

url = f"https://api.themoviedb.org/3/movie/{movie_id}"

params = {
    "language": "es-ES",
    "append_to_response": "credits"
}

response = requests.get(url, headers=headers, params=params)

print("Estado:", response.status_code)

movie = response.json()

print("Título:", movie["title"])
print("Título original:", movie["original_title"])
print("Duración:", movie["runtime"], "minutos")
print("Países:", [
    country["name"]
    for country in movie["production_countries"]
])
print("Géneros:", [
    genre["name"]
    for genre in movie["genres"]
])

print("\nDirector:")
for person in movie["credits"]["crew"]:
    if person["job"] == "Director":
        print(person["name"])

print("\nReparto:")
for person in movie["credits"]["cast"][:10]:
    print(person["name"], "-", person["character"])

poster_path = movie["poster_path"]

if poster_path:
    poster_url = f"https://image.tmdb.org/t/p/w500{poster_path}"
    print("\nPóster:", poster_url)