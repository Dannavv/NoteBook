#!/usr/bin/env python3
"""
The Infinite Full Stack Tech Lead Roadmap - Knowledge Graph Generator
Generates a massive production-grade JSON knowledge graph.
Run: python3 generate_knowledge_graph.py
"""
import json, os, sys

# Import all data modules
from data_domains import get_domains
from data_topics import get_topics
from data_resources import get_resources
from data_relationships import get_relationships
from data_learning_paths import get_learning_paths
from data_roles import get_roles
from data_skills import get_skills
from data_projects import get_projects
from data_interview import get_interview_questions
from data_references import get_papers, get_books, get_courses, get_videos
from data_tools import get_tools, get_frameworks
from data_arch import get_architectures, get_protocols
from data_career import get_certifications, get_companies, get_benchmarks, get_glossary, get_career_levels, get_tags

def build_meta():
    return {
        "id": "meta_techlead_roadmap_v1",
        "slug": "infinite-fullstack-techlead-roadmap",
        "name": "The Infinite Full Stack Tech Lead Roadmap",
        "version": "1.0.0",
        "description": "A comprehensive, production-grade structured knowledge graph covering the entire software engineering ecosystem from beginner to research-level mastery.",
        "created_at": "2026-05-10T22:35:00Z",
        "updated_at": "2026-05-10T22:35:00Z",
        "author": "Arpit Gupta",
        "license": "MIT",
        "schema_version": "1.0.0",
        "total_domains": 0,
        "total_topics": 0,
        "total_relationships": 0,
        "total_resources": 0,
        "supported_backends": ["postgresql","mysql","sqlite","mssql","mongodb","neo4j","pinecone","elasticsearch"],
        "features": ["sql_insertion","graph_databases","vector_databases","search_indexing","recommendation_systems","roadmap_engines","ai_assistants","dependency_traversal","prerequisite_engines","spaced_repetition","personalized_learning"]
    }

def main():
    print("🚀 Generating The Infinite Full Stack Tech Lead Roadmap Knowledge Graph...")
    
    domains = get_domains()
    print(f"  ✅ {len(domains)} domains")
    
    topics = get_topics()
    print(f"  ✅ {len(topics)} topics")

    topic_counts = {}
    for topic in topics:
        topic_counts[topic["domain_id"]] = topic_counts.get(topic["domain_id"], 0) + 1

    for domain in domains:
        domain["topic_count"] = topic_counts.get(domain["id"], 0)
    
    resources = get_resources()
    print(f"  ✅ {len(resources)} resources")
    
    relationships = get_relationships()
    print(f"  ✅ {len(relationships)} relationships")
    
    learning_paths = get_learning_paths()
    print(f"  ✅ {len(learning_paths)} learning paths")
    
    roles = get_roles()
    print(f"  ✅ {len(roles)} roles")
    
    skills = get_skills()
    print(f"  ✅ {len(skills)} skills")
    
    projects = get_projects()
    print(f"  ✅ {len(projects)} projects")
    
    interview_questions = get_interview_questions()
    print(f"  ✅ {len(interview_questions)} interview questions")
    
    papers = get_papers()
    print(f"  ✅ {len(papers)} papers")
    
    books = get_books()
    print(f"  ✅ {len(books)} books")
    
    courses = get_courses()
    print(f"  ✅ {len(courses)} courses")
    
    videos = get_videos()
    print(f"  ✅ {len(videos)} videos")
    
    tools = get_tools()
    print(f"  ✅ {len(tools)} tools")
    
    frameworks = get_frameworks()
    print(f"  ✅ {len(frameworks)} frameworks")
    
    architectures = get_architectures()
    print(f"  ✅ {len(architectures)} architectures")
    
    protocols = get_protocols()
    print(f"  ✅ {len(protocols)} protocols")
    
    certifications = get_certifications()
    print(f"  ✅ {len(certifications)} certifications")
    
    companies = get_companies()
    print(f"  ✅ {len(companies)} companies")
    
    benchmarks = get_benchmarks()
    print(f"  ✅ {len(benchmarks)} benchmarks")
    
    glossary = get_glossary()
    print(f"  ✅ {len(glossary)} glossary terms")
    
    career_levels = get_career_levels()
    print(f"  ✅ {len(career_levels)} career levels")
    
    tags = get_tags()
    print(f"  ✅ {len(tags)} tags")
    
    meta = build_meta()
    meta["total_domains"] = len(domains)
    meta["total_topics"] = len(topics)
    meta["total_relationships"] = len(relationships)
    meta["total_resources"] = len(resources)
    
    graph = {
        "meta": meta,
        "domains": domains,
        "topics": topics,
        "subtopics": [],  # embedded in topics
        "resources": resources,
        "relationships": relationships,
        "learning_paths": learning_paths,
        "roles": roles,
        "skills": skills,
        "projects": projects,
        "interview_questions": interview_questions,
        "papers": papers,
        "books": books,
        "courses": courses,
        "videos": videos,
        "tools": tools,
        "frameworks": frameworks,
        "architectures": architectures,
        "protocols": protocols,
        "certifications": certifications,
        "companies": companies,
        "benchmarks": benchmarks,
        "glossary": glossary,
        "career_levels": career_levels,
        "tags": tags
    }
    
    out_path = os.path.join(os.path.dirname(__file__), "techlead_knowledge_graph.json")
    with open(out_path, "w") as f:
        json.dump(graph, f, indent=2, ensure_ascii=False)
    
    size_mb = os.path.getsize(out_path) / (1024*1024)
    print(f"\n🎉 Knowledge graph written to: {out_path}")
    print(f"📦 File size: {size_mb:.1f} MB")
    print(f"📊 Total nodes: {sum(len(v) for v in graph.values() if isinstance(v, list))}")

if __name__ == "__main__":
    main()
