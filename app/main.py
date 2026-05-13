from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlmodel import SQLModel

from app.core.database import engine

from fastapi.middleware.cors import CORSMiddleware

# ── Importar TODOS los modelos antes de create_all ───────────────────────
# SQLModel necesita que las clases estén en memoria para crear las tablas.
# El orden importa: primero los modelos sin dependencias externas.
from app.producto.model import Producto, ProductoCategoriaLink
from app.categoria.model import Categoria 

# ── Routers ───────────────────────────────────────────────────────────────
from app.producto.router import router as producto_router
from app.categoria.router import router as categoria_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield


app = FastAPI(
    title="FastAPI + SQLModel — Relaciones N:M",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS para poder acceder desde el Frontend
app.add_middleware(
CORSMiddleware,
allow_origins=['http://localhost:5173'],
allow_methods=['*'],
allow_headers=['*'],
)

app.include_router(producto_router)
app.include_router(categoria_router)