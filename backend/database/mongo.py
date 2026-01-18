from pymongo import MongoClient

# Local MongoDB (NO SSL, NO TLS)
MONGO_URI = "mongodb://localhost:27017"

client = MongoClient(MONGO_URI)

db = client["visioncure"]

# Collections
users_collection = db["users"]
cases_collection = db["cases"]   
predictions_collection = db["predictions"]
