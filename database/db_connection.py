
import os
import psycopg2
from dotenv import load_dotenv

# Load environment variables from the project root
load_dotenv()


def get_connection():
    password = os.getenv("DB_PASSWORD")

    if not password:
        print("Database configuration error: DB_PASSWORD is missing.")
        return None

    try:
        connection = psycopg2.connect(
            host="localhost",
            database="student_management_db",
            user="postgres",
            password=password,
            port="5432"
        )

        return connection

    except psycopg2.Error:
        print("Database connection failed. Please check your database configuration.")
        return None
