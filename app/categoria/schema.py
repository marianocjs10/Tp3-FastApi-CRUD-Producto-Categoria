from typing import List, Optional

from sqlmodel import SQLModel, Field


# ─── Base ──────────────────────────────────────────────────────────────────
class CategoriaBase(SQLModel):
    nombre: str
    descripcion: Optional[str]


# ─── Request schemas ───────────────────────────────────────────────────────
class CategoriaCreate(CategoriaBase):
    pass


class CategoriaUpdate(SQLModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None


# ─── Response schemas ──────────────────────────────────────────────────────
class CategoriaRead(CategoriaBase):
    id: int


class ProductoBasicRead(SQLModel):
    """Schema reducido de Producto para evitar import circular en schemas."""
    nombre: str
    descripcion:Optional[str]
    precio_base:Optional[str]
    imagen_url: str
    disponible:bool = True


class CategoriaReadFull(CategoriaRead):
    """Categoria con todas sus relaciones anidadas."""
    productos_links: List[ProductoBasicRead] = []


# ─── Operaciones N:M ──────────────────────────────────────────────────────
class ProductoCategoriaAssign(SQLModel):
    producto_id: int