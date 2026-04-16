from models import db
from sqlalchemy.orm import sessionmaker

def pegar_sessao():
    try: # 
        Session = sessionmaker(bind=db) # Criando a conexão com o banco de dados
        session = Session() # Criando uma instância da conexão, abrindo uma sessão no banco de dados
        yield session
    finally: # Garante que a sessão é fechada mesmo se der erro. Finally é chamado independente se der erro ou não.
        session.close()