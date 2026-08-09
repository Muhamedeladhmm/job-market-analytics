import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.connection import get_db_connection

def get_aggregations():
    db = get_db_connection()
    jobs = db.jobs
    
    pipelines = {}

    # 1. Average Salary by Job Title (Uses $match, $group, $sort, $limit)
    pipelines['avg_salary_by_title'] = [
        {"$match": {"salary_info.salary_year_avg": {"$ne": None}}},
        {"$group": {
            "_id": "$job_title_short",
            "avg_salary": {"$avg": "$salary_info.salary_year_avg"},
            "count": {"$sum": 1}
        }},
        {"$sort": {"avg_salary": -1}},
        {"$limit": 10}
    ]

    # 2. Jobs Count by Country (Uses $group, $sort, $limit)
    pipelines['jobs_by_country'] = [
        {"$group": {
            "_id": "$country",
            "total_jobs": {"$sum": 1}
        }},
        {"$sort": {"total_jobs": -1}},
        {"$limit": 10}
    ]

    # 3. Remote vs Onsite Analysis (Uses $group, $project with $cond)
    # Demonstrates advanced $project with conditional logic
    pipelines['remote_analysis'] = [
        {"$group": {
            "_id": "$work_from_home",
            "count": {"$sum": 1},
            "avg_salary": {"$avg": "$salary_info.salary_year_avg"}
        }},
        {"$project": {
            "work_mode": {"$cond": {"if": "$_id", "then": "Remote", "else": "Onsite"}},
            "count": 1,
            "avg_salary": {"$round": ["$avg_salary", 2]},
            "salary_level": {
                "$cond": {
                    "if": {"$gte": ["$avg_salary", 100000]},
                    "then": "High Paying",
                    "else": "Standard"
                }
            },
            "_id": 0
        }}
    ]

    # 4. Top Skills Analysis (Uses $unwind, $group, $lookup, $project)
    pipelines['top_skills'] = [
        {"$unwind": "$skills"},
        {"$group": {
            "_id": "$skills",
            "count": {"$sum": 1}
        }},
        {"$lookup": {
            "from": "skills",
            "localField": "_id",
            "foreignField": "_id",
            "as": "skill_info"
        }},
        {"$unwind": "$skill_info"},
        {"$project": {
            "skill_name": "$skill_info.name",
            "count": 1,
            "_id": 0
        }},
        {"$sort": {"count": -1}},
        {"$limit": 15}
    ]

    # 5. Company Hiring Trends (Uses $group, $project, $sort, $limit)
    # Answers: "Which companies offer the best salary range for high-demand roles?"
    pipelines['company_hiring'] = [
        {"$match": {"salary_info.salary_year_avg": {"$gt": 0}}},
        {"$group": {
            "_id": "$company_name",
            "job_count": {"$sum": 1},
            "min_salary": {"$min": "$salary_info.salary_year_avg"},
            "max_salary": {"$max": "$salary_info.salary_year_avg"},
            "avg_salary": {"$avg": "$salary_info.salary_year_avg"}
        }},
        {"$project": {
            "company": "$_id",
            "job_count": 1,
            "salary_range": {"$subtract": ["$max_salary", "$min_salary"]},
            "avg_salary": {"$round": ["$avg_salary", 0]},
            "_id": 0
        }},
        {"$sort": {"job_count": -1}},
        {"$limit": 10}
    ]

    results = {}
    for name, pipeline in pipelines.items():
        results[name] = list(jobs.aggregate(pipeline))
    
    return results
