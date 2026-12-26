from typing import Optional
from sqlmodel import SQLModel, Field


class UsuarioBase(SQLModel):
    nombre: str
    correo: str = Field(index=True, unique=True)
    edad: int


class UsuarioCreate(UsuarioBase):
    pass


class UsuarioRead(UsuarioBase):
    id: int


class Usuario(UsuarioBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)


class UsuarioUpdate(SQLModel):
    nombre: Optional[str] = None
    correo: Optional[str] = None
    edad: Optional[int] = None