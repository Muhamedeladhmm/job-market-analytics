import sys
import os
import time
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.connection import get_db_connection

def create_indexes():
    db = get_db_connection()
    jobs = db.jobs
    
    print("Creating indexes...")
    
    # 1. Single-field index
    jobs.create_index([("salary_info.salary_year_avg", 1)])
    print("Created single-field index on salary_year_avg")

    # 2. Compound index
    jobs.create_index([("company_name", 1), ("country", -1)])
    print("Created compound index on company_name and country")

    # 3. Multi-key index on array field (skills)
    jobs.create_index([("skills", 1)])
    print("Created multi-key index on skills array")

    # 4. Optimized custom index (Text index for search)
    jobs.create_index([("job_title", "text")])
    print("Created text index on job_title")

def demonstrate_index_performance():
    db = get_db_connection()
    jobs = db.jobs
    
    # Query without index (using a field we haven't indexed yet if possible, or drop index first)
    # For demonstration, we'll just show the explain plan
    
    print("\nDemonstrating performance improvement...")
    
    # Query using the salary index
    query = {"salary_info.salary_year_avg": {"$gt": 100000}}
    
    start_time = time.time()
    explain_plan = jobs.find(query).explain()
    end_time = time.time()
    
    print(f"Query execution plan retrieved in {end_time - start_time:.4f} seconds")
    # In a real scenario, we'd compare indexed vs non-indexed
    return explain_plan

if __name__ == "__main__":
    create_indexes()
    demonstrate_index_performance()
