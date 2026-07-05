from fastapi import FastAPI

from app.infrastructure.database import close_mongo_connection, connect_to_mongo
from app.presentation.routes import router

app = FastAPI(title = "World Cup API")

@app.on_event("startup")
async def startup_event() -> None:
    await connect_to_mongo()
    
@app.on_event("shutdown")
async def shutdown_event() -> None:
    await close_mongo_connection()
    
app.include_router(router)