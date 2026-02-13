from pydantic import BaseModel
from typing import Optional

class Catalogo(BaseModel):
    id: Optional[int] = None  
    perfiles: int
    idioma: str
    calidad: str