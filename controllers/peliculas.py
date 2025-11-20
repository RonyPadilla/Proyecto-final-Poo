import json
import logging

from fastapi import HTTPException

from models.peliculas import Pelicula
from models.peliculas_actores import PeliculaActor
from utils.database import execute_query_json

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def get_one(id: int) -> Pelicula:
    
    sqlscript = """
        SELECT [id], [titulo], [anio], [duracion], [descripcion], [genero_id]
        FROM [movies_schema].[peliculas]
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
            raise HTTPException(status_code=404, detail="Película no encontrada")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener la película: {str(e)}")

async def get_all() -> list[Pelicula]:
    sqlscript = """
        SELECT [id], [titulo], [anio], [duracion], [descripcion], [genero_id]
        FROM [movies_schema].[peliculas];
    """
    result_dict = []
    try:
        result = await execute_query_json(sqlscript)
        result_dict = json.loads(result)
        return result_dict
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener las películas: {str(e)}")

async def create_pelicula(pelicula: Pelicula):
    sqlscript = """
        INSERT INTO [movies_schema].[peliculas] ([titulo], [anio], [duracion], [descripcion], [genero_id])
        VALUES (?, ?, ?, ?, ?);
    """
    
    params = [
        pelicula.titulo,
        pelicula.anio,
        pelicula.duracion,
        pelicula.descripcion,
        pelicula.genero_id
    ]
    
    insert_result = None
    try:
        insert_result = await execute_query_json(sqlscript, params, needs_commit=True)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al crear la película: {str(e)}")
    
    sqlfind="""
        select [id]
        ,[titulo]
        ,[anio]
        ,[duracion]
        ,[descripcion]
    from [movies_schema].[peliculas]
    where [titulo] = ?;

    """
    
    params_find = [pelicula.titulo]
    
    result_dict = []
    try:
        result = await execute_query_json(sqlfind, params=params_find)
        result_dict = json.loads(result)
        
        if len(result_dict) > 0:
            
            return result_dict[0]  
        return [0]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener la película creada: {str(e)}")
    
    result = await execute_query_json(sqlscript)
    result_dict = json.loads(result)
    
from fastapi import HTTPException
import json

async def create_pelicula_actores(pelicula_actor: PeliculaActor):
    # Validar si ya existe
    sql_check = """
            SELECT [pelicula_id], [actor_id], [rol]
            FROM [movies_schema].[peliculas_actores]
            WHERE [pelicula_id] = ? AND [actor_id] = ?;
    """
    params_check = [pelicula_actor.pelicula_id, pelicula_actor.actor_id]
    
    try:
        check_result = await execute_query_json(sql_check, params_check)
        check_list = json.loads(check_result)
        if len(check_list) > 0:
            raise HTTPException(status_code=400, detail="El actor ya está asociado a esta película")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al validar duplicado: {str(e)}")

    # Insertar relación
    sql_insert = """
        INSERT INTO [movies_schema].[peliculas_actores] ([pelicula_id], [actor_id], [rol])
        VALUES (?, ?, ?);
    """
    params_insert = [pelicula_actor.pelicula_id, pelicula_actor.actor_id, pelicula_actor.rol]
    
    try:
        await execute_query_json(sql_insert, params_insert, needs_commit=True)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al crear la relación película-actor: {str(e)}")
    
    # Devolver la relación creada
    sql_select = """
            SELECT [pelicula_id], [actor_id], [rol]
            FROM [movies_schema].[peliculas_actores]
            WHERE [pelicula_id] = ? AND [actor_id] = ?;
    """
    try:
        result = await execute_query_json(sql_select, params_insert[:2])
        result_dict = json.loads(result)
        if len(result_dict) == 0:
            raise HTTPException(status_code=404, detail="No se encontró la relación creada")
        return result_dict[0]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener la relación creada: {str(e)}")

async def get_actores_de_una_pelicula(pelicula_id: int):
    sqlscript = """
            SELECT 
                a.id AS actor_id,
                a.nombre AS actor_nombre,
                pa.rol
            FROM movies_schema.peliculas_actores pa
            JOIN movies_schema.actores a ON pa.actor_id = a.id
            WHERE pa.pelicula_id = ?;
    """
    
    params = [pelicula_id]
    result_dict = []
    try:
        result = await execute_query_json(sqlscript, params=params)
        result_dict = json.loads(result)
        return result_dict
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener los actores de la película: {str(e)}")
    