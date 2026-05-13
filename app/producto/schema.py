from typing import List, Optional

from sqlmodel import SQLModel, Field


# ─── Base ──────────────────────────────────────────────────────────────────
class ProductoBase(SQLModel):
    nombre: str
    descripcion:Optional[str]
    precio_base:Optional[str]
    imagen_url: str
    disponible:bool = True


# ─── Request schemas ───────────────────────────────────────────────────────
class ProductoCreate(ProductoBase):
    pass


class ProductoUpdate(SQLModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    precio_base: Optional[str] = None
    imagen_url: Optional[str] = None
    disponible: Optional[bool] = None


# ─── Response schemas ──────────────────────────────────────────────────────
class ProductoRead(ProductoBase):
    id: int


class CategoriaBasicRead(SQLModel):
    """Schema reducido de Categoria para evitar import circular en schemas."""
    id: int
    nombre: str


class ProductoReadFull(ProductoRead):
    """Producto con todas sus relaciones anidadas."""
    categorias: List[CategoriaBasicRead] = []


# ─── Operaciones N:M ──────────────────────────────────────────────────────
class ProductoCategoriaAssign(SQLModel):
    categoria_id: int
