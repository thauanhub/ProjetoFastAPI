from fastapi import APIRouter

order_router = APIRouter(prefix="/orders",tags=["order"])

# @roteador.tipo_de_requisição("/caminho")
# decorator atribui uma nova funcionalidade ao metodo. 
# Nesse caso, essa função é executada sempre 
# que tiver uma requisição do tipo get na rota padrão do pedidos "/".
@order_router.get("/")
async def orders():
    """
    Essa é a rota padrão de pedidos.
     
    Todas as rotas de pedidos precisam de autenticação.
    """
    # Toda comunicação é feito por JSON (Dicionários transformados em JSON)
    return {"mensagem": "Você acessou a rota de pedidos"} 

    