from matching.mdc_strategy import merge_records
from matching.fuzzy_match import similarity
from matching.fuzzy_match import find_best_match
from connectors.tmdb_api import TMDBClient
from connectors.imdb_sqlite import IMDBExtractor
from connectors.kaggle_polars import KaggleLoader


# ----------------------------
# Fuzzy matching helper
# ----------------------------
def find_best_match(title, dataset, title_col="title"):
    """
    Retourne la meilleure ligne correspondante dans un dataset
    basé sur la similarité de titre
    """
    best_match = {}
    best_score = 0

    for _, row in dataset.iterrows():
        score = similarity(title, str(row.get(title_col, "")))

        if score > best_score:
            best_score = score
            best_match = row.to_dict()

    return best_match if best_score >= 0.6 else {}


# ----------------------------
# PIPELINE PRINCIPAL
# ----------------------------
def run_pipeline():

    # ----------------------------
    # 1. EXTRACTION
    # ----------------------------
    tmdb = TMDBClient("API_KEY")

    data_tmdb = tmdb.get_horror_movies()
    data_imdb = IMDBExtractor("imdb.db").get_horror_movies()
    data_kaggle = KaggleLoader().load("kaggle.csv")

    print(f"TMDB: {len(data_tmdb)}")
    print(f"IMDB: {len(data_imdb)}")
    print(f"KAGGLE: {len(data_kaggle)}")

    gold_dataset = []

    # ----------------------------
    # 2. TRANSFORMATION + MDM
    # ----------------------------
    for movie in data_tmdb:

        title = movie.get("title")

        # matching IMDB + Kaggle
        imdb_match = find_best_match(title, data_imdb, title_col="primaryTitle")
        kaggle_match = find_best_match(title, data_kaggle, title_col="title")

        # ----------------------------
        # 3. FUSION (MDM)
        # ----------------------------
        merged = merge_records(
            movie,          # TMDB (source maître)
            {},             # Rotten Tomatoes (mock ou futur)
            imdb_match,     # IMDB matché
            kaggle_match,   # Kaggle matché
            {}              # Spark (placeholder)
        )

        gold_dataset.append(merged)

    # ----------------------------
    # 4. OUTPUT
    # ----------------------------
    print(f"GOLD SIZE: {len(gold_dataset)}")

    return gold_dataset


# ----------------------------
# EXECUTION DIRECTE
# ----------------------------
if __name__ == "__main__":
    run_pipeline()