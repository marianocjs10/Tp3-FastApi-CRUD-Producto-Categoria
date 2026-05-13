from typing import TYPE_CHECKING, List, Optional

from sqlalchemy import Column, ForeignKey, Integer
from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    # Solo para type hints: evita import circular en runtime
    from app.categoria import Categoria


# ─────────────────────────────────────────────────────────────────────────────
# Tabla de enlace N:M  →  Producto ↔ Categoria 
# ─────────────────────────────────────────────────────────────────────────────
class ProductoCategoriaLink(SQLModel, table=True):

    __tablename__ = "producto_categoria_link"

    producto_id: int = Field(
        sa_column=Column(
            Integer,
            ForeignKey("producto.id", ondelete="CASCADE"),
            primary_key=True,
            nullable=False,
        )
    )
    categoria_id: int = Field(
        sa_column=Column(
            Integer,
            ForeignKey("categoria.id", ondelete="CASCADE"),
            primary_key=True,
            nullable=False,
        )
    )


# ─────────────────────────────────────────────────────────────────────────────
# Producto
# ─────────────────────────────────────────────────────────────────────────────
class Producto(SQLModel, table=True):
    
    __tablename__ = "producto"

    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str = Field(index=True)
    descripcion:str = Field(default=None)
    precio_base:str
    imagen_url: str
    disponible: bool

    # ── Relación N:M con Categoria via ProductoCategoriaLink ────────────────────
    # Un Producto puede tener múltiples Categorias y viceversa
    categorias: List["Categoria"] = Relationship(
        back_populates="productos_links",
        link_model=ProductoCategoriaLink,
    )