import json
import logging

from fastapi import HTTPException

from models.generos import Genero
from utils.database import execute_query_json

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def get_all() -> list[Genero]:
    sqlscript = """
        SELECT [id], [nombre]
        FROM [movies_schema].[generos];
    """
    result_dict = []
    try:
        result = await execute_query_json(sqlscript)
        result_dict = json.loads(result)
        return result_dict
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener los géneros: {str(e)}")

async def create_genero(genero: Genero):
    sqlscript = """
        INSERT INTO [movies_schema].[generos] ([nombre])
        VALUES (?);
    """
    
    params = [
        genero.nombre,
    ]
    
    insert_result = None
    try:
        insert_result = await execute_query_json(sqlscript, params, needs_commit=True)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al crear el género: {str(e)}")
    
    sqlfind="""
        SELECT [id], [nombre]
        FROM [movies_schema].[generos]
        WHERE [nombre] = ?;
    """
    
    params_find = [genero.nombre]
    
    result_dict = []
    try:
        result = await execute_query_json(sqlfind, params=params_find)
        result_dict = json.loads(result)
        
        if len(result_dict) > 0:
            return result_dict[0]  
        return [0]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener el género creado: {str(e)}")
    
    result = await execute_query_json(sqlscript)
    result_dict = json.loads(result)