from fastapi import APIRouter, status
from models.peliculas import Pelicula
from models.peliculas_actores import PeliculaActor
from controllers.peliculas import (create_pelicula, get_all, get_one, create_pelicula_actores, get_actores_de_una_pelicula)

router = APIRouter(prefix="/peliculas")

@router.get("/", tags=["Peliculas"], status_code=status.HTTP_200_OK)
async def get_all_peliculas():
    result = await get_all()
    return result   

@router.post("/", tags=["Peliculas"], status_code=status.HTTP_201_CREATED)
async def create_new_pelicula(pelicula_data: Pelicula):
    result = await create_pelicula(pelicula_data)
    return result

@router.get("/{id}", tags=["Peliculas"], status_code=status.HTTP_200_OK)
async def get_pelicula_by_id(id: int):
    result: Pelicula = await get_one(id)
    return result

@router.post("/create", tags=["peliculas_actores"], status_code=status.HTTP_201_CREATED)
async def create_pelicula_actor(pelicula_actor_data: PeliculaActor):
    # Lógica para crear una relación película-actor
    result = await create_pelicula_actores(pelicula_actor_data)
    return result

@router.get("/actores/{pelicula_id}", tags=["peliculas_actores"], status_code=status.HTTP_200_OK)
async def get_new_actores_de_una_pelicula(pelicula_id: int):
    result: Pelicula = await get_actores_de_una_pelicula(pelicula_id)
    return result

