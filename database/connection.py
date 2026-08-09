from pymongo import MongoClient
import os

def get_db_connection():
    """
    Establishes a connection to MongoDB.
    Using default local connection for the project.
    """
    try:
        # Default MongoDB connection string
        client = MongoClient('mongodb://localhost:27017/')
        db = client['job_market_db']
        return db
    except Exception as e:
        print(f"Error connecting to MongoDB: {e}")
        return None

def close_connection(client):
    client.close()
