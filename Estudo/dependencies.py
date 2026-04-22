from fastapi import Depends, HTTPException
from main import SECRET_KEY, ALGORITHM, oauth2_schema
from models import db
from sqlalchemy.orm import sessionmaker, Session
from models import Usuario
from jose import jwt, JWTError

def pegar_sessao():
    try: # 
        Session = sessionmaker(bind=db) # Criando a conexão com o banco de dados
        session = Session() # Criando uma instância da conexão, abrindo uma sessão no banco de dados
        yield session
    finally: # Garante que a sessão é fechada mesmo se der erro. Finally é chamado independente se der erro ou não.
        session.close()
        
def verificar_token(token: str = Depends(oauth2_schema), session: Session = Depends(pegar_sessao)):
    print(f"Token recebido no backend: '{token}'")
    try:
        dic_info = jwt.decode(token, SECRET_KEY, ALGORITHM)
        id_usuario = int(dic_info.get("sub"))
    except JWTError as erro:
        # só para saber o motivo do erro no terminal
        print(erro)
        raise HTTPException(status_code=401, detail="Acesso Negado, verifique a validade do token")
    # verificar se o token é valido
    # extrair o ID do usuario do token
    usuario = session.query(Usuario).filter(Usuario.id==id_usuario).first()
    if not usuario:
        raise HTTPException(status_code=401, detail="Acesso Inválido")
    return usuario