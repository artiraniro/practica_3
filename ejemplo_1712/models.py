from sqlmodel import SQLModel, Field


class UsuarioBase(SQLModel):
    nombre: str
    correo: str
    edad: int


class Usuario(UsuarioBase, table=True):
    id: int | None = Field(default=None, primary_key=True)


class UsuarioCreate(UsuarioBase):
    pass


class UsuarioRead(UsuarioBase):
    id: int


class UsuarioUpdate(SQLModel):
    nombre: str | None = None
    correo: str | None = None
    edad: int | None = None