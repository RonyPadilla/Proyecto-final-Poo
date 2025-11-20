import json
import logging

from fastapi import HTTPException

from models.actores import Actor
from utils.database import execute_query_json

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def get_one(id: int) -> Actor:
    
    sqlscript = """
        SELECT [id], [nombre], [fecha_nacimiento], [nacionalidad]
        FROM [movies_schema].[actores]
        WHERE [id] = ?;
    """
    
    params = [id]
    result_dict = []
    try:
        result = await execute_query_json(sqlscript, params=params)
        result_dict = json.loads(result)
        
        if len(result_dict) > 0:
            return result_dict[0]  
        else:
            raise HTTPException(status_code=404, detail="Actor no encontrado")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener el actor: {str(e)}")

async def get_all() -> list[Actor]:
    sqlscript = """
        SELECT [id], [nombre], [fecha_nacimiento], [nacionalidad]
        FROM [movies_schema].[actores];
    """
    result_dict = []
    try:
        result = await execute_query_json(sqlscript)
        result_dict = json.loads(result)
        return result_dict
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener los actores: {str(e)}")

async def create_actor(actor: Actor):
    sqlscript = """
        INSERT INTO [movies_schema].[actores] ([nombre], [fecha_nacimiento], [nacionalidad])
        VALUES (?, ?, ?);
    """
    
    params = [
        actor.nombre,
        actor.fecha_nacimiento,
        actor.nacionalidad
    ]
    
    insert_result = None
    try:
        insert_result = await execute_query_json(sqlscript, params, needs_commit=True)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al crear el actor: {str(e)}")
    
    sqlfind="""
        SELECT [id], [nombre], [fecha_nacimiento], [nacionalidad]
        FROM [movies_schema].[actores]
        WHERE [nombre] = ?;
    """
    
    params_find = [actor.nombre]
    
    result_dict = []
    try:
        result = await execute_query_json(sqlfind, params=params_find)
        result_dict = json.loads(result)
        
        if len(result_dict) > 0:
            return result_dict[0]  
        return [0]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener el actor creado: {str(e)}")
    
    result = await execute_query_json(sqlscript)
    result_dict = json.loads(result)