
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer

# Inicializa a aplicação
app = FastAPI(
    title="API Sentinel",
    description="API introdutória para estudos de segurança da informação.",
    version="0.1.0"
)

# Ferramenta para receber tokens de autenticação
security = HTTPBearer()

# Tokens fictícios para identificar os usuários
tokens = {
    "token-usuario-1": 1,
    "token-usuario-2": 2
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


# Primeira rota da API
@app.get("/")
def read_root():
    return {
        "message": "API Sentinel está funcionando!"
    }


# Identifica o usuário por meio do token
def obter_usuario_atual(token = Depends(security)):
    usuario_id = tokens.get(token.credentials)

    if usuario_id is None:
        raise HTTPException(
            status_code=401,
            detail="Token inválido."
        )

    return usuario_id


# Rota protegida para consultar os pedidos
@app.get("/pedidos")
def listar_pedidos(usuario_id: int = Depends(obter_usuario_atual)):
    pedidos_usuario = [
        pedido for pedido in pedidos
        if pedido["usuario_id"] == usuario_id
    ]

    return pedidos_usuario
