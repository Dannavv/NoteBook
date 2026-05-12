"""Reference data: Papers, Books, Courses, Videos."""

def get_papers():
    return [{
        "id": "paper_raft",
        "slug": "raft-consensus",
        "name": "In Search of an Understandable Consensus Algorithm",
        "description": "The Raft consensus algorithm.",
        "created_at": "2026-05-10T22:35:00Z",
        "updated_at": "2026-05-10T22:35:00Z",
        "difficulty": "Hard",
        "category": "Academic",
        "tags": ["distributed", "consensus"],
        "status": "active"
    }]

def get_books():
    return [{
        "id": "book_ddia",
        "slug": "ddia",
        "name": "Designing Data-Intensive Applications",
        "description": "The big data systems bible.",
        "created_at": "2026-05-10T22:35:00Z",
        "updated_at": "2026-05-10T22:35:00Z",
        "difficulty": "Hard",
        "category": "Literature",
        "tags": ["architecture", "data"],
        "status": "active"
    }]

def get_courses():
    return [{
        "id": "course_mit_dist",
        "slug": "mit-6-824",
        "name": "MIT 6.824: Distributed Systems",
        "description": "World-class distributed systems course.",
        "created_at": "2026-05-10T22:35:00Z",
        "updated_at": "2026-05-10T22:35:00Z",
        "difficulty": "Extreme",
        "category": "Education",
        "tags": ["mit", "distributed"],
        "status": "active"
    }]

def get_videos():
    return [{
        "id": "video_system_design",
        "slug": "system-design-intro",
        "name": "System Design Interview Introduction",
        "description": "High-level overview of system design.",
        "created_at": "2026-05-10T22:35:00Z",
        "updated_at": "2026-05-10T22:35:00Z",
        "difficulty": "Medium",
        "category": "Visual",
        "tags": ["interview", "design"],
        "status": "active"
    }]
