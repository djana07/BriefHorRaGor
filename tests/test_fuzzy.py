from matching.fuzzy_match import match_movies

def test_fuzzy():
    assert match_movies("The Shining", "Shining", 1980, 1980) == True
    print("✅ FUZZY OK")

if __name__ == "__main__":
    test_fuzzy()