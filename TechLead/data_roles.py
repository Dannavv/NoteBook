"""Role data."""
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
