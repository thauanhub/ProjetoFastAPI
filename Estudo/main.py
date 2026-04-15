# para rodar o nosso código, executar no terminal: uvicorn main:app --reload

#endpoint:
# /ordens (path)

# Rest APIs
# GET -> Leitura/Retorno
# Post -> Enviar/Criar
# Put/Patch -> Edição/Update
# Delete -> Deletar/Excluir


from fastapi import FastAPI

app = FastAPI()

from auth_routes import auth_router
from order_routes import order_router

app.include_router(auth_router)
app.include_router(order_router)


