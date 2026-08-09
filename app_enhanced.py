import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from database.connection import get_db_connection
from crud.crud_operations import JobCRUD
from queries.queries import run_predefined_queries
from aggregation.aggregation import get_aggregations
from mapreduce.mapreduce import run_map_reduce
import sys
import os
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Job Market Analytics Platform",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern professional look
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        border-left: 5px solid #2e7bcf;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: #f0f2f6;
        border-radius: 4px 4px 0px 0px;
        padding: 10px;
        font-weight: 500;
    }
    .stTabs [aria-selected="true"] {
        background-color: #2e7bcf;
        color: white;
    }
    h1 {
        color: #1f77b4;
        border-bottom: 3px solid #2e7bcf;
        padding-bottom: 10px;
    }
    h2 {
        color: #2e7bcf;
        margin-top: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

def main():
    st.sidebar.title("🗂️ Navigation")
    st.sidebar.markdown("---")
    
    page = st.sidebar.radio("Select Page", [
        "🏠 Dashboard Home",
        "📈 Jobs Analytics",
        "💰 Salary Analytics",
        "🏢 Companies Analytics",
        "🛠️ Skills Analytics",
        "📝 CRUD Management",
        "🔄 Aggregation Results",
        "🗺️ MapReduce Results",
        "🔍 Advanced Search",
        "📊 Data Visualization"
    ])

    db = get_db_connection()
    if db is None:
        st.error("❌ Could not connect to MongoDB. Please ensure the service is running.")
        return

    crud = JobCRUD()

    if page == "🏠 Dashboard Home":
        show_home(db)
    elif page == "📈 Jobs Analytics":
        show_jobs_analytics(db)
    elif page == "💰 Salary Analytics":
        show_salary_analytics(db)
    elif page == "🏢 Companies Analytics":
        show_companies_analytics(db)
    elif page == "🛠️ Skills Analytics":
        show_skills_analytics(db)
    elif page == "📝 CRUD Management":
        show_crud_management(crud)
    elif page == "🔄 Aggregation Results":
        show_aggregation_results(db)
    elif page == "🗺️ MapReduce Results":
        show_mapreduce_results(db)
    elif page == "🔍 Advanced Search":
        show_advanced_search(db)
    elif page == "📊 Data Visualization":
        show_data_viz(db)

def show_home(db):
    st.title("🚀 Job Market Analytics Platform")
    st.markdown("### Real-time insights into the global job market")
    
    # KPI Cards
    col1, col2, col3, col4 = st.columns(4)
    
    total_jobs = db.jobs.count_documents({"deleted_at": None})
    total_companies = len(db.jobs.distinct("company"))

    # Average salary using real dataset columns
    avg_salary_result = list(db.jobs.aggregate([
        {
            "$project": {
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
                "_id": None,
                "avg": {"$avg": "$avg_salary"}
            }
        }
    ]))

    avg_salary_val = (
        avg_salary_result[0]['avg']
        if avg_salary_result and 'avg' in avg_salary_result[0] and avg_salary_result[0]['avg'] is not None
        else 0
    )

    # Remote jobs percentage
    remote_jobs = db.jobs.count_documents({"remote_option": "Remote"})
    remote_pct = (remote_jobs / total_jobs * 100) if total_jobs > 0 else 0

    col1.metric("📊 Total Jobs", f"{total_jobs:,}")
    col2.metric("🏢 Companies", f"{total_companies:,}")
    col3.metric("💵 Avg Salary", f"${avg_salary_val:,.0f}")
    col4.metric("🌍 Remote Jobs", f"{remote_pct:.1f}%")

    st.markdown("---")
    
    # Recent Jobs Table
    st.subheader("📋 Recent Job Postings")
    recent_jobs = list(db.jobs.find({"deleted_at": None}).sort("posting_date", -1).limit(10))
    
    # حماية المتغير df_recent بتهيئة أولية لمنع UnboundLocalError
    df_recent = pd.DataFrame()
    if recent_jobs:
        df_recent = pd.DataFrame(recent_jobs)
        display_cols = ['job_title', 'company', 'country', 'posting_date']
        available_cols = [col for col in display_cols if col in df_recent.columns]
        
        if not df_recent.empty and available_cols:
            st.dataframe(df_recent[available_cols], use_container_width=True)
    else:
        st.info("No job postings found in the database.")
    
    # Top Hiring Countries
    st.subheader("🌐 Top Hiring Countries")
    top_countries = list(db.jobs.aggregate([
        {"$group": {"_id": "$country", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 10}
    ]))
    if top_countries:
        df_countries = pd.DataFrame(top_countries)
        fig = px.bar(df_countries, x="_id", y="count", title="Jobs by Country", labels={"_id": "Country", "count": "Number of Jobs"})
        st.plotly_chart(fig, use_container_width=True)

def show_jobs_analytics(db):
    st.title("📈 Jobs Analytics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Job Distribution by Title")
        job_titles = list(db.jobs.aggregate([
            {"$group": {"_id": "$job_title", "count": {"$sum": 1}}},
            {"$sort": {"count": -1}},
            {"$limit": 10}
        ]))
        if job_titles:
            df_titles = pd.DataFrame(job_titles)
            fig = px.pie(df_titles, values="count", names="_id", title="Top 10 Job Titles")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No job title data available.")
    
    with col2:
        st.subheader("Job Postings Over Time")
        jobs_by_date = list(db.jobs.aggregate([
            {
                "$match": {
                    "posting_date": {
                        "$ne": None
                    }
                }
            },
            {
                "$group": {
                    "_id": "$posting_date",
                    "count": {
                        "$sum": 1
                    }
                }
            },
            {
                "$sort": {
                    "_id": 1
                }
            },
            {
                "$limit": 30
            }
        ]))
        if jobs_by_date:
            df_dates = pd.DataFrame(jobs_by_date)
            fig = px.line(df_dates, x="_id", y="count", title="Jobs Posted Over Time", labels={"_id": "Date", "count": "Number of Jobs"})
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No timeline data available.")

def show_salary_analytics(db):
    st.title("💰 Salary Analytics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Average Salary by Job Title")
        salary_by_title = list(db.jobs.aggregate([
            {"$match": {"salary_max_usd": {"$ne": None}}},
            {"$group": {"_id": "$job_title", "avg_salary": {"$avg": "$salary_max_usd"}}},
            {"$sort": {"avg_salary": -1}},
            {"$limit": 10}
        ]))
        if salary_by_title:
            df_salary = pd.DataFrame(salary_by_title)
            fig = px.bar(df_salary, x="_id", y="avg_salary", title="Avg Salary by Job Title", labels={"_id": "Job Title", "avg_salary": "Avg Salary ($)"})
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No salary data available by title.")
    
    with col2:
        st.subheader("Salary Distribution")
        salary_data = list(db.jobs.find({"salary_max_usd": {"$ne": None}}, {"salary_max_usd": 1}))
        
        # حماية المتغير salaries بتهيئته كقائمة فارغة لمنع UnboundLocalError
        salaries = []
        if salary_data:
            salaries = [s.get('salary_max_usd', 0) for s in salary_data if s.get('salary_max_usd') is not None]
        
        if salaries:
            fig = px.histogram(x=salaries, nbins=50, title="Salary Distribution", labels={"x": "Annual Salary ($)", "y": "Frequency"})
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No salary distribution data available.")

def show_companies_analytics(db):
    st.title("🏢 Companies Analytics")
    
    st.subheader("Top Hiring Companies")
    top_companies = list(db.jobs.aggregate([
        {"$group": {"_id": "$company", "job_count": {"$sum": 1}, "avg_salary": {"$avg": "$salary_max_usd"}}},
        {"$sort": {"job_count": -1}},
        {"$limit": 15}
    ]))
    
    if top_companies:
        df_companies = pd.DataFrame(top_companies)
        fig = px.bar(df_companies, x="_id", y="job_count", color="avg_salary", title="Top Hiring Companies", labels={"_id": "Company", "job_count": "Number of Jobs"})
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(df_companies, use_container_width=True)
    else:
        st.info("No company analytics data available.")

def show_skills_analytics(db):
    st.title("🛠️ Skills Analytics")
    
    st.subheader("Most In-Demand Skills")
    skills_data = list(db.jobs.aggregate([
        {
            "$match": {
                "skills": {
                    "$exists": True,
                    "$ne": []
                }
            }
        },
        {
            "$unwind": "$skills"
        },
        {
            "$group": {
                "_id": "$skills",
                "count": {
                    "$sum": 1
                }
            }
        },
        {
            "$sort": {
                "count": -1
            }
        },
        {
            "$limit": 15
        }
    ]))
    if skills_data:
        df_skills = pd.DataFrame(skills_data)
        fig = px.bar(df_skills, x="_id", y="count", title="Top 15 In-Demand Skills", labels={"_id": "Skill", "count": "Frequency"})
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No skills data available.")

def show_crud_management(crud):
    st.title("📝 CRUD Management")
    
    tab1, tab2, tab3, tab4 = st.tabs(["➕ Add Job", "✏️ Edit Job", "🗑️ Delete Job", "📖 View Jobs"])
    
    with tab1:
        st.subheader("Add New Job Posting")
        with st.form("add_job_form"):
            col1, col2 = st.columns(2)
            with col1:
                title = st.text_input("Job Title")
                company = st.text_input("Company Name")
                location = st.text_input("Location")
            with col2:
                salary = st.number_input("Annual Salary ($)", min_value=0, step=1000)
                remote = st.checkbox("Remote Work")
                schedule = st.selectbox("Schedule Type", ["Full-time", "Part-time", "Contract"])
            
            submit = st.form_submit_button("✅ Add Job")
            
            if submit:
                if title and company:
                    new_job = {
                        "job_title": title,
                        "company": company,
                        "location": location,
                        "salary_max_usd": salary,
                        "salary_info": {"salary_year_avg": salary, "salary_rate": "year"},
                        "remote_option": "Remote" if remote else "Onsite",
                        "schedule_type": schedule,
                        "posting_date": datetime.now(),
                        "deleted_at": None,
                        "skills": [],
                        "country": "United States"
                    }
                    result = crud.create_job(new_job)
                    st.success(f"✅ Job added successfully! ID: {result.inserted_id}")
                else:
                    st.error("❌ Please fill in all required fields")

    with tab2:
        st.subheader("Edit Existing Job")
        job_id = st.text_input("Enter Job ID to Edit")
        if job_id:
            try:
                from bson.objectid import ObjectId
                job = crud.get_job_by_id(job_id)
                if job:
                    with st.form("edit_job_form"):
                        new_title = st.text_input("Job Title", value=job.get('job_title', ''))
                        new_salary = st.number_input("Annual Salary", value=float(job.get('salary_max_usd', 0) or job.get('salary_info', {}).get('salary_year_avg', 0)))
                        submit = st.form_submit_button("💾 Update Job")
                        if submit:
                            crud.update_job(job_id, {"job_title": new_title, "salary_max_usd": new_salary})
                            st.success("✅ Job updated successfully!")
                else:
                    st.error("❌ Job not found")
            except Exception as e:
                st.error(f"❌ Invalid Job ID or Error: {e}")

    with tab3:
        st.subheader("Delete Job")
        job_id = st.text_input("Enter Job ID to Delete")
        delete_type = st.radio("Delete Type", ["Soft Delete (Archive)", "Hard Delete (Permanent)"])
        if st.button("🗑️ Delete"):
            try:
                if delete_type == "Soft Delete (Archive)":
                    crud.soft_delete_job(job_id)
                    st.success("✅ Job archived successfully!")
                else:
                    crud.hard_delete_job(job_id)
                    st.success("✅ Job permanently deleted!")
            except Exception as e:
                st.error(f"❌ Error deleting job: {e}")

    with tab4:
        st.subheader("View All Jobs")
        jobs = crud.search_jobs(limit=100)
        if jobs:
            df = pd.DataFrame(jobs)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No jobs found in database.")

def show_aggregation_results(db):
    st.title("🔄 Aggregation Pipelines")
    
    agg_results = get_aggregations()
    
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["Avg Salary", "Jobs by Country", "Remote Analysis", "Top Skills", "Company Hiring"])
    
    with tab1:
        st.subheader("Average Salary by Job Title")
        if agg_results.get('avg_salary_by_title'):
            df = pd.DataFrame(agg_results['avg_salary_by_title'])
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No data available.")
    
    with tab2:
        st.subheader("Jobs Count by Country")
        if agg_results.get('jobs_by_country'):
            df = pd.DataFrame(agg_results['jobs_by_country'])
            fig = px.bar(df, x="_id", y="total_jobs", title="Jobs by Country")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No data available.")
    
    with tab3:
        st.subheader("Remote vs Onsite Analysis")
        if agg_results.get('remote_analysis'):
            df = pd.DataFrame(agg_results['remote_analysis'])
            fig = px.pie(df, values="count", names="work_mode", title="Remote vs Onsite")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No data available.")
    
    with tab4:
        st.subheader("Top Skills")
        if agg_results.get('top_skills'):
            df = pd.DataFrame(agg_results['top_skills'])
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No data available.")
    
    with tab5:
        st.subheader("Company Hiring Trends")
        if agg_results.get('company_hiring'):
            df = pd.DataFrame(agg_results['company_hiring'])
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No data available.")

def show_mapreduce_results(db):
    st.title("🗺️ MapReduce Results")
    
    st.info("Running MapReduce jobs... (This may take a moment)")
    
    try:
        mr_results = run_map_reduce()
        
        tab1, tab2, tab3 = st.tabs(["Job 1: Frequency", "Job 2: Aggregation", "Job 3: Custom Logic"])
        
        with tab1:
            st.subheader("Jobs per Category (Frequency Count)")
            if mr_results.get('job1'):
                df = pd.DataFrame(mr_results['job1'])
                st.dataframe(df, use_container_width=True)
            else:
                st.info("No MapReduce output for Job 1.")
        
        with tab2:
            st.subheader("Total Salary by Company (Numeric Aggregation)")
            if mr_results.get('job2'):
                df = pd.DataFrame(mr_results['job2'])
                st.dataframe(df, use_container_width=True)
            else:
                st.info("No MapReduce output for Job 2.")
        
        with tab3:
            st.subheader("Average Salary Score (Custom Logic)")
            if mr_results.get('job3'):
                df = pd.DataFrame(mr_results['job3'])
                st.dataframe(df, use_container_width=True)
            else:
                st.info("No MapReduce output for Job 3.")
    except Exception as e:
        st.error(f"Error running MapReduce: {e}")

def show_advanced_search(db):
    st.title("🔍 Advanced Search")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        search_term = st.text_input("Search Job Title (Regex)")
    with col2:
        min_salary = st.number_input("Min Salary", min_value=0, step=10000)
    with col3:
        max_salary = st.number_input("Max Salary", min_value=0, step=10000, value=500000)
    
    col1, col2 = st.columns(2)
    with col1:
        country_filter = st.text_input("Country")
    with col2:
        remote_only = st.checkbox("Remote Jobs Only")
    
    if st.button("🔎 Search"):
        filters = {"deleted_at": None}
        
        if search_term:
            filters["job_title"] = {"$regex": search_term, "$options": "i"}
        
        if min_salary or max_salary:
            filters["salary_max_usd"] = {}
            if min_salary:
                filters["salary_max_usd"]["$gte"] = min_salary
            if max_salary:
                filters["salary_max_usd"]["$lte"] = max_salary
        
        if country_filter:
            filters["country"] = country_filter
        
        if remote_only:
            filters["remote_option"] = "Remote"
        
        results = list(db.jobs.find(filters).limit(50))
        
        if results:
            df = pd.DataFrame(results)
            st.success(f"Found {len(results)} jobs")
            st.dataframe(df, use_container_width=True)
        else:
            st.warning("No jobs found matching your criteria")

def show_data_viz(db):
    st.title("📊 Data Visualization")
    
    st.subheader("Interactive Dashboard")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Salary vs Job Title")
        salary_data = list(db.jobs.aggregate([
            {"$match": {"salary_max_usd": {"$ne": None}}},
            {"$group": {"_id": "$job_title", "avg_salary": {"$avg": "$salary_max_usd"}, "count": {"$sum": 1}}},
            {"$sort": {"avg_salary": -1}},
            {"$limit": 10}
        ]))
        if salary_data:
            df = pd.DataFrame(salary_data)
            fig = px.scatter(df, x="count", y="avg_salary", size="count", hover_name="_id", title="Salary vs Job Count")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No data available.")
    
    with col2:
        st.subheader("Remote vs Salary")
        remote_salary = list(db.jobs.aggregate([
            {"$match": {"salary_max_usd": {"$ne": None}}},
            {"$group": {"_id": "$remote_option", "avg_salary": {"$avg": "$salary_max_usd"}}},
        ]))
        if remote_salary:
            df = pd.DataFrame(remote_salary)
            df['work_mode'] = df['_id'].apply(lambda x: 'Remote' if x == 'Remote' or x is True else 'Onsite')
            fig = px.bar(df, x="work_mode", y="avg_salary", title="Average Salary: Remote vs Onsite")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No data available.")

if __name__ == "__main__":
    main()