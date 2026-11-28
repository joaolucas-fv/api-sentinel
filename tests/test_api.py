from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


# Testa se a API está funcionando
def test_rota_inicial():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "API Sentinel está funcionando!"
    }


# Testa o acesso do usuario 1
def test_usuario_1_acessa_seu_pedido():
    response = client.get(
        "/pedidos",
        headers={"Authorization": "Bearer token-usuario-1"}
    )

    assert response.status_code == 200
    assert response.json() == [{
        "id": 1,
        "usuario_id": 1,
        "produto": "Teclado",
        "status": "Enviado"
    }]


# Testa o acesso do usuario 2
def test_usuario_2_acessa_seu_pedido():
    response = client.get(
        "/pedidos",
        headers={"Authorization": "Bearer token-usuario-2"}
    )

    assert response.status_code == 200
    assert response.json() == [{
        "id": 2,
        "usuario_id": 2,
        "produto": "Mouse",
        "status": "Em preparação"
    }]


# Testa o bloqueio de um token invalido
def test_token_invalido_e_bloqueado():
    response = client.get(
        "/pedidos",
        headers={"Authorization": "Bearer token-invalido"}
    )

    assert response.status_code == 401
    assert response.json() == {
        "detail": "Token inválido."
    }
