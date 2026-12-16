import os
import pandas as pd
from dotenv import load_dotenv
from pyalex import Works, config

load_dotenv()
config.email = os.getenv("OPENALEX_EMAIL")

resultados = (
    Works()
    .search("semiconductor")
    .filter(authorships={"institutions": {"country_code": "BR"}},
            publication_year="2015-2025")
    .get(per_page=50)
)

linhas = [{
    "id": w["id"],
    "titulo": w.get("title"),
    "ano": w.get("publication_year"),
    "citacoes": w.get("cited_by_count"),
    "doi": w.get("doi"),
} for w in resultados]

pd.DataFrame(linhas).to_excel("dados/brutos/teste_openalex.xlsx", index=False)
print(f"{len(linhas)} publicações salvas.")