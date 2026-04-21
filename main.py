# Desafio DIO - Criar um ETL e Pipeline
# Minha escolha foi o futebol, onde irei extrair os dados de um arquivo JSON, transformar e enriquecer os dados, e por fim carregar em um arquivo CSV.
# Colocar em um repositório no GitHub e compartilhar o link.

import pandas as pd
import json

def extract_json(path):
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data
  
players_db = {
    "Flamengo": ["Pedro", "Arrascaeta", "Bruno Henrique"],
    "Palmeiras": ["Gustavo Gómez", "Vitor Roque", "Jhon Arias"],
    "Fluminense": ["Ganso", "Neymar Jr.", "Gabriel Barbosa"],
    "São Paulo": ["Calleri", "Luciano", "Ferreirinha"],
    "Bahia": ["Léo Vieira", "Cristian Oliveira", "Erick Pulga"]
}

def transform_data(data):
  next_games_map = {
    1: "Vs Red Bull Bragantino",
    2: "Vs Atlético Mineiro",
    3: "Vs Chapecoense",
    4: "Vs Mirassol",
    5: "Vs Santos"
  }
  
  for i, team in enumerate(data, start=1):
    team_name = team["name"]
    team["jogadores"] = players_db.get(team_name, [])
    team["proximos_jogos"] = [next_games_map.get(i, "")]
  
  return data

def load_csv(data, output_path):
    rows = []

    for team in data:
        row = {
            "time": team["name"],
            "posicao": team["data"]["position"],
            "pontos": team["data"]["points"],
            "vitorias": team["data"]["wins"],
            "empates": team["data"]["draws"],
            "derrotas": team["data"]["losses"],
            "jogadores": ", ".join(team["jogadores"]),
            "proximos_jogos": ", ".join(team["proximos_jogos"])
        }
        rows.append(row)

    df = pd.DataFrame(rows)
    df.to_csv(output_path, index=False, encoding='utf-8')

    print("CSV gerado com sucesso.")
  
def main():
    path_json = "api_futebol.json"
    path_csv = "FutebolCSV.csv"

    data = extract_json(path_json)
    data = transform_data(data)
    load_csv(data, path_csv)

if __name__ == "__main__":
    main()