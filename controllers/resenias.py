import json
import logging

from fastapi import HTTPException

from models.resenias import Resenia
from utils.database import execute_query_json

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def get_resenias_por_pelicula(pelicula_id: int) -> list[dict]:

    sqlscript = """
        SELECT r.id, r.pelicula_id, r.usuario_id, r.calificacion, r.comentario, u.nombre_usuario
        FROM movies_schema.resenias r
        JOIN movies_schema.usuarios u ON r.usuario_id = u.id
        WHERE r.pelicula_id = ?;
    """
    
    params = [pelicula_id]
    
    try:
        result = await execute_query_json(sqlscript, params=params)
        reviews_list = json.loads(result)
        return reviews_list  # devuelve todas las reseñas en una lista
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener las reseñas: {str(e)}")

async def get_all() -> list[Resenia]:
    sqlscript = """
        SELECT [id], [pelicula_id], [usuario_id], [calificacion], [comentario]
        FROM [movies_schema].[resenias];
    """
    result_dict = []
    try:
        result = await execute_query_json(sqlscript)
        result_dict = json.loads(result)
        return result_dict
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener las reseñas: {str(e)}")

async def delete_resenia(resenia_id: int) -> str:
    
    deletescript = """
        DELETE FROM [movies_schema].[resenias]
        WHERE [id] = ?;
    """
    
    params = [resenia_id]
    
    try:
        await execute_query_json(deletescript, params, needs_commit=True)
        return "Reseña eliminada correctamente"
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener la reseña creada: {str(e)}")

    
    

async def update_resenia(resenia: Resenia) -> Resenia:
    
    data = resenia.model_dump(exclude_none=True)
    
    keys = [k for k in data.keys() if k not in ('id', 'pelicula_id', 'usuario_id')]

    if not keys:
        raise HTTPException(status_code=400, detail="No hay campos para actualizar")

    variables = ", ".join(f"{k} = ?" for k in keys)
    updatescript = f"""
        UPDATE [movies_schema].[resenias]
        SET {variables}
        WHERE [id] = ?;
    """
    params = [data[k] for k in keys]
    params.append(resenia.id)
    
    update_result = None
    try:
        update_result = await execute_query_json(updatescript, params, needs_commit=True)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al crear la reseña: {str(e)}")
    
    sqlfind="""
        SELECT [id], [pelicula_id], [usuario_id], [calificacion], [comentario]
        FROM [movies_schema].[resenias]
        WHERE [id] = ?;
    """
    
    params_find = [resenia.id]
    
    result_dict = []
    try:
        result = await execute_query_json(sqlfind, params=params_find)
        result_dict = json.loads(result)
        
        if len(result_dict) > 0:
            return result_dict[0]  
        return [0]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener la reseña creada: {str(e)}")
    
    result = await execute_query_json(sqlscript)
    result_dict = json.loads(result)
        
        
    

async def create_resenia(resenia: Resenia) -> Resenia:
    sqlscript = """
        INSERT INTO [movies_schema].[resenias] ([pelicula_id], [usuario_id], [calificacion], [comentario])
        VALUES (?, ?, ?, ?);
    """
    
    params = [
        resenia.pelicula_id,
        resenia.usuario_id,
        resenia.calificacion,
        resenia.comentario
    ]
    
    insert_result = None
    try:
        insert_result = await execute_query_json(sqlscript, params, needs_commit=True)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al crear la reseña: {str(e)}")
    
    sqlfind="""
        SELECT [id], [pelicula_id], [usuario_id], [calificacion], [comentario]
        FROM [movies_schema].[resenias]
        WHERE [pelicula_id] = ? AND [usuario_id] = ?;
    """
    
    params_find = [resenia.pelicula_id, resenia.usuario_id]
    
    result_dict = []
    try:
        result = await execute_query_json(sqlfind, params=params_find)
        result_dict = json.loads(result)
        
        if len(result_dict) > 0:
            return result_dict[0]  
        return [0]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener la reseña creada: {str(e)}")
    
    result = await execute_query_json(sqlscript)
    result_dict = json.loads(result)
    
