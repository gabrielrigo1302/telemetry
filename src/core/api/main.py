from fastapi import FastAPI
from .routes import rotas

aplicacao = FastAPI(title="Atena", version="0.0.1", description="Atena ")

for rota in rotas:
    aplicacao.include_router(rota)
