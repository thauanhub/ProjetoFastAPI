from pydantic import BaseModel
from typing import Optional

class UsuarioSchema(BaseModel):
    nome: str
    email: str
    senha: str
    ativo: Optional[bool]
    admin: Optional[bool]
    
    class Config: # a class UsuarioSchema vai ser transforma como um sql no banco de dados
        from_attributes = True

class PedidoSchema(BaseModel):
    id_usuario: int
    
    class Config:
        from_attributes = True    

# Schema é classe que padroniza a forma que chega as informações
class LoginSchema(BaseModel):
    email: str
    senha: str
    
    class Config:
        from_attributes = True