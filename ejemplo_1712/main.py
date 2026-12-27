from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Mi primera API",
    description="API sencilla de gestión de usuarios",
    version="1.0.0"
)

# Modelo de datos
class Usuario(BaseModel):
    nombre: str
    correo: str
    edad: int

class UsuarioUpdate(BaseModel):
    nombre: str | None = None
    correo: str | None = None
    edad: int | None = None

# Base de datos temporal
usuarios = []
contador = 1


# Endpoint principal
@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido a mi API FastAPI"}


# Registrar usuario
@app.post("/usuarios")
def crear_usuario(usuario: Usuario):
    global contador

    nuevo_usuario = {
        "id": contador,
        "nombre": usuario.nombre,
        "correo": usuario.correo,
        "edad": usuario.edad
    }

    usuarios.append(nuevo_usuario)
    contador += 1

    return nuevo_usuario


# Listar usuarios
@app.get("/usuarios")
def listar_usuarios():
    return usuarios


# Buscar usuario por ID
@app.get("/usuarios/{id}")
def buscar_usuario(id: int):
    for usuario in usuarios:
        if usuario["id"] == id:
            return usuario

    raise HTTPException(
        status_code=404,
        detail="Usuario no encontrado"
    )


# Actualizar usuario
@app.put("/usuarios/{id}")
def actualizar_usuario(id: int, datos: Usuario):
    for usuario in usuarios:
        if usuario["id"] == id:
            usuario.update(datos.model_dump())
            return usuario

    raise HTTPException(
        status_code=404,
        detail="Usuario no encontrado"
    )

# Actualizar usuario parcialmente
@app.patch("/usuarios/{id}")
def actualizar_usuario_parcial(id: int, datos: UsuarioUpdate):
    for usuario in usuarios:
        if usuario["id"] == id:
            usuario.update(datos.model_dump(exclude_unset=True))
            return usuario

    raise HTTPException(
        status_code=404,
        detail="Usuario no encontrado"
    )

# Eliminar usuario
@app.delete("/usuarios/{id}")
def eliminar_usuario(id: int):
    for usuario in usuarios:
        if usuario["id"] == id:
            usuarios.remove(usuario)
            return {"mensaje": "Usuario eliminado correctamente"}

    raise HTTPException(
        status_code=404,
        detail="Usuario no encontrado"
    )
