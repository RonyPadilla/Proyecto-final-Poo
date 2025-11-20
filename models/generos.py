from pydantic import BaseModel, Field
from typing import Optional

class Genero(BaseModel):
    
    id: Optional[int] = Field(default=None, description="El ID autoincrementable para géneros")
    
    nombre: Optional[str] = Field(
        pattern=r"^[a-zA-Z0-9ñÑáéíóúÁÉÍÓÚ\s]+$",
        examples=["Acción", "Comedia", "Drama"],
        description="El nombre del género"
    )