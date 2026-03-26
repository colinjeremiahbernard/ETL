import pandas as pd  # type: ignore
import os

def extract():
    """Extrai os dados do CSV em stats/raw/data.csv"""
    df = pd.read_csv(os.path.join("stats", "raw", "data.csv"))
    return df

if __name__ == "__main__":
    df = extract()
    print("Usuários extraídos:")
    print(df)

