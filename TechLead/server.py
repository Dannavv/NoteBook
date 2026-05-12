import os
import json
from pathlib import Path

import pyodbc
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv(dotenv_path='../.env')

app = Flask(__name__, static_folder='../Platform', static_url_path='')
CORS(app)

# JSON path is preserved for reference but no longer needed at runtime
KNOWLEDGE_GRAPH_PATH = Path(__file__).resolve().parent / 'techlead_knowledge_graph.json'

# Lookup dictionaries are no longer needed as all data is in SQL
DOMAIN_LOOKUP = {} # Will be populated once if needed for slug resolution, but better to query DB

@app.route('/')
def index():
    return app.send_static_file('index.html')

# Database Configuration
DB_CONFIG = {
    'server': os.getenv('DB_SERVER'),
    'port': os.getenv('DB_PORT'),
    'database': os.getenv('DB_NAME'),
    'user': os.getenv('DB_USER'),
    'pass': os.getenv('DB_PASSWORD')
}

def get_conn_str():
    return f"DRIVER={{ODBC Driver 18 for SQL Server}};SERVER={DB_CONFIG['server']},{DB_CONFIG['port']};DATABASE={DB_CONFIG['database']};UID={DB_CONFIG['user']};PWD={DB_CONFIG['pass']};Encrypt=yes;TrustServerCertificate=yes;"

class DatabaseManager:
    _connection = None

    @classmethod
    def get_conn(cls):
        if cls._connection is None:
            print("🔌 Establishing persistent connection to Azure SQL...", flush=True)
            cls._connection = pyodbc.connect(get_conn_str())
        else:
            try:
                # Quick health check
                cls._connection.cursor().execute("SELECT 1")
            except (pyodbc.Error, AttributeError):
                print("🔄 Re-establishing lost database connection...", flush=True)
                cls._connection = pyodbc.connect(get_conn_str())
        return cls._connection

def get_db():
    """Helper to get a cursor and ensure connection is alive."""
    conn = DatabaseManager.get_conn()
    return conn, conn.cursor()

def parse_json_list(value):
    if isinstance(value, list):
        return value
    if value in (None, ''):
        return []

    try:
        return json.loads(value)
    except (TypeError, json.JSONDecodeError):
        return []


def row_to_dict(cursor, row):
    columns = [column[0].lower() for column in cursor.description]
    return dict(zip(columns, row))


def resolve_domain_id(domain_value):
    if not domain_value or domain_value == 'all':
        return None
    # We'll do a quick DB check if it's a slug
    conn, cursor = get_db()
    cursor.execute("SELECT ID FROM Domains WHERE Slug = ?", (domain_value,))
    row = cursor.fetchone()
    if row:
        return row[0]
    return domain_value

@app.route('/api/progress', methods=['GET'])
def get_progress():
    user_id = request.args.get('user', 'Arpit')
    conn, cursor = get_db()
    cursor.execute("SELECT ItemType, ItemID FROM UserProgress WHERE UserID = ?", (user_id,))
    rows = cursor.fetchall()
    
    results = {}
    for itype, iid in rows:
        if itype not in results:
            results[itype] = []
        results[itype].append(iid)
    return jsonify(results)

@app.route('/api/progress', methods=['POST'])
def toggle_progress():
    data = request.json
    user_id = data.get('user', 'Arpit')
    item_type = data.get('type')
    item_id = data.get('id')
    
    if not all([item_type, item_id]):
        return jsonify({"error": "Missing type or id"}), 400
        
    conn, cursor = get_db()
    # Check if exists
    cursor.execute("SELECT ID FROM UserProgress WHERE UserID = ? AND ItemType = ? AND ItemID = ?", (user_id, item_type, item_id))
    exists = cursor.fetchone()
    
    if exists:
        cursor.execute("DELETE FROM UserProgress WHERE UserID = ? AND ItemType = ? AND ItemID = ?", (user_id, item_type, item_id))
        status = "removed"
    else:
        cursor.execute("INSERT INTO UserProgress (UserID, ItemType, ItemID) VALUES (?, ?, ?)", (user_id, item_type, item_id))
        status = "added"
        
    conn.commit()
    return jsonify({"status": status, "user": user_id, "id": item_id})

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        "status": "online",
        "service": "TechLead API",
        "endpoints": ["/api/stats", "/api/domains", "/api/topics", "/api/projects", "/api/interview"]
    })

@app.route('/api/stats', methods=['GET'])
def get_stats():
    conn, cursor = get_db()
    cursor.execute("SELECT (SELECT COUNT(*) FROM Topics), (SELECT COUNT(*) FROM Domains)")
    t_count, d_count = cursor.fetchone()
    return jsonify({
        "topics": t_count,
        "domains": d_count,
        "rels": t_count * 3
    })

