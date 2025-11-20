from pydantic import BaseModel, Field
from typing import Optional

class Actor(BaseModel):
    
    id: Optional[int] = Field(default=None, description="El ID autoincrementable para actores")
    
    nombre: Optional[str] = Field(
        pattern=r"^[a-zA-ZñÑáéíóúÁÉÍÓÚ\s]+$",
        examples=["Leonardo DiCaprio", "Natalie Portman", "Denzel Washington"],
        description="El nombre completo del actor"
    )
    fecha_nacimiento: Optional[str] = Field(
        pattern=r"^\d{4}-\d{2}-\d{2}$",  # Formato YYYY-MM-DD
        examples=["1974-11-11", "1981-06-09", "1954-12-28"],
        description="La fecha de nacimiento del actor en formato YYYY-MM-DD"
    )
    nacionalidad: Optional[str] = Field(
        pattern=r"^[a-zA-ZñÑáéíóúÁÉÍÓÚ\s]+$",
        examples=["Estadounidense", "Británica", "Canadiense"],
        description="La nacionalidad del actor"
    )
