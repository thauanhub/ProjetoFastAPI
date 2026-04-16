from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from dependencies import pegar_sessao
from schemas import PedidoSchema
from models import Pedido

order_router = APIRouter(prefix="/pedidos",tags=["order"])

# @roteador.tipo_de_requisição("/caminho")
# decorator atribui uma nova funcionalidade ao metodo. 
# Nesse caso, essa função é executada sempre 
# que tiver uma requisição do tipo get na rota padrão do pedidos "/".
@order_router.get("/")
async def pedidos():
    """
    Essa é a rota padrão de pedidos.
     
    Todas as rotas de pedidos precisam de autenticação.
    """
    # Toda comunicação é feito por JSON (Dicionários transformados em JSON)
    return {"mensagem": "Você acessou a rota de pedidos"} 

@order_router.post("/pedido")
async def criar_pedido(pedido_schema: PedidoSchema, session: Session = Depends(pegar_sessao)):
    novo_pedido = Pedido(usuario=pedido_schema.id_usuario)
    session.add(novo_pedido)
    session.commit()
    return {"mensagem:" f"Pedido criado com sucesso. ID do pedido: {novo_pedido.id}"}