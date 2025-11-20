from pydantic import BaseModel, Field
from typing import Optional

class Pelicula(BaseModel):
    
    id: Optional[int] = Field(default=None, description="El ID autoincrementable para películas")
    
    titulo: Optional[str] = Field(
        pattern=r"^[a-zA-Z0-9ñÑáéíóúÁÉÍÓÚ\s]+$",
        examples=["Inception", "Avatar", "Titanic"],
        description="El título de la película"
    )
    anio: Optional[int] = Field(
        ge=1800, le=2100,  # rango de años válido
        examples=[1999, 2001, 2020],
        description="El año de lanzamiento de la película"
    )
    duracion: Optional[int] = Field(
        ge=1, le=500,  # duración en minutos
        examples=[120, 150, 90],
        description="La duración de la película en minutos"
    )
    descripcion: Optional[str] = Field(
        pattern=r"^[a-zA-Z0-9ñÑáéíóúÁÉÍÓÚ.,;:()\"'!?\s-]+$",
        examples=["Una película de ciencia ficción sobre sueños dentro de sueños."],
        description="Una breve descripción de la película"
    )
    genero_id: Optional[int] = Field(
        default=None,
        description="El ID del género de la película"
    )
