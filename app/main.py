from fastapi import FastAPI

from app.api.v1.query_routes import router as query_router

app = FastAPI(title="Crypto Coach Query")


@app.get("/health")
async def health():
    return {"status": "ok"}


# Incluimos las rutas de /api/v1/query
app.include_router(query_router)
