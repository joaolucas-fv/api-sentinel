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
