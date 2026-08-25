from pymongo import MongoClient
import certifi

from app.config import settings


client = MongoClient(
    settings.mongodb_url,
    tlsCAFile=certifi.where()
)

database = client[settings.database_name]

users_collection = database["users"]