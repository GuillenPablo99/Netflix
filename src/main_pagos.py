from fastapi import FastAPI
from src.infraestructura.api.pagos.router import router as pagos_router

app = FastAPI(title="Netflix - Microservicio Pagos")

# Registro del router en la aplicación
app.include_router(pagos_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=3002)