from dotenv import load_dotenv
import os
import pyodbc
import logging
import json
import asyncio

load_dotenv()

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

driver = os.getenv("SQL_DRIVER")
server = os.getenv("SQL_SERVER")
database = os.getenv("SQL_DATABASE")
username = os.getenv("SQL_USERNAME")
password = os.getenv("SQL_PASSWORD")

connection_string = f"DRIVER={{{driver}}};SERVER={server};DATABASE={database};UID={username};PWD={password};Encrypt=yes;TrustServerCertificate=no;Connection Timeout=10"

async def get_db_connection():
    def connect():
        logger.info("Intentando conectar a la base de datos...")
        conn = pyodbc.connect(connection_string, timeout=10)
        logger.info("Conexión exitosa a la base de datos.")
        return conn

    return await asyncio.to_thread(connect)


async def execute_query_json(sql_template, params=None, needs_commit=False):
    conn = await get_db_connection()
    cursor = conn.cursor()

    def run_query():
        param_info = "(sin parámetros)" if not params else f"(con {len(params)} parámetros)"
        logger.info(f"Ejecutando consulta {param_info}: {sql_template}")

        if params:
            cursor.execute(sql_template, params)
        else:
            cursor.execute(sql_template)

        results = []
        if cursor.description:
            columns = [col[0] for col in cursor.description]
            logger.info(f"Columnas obtenidas: {columns}")
            for row in cursor.fetchall():
                processed_row = [str(item) if isinstance(item, (bytes, bytearray)) else item for item in row]
                results.append(dict(zip(columns, processed_row)))
        else:
            logger.info("La consulta no devolvió columnas (posiblemente INSERT/UPDATE/DELETE).")

        if needs_commit:
            logger.info("Realizando commit de la transacción.")
            conn.commit()

        return results

    try:
        results = await asyncio.to_thread(run_query)
        return json.dumps(results, default=str)
    except pyodbc.Error as e:
        logger.error(f"Error ejecutando la consulta (SQLSTATE: {e.args[0]}): {str(e)}")
        if needs_commit:
            try:
                conn.rollback()
            except pyodbc.Error as rb_e:
                logger.error(f"Error durante rollback: {rb_e}")
        raise
    finally:
        cursor.close()
        conn.close()
        logger.info("Conexión cerrada.")
