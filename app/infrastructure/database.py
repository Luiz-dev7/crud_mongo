import asyncio
import os
from pathlib import Path

from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient

BASE_DIR = Path(__file__).resolve().parent.parent.parent
load_dotenv(BASE_DIR / ".env")

MONGO_URI = os.getenv("MONGO_URI", "mongodb://mongo:27017")
MONGO_DB = os.getenv("MONGO_DB", "worldcup_db")

mongo_client: AsyncIOMotorClient | None = None
database = None

def get_database():
    if database is None:
        raise RuntimeError("MongoDB não inicializado. Chame connect_to_mongo() antes.")
    return database

def get_collection(name: str):
    return get_database()[name]

async def connect_to_mongo():
    global mongo_client, database

    for attempt in range(15):
        try:
            mongo_client = AsyncIOMotorClient(MONGO_URI, serverSelectionTimeoutMS=5000)
            database = mongo_client[MONGO_DB]
            await mongo_client.admin.command("ping")
            return database
        except Exception:
            if attempt == 14:
                raise
            await asyncio.sleep(2)

    raise RuntimeError("Não foi possível conectar ao MongoDB")

async def close_mongo_connection():
    global mongo_client
    if mongo_client:
        mongo_client.close()
        mongo_client = None