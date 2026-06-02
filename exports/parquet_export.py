import pandas as pd

def export_gold(data, output_path="data/gold.parquet"):
    df = pd.DataFrame(data)
    df.to_parquet(output_path, index=False)