from fastapi import APIRouter, HTTPException
from src.domain.pagos.model import Pago

router = APIRouter(prefix="/pagos", tags=["Pagos"])
db_pagos = []
id_counter = 1

@router.get("/")
def listar():
    return db_pagos

@router.post("/")
def crear(pago: Pago):
    global id_counter
    pago.id = id_counter
    db_pagos.append(pago)
    id_counter += 1
    return pago

@router.put("/{pago_id}")
def actualizar(pago_id: int, pago_update: Pago):
    for idx, p in enumerate(db_pagos):
        if p.id == pago_id:
            pago_update.id = pago_id
            db_pagos[idx] = pago_update
            return {"message": "Pago actualizado", "data": pago_update}
    raise HTTPException(status_code=404, detail="Pago no encontrado")

@router.delete("/{pago_id}")
def eliminar(pago_id: int):
    global db_pagos
    db_pagos = [p for p in db_pagos if p.id != pago_id]
    return {"message": "Registro de pago eliminado"}