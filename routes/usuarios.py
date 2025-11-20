from fastapi import APIRouter, status
from models.usuarios import usuario
from controllers.usuarios import (create_usuario, update_usuario, delete_usuario, get_all, get_one)

router = APIRouter(prefix="/usuarios")

@router.get("/", tags=["Usuarios"], status_code=status.HTTP_200_OK)
async def get_all_usuarios():
    result = await get_all()
    return result   

@router.post("/", tags=["Usuarios"])
async def create_new_usuario(usuario_data: usuario, status_code=status.HTTP_201_CREATED):
    result = await create_usuario(usuario_data)
    return result

@router.put("/{id}", tags=["Usuarios"], status_code=status.HTTP_201_CREATED)
async def update_usuario_route(id: int, usuario_data: usuario):
    usuario_data.id = id
    result = await update_usuario(usuario_data)
    return result

@router.delete("/{id}", tags=["Usuarios"], status_code=status.HTTP_204_NO_CONTENT)
async def delete_usuario_route(id: int):
    status: str = await delete_usuario(id)
    return status

@router.get("/{id}", tags=["Usuarios"], status_code=status.HTTP_200_OK)
async def get_usuario_by_id(id: int):   
    result: usuario = await get_one(id)
    return result   
