import pandas as pd
import ast
from pymongo import InsertOne, UpdateOne, DeleteOne
from connection import get_db_connection
from bson.objectid import ObjectId

def insert_data():
    db = get_db_connection()
    if db is None:
        return

    # Clear existing data for a fresh start
    db.jobs.drop()
    db.companies.drop()
    db.skills.drop()
    db.locations.drop()
    db.applications.drop()

    print("Reading cleaned dataset...")
    df = pd.read_csv('../dataset/cleaned_jobs.csv')
    
    # Convert string representations back to objects
    df['job_skills'] = df['job_skills'].apply(ast.literal_eval)
    df['job_type_skills'] = df['job_type_skills'].apply(ast.literal_eval)
    df['salary_info'] = df['salary_info'].apply(ast.literal_eval)

    # 1. Create Companies Collection (One-to-Many Relationship)
    print("Creating companies collection...")
    unique_companies = df['company_name'].unique()
    companies_data = [{"name": name, "industry": "Technology", "rating": 4.0} for name in unique_companies]
    db.companies.insert_many(companies_data)
    
    # Map company names to their ObjectIds
    company_map = {c['name']: c['_id'] for c in db.companies.find()}

    # 2. Create Skills Collection (Many-to-Many Relationship)
    print("Creating skills collection...")
    all_skills = set()
    for skills_list in df['job_skills']:
        all_skills.update(skills_list)
    
    skills_data = [{"name": skill, "category": "Technical"} for skill in all_skills]
    if skills_data:
        db.skills.insert_many(skills_data)
    
    skill_map = {s['name']: s['_id'] for s in db.skills.find()}

    # 3. Create Jobs Collection
    print("Creating jobs collection...")
    jobs_to_insert = []
    for _, row in df.iterrows():
        job_doc = {
            "job_title": row['job_title'],
            "job_title_short": row['job_title_short'],
            "company_id": company_map.get(row['company_name']),
            "company_name": row['company_name'],
            "location": row['job_location'],
            "via": row['job_via'],
            "schedule_type": row['job_schedule_type'],
            "work_from_home": row['job_work_from_home'],
            "posted_date": row['job_posted_date'],
            "salary_info": row['salary_info'], # Embedded document (One-to-One)
            "skills": [skill_map.get(s) for s in row['job_skills'] if skill_map.get(s)], # References
            "country": row['job_country'],
            "deleted_at": None # For soft delete
        }
        jobs_to_insert.append(job_doc)

    # Demonstrate insert_many()
    if jobs_to_insert:
        db.jobs.insert_many(jobs_to_insert)
    
    # Demonstrate bulk_write() with mixed operations
    # bulk_write() is highly efficient as it sends multiple operations in a single request
    print("Demonstrating bulk_write() with mixed operations...")
    bulk_ops = [
        # Update existing jobs
        UpdateOne({"job_title_short": "Data Scientist"}, {"$set": {"featured": True}}),
        # Insert a new job
        InsertOne({
            "job_title": "AI Research Engineer",
            "job_title_short": "AI Engineer",
            "company_name": "Future AI",
            "location": "San Francisco, CA",
            "salary_info": {"salary_year_avg": 180000, "salary_rate": "year"},
            "posted_date": "2024-01-01",
            "deleted_at": None
        }),
        # Delete a dummy or invalid record (if any existed)
        DeleteOne({"job_title": "Invalid Job Title"})
    ]
    db.jobs.bulk_write(bulk_ops)

    print("Data insertion complete!")

if __name__ == "__main__":
    insert_data()
