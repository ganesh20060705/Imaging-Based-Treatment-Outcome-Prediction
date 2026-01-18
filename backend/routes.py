from fastapi import APIRouter
from database.mongo import db

router = APIRouter()

@router.get("/health")
def health():
    return {"status": "API working"}

@router.get("/db-test")
def test_db():
    collections = db.list_collection_names()
    return {
        "status": "MongoDB connected",
        "collections": collections
    }