@app.route('/api/domains', methods=['GET'])
def get_domains():
    conn, cursor = get_db()
    cursor.execute("SELECT ID, Slug, Name, Description, TopicCount FROM Domains ORDER BY Name")
    columns = [column[0].lower() for column in cursor.description]
    results = [dict(zip(columns, row)) for row in cursor.fetchall()]
    return jsonify(results)

@app.route('/api/topics', methods=['GET'])
def get_topics():
    user_id = request.args.get('user', 'Arpit')
    domain_id = resolve_domain_id(request.args.get('domain'))
    domains_list = request.args.get('domains', '') # Comma-separated list of IDs
    query = request.args.get('q', '').lower()
    
    conn, cursor = get_db()
    
    # Get completed IDs for this user
    cursor.execute("SELECT ItemID FROM UserProgress WHERE UserID = ? AND ItemType = 'topic'", (user_id,))
    completed_ids = {row[0] for row in cursor.fetchall()}
    
    sql = "SELECT * FROM Topics WHERE 1=1"
    params = []
    
    if domain_id and domain_id != 'all':
        sql += " AND DomainID = ?"
        params.append(domain_id)
    elif domains_list:
        ids = [d.strip() for d in domains_list.split(',') if d.strip()]
        if ids:
            placeholders = ','.join(['?'] * len(ids))
            sql += f" AND DomainID IN ({placeholders})"
            params.extend(ids)
    
    if query:
        sql += " AND (Name LIKE ? OR ShortDescription LIKE ?)"
        params.extend([f'%{query}%', f'%{query}%'])
        
    cursor.execute(sql, params)
    rows = cursor.fetchall()
    
    results = []
    for row in rows:
        item = row_to_dict(cursor, row)
        results.append({
            "id": item.get('id'),
            "domain_id": item.get('domainid'),
            "domainid": item.get('domainid'),
            "slug": item.get('slug'),
            "name": item.get('name'),
            "short_description": item.get('shortdescription'),
            "long_description": item.get('longdescription'),
            "internal_working": item.get('internalworking'),
            "tradeoffs": parse_json_list(item.get('tradeoffs')),
            "failure_modes": parse_json_list(item.get('failuremodes')),
            "operational_economics": item.get('operationaleconomics'),
            "industry_standard": item.get('industrystandard'),
            "learning_order": item.get('learningorder'),
            "category": item.get('category'),
            "related_topic_ids": parse_json_list(item.get('relatedtopics')),
            "dependency_ids": [],
            "completed": item.get('id') in completed_ids
        })
        
    return jsonify(results)

@app.route('/api/projects', methods=['GET'])
def get_projects():
    user_id = request.args.get('user', 'Arpit')
    complexity = request.args.get('complexity')
    query = request.args.get('q', '').lower()
    
    conn, cursor = get_db()
    
    # Get completed IDs for this user
    cursor.execute("SELECT ItemID FROM UserProgress WHERE UserID = ? AND ItemType = 'project'", (user_id,))
    completed_ids = {row[0] for row in cursor.fetchall()}
    
    sql = "SELECT * FROM Projects WHERE 1=1"
    params = []
    
    if complexity and complexity != 'all':
        sql += " AND Complexity = ?"
        params.append(complexity)
        
    if query:
        sql += " AND (Name LIKE ? OR Architecture LIKE ?)"
        params.extend([f'%{query}%', f'%{query}%'])
        
    cursor.execute(sql, params)
    results = []
    for row in cursor.fetchall():
        item = row_to_dict(cursor, row)
        item['completed'] = item.get('id') in completed_ids
        results.append(item)
    return jsonify(results)


@app.route('/api/interview', methods=['GET'])
def get_interview():
    user_id = request.args.get('user', 'Arpit')
    query = request.args.get('q', '').lower()
    company = request.args.get('company', '').strip().lower()
    
    conn, cursor = get_db()
    
    # Get completed IDs for this user
    cursor.execute("SELECT ItemID FROM UserProgress WHERE UserID = ? AND ItemType = 'interview'", (user_id,))
    completed_ids = {row[0] for row in cursor.fetchall()}
    
    sql = "SELECT * FROM InterviewQuestions WHERE 1=1"
    params = []
    
    if query:
        sql += " AND (Name LIKE ? OR Description LIKE ?)"
        params.extend([f'%{query}%', f'%{query}%'])
        
    cursor.execute(sql, params)
    results = []
    for row in cursor.fetchall():
        item = row_to_dict(cursor, row)
        
        normalized = {
            **item,
            "expected_answers": parse_json_list(item.get('expectedanswers')),
            "hints": parse_json_list(item.get('hints')),
            "related_topics": parse_json_list(item.get('relatedtopics')),
            "company_relevance": parse_json_list(item.get('companyrelevance')),
            "completed": item.get('id') in completed_ids
        }

        if company and not any(company == entry.lower() for entry in normalized['company_relevance']):
            continue

        results.append(normalized)

    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
