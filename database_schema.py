import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

def initialize_database_schema():
    print("🔄 Connecting to Cloud-Vault AWS RDS Engine...")
    
    create_table_query = """
    CREATE TABLE IF NOT EXISTS transactions (
        transaction_id SERIAL PRIMARY KEY,
        user_id VARCHAR(50) NOT NULL,
        amount DECIMAL(12, 2) NOT NULL,
        category VARCHAR(50) NOT NULL,
        description TEXT,
        transaction_type VARCHAR(10) CHECK (transaction_type IN ('CREDIT', 'DEBIT')),
        created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
    );
    """
    
    try:
        conn = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            port=os.getenv("DB_PORT")
        )
        
        cursor = conn.cursor()
        print("⚡ Executing Schema DDL: Creating 'transactions' table...")
        cursor.execute(create_table_query)
        conn.commit()
        
        print("\n✨ SUCCESS! Relational table 'transactions' provisioned successfully!")
        cursor.close()
        conn.close()
        print("🔒 Connection safely closed.")

    except Exception as error:
        print("\n❌ SCHEMA CREATION FAILED!")
        print(f"Error Details: {error}")

if __name__ == "__main__":
    initialize_database_schema()
