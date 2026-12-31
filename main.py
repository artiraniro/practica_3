from typing import List
from fastapi import Depends, FastAPI, HTTPException
from sqlmodel import Session, select

from models import Usuario, UsuarioCreate, UsuarioRead, UsuarioUpdate
from session import create_db_and_tables, get_session

app = FastAPI(
    title="Practica con FastAPI",
    description="API de gestion de usuarios con SQLite",
    version="1.0.0",
)


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido a mi API FastAPI"}


@app.post("/usuarios", response_model=UsuarioRead, status_code=201)
def crear_usuario(
    usuario: UsuarioCreate,
    session: Session = Depends(get_session),
):
    nuevo_usuario = Usuario.model_validate(usuario)
    session.add(nuevo_usuario)
    session.commit()
    session.refresh(nuevo_usuario)
    return nuevo_usuario


@app.get("/usuarios", response_model=List[UsuarioRead])
def listar_usuarios(session: Session = Depends(get_session)):
    usuarios = session.exec(select(Usuario)).all()
    return usuarios


@app.get("/usuarios/{id}", response_model=UsuarioRead)
def buscar_usuario(id: int, session: Session = Depends(get_session)):
    usuario = session.get(Usuario, id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario


@app.patch("/usuarios/{id}", response_model=UsuarioRead)
def actualizar_usuario_parcial(
    id: int,
    datos: UsuarioUpdate,
    session: Session = Depends(get_session),
):
    usuario = session.get(Usuario, id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    cambios = datos.model_dump(exclude_unset=True)
    for campo, valor in cambios.items():
        setattr(usuario, campo, valor)

    session.add(usuario)
    session.commit()
    session.refresh(usuario)
    return usuario


@app.delete("/usuarios/{id}")
def eliminar_usuario(id: int, session: Session = Depends(get_session)):
    usuario = session.get(Usuario, id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    session.delete(usuario)
    session.commit()
    return {"mensaje": "Usuario eliminado correctamente"}

#Modificado por Luis Sanchez Rafael
#Modificado por Cabrera Santamaria Brayan

@app.put("/students/{student_id}", response_model=StudentRead, summary="Actualizar estudiante completo")
def replace_student(student_id: int, datos: StudentCreate, session: Session = Depends(get_session)):
    student = session.get(Student, student_id)
    if student is not None:
        student.sqlmodel_update(datos.model_dump())
        try:
            session.commit()
        except IntegrityError as error:
            session.rollback()
            raise HTTPException(status_code=409, detail="El correo ya está registrado") from error
        session.refresh(student)
        return student

    raise HTTPException(status_code=404, detail="Estudiante no encontrado")

