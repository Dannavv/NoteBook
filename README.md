# TechLead Pro Platform

A comprehensive knowledge graph and roadmap ecosystem for engineering leadership and technical mastery.

## Tech Stack
- **Backend**: Flask (Python)
- **Database**: Azure SQL (MSSQL) with `pyodbc`
- **Frontend**: Vanilla JS, HTML5, CSS3 (Custom Design System)

## Features
- **Ecosystem Explorer**: Deep dive into 5,000+ engineering topics across 100+ domains.
- **Project Bank**: Architecturally curated projects with scalability blueprints.
- **Interview Prep**: Targeted technical questions with Tech Lead-level solutions.
- **Dark Mode**: Native system-aware and manual theme switching.
- **Persistent DB**: Optimized connection pooling for high-performance data retrieval.

## Setup
1. Clone the repository.
2. Create a virtual environment: `python3 -m venv .venv && source .venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Configure `.env` with your Azure SQL credentials.
5. Run the migration: `cd TechLead && python3 migrate_to_db.py`
6. Start the server: `python3 TechLead/server.py`
7. Open `http://localhost:5000` in your browser.

## Project Structure
- `Platform/`: Frontend assets (HTML, CSS, JS)
- `TechLead/`: Backend logic and data migration scripts
- `techlead_knowledge_graph.json`: Source data (used for migration)
# NoteBook
