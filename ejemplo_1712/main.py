from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Session, select

from models import Usuario, UsuarioCreate, UsuarioRead, UsuarioUpdate
from session import create_db_and_tables, get_session

app = FastAPI()


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


# POST - Registrar usuario
@app.post("/usuarios", response_model=UsuarioRead)
def crear_usuario(
    datos: UsuarioCreate,
    session: Session = Depends(get_session)
):
    usuario = Usuario.model_validate(datos)

    session.add(usuario)
    session.commit()
    session.refresh(usuario)

    return usuario


# GET - Listar usuarios
@app.get("/usuarios", response_model=list[UsuarioRead])
def listar_usuarios(
    session: Session = Depends(get_session)
):
    usuarios = session.exec(select(Usuario)).all()

    return usuarios


# GET - Buscar usuario por ID
@app.get("/usuarios/{id}", response_model=UsuarioRead)
def obtener_usuario(
    id: int,
    session: Session = Depends(get_session)
):
    usuario = session.get(Usuario, id)

    if not usuario:
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    return usuario


# PUT - Actualizar usuario completamente
@app.put("/usuarios/{id}", response_model=UsuarioRead)
def actualizar_usuario(
    id: int,
    datos: UsuarioCreate,
    session: Session = Depends(get_session)
):
    usuario = session.get(Usuario, id)

    if not usuario:
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    usuario_data = datos.model_dump()

    for key, value in usuario_data.items():
        setattr(usuario, key, value)

    session.add(usuario)
    session.commit()
    session.refresh(usuario)

    return usuario


# PATCH - Actualizar usuario parcialmente
@app.patch("/usuarios/{id}", response_model=UsuarioRead)
def actualizar_usuario_parcial(
    id: int,
    datos: UsuarioUpdate,
    session: Session = Depends(get_session)
):
    usuario = session.get(Usuario, id)

    if not usuario:
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    usuario_data = datos.model_dump(exclude_unset=True)

    if any(value is None for value in usuario_data.values()):
        raise HTTPException(
            status_code=422,
            detail="Los campos no pueden ser nulos"
        )

    for key, value in usuario_data.items():
        setattr(usuario, key, value)

    session.add(usuario)
    session.commit()
    session.refresh(usuario)

    return usuario


# DELETE - Eliminar usuario
@app.delete("/usuarios/{id}")
def eliminar_usuario(
    id: int,
    session: Session = Depends(get_session)
):
    usuario = session.get(Usuario, id)

    if not usuario:
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    session.delete(usuario)
    session.commit()

    return {"mensaje": "Usuario eliminado correctamente"}