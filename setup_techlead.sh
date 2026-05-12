#!/bin/bash

# Setup TechLead Table Script (Native Linux Version)

# Check if .env exists
if [ ! -f .env ]; then
    echo "Error: .env file not found!"
    exit 1
fi

# Load variables from .env
# This handles the variables properly even if there are spaces or special characters
set -a
source .env
set +a

# Path to the native Linux SQL tool
SQLCMD="/opt/mssql-tools18/bin/sqlcmd"

if [ ! -f "$SQLCMD" ]; then
    echo "Error: $SQLCMD not found. Please install mssql-tools18 first."
    exit 1
fi

echo "🚀 Starting TechLead table setup using native Linux tool (sqlcmd)..."

# Run the SQL commands
# -C: Trust server certificate (needed for many Azure/Linux setups)
# -S: Server
# -d: Database
# -U: User
# -P: Password
# -Q: Query to execute
$SQLCMD -S "$DB_SERVER,$DB_PORT" -d "$DB_NAME" -U "$DB_USER" -P "$DB_PASSWORD" -C -Q "
SET NOCOUNT ON;

-- 1. Clean up old table
IF OBJECT_ID('TechLead', 'U') IS NOT NULL 
BEGIN
    PRINT 'Removing old TechLead table...';
    DROP TABLE TechLead;
END

-- 2. Create the table
PRINT 'Creating TechLead table...';
CREATE TABLE TechLead (
    LeadID INT PRIMARY KEY IDENTITY(1,1),
    FullName NVARCHAR(100) NOT NULL,
    Email NVARCHAR(100) UNIQUE NOT NULL,
    ExperienceYears INT,
    Expertise NVARCHAR(200),
    JoiningDate DATETIME DEFAULT GETDATE()
);

-- 3. Seed testing data
PRINT 'Seeding testing data...';
INSERT INTO TechLead (FullName, Email, ExperienceYears, Expertise)
VALUES 
('Arpit Gupta', 'arpit@example.com', 8, 'Full Stack Development, Azure Cloud'),
('John Doe', 'john.doe@techcorp.com', 12, 'System Architecture, Go, Kubernetes'),
('Jane Smith', 'jane.smith@innovate.io', 6, 'Frontend Engineering, React, TypeScript'),
('Alice Brown', 'alice.b@startup.ly', 10, 'Backend Development, Python, PostgreSQL'),
('Bob Wilson', 'bob.wilson@enterprise.net', 15, 'Engineering Management, DevOps');

PRINT '✅ TechLead table setup complete!';

-- 4. Display the data
PRINT '';
PRINT '--- Current Data in TechLead ---';
SELECT 
    CAST(LeadID AS VARCHAR(5)) + ' | ' + 
    LEFT(FullName, 20) + ' | ' + 
    Expertise AS 'Database Records'
FROM TechLead;
"

if [ $? -eq 0 ]; then
    echo "🚀 Success! You can now check your data in DBeaver."
else
    echo "❌ There was an error during the setup."
fi
