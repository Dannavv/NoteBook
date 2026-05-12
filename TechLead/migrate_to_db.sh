#!/bin/bash

# Knowledge Graph Migration Script
# Migrates techlead_knowledge_graph.json into Azure SQL Database

echo "🚀 Initializing TechLead Database Migration..."

# 1. Setup Virtual Environment if not exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    pip install pyodbc python-dotenv
else
    source venv/bin/activate
fi

# 2. Run the Migration Script
echo "📡 Connecting to Database and Syncing Data..."
python3 migrate_to_db.py

# 3. Handle result
if [ $? -eq 0 ]; then
    echo "🎉 Database sync complete!"
else
    echo "❌ Migration failed. Please check your .env credentials and ODBC drivers."
fi

# 4. Deactivate venv
deactivate
