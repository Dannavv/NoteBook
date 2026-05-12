import json
import os
# pyrefly: ignore [missing-import]
import pyodbc
from dotenv import load_dotenv

# Load credentials from .env
load_dotenv(dotenv_path='../.env')

def get_connection():
    server = os.getenv('DB_SERVER')
    port = os.getenv('DB_PORT')
    database = os.getenv('DB_NAME')
    username = os.getenv('DB_USER')
    password = os.getenv('DB_PASSWORD')
    
    # Connection string for MSSQL using ODBC Driver 18
    conn_str = f'DRIVER={{ODBC Driver 18 for SQL Server}};SERVER={server},{port};DATABASE={database};UID={username};PWD={password};Encrypt=yes;TrustServerCertificate=yes;'
    return pyodbc.connect(conn_str)

def create_schema(cursor):
    print("🛠 Creating Schema...")
    
    # Topics table first (to respect FK)
    cursor.execute("IF OBJECT_ID('Topics', 'U') IS NOT NULL DROP TABLE Topics;")
    # Domains table
    cursor.execute("IF OBJECT_ID('Domains', 'U') IS NOT NULL DROP TABLE Domains;")
    
    # Create Domains
    cursor.execute("""
    CREATE TABLE Domains (
        ID NVARCHAR(255) PRIMARY KEY,
        Slug NVARCHAR(255),
        Name NVARCHAR(255) NOT NULL,
        Description NVARCHAR(MAX),
        TopicCount INT
    );
    """)
    
    # Create Topics
    cursor.execute("""
    CREATE TABLE Topics (
        ID NVARCHAR(255) PRIMARY KEY,
        DomainID NVARCHAR(255) REFERENCES Domains(ID),
        Slug NVARCHAR(255),
        Name NVARCHAR(255) NOT NULL,
        ShortDescription NVARCHAR(MAX),
        LongDescription NVARCHAR(MAX),
        InternalWorking NVARCHAR(MAX),
        Tradeoffs NVARCHAR(MAX),
        FailureModes NVARCHAR(MAX),
        OperationalEconomics NVARCHAR(MAX),
        IndustryStandard NVARCHAR(MAX),
        LearningOrder INT,
        Category NVARCHAR(255),
        RelatedTopics NVARCHAR(MAX)
    );
    """)
    
    # Projects table
    cursor.execute("""
    IF OBJECT_ID('Projects', 'U') IS NOT NULL DROP TABLE Projects;
    CREATE TABLE Projects (
        ID NVARCHAR(255) PRIMARY KEY,
        Slug NVARCHAR(255),
        Name NVARCHAR(255),
        Architecture NVARCHAR(MAX),
        Complexity NVARCHAR(100),
        Scalability NVARCHAR(MAX),
        Deployment NVARCHAR(MAX),
        Security NVARCHAR(MAX)
    );
    """)
    
    # Interview Questions table
    cursor.execute("""
    IF OBJECT_ID('InterviewQuestions', 'U') IS NOT NULL DROP TABLE InterviewQuestions;
    CREATE TABLE InterviewQuestions (
        ID NVARCHAR(255) PRIMARY KEY,
        Name NVARCHAR(MAX),
        Description NVARCHAR(MAX),
        ExpectedAnswers NVARCHAR(MAX),
        Hints NVARCHAR(MAX),
        RelatedTopics NVARCHAR(MAX),
        CompanyRelevance NVARCHAR(MAX)
    );
    """)

    # User Progress table
    cursor.execute("""
    IF OBJECT_ID('UserProgress', 'U') IS NOT NULL DROP TABLE UserProgress;
    CREATE TABLE UserProgress (
        ID INT IDENTITY(1,1) PRIMARY KEY,
        UserID NVARCHAR(255) NOT NULL,
        ItemType NVARCHAR(50) NOT NULL, -- 'topic', 'project', 'interview'
        ItemID NVARCHAR(255) NOT NULL,
        CompletedAt DATETIME DEFAULT GETDATE(),
        UNIQUE(UserID, ItemType, ItemID)
    );
    """)

def migrate():
    json_path = 'techlead_knowledge_graph.json'
    if not os.path.exists(json_path):
        print(f"❌ Error: {json_path} not found.")
        return

    print(f"📖 Loading {json_path}...")
    with open(json_path, 'r') as f:
        data = json.load(f)

    conn = get_connection()
    cursor = conn.cursor()
    cursor.fast_executemany = True # High-speed bulk inserts
    
    try:
        create_schema(cursor)
        conn.commit()
        
        # Insert Domains
        print("📥 Migrating Domains...")
        domain_sql = "INSERT INTO Domains (ID, Slug, Name, Description, TopicCount) VALUES (?, ?, ?, ?, ?)"
        domain_data = [(d['id'], d.get('slug'), d['name'], d['description'], d.get('topic_count', 0)) for d in data['domains']]
        cursor.executemany(domain_sql, domain_data)
        
        # Insert Topics (Batching for stability)
        print("📥 Migrating Topics (5000+ nodes)...")
        topic_sql = """
        INSERT INTO Topics (
            ID, DomainID, Slug, Name, ShortDescription, LongDescription, 
            InternalWorking, Tradeoffs, FailureModes, OperationalEconomics, 
            IndustryStandard, LearningOrder, Category, RelatedTopics
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        
        batch_size = 500
        topics = data['topics']
        for i in range(0, len(topics), batch_size):
            batch = topics[i:i + batch_size]
            batch_data = []
            for t in batch:
                batch_data.append((
                    t['id'], t['domain_id'], t['slug'], t['name'], t['short_description'], t.get('long_description'),
                    t.get('internal_working'), json.dumps(t.get('tradeoffs', [])), 
                    json.dumps(t.get('failure_modes', [])), t.get('operational_economics'),
                    t.get('industry_standard'), t['learning_order'], t.get('subcategory'),
                    json.dumps(t.get('related_topic_ids', []) + t.get('dependency_ids', []))
                ))
            cursor.executemany(topic_sql, batch_data)
            print(f"   - Synced {min(i + batch_size, len(topics))} / {len(topics)} topics")
            
        # Insert Projects
        print("📥 Migrating Projects...")
        project_sql = """
        INSERT INTO Projects (ID, Slug, Name, Architecture, Complexity, Scalability, Deployment, Security)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """
        project_data = []
        for p in data['projects']:
            project_data.append((
                p['id'], p['slug'], p['name'], p['architecture'], p['complexity'],
                p['scalability'], p['deployment'], p['security']
            ))
        cursor.executemany(project_sql, project_data)

        # Insert Interview Questions
        print("📥 Migrating Interview Questions...")
        iq_sql = "INSERT INTO InterviewQuestions (ID, Name, Description, ExpectedAnswers, Hints, RelatedTopics, CompanyRelevance) VALUES (?, ?, ?, ?, ?, ?, ?)"
        iq_data = []
        for q in data['interview_questions']:
            iq_data.append((
                q['id'], q['name'], q['description'], 
                json.dumps(q.get('expected_answers', [])), 
                json.dumps(q.get('hints', [])),
                json.dumps(q.get('related_topics', [])),
                json.dumps(q.get('company_relevance', []))
            ))
        cursor.executemany(iq_sql, iq_data)

        conn.commit()
        print("✅ Migration Successful!")
        
    except Exception as e:
        print(f"❌ Migration Failed: {e}")
        conn.rollback()
    finally:
        cursor.close()
        conn.close()

if __name__ == "__main__":
    migrate()
