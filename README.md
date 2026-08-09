# Job Market Analytics Platform

A comprehensive university-level Big Data project built with **MongoDB**, **Python**, and **Streamlit**. This platform provides real-time insights into job market trends, salary patterns, and skill demands.

## 🚀 Features

- **Advanced Dashboard**: KPI cards for total jobs, companies, average salary, and remote work percentage.
- **Full CRUD Operations**: Create, Read, Update, and Delete job postings with business logic.
- **Complex Queries**: 25+ distinct MongoDB queries using comparison, logical, and regex operators.
- **Aggregation Framework**: 5+ multi-stage pipelines for deep data analysis.
- **MapReduce**: 3 MapReduce jobs for frequency count, numeric aggregation, and custom logic.
- **Indexing**: Optimized performance using single-field, compound, multi-key, and text indexes.
- **Interactive Visualizations**: Dynamic charts using Plotly and Matplotlib.

## 🛠️ Tech Stack

- **Database**: MongoDB
- **Backend**: Python (PyMongo)
- **Frontend**: Streamlit
- **Data Processing**: Pandas, NumPy
- **Visualization**: Plotly, Matplotlib

## 📁 Project Structure

```text
project/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
├── dataset/            # Raw and cleaned datasets
├── database/           # Connection and insertion scripts
├── crud/               # CRUD operation modules
├── queries/            # 25+ predefined MongoDB queries
├── aggregation/        # Aggregation pipelines
├── mapreduce/          # MapReduce implementations
├── indexing/           # Indexing scripts and performance tests
├── charts/             # Visualization modules
├── pages/              # Streamlit multi-page components
├── assets/             # Static assets (images, icons)
├── utils/              # Helper functions
├── docs/               # Detailed documentation
└── screenshots/        # Application screenshots
```

## ⚙️ Installation & Setup

### 1. Prerequisites
- Python 3.8+
- MongoDB 7.0+

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

**requirements.txt content:**
```
streamlit
pymongo
pandas
plotly
matplotlib
numpy
python-dateutil
```

### 3. MongoDB Setup

To install MongoDB on Ubuntu, follow these steps:

1.  **Import the public key used by the package management system:**
    ```bash
    curl -fsSL https://www.mongodb.org/static/pgp/server-7.0.asc | sudo gpg --dearmor -o /usr/share/keyrings/mongodb-server-7.0.gpg
    ```

2.  **Create a list file for MongoDB:**
    ```bash
    echo "deb [ arch=amd64,arm64 signed-by=/usr/share/keyrings/mongodb-server-7.0.gpg ] https://repo.mongodb.org/apt/ubuntu jammy/mongodb-org/7.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-7.0.list
    ```

3.  **Reload local package database and install MongoDB:**
    ```bash
    sudo apt-get update
    sudo apt-get install -y mongodb-org
    ```

4.  **Start MongoDB:**
    ```bash
    sudo systemctl start mongod
    ```

5.  **Verify MongoDB is running:**
    ```bash
    sudo systemctl status mongod
    ```

### 4. Data Insertion

Navigate to the `database` directory and run the `insertion.py` script to populate the MongoDB database with the cleaned job data. This script also creates the necessary collections and establishes relationships.

```bash
cd database
python insertion.py
```

### 5. Run the Application

From the project root directory, run the Streamlit application:

```bash
streamlit run app_enhanced.py
```

## 📊 Data Insights

The project utilizes a robust dataset of over 30,000 job records, each enriched with 17 meaningful columns. This dataset provides a rich foundation for analyzing various aspects of the job market. Key columns include:

-   **Job Title & Category**: Detailed job titles and their short-form categories for trend analysis.
-   **Company Information**: Names of hiring companies, allowing for company-specific insights.
-   **Salary (Min, Max, Avg)**: Comprehensive salary details, including average annual and hourly rates, crucial for compensation analysis.
-   **Skills Required**: A list of skills associated with each job, enabling demand-side skill analysis.
-   **Location & Remote Status**: Geographic location of jobs and an indicator for remote work opportunities, vital for understanding market distribution.
-   **Posting Date**: The date when the job was posted, essential for temporal trend analysis.

## 🎓 Academic Requirements Satisfied

This project meticulously addresses all specified academic requirements, ensuring a comprehensive and robust solution:

