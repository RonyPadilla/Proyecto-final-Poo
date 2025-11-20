import json
import logging

from fastapi import HTTPException
from models.usuarios import usuario
from utils.database import execute_query_json

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def get_one(id: int) -> usuario:
    
    sqlscript = """
        SELECT [id], [nombre_usuario], [email]
        FROM [movies_schema].[usuarios]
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
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener el usuario: {str(e)}")

async def get_all() -> list[usuario]:
    sqlscript = """
        SELECT [id], [nombre_usuario], [email]
        FROM [movies_schema].[usuarios];
    """
    result_dict = []
    try:
        result = await execute_query_json(sqlscript)
        result_dict = json.loads(result)
        return result_dict
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener los usuarios: {str(e)}")

async def update_usuario(usuario: usuario) -> usuario:
    data = usuario.model_dump(exclude_none=True)
    
    keys = [k for k in data.keys() if k != 'id']
    
    if not keys:
        raise HTTPException(status_code=400, detail="No hay campos para actualizar")
    
    variables = ", ".join(f"{k} = ?" for k in keys)
    updatescript = f"""
        UPDATE [movies_schema].[usuarios]
        SET {variables}
        WHERE [id] = ?;
    """
    params = [data[k] for k in keys]
    params.append(usuario.id)
    
    update_result = None
    try:
        update_result = await execute_query_json(updatescript, params, needs_commit=True)       
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al actualizar el usuario: {str(e)}")  
    
    sqlfind="""
        SELECT [id], [nombre_usuario], [email]
        FROM [movies_schema].[usuarios]
        WHERE [id] = ?;
    """
    
    params_find = [usuario.id]
    result_dict = []
    try:
        result = await execute_query_json(sqlfind, params=params_find)
        result_dict = json.loads(result)
        
        if len(result_dict) > 0:
            return result_dict[0]  
        return [0]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener el usuario actualizado: {str(e)}")
    result = await execute_query_json(sqlscript)
    result_dict = json.loads(result)
    
    
    

async def create_usuario(nuevo_usuario: usuario):
    sqlscript = """
        INSERT INTO [movies_schema].[usuarios] ([nombre_usuario], [email])
        VALUES (?, ?);
    """
    
    params = [
        nuevo_usuario.nombre_usuario,
        nuevo_usuario.email
    ]
    
    insert_result = None
    try:
        insert_result = await execute_query_json(sqlscript, params, needs_commit=True)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al crear el usuario: {str(e)}")
    
    sqlfind="""
        SELECT [id]
              ,[nombre_usuario]
              ,[email]
        FROM [movies_schema].[usuarios]
        WHERE [nombre_usuario] = ?;
    """
    
    params_find = [nuevo_usuario.nombre_usuario]
    
    result_dict = []
    try:
        result = await execute_query_json(sqlfind, params=params_find)
        result_dict = json.loads(result)
        
        if len(result_dict) > 0:
            return result_dict[0]  
        return [0]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener el usuario creado: {str(e)}")
    
    result = await execute_query_json(sqlscript)
    result_dict = json.loads(result)
    
async def delete_usuario(id: int):
    sqlscript = """
        DELETE FROM [movies_schema].[usuarios]
        WHERE [id] = ?;
    """
    
    params = [id]
    
    delete_result = None
    try:
        delete_result = await execute_query_json(sqlscript, params, needs_commit=True)
        return {"detail": "Usuario eliminado correctamente"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al eliminar el usuario: {str(e)}")
    
    result = await execute_query_json(sqlscript)
    result_dict = json.loads(result)
