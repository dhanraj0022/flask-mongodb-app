from pymongo import MongoClient
from pymongo.errors import ServerSelectionTimeoutError

try:
    client = MongoClient("mongodb://127.0.0.1:27017/", serverSelectionTimeoutMS=5000)
    print("Connected to MongoDB: ", client.list_database_names())
except ServerSelectionTimeoutError as e:
    print("Connection failed: ", e)