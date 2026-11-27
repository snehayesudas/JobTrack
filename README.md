JOBTRACK – JOB APPLICATION TRACKER

JobTrack is a web-based application developed using Python, Streamlit and MySQL to simplify job application management. It provides a centralized platform to record applications, track their progress, manage interview schedules and monitor job search activity.

PROJECT OVERVIEW

Managing multiple job applications can become challenging without a structured tracking system. JobTrack helps users organize applications, monitor recruitment progress and maintain a clear record of their job search activities.

KEY FEATURES

Interactive dashboard displaying application statistics and trends.
Add, view, update and delete job application records.
Track application statuses: Applied, Interview, Selected and Rejected.
Search and filter applications by company, role, status and job type.
Record and monitor upcoming interview schedules.
Visualize application status distribution and monthly trends.
Export application records in CSV format.
Store application information using a MySQL database.

TECHNOLOGIES USED

Python
Streamlit
MySQL
Pandas
Plotly
MySQL Connector
python-dotenv

PROJECT STRUCTURE

JobTrack/
    src/
        db_connection.py
        operations.py
    app.py
    requirements.txt
    .gitignore
    README.md

INSTALLATION AND SETUP

1. Clone the Repository

git clone https://github.com/snehayesudas/JobTrack.git

cd JobTrack

2. Create a Virtual Environment

python -m venv venv

Activate on Windows:

venv\Scripts\activate

3. Install Dependencies

pip install -r requirements.txt

4. Configure MySQL

Create a database named job_tracker and configure the applications table.

5. Configure Environment Variables

Create a .env file in the project root directory.

DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=job_tracker
DB_PORT=3306

Update the credentials according to your local MySQL configuration. Do not upload the .env file to GitHub.

6. Run the Application

streamlit run app.py

The application will open in your browser through the local Streamlit server.

AUTHOR

Sneha Yesudas

GitHub:
https://github.com/snehayesudas

REPOSITORY

https://github.com/snehayesudas/JobTrack
