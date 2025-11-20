from pydantic import BaseModel, Field
from typing import Optional

class usuario(BaseModel):
    
    id: Optional[int] = Field(default=None, description="El ID autoincrementable para usuarios")
    
    nombre_usuario: Optional[str] = Field(
        pattern=r"^[a-zA-Z0-9ñÑáéíóúÁÉÍÓÚ\s]+$",
        examples=["juan123", "maria_smith", "usuario2024"],
        description="El nombre de usuario"
    )
    email: Optional[str] = Field(
        pattern=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$",
        default=None,
        examples=["usuario@example.com"],
        description="La dirección de correo electrónico del usuario"
        )
    