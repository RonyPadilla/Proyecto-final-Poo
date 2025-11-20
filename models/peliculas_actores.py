from pydantic import BaseModel, Field
from typing import Optional
import re

class PeliculaActor(BaseModel):
    id: Optional[int] = Field(default=None, description="El ID autoincrementable para la relación película-actor")
    
    pelicula_id: Optional[int] = Field(
        default=None,
        description="El ID de la película en la relación"
    )
    actor_id: Optional[int] = Field(
        default=None,
        description="El ID del actor en la relación"
    )
    rol: Optional[str] = Field(
        default=None,
        pattern=r"^[a-zA-Z0-9ñÑáéíóúÁÉÍÓÚ.,;:()\"'!?\s-]+$",
        examples=["Protagonista", "Antagonista", "Cameo"],
        description="El rol del actor en la película"
    )
