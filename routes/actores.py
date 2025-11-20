from fastapi import APIRouter, status
from models.actores import Actor
from controllers.actores import (create_actor, get_all, get_one)

router = APIRouter(prefix="/actores")

@router.get("/{id}", tags=["Actores"], status_code=status.HTTP_200_OK)
async def get_actor_by_id(id: int):
    result: Actor = await get_one(id)
    return result

@router.get("/", tags=["Actores"], status_code=status.HTTP_200_OK)
async def get_all_actores():
    result = await get_all()
    return result

@router.post("/", tags=["Actores"], status_code=status.HTTP_201_CREATED)
async def create_new_actor(actor_data: Actor):
    result = await create_actor(actor_data)
    return result   
