from exports.parquet_export import export_gold
import pandas as pd

def test_export():
    data = [
        {"title": "Test Movie", "release_date": "2000-01-01"}
    ]

    export_gold(data, "data/test.parquet")

    df = pd.read_parquet("data/test.parquet")

    assert len(df) == 1

    print("✅ EXPORT OK")

if __name__ == "__main__":
    test_export()