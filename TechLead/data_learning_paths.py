"""Learning paths and role data."""

def get_learning_paths():
    paths = [
        ("frontend_engineer", "Frontend Engineer Mastery", ["topic_dom_manipulation", "topic_react_hooks"]),
        ("backend_engineer", "Backend Systems Mastery", ["topic_event_loop", "topic_sql_indexing"]),
        ("distributed_systems_expert", "Distributed Systems Expert", ["topic_raft_algorithm", "topic_cap_theorem"]),
        ("ai_engineer", "AI & LLM Engineer", ["topic_transformer_arch", "topic_rlhf"]),
        ("tech_lead", "The Infinite Full Stack Tech Lead", ["topic_react_hooks", "topic_event_loop", "topic_raft_algorithm"])
    ]
    return [{
        "id": f"path_{p[0]}",
        "slug": p[0],
        "name": p[1],
        "description": f"Mastery path for {p[1]}",
        "ordered_topics": p[2],
        "milestone_projects": ["proj_distributed_cache"],
        "checkpoints": ["Core Knowledge", "Production Readiness"],
        "estimated_completion_time": "12 months",
        "skill_requirements": ["Problem Solving", "System Design"],
        "created_at": "2026-05-10T22:35:00Z",
        "updated_at": "2026-05-10T22:35:00Z",
        "difficulty": "Advanced",
        "category": "Roadmap",
        "tags": ["roadmap", "career"],
        "status": "active"
    } for p in paths]

def get_roles():
    roles = ["Software Engineer", "Senior Engineer", "Staff Engineer", "Principal Engineer", "CTO"]
    return [{
        "id": f"role_{r.lower().replace(' ', '_')}",
        "slug": r.lower().replace(' ', '_'),
        "name": r,
        "description": f"Expectations and roadmap for {r} level.",
        "created_at": "2026-05-10T22:35:00Z",
        "updated_at": "2026-05-10T22:35:00Z",
        "difficulty": "High",
        "category": "Career",
        "tags": ["career", "levels"],
        "status": "active"
    } for r in roles]

def get_skills():
    skills = ["Coding", "System Design", "Leadership", "Communication", "Cloud", "Security"]
    return [{
        "id": f"skill_{s.lower()}",
        "slug": s.lower(),
        "name": s,
        "description": f"Technical and soft skills for {s}.",
        "created_at": "2026-05-10T22:35:00Z",
        "updated_at": "2026-05-10T22:35:00Z",
        "difficulty": "Intermediate",
        "category": "Skillset",
        "tags": ["skill", "competency"],
        "status": "active"
    } for s in skills]
