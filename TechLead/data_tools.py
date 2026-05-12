"""Tools and Frameworks data."""

def get_tools():
    tools = ["Docker", "Kubernetes", "Terraform", "PostgreSQL", "Redis", "Kafka", "Prometheus", "Vault"]
    return [{
        "id": f"tool_{t.lower()}",
        "slug": t.lower(),
        "name": t,
        "description": f"Industry standard tool for {t}.",
        "created_at": "2026-05-10T22:35:00Z",
        "updated_at": "2026-05-10T22:35:00Z",
        "difficulty": "Medium",
        "category": "Tooling",
        "tags": ["production", "devops"],
        "status": "active"
    } for t in tools]

def get_frameworks():
    fws = ["React", "Next.js", "Spring Boot", "FastAPI", "Django", "PyTorch", "TensorFlow"]
    return [{
        "id": f"fw_{f.lower().replace('.', '')}",
        "slug": f.lower().replace('.', ''),
        "name": f,
        "description": f"Powerful framework: {f}.",
        "created_at": "2026-05-10T22:35:00Z",
        "updated_at": "2026-05-10T22:35:00Z",
        "difficulty": "Medium",
        "category": "Framework",
        "tags": ["web", "backend", "ai"],
        "status": "active"
    } for f in fws]
