"""Skill data."""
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
