#!/usr/bin/env python3
"""
DEZoomcamp Docker Setup - Database Helper Script
Helps with PostgreSQL connection, database setup, and diagnostics
"""

import os
import sys
import psycopg2
from psycopg2 import sql
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables from .env
env_path = Path(__file__).parent / ".env"
if env_path.exists():
    load_dotenv(env_path)

# Database configuration from environment
DB_HOST = os.getenv("POSTGRES_HOST", "localhost")
DB_PORT = int(os.getenv("POSTGRES_PORT", "5432"))
DB_NAME = os.getenv("POSTGRES_DB", "ny_taxi")
DB_USER = os.getenv("POSTGRES_USER", "postgres")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD", "postgres")


def get_connection():
    """Establish a PostgreSQL connection"""
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD
        )
        return conn
    except psycopg2.OperationalError as e:
        print(f"❌ Connection failed: {e}")
        print(f"Tried connecting to: postgresql://{DB_USER}@{DB_HOST}:{DB_PORT}/{DB_NAME}")
        return None


def test_connection():
    """Test database connection"""
    print("🔍 Testing PostgreSQL connection...")
    print(f"   Host: {DB_HOST}")
    print(f"   Port: {DB_PORT}")
    print(f"   Database: {DB_NAME}")
    print(f"   User: {DB_USER}")
    print()
    
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT version();")
        version = cursor.fetchone()
        print(f"✅ Successfully connected!")
        print(f"   PostgreSQL version: {version[0]}")
        cursor.close()
        conn.close()
    else:
        return False
    return True


def list_tables():
    """List all tables in the database"""
    conn = get_connection()
    if not conn:
        return
    
    cursor = conn.cursor()
    cursor.execute("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public'
    """)
    tables = cursor.fetchall()
    
    if tables:
        print(f"\n📊 Tables in '{DB_NAME}':")
        for table in tables:
            cursor.execute(f"SELECT COUNT(*) FROM {table[0]}")
            count = cursor.fetchone()[0]
            print(f"   • {table[0]} ({count} rows)")
    else:
        print(f"\n📊 No tables found in '{DB_NAME}'")
    
    cursor.close()
    conn.close()


def create_sample_table():
    """Create a sample table for testing"""
    conn = get_connection()
    if not conn:
        return
    
    cursor = conn.cursor()
    try:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sample_data (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100),
                value FLOAT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
        print("✅ Sample table 'sample_data' created successfully!")
    except Exception as e:
        print(f"❌ Error creating table: {e}")
        conn.rollback()
    finally:
        cursor.close()
        conn.close()


def show_help():
    """Show help message"""
    help_text = """
DEZoomcamp Database Helper

Usage: python db_helper.py [command]

Commands:
  test              Test PostgreSQL connection
  tables            List all tables in the database
  create-sample     Create a sample table for testing
  help              Show this help message

Environment variables (from .env):
  POSTGRES_HOST     Database host (default: localhost)
  POSTGRES_PORT     Database port (default: 5432)
  POSTGRES_DB       Database name (default: ny_taxi)
  POSTGRES_USER     Database user (default: postgres)
  POSTGRES_PASSWORD Database password (default: postgres)

Examples:
  python db_helper.py test
  python db_helper.py tables
  python db_helper.py create-sample

Connection String:
  postgresql://{user}@{host}:{port}/{db}
    """.format(
        user=DB_USER,
        host=DB_HOST,
        port=DB_PORT,
        db=DB_NAME
    )
    print(help_text)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        show_help()
        sys.exit(0)
    
    command = sys.argv[1].lower()
    
    commands = {
        "test": test_connection,
        "tables": list_tables,
        "create-sample": create_sample_table,
        "help": show_help,
        "-h": show_help,
        "--help": show_help,
    }
    
    if command in commands:
        commands[command]()
    else:
        print(f"Unknown command: {command}")
        show_help()
        sys.exit(1)
