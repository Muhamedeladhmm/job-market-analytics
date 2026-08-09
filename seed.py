from database.connection import get_db_connection
from datetime import datetime

db = get_db_connection()

mock_jobs = [
    {
        "job_title": "Senior AI Engineer",
        "company": "TechVision AI",
        "country": "United States",
        "salary_min_usd": 120000,
        "salary_max_usd": 160000,
        "remote_option": "Remote",
        "posting_date": datetime.now(),
        "skills": ["Python", "PyTorch", "YOLO", "FastAPI"],
        "deleted_at": None
    },
    {
        "job_title": "Computer Vision Specialist",
        "company": "DeepData Labs",
        "country": "Germany",
        "salary_min_usd": 90000,
        "salary_max_usd": 115000,
        "remote_option": "Remote",
        "posting_date": datetime.now(),
        "skills": ["Python", "OpenCV", "TensorFlow", "Docker"],
        "deleted_at": None
    },
    {
        "job_title": "Full Stack Developer",
        "company": "InnovateX Egypt",
        "country": "Egypt",
        "salary_min_usd": 30000,
        "salary_max_usd": 45000,
        "remote_option": "Onsite",
        "posting_date": datetime.now(),
        "skills": ["React", "Node.js", "MongoDB", "Tailwind"],
        "deleted_at": None
    },
    {
        "job_title": "MLOps Engineer",
        "company": "CloudScale",
        "country": "United Kingdom",
        "salary_min_usd": 100000,
        "salary_max_usd": 135000,
        "remote_option": "Remote",
        "posting_date": datetime.now(),
        "skills": ["Python", "Kubernetes", "MLflow", "AWS"],
        "deleted_at": None
    },
    {
        "job_title": "Data Scientist",
        "company": "Smart Analytics",
        "country": "United Arab Emirates",
        "salary_min_usd": 70000,
        "salary_max_usd": 95000,
        "remote_option": "Onsite",
        "posting_date": datetime.now(),
        "skills": ["Python", "Pandas", "Scikit-Learn", "SQL"],
        "deleted_at": None
    }
]

# مسح القديم وإضافة البيانات الجديدة للتيست
db.jobs.delete_many({})
db.jobs.insert_many(mock_jobs)
print("✅ Mock data inserted successfully!")