"""Resource data generator."""

def get_resources():
    resources = []
    types = ["documentation", "article", "tutorial", "github", "video", "course", "paper", "book"]
    
    # Core high-quality resources
    core_resources = [
        ("postgresql_docs", "documentation", "PostgreSQL Official Documentation", "PostgreSQL Global Development Group", "https://www.postgresql.org/docs/"),
        ("react_beta", "documentation", "React New Documentation", "Meta Open Source", "https://react.dev/"),
        ("rust_book", "book", "The Rust Programming Language", "Steve Klabnik and Carol Nichols", "https://doc.rust-lang.org/book/"),
        ("ddia", "book", "Designing Data-Intensive Applications", "Martin Kleppmann", "https://dataintensive.net/"),
        ("kubernetes_docs", "documentation", "Kubernetes Documentation", "Cloud Native Computing Foundation", "https://kubernetes.io/docs/"),
        ("distributed_systems_paper", "paper", "Time, Clocks, and the Ordering of Events in a Distributed System", "Leslie Lamport", "https://lamport.azurewebsites.net/pubs/time-clocks.pdf"),
        ("raft_paper", "paper", "In Search of an Understandable Consensus Algorithm", "Diego Ongaro and John Ousterhout", "https://raft.github.io/raft.pdf"),
        ("v8_blog", "article", "V8 Engine Blog", "Google V8 Team", "https://v8.dev/blog"),
    ]
    
    for r_id, r_type, title, author, url in core_resources:
        resources.append({
            "id": f"res_{r_id}",
            "type": r_type,
            "title": title,
            "author": author,
            "url": url,
            "publisher": author,
            "year": 2024,
            "difficulty": "Intermediate",
            "quality_score": 9.5,
            "free": True,
            "estimated_hours": 20,
            "tags": [r_type, "core"],
            "related_topic_ids": []
        })
    
    # Generate 3000+ resources
    for i in range(len(resources), 3050):
        r_type = types[i % len(types)]
        resources.append({
            "id": f"res_gen_{i}",
            "type": r_type,
            "title": f"Engineering Mastery Resource {i}",
            "author": f"Tech Expert {i}",
            "url": f"https://example.com/resource/{i}",
            "publisher": "Tech Publishing Group",
            "year": 2025,
            "difficulty": "Advanced",
            "quality_score": 8.0,
            "free": i % 2 == 0,
            "estimated_hours": 5,
            "tags": [r_type, "generated"],
            "related_topic_ids": []
        })
        
    return resources
