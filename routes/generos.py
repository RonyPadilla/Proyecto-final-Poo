from fastapi import APIRouter, status
from models.generos import Genero
from controllers.generos import (create_genero, get_all)

router = APIRouter(prefix="/generos")   

@router.get("/", tags=["Generos"], status_code=status.HTTP_200_OK)
async def get_all_generos():
    result = await get_all()
    return result

@router.post("/", tags=["Generos"], status_code=status.HTTP_201_CREATED)
async def create_new_genero(genero_data: Genero):
    result = await create_genero(genero_data)
    return result