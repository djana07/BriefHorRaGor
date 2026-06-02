from matching.mdc_strategy import merge_records

def test_merge():
    tmdb = {"title": "The Shining", "release_date": "1980-05-23", "id": 1, "overview": "hotel story"}
    rt = {"tomatometer": 90, "consensus": "great"}
    imdb = {"averageRating": 8.4, "numVotes": 10000}
    kaggle = {"synopsis": "hotel haunted"}
    spark = {}

    result = merge_records(tmdb, rt, imdb, kaggle, spark)

    assert result["title"] == "The Shining"
    assert result["imdb_rating"] == 8.4

    print("✅ MERGE OK")

if __name__ == "__main__":
    test_merge()