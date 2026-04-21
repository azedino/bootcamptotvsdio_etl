# ⚽ ETL Futebol - Pipeline de Dados

Um projeto de **ETL (Extract, Transform, Load)** desenvolvido para o desafio DIO, focado em processamento e enriquecimento de dados de times de futebol brasileiros.

## 📋 Descrição

Este projeto implementa um pipeline completo que:

- **Extrai** dados de um arquivo JSON contendo informações de times de futebol
- **Transforma** os dados enriquecendo-os com informações de jogadores e próximos jogos
- **Carrega** os dados processados em um arquivo CSV para fácil análise

## 🎯 Objetivo

Demonstrar a implementação de um pipeline ETL prático, utilizando dados do futebol brasileiro como caso de uso, integrando times, estatísticas, elencos e jogos agendados.

## 📁 Estrutura do Projeto

```
ETL_Futebol/
├── main.py              # Script principal com as funções do pipeline
├── api_futebol.json     # Dados brutos dos times (entrada)
├── FutebolCSV.csv       # Dados processados (saída)
└── README.md            # Este arquivo
```

## 🔧 Componentes

### 1. **Extract** (`extract_json`)

Lê dados do arquivo JSON contendo informações dos times de futebol com estatísticas como posição, pontos, vitórias, empates e derrotas.

### 2. **Transform** (`transform_data`)

Enriquece os dados originais adicionando:

- **Jogadores**: Elenco específico de cada time
- **Próximos Jogos**: Calendário dos próximos compromissos

### 3. **Load** (`load_csv`)

Converte os dados transformados em um arquivo CSV com as seguintes colunas:

- time
- posicao
- pontos
- vitorias
- empates
- derrotas
- jogadores
- proximos_jogos

## 📊 Dados de Entrada

O arquivo `api_futebol.json` contém informações de 5 times principais:

- Palmeiras
- Flamengo
- Fluminense
- São Paulo
- Bahia

Cada time possui dados estatísticos da temporada (posição, pontos, vitórias, empates, derrotas).

## 📤 Dados de Saída

O arquivo `FutebolCSV.csv` contém uma tabela consolidada com todas as informações dos times, seus jogadores e próximos compromissos, facilitando análises e visualizações.

## 🚀 Como Executar

### Pré-requisitos

- Python 3.7+
- Pandas

### Instalação

```bash
pip install pandas
```

### Execução

```bash
python main.py
```

O script processará os dados e gerará automaticamente o arquivo `FutebolCSV.csv`.

## 💻 Tecnologias Utilizadas

- **Python 3** - Linguagem principal
- **Pandas** - Manipulação e exportação de dados
- **JSON** - Formato de dados de entrada
- **CSV** - Formato de dados de saída

## 📝 Exemplo de Saída

| time      | posicao | pontos | vitorias | empates | derrotas | jogadores                              | proximos_jogos         |
| --------- | ------- | ------ | -------- | ------- | -------- | -------------------------------------- | ---------------------- |
| Palmeiras | 1       | 29     | 9        | 2       | 1        | Gustavo Gómez, Vitor Roque, Jhon Arias | Vs Red Bull Bragantino |
| Flamengo  | 2       | 23     | 7        | 2       | 2        | Pedro, Arrascaeta, Bruno Henrique      | Vs Atlético Mineiro    |

## 📚 Aprendizados

Este projeto demonstra conceitos fundamentais de:

- Processamento de dados com Python
- Manipulação de arquivos JSON
- Transformação de dados com Pandas
- Conceitos de ETL na prática

## 👤 Autor

[azedino](https://github.com/azedino/)

Projeto desenvolvido como parte do desafio DIO - Criação de um ETL e Pipeline.
