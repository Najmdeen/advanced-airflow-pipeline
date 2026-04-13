#!/usr/bin/env python3
"""
Script to export MySQL tables to CSV files
Usage: Update MYSQL_HOST with your RDS endpoint, then run: python export_tables.py
"""

import pandas as pd
from sqlalchemy import create_engine
import sys

# MySQL connection details
MYSQL_HOST = "de-c2w4lab2-rds.cte8co04y3go.us-east-1.rds.amazonaws.com"
MYSQL_USER = "admin"
MYSQL_PASSWORD = "Admin_Pwrd987*"
MYSQL_PORT = "3306"
MYSQL_DATABASE = "classicmodels"

# Tables to export
TABLES = ["orders", "customers", "products", "payments", "employees", "offices", "orderdetails", "productlines"]

def export_tables():
    """Export all tables from classicmodels database to CSV files"""
    
    # Create connection string
    connection_string = (
        f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@"
        f"{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}"
    )
    
    print(f"Connecting to {MYSQL_DATABASE} database...")
    
    try:
        # Create database engine
        engine = create_engine(connection_string)
        
        # Export each table
        for table in TABLES:
            print(f"Exporting {table}...")
            
            # Read table into DataFrame
            df = pd.read_sql(f"SELECT * FROM {table}", engine)
            
            # Save to CSV
            output_file = f"data_{table}.csv"
            df.to_csv(output_file, index=False)
            
            print(f"  ✓ Saved {len(df)} rows to {output_file}")
        
        print("\n✅ All tables exported successfully!")
        
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    if "YOUR_MYSQL_ENDPOINT_HERE" in MYSQL_HOST:
        print("❌ Error: Please update MYSQL_HOST in the script with your RDS endpoint")
        print("   Find it in CloudFormation Outputs -> MySQLEndpoint")
        sys.exit(1)
    
    export_tables()
