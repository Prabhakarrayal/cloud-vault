import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

def check_connection():
    print("🔄 Testing connection to AWS RDS PostgreSQL...")
    try:
        conn = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            port=os.getenv("DB_PORT")
        )
        print("⚡ SUCCESS: Connected to AWS RDS PostgreSQL successfully!")
        conn.close()
        print("🔒 Connection closed safely.")
    except Exception as error:
        print("❌ CONNECTION FAILED!")
        print(f"Error Details: {error}")

if __name__ == "__main__":
    check_connection()
