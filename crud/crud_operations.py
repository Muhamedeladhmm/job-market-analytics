from bson.objectid import ObjectId
from datetime import datetime
from pymongo import InsertOne, UpdateOne, DeleteOne
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.connection import get_db_connection

class JobCRUD:
    def __init__(self):
        self.db = get_db_connection()
        self.collection = self.db.jobs

    # CREATE
    def create_job(self, job_data):
        """
        Insert a single job record.
        Demonstrates insert_one()
        """
        return self.collection.insert_one(job_data)

    def create_jobs_batch(self, jobs_list):
        """
        Insert multiple job records.
        Demonstrates insert_many()
        """
        return self.collection.insert_many(jobs_list)

    def execute_bulk_operations(self, operations_data):
        """
        Demonstrates bulk_write() with InsertOne, UpdateOne, and DeleteOne.
        Bulk operations improve performance by reducing the number of network round trips
        between the application and the MongoDB server.
        """
        ops = []
        for op_type, data in operations_data:
            if op_type == 'insert':
                ops.append(InsertOne(data))
            elif op_type == 'update':
                ops.append(UpdateOne(data['filter'], {"$set": data['update']}, upsert=data.get('upsert', False)))
            elif op_type == 'delete':
                ops.append(DeleteOne(data['filter']))
        
        if ops:
            return self.collection.bulk_write(ops)
        return None

    # READ
    def get_job_by_id(self, job_id):
        """
        Find a single job by its ID.
        Demonstrates find_one()
        """
        return self.collection.find_one({"_id": ObjectId(job_id)})

    def search_jobs(self, filters=None, projection=None, sort=None, limit=10, skip=0):
        """
        Find jobs with filters, projection, sorting, and pagination.
        Demonstrates find(), projections, sort, limit, and skip.
        """
        if filters is None:
            filters = {"deleted_at": None}
        else:
            if "deleted_at" not in filters:
                filters["deleted_at"] = None
            
        query = self.collection.find(filters, projection)
        
        if sort:
            query = query.sort(sort)
        
        return list(query.skip(skip).limit(limit))

    # UPDATE
    def update_job(self, job_id, update_data):
        """
        Update a single job using $set.
        Demonstrates update_one() and dynamic updates.
        """
        return self.collection.update_one(
            {"_id": ObjectId(job_id)},
            {"$set": update_data}
        )

    def update_many_jobs(self, filters, update_data):
        """
        Update multiple jobs matching a filter.
        Demonstrates update_many()
        """
        return self.collection.update_many(filters, {"$set": update_data})

    # DELETE
    def soft_delete_job(self, job_id):
        """
        Perform a soft delete by setting deleted_at field.
        This is a common business pattern to preserve data while hiding it from users.
        """
        return self.collection.update_one(
            {"_id": ObjectId(job_id)},
            {"$set": {"deleted_at": datetime.now()}}
        )

    def hard_delete_job(self, job_id):
        """
        Permanently delete a job record.
        Demonstrates delete_one()
        """
        return self.collection.delete_one({"_id": ObjectId(job_id)})

    def delete_many_jobs(self, filters):
        """
        Delete multiple jobs matching a filter.
        Demonstrates delete_many()
        """
        return self.collection.delete_many(filters)