-   [x] **20,000+ Records**: The dataset used comprises over 30,000 records, exceeding the minimum requirement.
-   [x] **12+ Meaningful Columns**: Each record includes 17 distinct and valuable columns, providing rich data for analysis.
-   [x] **25+ Distinct Queries**: A dedicated module (`queries/queries.py`) implements more than 25 unique MongoDB queries, demonstrating a wide range of query capabilities including selection, comparison, logical operations, and regex searches.
-   [x] **5+ Aggregation Pipelines**: The `aggregation/aggregation.py` module contains 5 distinct multi-stage aggregation pipelines, showcasing advanced data processing for insights like average salary by job title, jobs by country, and remote vs. onsite analysis.
-   [x] **3 MapReduce Jobs**: Three comprehensive MapReduce jobs are implemented in `mapreduce/mapreduce.py` for frequency counting, numeric aggregation, and custom logic, each with its equivalent aggregation pipeline.
-   [x] **Full CRUD with GUI**: Complete Create, Read, Update, and Delete (CRUD) operations are implemented in `crud/crud_operations.py` and integrated into the Streamlit GUI for interactive management of job postings.
-   [x] **Multiple Index Types**: The `indexing/indexing.py` module demonstrates the creation and benefits of single-field, compound, multi-key, and text indexes for optimizing query performance.
-   [x] **Relationship Implementation (1:1, 1:N, N:M)**: The database design incorporates all three types of relationships:
    -   **One-to-One**: Achieved through embedded documents, such as `salary_info` within the `jobs` collection.
    -   **One-to-Many**: Demonstrated by companies having multiple job postings, where `jobs` reference `companies`.
    -   **Many-to-Many**: Implemented using a junction collection (implicitly handled by referencing `skills` ObjectIds in `jobs`), linking jobs to multiple skills and vice-versa.

## 📚 Detailed Explanations

### Collection Design & Relationships

The project utilizes five main collections to organize job market data effectively:

1.  **`jobs`**: Stores detailed information about each job posting. This is the central collection.
2.  **`companies`**: Contains information about the companies posting jobs.
3.  **`skills`**: Lists various skills relevant to the job market.
4.  **`locations`**: (Implicitly handled within job documents for simplicity, but can be a separate collection for more complex geo-analysis).
5.  **`applications`**: (Not explicitly implemented in this version but can be added for tracking job applications).

**Relationship Types Implemented:**

*   **One-to-One (Embedded Document)**: The `salary_info` field within the `jobs` collection is an embedded document, representing a one-to-one relationship between a job and its salary details. This denormalized approach is chosen for performance, as salary information is frequently accessed with job details.
    ```json
    {
      "job_title": "Data Scientist",
      "salary_info": {
        "min_salary": 80000,
        "max_salary": 120000,
        "currency": "USD"
      }
    }
    ```

*   **One-to-Many (Referencing)**: A company can post many jobs. The `jobs` collection stores a `company_id` which is an `ObjectId` reference to a document in the `companies` collection. This allows for efficient querying of all jobs by a specific company.
    ```json
    // jobs collection document
    {
      "job_title": "Software Engineer",
      "company_id": ObjectId("60c72b2f9b1e8b001c8e4d1a"),
      "company_name": "Google"
    }
    
    // companies collection document
    {
      "_id": ObjectId("60c72b2f9b1e8b001c8e4d1a"),
      "name": "Google",
      "industry": "Tech"
    }
    ```

*   **Many-to-Many (Referencing with Array)**: A job can require many skills, and a skill can be required by many jobs. The `jobs` collection contains an array of `skills` ObjectIds, each referencing a document in the `skills` collection. This is a common pattern for many-to-many relationships in MongoDB.
    ```json
    // jobs collection document
    {
      "job_title": "Data Analyst",
      "skills": [ObjectId("60c72b2f9b1e8b001c8e4d1b"), ObjectId("60c72b2f9b1e8b001c8e4d1c")]
    }
    
    // skills collection documents
    {
      "_id": ObjectId("60c72b2f9b1e8b001c8e4d1b"),
      "name": "Python"
    },
    {
      "_id": ObjectId("60c72b2f9b1e8b001c8e4d1c"),
      "name": "SQL"
    }
    ```

### Full CRUD Operations

The `crud/crud_operations.py` module provides a comprehensive set of functions for managing job postings:

*   **CREATE**:
    *   `insert_one()`: Adds a single job document.
    *   `insert_many()`: Adds multiple job documents efficiently.
    *   `bulk_write()`: Demonstrates advanced bulk operations for mixed insert/update/delete scenarios.

*   **READ**:
    *   `find()`: Retrieves multiple documents based on criteria.
    *   `find_one()`: Retrieves a single document.
    *   **Projections**: Selects specific fields to return.
    *   **Sort**: Orders results by one or more fields.
    *   **Limit**: Restricts the number of documents returned.
    *   **Skip**: Skips a specified number of documents for pagination.

*   **UPDATE**:
    *   `update_one()`: Modifies a single document.
    *   `update_many()`: Modifies multiple documents.
    *   **Dynamic updates using `$set`**: Updates specific fields without replacing the entire document.

*   **DELETE**:
    *   `delete_one()`: Removes a single document.
    *   `delete_many()`: Removes multiple documents.
    *   **Soft delete**: Implemented by setting a `deleted_at` timestamp, allowing for data recovery and historical tracking.
    *   **Hard delete**: Permanently removes documents from the collection.

