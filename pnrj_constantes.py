from decouple import config, Csv

# Dados conexão postgres
SQLALCHEMY_DATABASE_URL = config('SQLALCHEMY_DB_URL')

# API Indices
HTTPINDICE = config('HTTPINDICE')

HOST = config('HOST')
DBNAME = config('DBNAME')
USER = config('USER')
PASSWORD = config('PASSWORD')
PORT = config('PORT')

# Indexadores do BCB
SELIC = config('SELIC')
INPC = config('INPC')
IPCA = config('IPCA')
IPCA15 = config('IPCA15')
SELICCOPOM = config('SELICCOPOM')
TR = config('TR')
TXLEGAL = config('TXLEGAL')

SERIES_BCB = {
    'SELIC': SELIC,
    'INPC': INPC,
    'IPCA': IPCA,
    'IPCA15': IPCA15,
    'SELICCOPOM': SELICCOPOM,
    'TR': TR,
    'TXLEGAL': TXLEGAL,
}

NOMES_SERIES = {str(codigo): nome for nome, codigo in SERIES_BCB.items()}

def nome_serie(codigo):
    codigo = str(codigo)
    nome = NOMES_SERIES.get(codigo)
    return f"{nome} ({codigo})" if nome else codigo



