from pipeline.orchestrator import run_pipeline
import pandas as pd


def test_golden_dataset():

    data = run_pipeline()

    assert isinstance(data, list), "Pipeline ne retourne pas une liste"
    assert len(data) > 0, "Dataset vide ❌"

    df = pd.DataFrame(data)

    # --------------------------
    # STRUCTURE
    # --------------------------
    required_cols = ["title", "release_date"]

    for col in required_cols:
        assert col in df.columns, f"Colonne manquante: {col}"

    # --------------------------
    # QUALITÉ
    # --------------------------
    assert df["title"].notnull().all(), "Title contient des valeurs nulles"
    assert df["title"].duplicated().sum() == 0, "Doublons détectés"

    # complétude globale
    completeness = df.notnull().mean().mean()
    assert completeness > 0.7, f"Complétude trop faible: {completeness}"

    print("🚀 GOLD DATASET VALIDATED")


if __name__ == "__main__":
    test_golden_dataset()