
import mysql.connector
from src.db_connection import create_connection


# 1. ADD APPLICATION

def add_application(company_name, job_role, job_type,
                    location, applied_date, status,
                    interview_date=None, job_link=None, notes=None):

    connection = create_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
        INSERT INTO applications
        (company_name, job_role, job_type, location,
         applied_date, status, interview_date, job_link, notes)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            company_name, job_role, job_type, location,
            applied_date, status, interview_date, job_link, notes
        )

        cursor.execute(query, values)
        connection.commit()

        print("Application added successfully!")
        return cursor.lastrowid

    except Exception as e:
        print("Error adding application:", e)
        return False

    finally:
        if cursor:
            cursor.close()
        connection.close()


# 2. VIEW APPLICATIONS

def view_applications():

    connection = create_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT * FROM applications
        ORDER BY applied_date DESC
        """

        cursor.execute(query)
        return cursor.fetchall()

    except Exception as e:
        print("Error retrieving applications:", e)
        return []

    finally:
        if cursor:
            cursor.close()
        connection.close()


# 3. UPDATE APPLICATION

def update_application(application_id, status,
                       interview_date=None, notes=None):

    connection = create_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
        UPDATE applications
        SET status = %s,
            interview_date = %s,
            notes = %s
        WHERE application_id = %s
        """

        cursor.execute(
            query,
            (status, interview_date, notes, application_id)
        )

        connection.commit()

        return cursor.rowcount >= 0

    except Exception as e:
        print("Update failed:", e)
        return False

    finally:
        if cursor:
            cursor.close()
        connection.close()


# 4. DELETE APPLICATION

def delete_application(application_id):

    connection = create_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
        DELETE FROM applications
        WHERE application_id = %s
        """

        cursor.execute(query, (application_id,))
        connection.commit()

        if cursor.rowcount > 0:
            print("Application deleted successfully!")
            return True

        print("No matching application found.")
        return False

    except Exception as e:
        print("Error deleting application:", e)
        return False

    finally:
        if cursor:
            cursor.close()
        connection.close()


# 5. DASHBOARD STATISTICS

def get_dashboard_stats():

    connection = create_connection()

    if connection is None:
        return {}

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT
            COUNT(*) AS total_applications,
            SUM(status = 'Applied') AS applied,
            SUM(status = 'Interview') AS interviews,
            SUM(status = 'Selected') AS selected,
            SUM(status = 'Rejected') AS rejected
        FROM applications
        """

        cursor.execute(query)
        return cursor.fetchone()

    except Exception as e:
        print("Error retrieving statistics:", e)
        return {}

    finally:
        if cursor:
            cursor.close()
        connection.close()


# 6. MONTHLY APPLICATION TRENDS

def get_monthly_applications():

    connection = create_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT
            DATE_FORMAT(applied_date, '%Y-%m') AS month,
            COUNT(*) AS total
        FROM applications
        GROUP BY DATE_FORMAT(applied_date, '%Y-%m')
        ORDER BY month
        """

        cursor.execute(query)
        return cursor.fetchall()

    except Exception as e:
        print("Error retrieving monthly trends:", e)
        return []

    finally:
        if cursor:
            cursor.close()
        connection.close()


# 7. UPCOMING INTERVIEWS

def get_upcoming_interviews():

    connection = create_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT
            application_id,
            company_name,
            job_role,
            interview_date,
            location
        FROM applications
        WHERE interview_date >= CURDATE()
        AND status = 'Interview'
        ORDER BY interview_date ASC
        """

        cursor.execute(query)
        return cursor.fetchall()

    except Exception as e:
        print("Error retrieving upcoming interviews:", e)
        return []

    finally:
        if cursor:
            cursor.close()
        connection.close()
