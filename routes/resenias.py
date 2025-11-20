from fastapi import APIRouter, status
from controllers.resenias import (create_resenia, update_resenia, delete_resenia, get_all, get_resenias_por_pelicula)
from models.resenias import Resenia

router = APIRouter(prefix="/resenias")

@router.get("/", tags=["Resenias"], status_code=status.HTTP_200_OK)
async def get_all_resenias():
    result = await get_all()
    return result

@router.post("/", tags=["Resenias"], status_code=status.HTTP_201_CREATED)
async def create_new_resenia(resenia_data: Resenia):
    result = await create_resenia(resenia_data)
    return result

@router.put("/{id}", tags=["Resenias"], status_code=status.HTTP_201_CREATED)
async def update_resenia_route(id: int, resenia_data: Resenia):
    resenia_data.id = id
    result = await update_resenia(resenia_data)
    return result

@router.delete("/{id}", tags=["Resenias"], status_code=status.HTTP_204_NO_CONTENT)
async def delete_resenia_route(id: int):
    status: str = await delete_resenia(id)
    return status 

@router.get("/{id}", tags=["Resenias"], status_code=status.HTTP_200_OK)
async def get_resenia_by_id(id: int):
    result: Resenia = await get_resenias_por_pelicula(id)
    return result
