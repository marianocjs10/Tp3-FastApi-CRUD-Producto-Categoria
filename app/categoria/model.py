from typing import TYPE_CHECKING, List, Optional

from sqlmodel import Field, Relationship, SQLModel

from app.producto.model import ProductoCategoriaLink

if TYPE_CHECKING:
    # Solo para type hints: evita import circular en runtime
    from app.producto import Producto

# ─────────────────────────────────────────────────────────────────────────────
# Categoria
# ─────────────────────────────────────────────────────────────────────────────
class Categoria(SQLModel, table=True):
    
    __tablename__ = "categoria"

    id: Optional[int] = Field(default=None, primary_key=True) 
    nombre: str = Field(index=True)
    descripcion: str = Field(default=None)

    # ── Relación N:M con Producto via ProductoCategoriaLink ────────────────────
    # Una Categoria puede tener múltiples Productos y viceversa
    productos_links: List["Producto"] = Relationship(
        back_populates="categorias",
        link_model= ProductoCategoriaLink,
    )