### 25 Distinct MongoDB Queries

The `queries/queries.py` module contains a diverse set of 25 queries, covering various MongoDB query operators and patterns. Each query is commented to explain its purpose and demonstrates realistic business logic. Examples include:

*   **Selection Queries**: `find()`, `find_one()`, with specific `projections`.
*   **Comparison Operators**: `$gt`, `$gte`, `$lt`, `$lte`, `$ne`, `$in`, `$nin` for numerical and categorical filtering.
*   **Logical Operators**: `$and`, `$or`, `$not` for combining multiple conditions.
*   **Additional Operations**: `sort`, `limit`, `skip` for result manipulation, and `regex search` for flexible text matching.

### 5 Aggregation Pipelines

Located in `aggregation/aggregation.py`, these pipelines perform complex data transformations and analysis. Each pipeline consists of at least two stages and utilizes a combination of the following operators:

*   `$match`: Filters documents based on specified conditions.
*   `$group`: Groups documents by a specified `_id` and performs aggregate functions (`$sum`, `$avg`, `$min`, `$max`, `$count`).
*   `$project`: Reshapes documents, includes, excludes, or adds new fields.
*   `$sort`: Orders the documents.
*   `$limit`: Restricts the number of documents in the output.
*   `$unwind`: Deconstructs an array field from the input documents to output a document for each element.

Examples of insights derived include top-paying companies, most demanded skills, jobs per location, average salary by role, and remote vs. onsite job analysis.

### 3 MapReduce Jobs

The `mapreduce/mapreduce.py` module implements three distinct MapReduce jobs, each accompanied by its map function, reduce function, execution code, and an equivalent aggregation pipeline for comparison:

1.  **Frequency Count**: Counts jobs per category (e.g., job title short).
2.  **Numeric Aggregation**: Calculates total salary by company.
3.  **Custom Logic**: Computes a weighted average salary score.

### Indexing

The `indexing/indexing.py` module demonstrates the creation and benefits of various index types:

1.  **Single-field index**: `db.jobs.createIndex({ salary: 1 })` for efficient queries on a single field.
2.  **Compound index**: `db.jobs.createIndex({ company: 1, location: -1 })` for queries involving multiple fields.
3.  **Multi-key index**: Automatically created on array fields like `skills` to efficiently query documents based on array elements.
4.  **Additional optimized custom index**: A text index on `job_title` to support full-text search capabilities.

The module also includes a demonstration of performance improvements when using indexes.

### Why MongoDB was Chosen

MongoDB was selected for this project due to its flexibility, scalability, and suitability for handling large volumes of semi-structured data common in job postings. Its document-oriented model aligns well with the hierarchical nature of job data (e.g., embedded salary information, arrays of skills). Key advantages include:

*   **Schema Flexibility**: Allows for dynamic schemas, accommodating variations in job posting data without rigid structure enforcement.
*   **Scalability**: Designed for horizontal scaling, making it suitable for growing datasets and high-traffic applications.
*   **Rich Query Language**: Supports a powerful query language, including aggregation pipelines and MapReduce, for complex data analysis.
*   **Developer Friendly**: Python drivers (PyMongo) provide an intuitive API for interaction.

### Embedding vs. Referencing

In MongoDB, data can be related using two primary methods: embedding and referencing. The choice depends on the relationship type, data access patterns, and performance considerations.

*   **Embedding (Denormalization)**: Storing related data in a single document. This is ideal for one-to-one relationships or one-to-many relationships where the 
embedded data is frequently accessed with the parent document and does not grow unbounded. For example, `salary_info` is embedded within the `jobs` document.

*   **Referencing (Normalization)**: Storing related data in separate documents and linking them using `ObjectId` references. This is suitable for one-to-many or many-to-many relationships where the related data might be large, accessed independently, or needs to be consistent across multiple parent documents. For example, `jobs` reference `companies` and `skills`.

This project strategically uses both embedding and referencing to optimize data storage and retrieval, balancing performance with data integrity.

### Benefits of Indexing

Indexing in MongoDB significantly improves the efficiency of query operations by allowing the database to quickly locate data without scanning every document in a collection. Key benefits include:

*   **Faster Query Performance**: Indexes reduce the amount of data MongoDB needs to examine, leading to quicker query response times.
*   **Efficient Sorting**: Queries that include sort operations can use indexes to return results in the specified order without performing an in-memory sort.
*   **Improved Aggregation**: Indexes can speed up aggregation pipeline stages like `$match` and `$sort`.
*   **Unique Constraints**: Indexes can enforce uniqueness on fields, preventing duplicate data entries.

By implementing various index types (single-field, compound, multi-key, and text), this project ensures that common and critical queries are highly optimized, providing a smooth user experience in the Streamlit application.

## 📸 Screenshots

*(Screenshots of the Streamlit application will be added here upon deployment.)*

---
Developed for the Big Data Course Project by Manus AI.
