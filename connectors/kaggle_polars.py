import polars as pl
import os

class KaggleLoader:

    def load(self, path):
        if not os.path.exists(path):
            print(f"⚠️ fichier manquant: {path} → dataset mock utilisé")

            return pl.DataFrame([
                {"title": "The Witch", "genre": "Horror"},
                {"title": "Hereditary", "genre": "Horror"}
            ])

        return pl.read_csv(path)