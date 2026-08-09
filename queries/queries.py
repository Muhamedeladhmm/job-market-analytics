import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.connection import get_db_connection

def run_predefined_queries():
    db = get_db_connection()
    jobs = db.jobs
    
    results = {}

    # --- SELECTION QUERIES ---
    # 1. find() all jobs (limited)
    results['q1'] = list(jobs.find().limit(5))

    # 2. find_one()
    results['q2'] = jobs.find_one()

    # 3. projections: Only title and company
    results['q3'] = list(jobs.find({}, {"job_title": 1, "company_name": 1, "_id": 0}).limit(5))

    # --- COMPARISON OPERATORS ---
    # 4. $gt: Salary > 120,000
    results['q4'] = list(jobs.find({"salary_info.salary_year_avg": {"$gt": 120000}}).limit(5))

    # 5. $gte: Salary >= 150,000
    results['q5'] = list(jobs.find({"salary_info.salary_year_avg": {"$gte": 150000}}).limit(5))

    # 6. $lt: Salary < 60,000
    results['q6'] = list(jobs.find({"salary_info.salary_year_avg": {"$lt": 60000}}).limit(5))

    # 7. $lte: Salary <= 70,000
    results['q7'] = list(jobs.find({"salary_info.salary_year_avg": {"$lte": 70000}}).limit(5))

    # 8. $ne: Jobs NOT in 'United States'
    results['q8'] = list(jobs.find({"country": {"$ne": "United States"}}).limit(5))

    # 9. $in: Specific job categories
    results['q9'] = list(jobs.find({"job_title_short": {"$in": ["Data Scientist", "Data Engineer"]}}).limit(5))

    # 10. $nin: Exclude specific categories
    results['q10'] = list(jobs.find({"job_title_short": {"$nin": ["Data Analyst", "Business Analyst"]}}).limit(5))

    # --- LOGICAL OPERATORS ---
    # 11. $and: Remote AND High Salary
    results['q11'] = list(jobs.find({
        "$and": [
            {"work_from_home": True},
            {"salary_info.salary_year_avg": {"$gt": 130000}}
        ]
    }).limit(5))

    # 12. $or: Specific locations OR specific titles
    results['q12'] = list(jobs.find({
        "$or": [
            {"location": {"$regex": "New York", "$options": "i"}},
            {"job_title": {"$regex": "Machine Learning", "$options": "i"}}
        ]
    }).limit(5))

    # 13. $not: Jobs that are NOT remote
    results['q13'] = list(jobs.find({"work_from_home": {"$not": {"$eq": True}}}).limit(5))

    # --- ADDITIONAL OPERATIONS ---
    # 14. sort: By salary descending
    results['q14'] = list(jobs.find({"salary_info.salary_year_avg": {"$ne": None}}).sort("salary_info.salary_year_avg", -1).limit(5))

    # 15. limit & skip: Pagination example
    results['q15'] = list(jobs.find().skip(20).limit(5))

    # 16. regex search: Jobs starting with 'Senior'
    results['q16'] = list(jobs.find({"job_title": {"$regex": "^Senior", "$options": "i"}}).limit(5))

    # 17. $exists: Jobs with defined salary
    results['q17'] = list(jobs.find({"salary_info.salary_year_avg": {"$exists": True}}).limit(5))

    # 18. $type: Verify salary is a number
    results['q18'] = list(jobs.find({"salary_info.salary_year_avg": {"$type": "number"}}).limit(5))

    # 19. $all: Jobs requiring multiple specific skills (conceptual)
    results['q19'] = list(jobs.find({"skills": {"$exists": True, "$not": {"$size": 0}}}).limit(5))

    # 20. $size: Jobs with exactly 3 skills listed (conceptual)
    results['q20'] = list(jobs.find({"skills": {"$size": 3}}).limit(5))

    # 21. $mod: Salary divisible by 10000 (demonstration of math operator)
    results['q21'] = list(jobs.find({"salary_info.salary_year_avg": {"$mod": [10000, 0]}}).limit(5))

    # 22. $nor: Neither Remote nor Low Salary
    results['q22'] = list(jobs.find({
        "$nor": [
            {"work_from_home": True},
            {"salary_info.salary_year_avg": {"$lt": 80000}}
        ]
    }).limit(5))

    # 23. Multiple Sort: Country (ASC) and Salary (DESC)
    results['q23'] = list(jobs.find().sort([("country", 1), ("salary_info.salary_year_avg", -1)]).limit(5))

    # 24. Complex Regex: Jobs containing 'Engineer' but not 'Senior'
    results['q24'] = list(jobs.find({
        "$and": [
            {"job_title": {"$regex": "Engineer", "$options": "i"}},
            {"job_title": {"$not": {"$regex": "Senior", "$options": "i"}}}
        ]
    }).limit(5))

    # 25. $elemMatch: Specific criteria in array (conceptual)
    results['q25'] = list(jobs.find({"skills": {"$elemMatch": {"$exists": True}}}).limit(5))

    return results
