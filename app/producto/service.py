from sqlmodel import Session, select  
from typing import List, Optional
from app.producto.schema import ProductoCreate, ProductoUpdate
from app.producto.model import Producto, ProductoCategoriaLink
from app.categoria.model import Categoria
from sqlalchemy.orm import selectinload

def create_producto(session: Session, data: ProductoCreate) -> Producto:
    producto = Producto.model_validate(data)
    session.add(producto)
    session.commit()
    session.refresh(producto)
    return producto

def get_productos(session) -> List[Producto]:
    stmt = select(Producto).options(
        selectinload(Producto.categorias)
    )
    return list(session.exec(stmt).all())

def get_producto(session: Session, producto_id: int)-> Optional[Producto]:
    stmt = (
        select(Producto)
        .where(Producto.id == producto_id)
        .options(
            selectinload(Producto.categorias)
        )
    )
    return session.exec(stmt).first()

def update_producto(session: Session, producto_id: int, data: ProductoUpdate) -> Optional[Producto]:
    producto = session.get(Producto, producto_id)
    if not producto:
        return None
    producto_data = data.model_dump(exclude_unset=True)
    for key, value in producto_data.items():
        setattr(producto, key, value)
    session.add(producto)
    session.commit()
    session.refresh(producto)
    return producto


def delete_producto(session, producto_id) -> bool:
    producto = session.get(Producto, producto_id)
    if not producto:
        return False
    session.delete(producto)
    session.commit()
    return True
    
# ─── Operaciones N:M  Producto ↔ Categoria ─────────────────────────────────────────
def add_producto_to_categoria(
    session: Session, producto_id: int, categoria_id: int
) -> Optional[Producto]:
    """Agrega un Producto a una Categoria via la tabla ProductoCategoriaLink (N:M)."""
    producto = session.get(Producto, producto_id)
    categoria = session.get(Categoria, categoria_id)
    if not producto or not categoria:
        return None

    # Verificar si el enlace ya existe para no duplicar
    existing = session.exec(
        select(ProductoCategoriaLink).where(
            ProductoCategoriaLink.producto_id == producto_id,
            ProductoCategoriaLink.categoria_id == categoria_id,
        )
    ).first()

    if not existing:
        link = ProductoCategoriaLink(producto_id=producto_id, categoria_id=categoria_id)
        session.add(link)
        session.commit()

    # Recargar con relaciones
    return get_producto(session, producto_id)


def remove_producto_from_categoria(
    session: Session, producto_id: int, categoria_id: int
) -> Optional[Producto]:
    """Elimina el enlace N:M entre un Producto y una Categoria."""
    link = session.exec(
        select(ProductoCategoriaLink).where(
            ProductoCategoriaLink.producto_id == producto_id,
            ProductoCategoriaLink.categoria_id == categoria_id,
        )
    ).first()

    if not link:
        return None

    session.delete(link)
    session.commit()
    return get_producto(session, producto_id)


def get_producto_categorias(session: Session, producto_id: int) -> List[Categoria]:
    """Retorna todos las Categorias a las que pertenece un Producto (N:M)."""
    producto = get_producto(session, producto_id)
    if not producto:
        return []
    return producto.categorias
