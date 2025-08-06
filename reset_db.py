from models.base import Base, engine

def recriar_banco():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    print("Banco resetado com sucesso.")

if __name__ == "__main__":
    recriar_banco()
