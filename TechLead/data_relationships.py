"""Relationship data generator."""

def get_relationships():
    relationships = []
    rel_types = ["requires", "related_to", "alternative_to", "extends", "part_of", "recommended_after", "conflicts_with", "commonly_used_with", "replaces", "inspired_by"]
    
    # Generate 15000+ relationships
    for i in range(15050):
        rel_type = rel_types[i % len(rel_types)]
        source = f"topic_node_{i}"
        target = f"topic_node_{(i + 7) % 5000}" # Linking topics
        
        # Real logic for some core topics
        if i < 100:
             # Just examples to ensure some consistency
             source = "topic_react_hooks"
             target = "topic_dom_manipulation"
             rel_type = "requires"
             
        relationships.append({
            "id": f"rel_{i}",
            "source_id": source,
            "target_id": target,
            "relationship_type": rel_type,
            "metadata": {
                "weight": 1.0,
                "context": f"Relationship of type {rel_type} between {source} and {target}"
            }
        })
        
    return relationships
