
---

## ⚙️ Fluxo ETL

1. **Extração** → `extract.py` lê `stats/raw/data.csv`  
2. **Transformação** → `transform.py` gera mensagens personalizadas  
3. **Carregamento** → `load.py` salva em TXT, CSV e JSON dentro de `stats/data`  
4. **Orquestração** → `main.py` executa todas as etapas em sequência  

---

## ▶️ Como Rodar

1. Clone este repositório  
2. Crie/ative o ambiente virtual:
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Linux/Mac
   .venv\Scripts\activate      # Windows
