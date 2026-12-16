"""
Testa cada termo do termos_busca.md no OpenAlex.

Para cada termo, mostra quantas publicações brasileiras (2015–2025) existem
com o termo no título ou resumo, e guarda 5 títulos de exemplo para avaliar
se o termo traz resultados relevantes ou ruído.

Saída: dados/brutos/teste_termos.xlsx
"""

import os
import re
import time

import pandas as pd
import requests
from dotenv import load_dotenv

load_dotenv()
EMAIL = os.getenv("OPENALEX_EMAIL")

URL = "https://api.openalex.org/works"
FILTRO_FIXO = "authorships.institutions.country_code:BR,publication_year:2015-2025"
PAUSA = 0.5  # segundos entre requisições (sem API key, vamos com calma)


def ler_termos(caminho="termos_busca.md"):
    """Lê as tabelas do .md e devolve uma lista de (etapa, idioma, termo)."""
    termos = []
    etapa = None
    with open(caminho, encoding="utf-8") as arquivo:
        for linha in arquivo:
            # Títulos das etapas: "## 1. Projeto (design de chips)"
            titulo = re.match(r"^## \d+\. (.+)", linha)
            if titulo:
                etapa = titulo.group(1).strip()
                continue
            # A seção de patentes não tem termos de texto: paramos aqui.
            if linha.startswith("## Classes de patente"):
                break
            # Linhas de tabela com termos entre aspas: | "EN" | "PT" | |
            if etapa and linha.startswith('| "'):
                colunas = [c.strip() for c in linha.strip().strip("|").split("|")]
                for idioma, celula in zip(["EN", "PT"], colunas[:2]):
                    termo = celula.strip('"')
                    if termo:
                        termos.append((etapa, idioma, termo))
    # Remove repetidos (ex.: "flip chip" aparece em EN e PT)
    vistos, unicos = set(), []
    for etapa, idioma, termo in termos:
        if termo.lower() not in vistos:
            vistos.add(termo.lower())
            unicos.append((etapa, idioma, termo))
    return unicos


def testar_termo(termo):
    """Consulta o OpenAlex e devolve (total, lista de títulos de exemplo)."""
    parametros = {
        # Aspas = frase exata, buscada no título e no resumo
        "filter": f'{FILTRO_FIXO},title_and_abstract.search:"{termo}"',
        "per_page": 5,
        "select": "title",
        "mailto": EMAIL,
    }
    resposta = requests.get(URL, params=parametros, timeout=30)
    resposta.raise_for_status()
    dados = resposta.json()
    titulos = [w.get("title") or "" for w in dados["results"]]
    return dados["meta"]["count"], titulos


def main():
    termos = ler_termos()
    print(f"{len(termos)} termos encontrados no termos_busca.md\n")

    linhas = []
    for etapa, idioma, termo in termos:
        try:
            total, titulos = testar_termo(termo)
        except requests.RequestException as erro:
            print(f"ERRO em '{termo}': {erro}")
            total, titulos = None, []
        print(f"{total!s:>7}  [{idioma}] {termo}")
        linhas.append({
            "etapa": etapa,
            "idioma": idioma,
            "termo": termo,
            "total_publicacoes": total,
            "exemplos_titulos": "\n".join(titulos),
        })
        time.sleep(PAUSA)

    tabela = pd.DataFrame(linhas)
    os.makedirs("dados/brutos", exist_ok=True)
    tabela.to_excel("dados/brutos/teste_termos.xlsx", index=False)

    print("\nTotal por etapa (soma; pode haver publicações repetidas entre termos):")
    print(tabela.groupby("etapa")["total_publicacoes"].sum().to_string())
    print("\nResultado salvo em dados/brutos/teste_termos.xlsx")


if __name__ == "__main__":
    main()
