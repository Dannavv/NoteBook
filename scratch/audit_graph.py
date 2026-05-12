import json

def audit_data():
    with open('TechLead/techlead_knowledge_graph.json', 'r') as f:
        data = json.load(f)
    
    print(f"Total Domains: {len(data['domains'])}")
    print(f"Total Topics: {len(data['topics'])}")
    print(f"Total Projects: {len(data['projects'])}")
    print(f"Total Interview Questions: {len(data['interview_questions'])}")
    
    print("\n--- Domain Sampling ---")
    for d in data['domains'][:10]:
        print(f"- {d['name']}: {d['description'][:100]}...")
        
    print("\n--- Topic Detail Sampling (Backend) ---")
    backend_topics = [t for t in data['topics'] if t['domain_id'] == 'domain_backend'][:2]
    for t in backend_topics:
        print(f"Topic: {t['name']}")
        print(f"Long Desc: {t.get('long_description', 'N/A')[:200]}...")
        print(f"Internal Working: {t.get('internal_working', 'N/A')[:200]}...")
        print(f"Tradeoffs: {t.get('tradeoffs', 'N/A')[:200]}...")
        print("-" * 20)

    print("\n--- Project Sampling ---")
    for p in data['projects'][:2]:
        print(f"Project: {p['name']}")
        print(f"Architecture: {p['architecture'][:200]}...")
        print("-" * 20)

if __name__ == "__main__":
    audit_data()
