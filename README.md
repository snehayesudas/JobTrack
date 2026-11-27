JOBTRACK – JOB APPLICATION TRACKER

JobTrack is a web-based application developed using Python, Streamlit and MySQL to simplify job application management. It provides a centralized platform to record applications, track their progress, manage interview schedules and monitor job search activity.


APPLICATION SCREENSHOTS

Dashboard
![JobTrack Dashboard](images/1.png)

Application Screenshot 2
![JobTrack Application Screenshot 2](images/2.png)

Application Screenshot 3
![JobTrack Application Screenshot 3](images/3.png)

Application Screenshot 4
![JobTrack Application Screenshot 4](images/4.png)

Application Screenshot 5
![JobTrack Application Screenshot 5](images/5.png)


PROJECT OVERVIEW

Managing multiple job applications can become challenging without a structured tracking system. JobTrack helps users organize applications, monitor recruitment progress and maintain a clear record of their job search activities.


KEY FEATURES

1. Interactive dashboard displaying application statistics and trends.
2. Add, view, update and delete job application records.
3. Track application statuses: Applied, Interview, Selected and Rejected.
4. Search and filter applications by company, role, status and job type.
5. Record and monitor upcoming interview schedules.
6. Visualize application status distribution and monthly trends.
7. Export application records in CSV format.
8. Store application information using a MySQL database.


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
│
├── images/
│   ├── 1.png
│   ├── 2.png
│   ├── 3.png
│   ├── 4.png
│   └── 5.png
│
├── src/
│   ├── db_connection.py
│   └── operations.py
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md


INSTALLATION AND SETUP

Prerequisites

Python 3.11 or later
MySQL Server
Git


1. CLONE THE REPOSITORY

git clone https://github.com/snehayesudas/JobTrack.git

cd JobTrack


2. CREATE A VIRTUAL ENVIRONMENT

python -m venv venv

Activate the environment on Windows:

venv\Scripts\activate


3. INSTALL DEPENDENCIES

pip install -r requirements.txt


4. CONFIGURE MYSQL

Create a database named job_tracker in MySQL.

Create the applications table using the following structure:

application_id INT AUTO_INCREMENT PRIMARY KEY
company_name VARCHAR(100) NOT NULL
job_role VARCHAR(100) NOT NULL
job_type VARCHAR(50)
location VARCHAR(100)
applied_date DATE NOT NULL
status VARCHAR(30) DEFAULT 'Applied'
interview_date DATE
job_link TEXT
notes TEXT


5. CONFIGURE ENVIRONMENT VARIABLES

Create a .env file in the project root directory.

Add the following configuration:

DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=job_tracker
DB_PORT=3306

Replace the database credentials with your local MySQL configuration.

Do not upload the .env file or expose database credentials publicly.


6. RUN THE APPLICATION

streamlit run app.py

The application will open in your browser through the local Streamlit server.


AUTHOR

Sneha Yesudas

GitHub:
https://github.com/snehayesudas


REPOSITORY

https://github.com/snehayesudas/JobTrack
