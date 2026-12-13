import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TMDB_TOKEN")

BASE_URL = "https://api.themoviedb.org/3"

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "accept": "application/json"
}

def search_movies(query):
    url = f"{BASE_URL}/search/movie"

    results = []

    for language in ["es-ES", "en-US"]:
        params = {
            "query": query,
            "language": language
        }

        response = requests.get(
            url,
            headers=HEADERS,
            params=params
        )

        response.raise_for_status()

        results.extend(response.json().get("results", []))

    unique_results = {
        movie["id"]: movie
        for movie in results
    }

    return list(unique_results.values())


def get_movie(movie_id):
    url = f"{BASE_URL}/movie/{movie_id}"

    params = {
        "language": "es-ES",
        "append_to_response": "credits"
    }

    response = requests.get(
        url,
        headers=HEADERS,
        params=params
    )

    response.raise_for_status()

    return response.json()