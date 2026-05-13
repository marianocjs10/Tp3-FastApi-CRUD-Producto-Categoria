from sqlmodel import Session, select  
from typing import List, Optional
from app.categoria.schema import CategoriaCreate, CategoriaUpdate
from app.categoria.model import Categoria
from sqlalchemy.orm import selectinload

def create_categoria(session: Session, data: CategoriaCreate) -> Categoria:
    categoria = Categoria.model_validate(data)
    session.add(categoria)
    session.commit()
    session.refresh(categoria)
    return categoria

def get_categorias(session) -> List[Categoria]:
    stmt = select(Categoria).options(
        selectinload(Categoria.productos_links)
    )
    return list(session.exec(stmt).all())

def get_categoria(session: Session, categoria_id: int)-> Optional[Categoria]:
    stmt = (
        select(Categoria)
        .where(Categoria.id == categoria_id)
        .options(
            selectinload(Categoria.productos_links)
        )
    )
    return session.exec(stmt).first()

def update_categoria(session: Session, categoria_id: int, data: CategoriaUpdate) -> Optional[Categoria]:
    categoria = session.get(Categoria, categoria_id)
    if not categoria:
        return None
    categoria_data = data.model_dump(exclude_unset=True)
    for key, value in categoria_data.items():
        setattr(categoria, key, value)
    session.add(categoria)
    session.commit()
    session.refresh(categoria)
    return categoria


def delete_categoria(session, categoria_id) -> bool:
    categoria = session.get(Categoria, categoria_id)
    if not categoria:
        return False
    session.delete(categoria)
    session.commit()
    return True
    