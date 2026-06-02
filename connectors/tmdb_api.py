import requests
import pandas as pd

class TMDBClient:

    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.themoviedb.org/3"

    def get_horror_movies(self):

        url = f"{self.base_url}/discover/movie"

        params = {
            "api_key": self.api_key,
            "with_genres": 27
        }

        response = requests.get(url, params=params)

        data = response.json()

        results = data.get("results", [])

        # fallback sécurité
        if not results:
            print("⚠️ TMDB vide → fallback mock")

            return [
                {"title": "The Shining", "release_date": "1980-05-23", "id": 1},
                {"title": "Hereditary", "release_date": "2018-06-08", "id": 2},
                {"title": "The Conjuring", "release_date": "2013-07-19", "id": 3}
            ]

        return results