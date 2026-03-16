from pymongo import MongoClient

def get_collection():
    client = MongoClient("mongodb://localhost:27017/")
    db = client["job_monitor"]
    return db["jobs"]

def is_duplicate(collection, apply_url: str) -> bool:
    result = collection.find_one({"apply_url": apply_url})
    if result is None:
        return False
    return True

def save_job(collection, job: dict) -> None:
    collection.insert_one(job)