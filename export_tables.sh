#!/bin/bash
# Script to export MySQL tables to CSV files

MYSQL_HOST="de-c2w4lab2-rds.cte8co04y3go.us-east-1.rds.amazonaws.com"
MYSQL_USER="admin"
MYSQL_PASSWORD='Admin_Pwrd987*'
MYSQL_DB="classicmodels"

echo "Exporting tables from classicmodels database..."

# Array of tables to export
tables=("orders" "customers" "products" "payments" "employees" "offices" "orderdetails" "productlines")

# Export each table
for table in "${tables[@]}"; do
    echo "Exporting $table..."
    mysql -h "$MYSQL_HOST" -u "$MYSQL_USER" -p"$MYSQL_PASSWORD" "$MYSQL_DB" \
        -e "SELECT * FROM $table" > "data_${table}.csv"
    
    if [ $? -eq 0 ]; then
        echo "  ✓ Saved to data_${table}.csv"
    else
        echo "  ✗ Failed to export $table"
    fi
done

echo ""
echo "✅ Export complete! Check the CSV files in this directory."
