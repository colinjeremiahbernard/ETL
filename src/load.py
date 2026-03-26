import os
import pandas as pd
import json

def load(df, mensagens):
    """Carrega os dados em TXT, CSV e JSON"""
    os.makedirs(os.path.join("stats", "data"), exist_ok=True)

    # TXT → apenas mensagens
    with open(os.path.join("stats", "data", "mensagens.txt"), "w", encoding="utf-8") as f:
        for m in mensagens:
            f.write(m + "\n")

    # CSV → todos os dados originais + mensagens
    df["mensagem"] = mensagens
    df.to_csv(os.path.join("stats", "data", "usuarios.csv"), index=False, encoding="utf-8")

    # JSON → chave-valor por usuário
    usuarios_json = df.to_dict(orient="records")
    with open(os.path.join("stats", "data", "usuarios.json"), "w", encoding="utf-8") as f:
        json.dump(usuarios_json, f, ensure_ascii=False, indent=4)

