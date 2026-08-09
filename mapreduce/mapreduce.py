from database.connection import get_db_connection

def run_map_reduce():

    db = get_db_connection()

    results = {}

    # ---------------------------------------------------
    # Job 1: Frequency Count
    # Jobs per Job Title
    # ---------------------------------------------------

    job1 = list(db.jobs.aggregate([
        {
            "$group": {
                "_id": "$job_title",
                "value": {"$sum": 1}
            }
        },
        {
            "$sort": {"value": -1}
        },
        {
            "$limit": 10
        }
    ]))

    results['job1'] = job1

    # ---------------------------------------------------
    # Job 2: Total Salary by Company
    # ---------------------------------------------------

    job2 = list(db.jobs.aggregate([

        {
            "$project": {
                "company": 1,
                "avg_salary": {
                    "$avg": [
                        "$salary_min_usd",
                        "$salary_max_usd"
                    ]
                }
            }
        },

        {
            "$group": {
                "_id": "$company",
                "value": {
                    "$sum": "$avg_salary"
                }
            }
        },

        {
            "$sort": {"value": -1}
        },

        {
            "$limit": 10
        }
    ]))

    results['job2'] = job2

    # ---------------------------------------------------
    # Job 3: Weighted Average Salary
    # ---------------------------------------------------

    job3 = list(db.jobs.aggregate([

        {
            "$project": {
                "job_title": 1,
                "avg_salary": {
                    "$avg": [
                        "$salary_min_usd",
                        "$salary_max_usd"
                    ]
                }
            }
        },

        {
            "$group": {
                "_id": "$job_title",
                "value": {
                    "$avg": "$avg_salary"
                }
            }
        },

        {
            "$sort": {"value": -1}
        },

        {
            "$limit": 10
        }
    ]))

    results['job3'] = job3

    return results