from pydantic import BaseModel
from typing import Optional

class Pago(BaseModel):
    id: Optional[int] = None
    metodoPagoPredeterminado: str
    historialFacturas: str
    fechaProximoPago: str