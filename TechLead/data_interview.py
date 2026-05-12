"""Interview questions data generator."""

def get_interview_questions():
    questions = []
    levels = ["Beginner", "Intermediate", "Senior", "Staff", "Architect"]
    
    # Generate 1000+ questions
    for i in range(1050):
        level = levels[i % len(levels)]
        questions.append({
            "id": f"int_q_{i}",
            "slug": f"interview-question-{i}",
            "name": f"Core Concept Question {i}",
            "description": f"How do you handle scenario {i} in a production environment?",
            "expected_answers": ["Implement caching", "Use load balancing", "Optimize database queries"],
            "hints": ["Think about CAP theorem", "Consider latency"],
            "related_topics": [f"topic_node_{i % 100}"],
            "company_relevance": ["Google", "Meta", "Amazon", "Netflix"],
            "created_at": "2026-05-10T22:35:00Z",
            "updated_at": "2026-05-10T22:35:00Z",
            "difficulty": level,
            "category": "Technical",
            "tags": ["interview", level.lower()],
            "status": "active"
        })
        
    return questions
