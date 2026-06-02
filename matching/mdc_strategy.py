
def merge_records(tmdb, rt, imdb, kaggle, spark):
    return {
        "title": tmdb.get("title"),
        "release_date": tmdb.get("release_date"),
        "tmdb_id": tmdb.get("id"),

        "imdb_rating": imdb.get("averageRating"),
        "imdb_votes": imdb.get("numVotes"),

        "rt_score": rt.get("tomatometer"),
        "rt_consensus": rt.get("consensus"),

        "overview": tmdb.get("overview") or kaggle.get("synopsis"),
        "source_priority": "TMDB"
    }