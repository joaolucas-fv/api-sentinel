from fastapi import FastAPI

# Inicializa a aplicação
app = FastAPI(
    title="API Sentinel",
    description="API introdutória para estudos de segurança da informação.",
    version="0.1.0"
)


# Primeira rota da API
@app.get("/")
def read_root():
    return {
        "message": "API Sentinel está funcionando!"
    }


# Lista de pedidos fictícios
pedidos = [
    {
        "id": 1,
        "usuario_id": 1,
        "produto": "Teclado",
        "status": "Enviado"
    },
    {
        "id": 2,
        "usuario_id": 2,
        "produto": "Mouse",
        "status": "Em preparação"
    }
]


# Rota para consultar todos os pedidos
@app.get("/pedidos")
def listar_pedidos():
    return pedidos
