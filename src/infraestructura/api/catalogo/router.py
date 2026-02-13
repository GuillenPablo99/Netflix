from fastapi import APIRouter, HTTPException
from src.domain.catalogo.model import Catalogo

router = APIRouter(prefix="/catalogo", tags=["Catálogo"])
db_catalogo = []
id_counter = 1

@router.get("/")
def listar():
    return db_catalogo

@router.post("/")
def crear(item: Catalogo):
    global id_counter
    item.id = id_counter
    db_catalogo.append(item)
    id_counter += 1
    return item

@router.put("/{item_id}")
def actualizar(item_id: int, item_update: Catalogo):
    for idx, item in enumerate(db_catalogo):
        if item.id == item_id:
            item_update.id = item_id
            db_catalogo[idx] = item_update
            return {"message": "Actualizado", "data": item_update}
    raise HTTPException(status_code=404, detail="Ítem no encontrado")

@router.delete("/{item_id}")
def eliminar(item_id: int):
    global db_catalogo
    for item in db_catalogo:
        if item.id == item_id:
            db_catalogo = [i for i in db_catalogo if i.id != item_id]
            return {"message": f"Ítem {item_id} eliminado"}
    raise HTTPException(status_code=404, detail="No encontrado")