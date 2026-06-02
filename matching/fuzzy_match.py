from difflib import SequenceMatcher
import pandas as pd


def similarity(a, b):
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


def find_best_match(title, dataset, title_col="title"):

    if isinstance(dataset, list):
        dataset = pd.DataFrame(dataset)

    best_match = {}
    best_score = 0

    for _, row in dataset.iterrows():

        score = similarity(title, str(row.get(title_col, "")))

        if score > best_score:
            best_score = score
            best_match = row.to_dict()

    return best_match if best_score >= 0.6 else {}

def match_movies(title1, title2, year1, year2):
    from difflib import SequenceMatcher

    if year1 != year2:
        return False

    score = SequenceMatcher(None, title1.lower(), title2.lower()).ratio()

    return score >= 0.6