import pandas as pd

class IMDBExtractor:

    def __init__(self, db_path=None):
        pass

    def get_horror_movies(self):
        return pd.DataFrame([
            {
                "tconst": "tt001",
                "primaryTitle": "The Shining",
                "startYear": 1980,
                "averageRating": 8.4,
                "numVotes": 200000
            },
            {
                "tconst": "tt002",
                "primaryTitle": "Halloween",
                "startYear": 1978,
                "averageRating": 7.9,
                "numVotes": 150000
            }
        ])