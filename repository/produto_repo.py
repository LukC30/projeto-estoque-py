from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from models.produto import Produto

def create_product(db: Session, nome: str, descricao: str, preco: float, quantidade: int):
    new_product = Produto(
        nome = nome,
        descricao = descricao,
        preco=preco,
        quantidade=quantidade
    )
    try:
        db.add(new_product)
        db.commit()
        db.refresh(new_product)
        return new_product
    except SQLAlchemyError as e:
        db.rollback()
        print(f"Erro ao criar: {e}")
        return None

def find_all_products(db: Session):
    try:
        products = db.query(Produto).all()
        return products
    except SQLAlchemyError as e:
        print(f"Erro ao buscar os produtos: {e}")
        return None

def find_product_by_id(db: Session, id: int): 
    try:
        return db.query(Produto).filter(Produto.id == id).first()
    except SQLAlchemyError as e:
        print(f"Erro ao buscar os produtos: {e}")
        return None
    
def update_product(db: Session, id: int, nome: str, descricao: str, preco: float, quantidade: int):

    new_product = {
        "id" : id,
        "nome" : nome,
        "descricao" : descricao,
        "preco" : preco,
        "quantidade" : quantidade
    }

    try:
        product = find_product_by_id(db, id)
        if not product:
            print("não tem produto com esse id")
            return None
        for key, value in new_product.items():
            setattr(product, key, value)

        db.commit()
        db.refresh(product)
        return product
    
    except SQLAlchemyError as e:
        db.rollback()
        print(f"Erro ao atualizar o produto: {e}")
        return None
        
def delete_product(db: Session, id: int):
    product = find_product_by_id(db, id)

    if not product:
        print(f"não tem produto com o id: {id}")
        return None
    try:
        db.delete(product)
        db.commit()
        return product
    
    except SQLAlchemyError as e:
        db.rollback()
        print(f"Erro ao atualizar o produto: {e}")
        return None
