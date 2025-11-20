from pydantic import BaseModel, Field
from typing import Optional

class Resenia(BaseModel):
    
    id: Optional[int] = Field(default=None, description="El ID autoincrementable para reseñas")
    
    pelicula_id: Optional[int] = Field(
        default=None,
        description="El ID de la película a la que pertenece la reseña"
    )
    usuario_id: Optional[int] = Field(
        default=None,
        description="El ID del usuario a la que pertenece la reseña"
    )
    calificacion: Optional[int] = Field(
        default=None,
        ge=1, le=10,  # calificación entre 1 y 10
        examples=[8, 9, 10],
        description="La calificación de la película del 1 al 10"
    )
    comentario: Optional[str] = Field(
        default=None,
        pattern=r"^[a-zA-Z0-9ñÑáéíóúÁÉÍÓÚ.,;:()\"'!?\s-]+$",
        examples=["Una reseña detallada de la película."],
        description="El comentario del usuario sobre la película"
    )
