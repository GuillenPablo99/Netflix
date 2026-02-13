from fastapi import FastAPI
from src.infraestructura.api.catalogo.router import router as catalogo_router

app = FastAPI(
    title="Netflix - Microservicio Catálogo y Reproducción",
    version="1.0.0"
)

app.include_router(catalogo_router)

@app.get("/")
def home():
    return {
        "microservicio": "Catálogo y Reproducción",
        "puerto": 3001,
        "status": "Online"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.main_catalogo:app", host="0.0.0.0", port=3001, reload=True)