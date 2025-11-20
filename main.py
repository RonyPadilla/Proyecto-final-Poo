import uvicorn
from fastapi import FastAPI
from routes.peliculas import router as peliculas_router
from routes.generos import router as generos_router
from routes.actores import router as actores_router
from routes.usuarios import router as usuarios_router
from routes.resenias import router as resenias_router

app = FastAPI()

app.include_router(peliculas_router)
app.include_router(generos_router)
app.include_router(actores_router)
app.include_router(usuarios_router)
app.include_router(resenias_router) 

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")

@app.get("/")
async def read_root():
    return {"message": "Welcome to the Movie API"}  
