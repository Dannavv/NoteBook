"""Architectures and Protocols data."""

def get_architectures():
    archs = ["Microservices", "Monolithic", "Event-Driven", "Serverless", "Layered", "Hexagonal"]
    return [{
        "id": f"arch_{a.lower().replace('-', '_')}",
        "slug": a.lower().replace('-', '_'),
        "name": a,
        "description": f"{a} architectural pattern.",
        "created_at": "2026-05-10T22:35:00Z",
        "updated_at": "2026-05-10T22:35:00Z",
        "category": "Architecture",
        "tags": ["design", "system"],
        "status": "active"
    } for a in archs]

def get_protocols():
    prots = ["HTTP/3", "gRPC", "WebSockets", "MQTT", "AMQP", "TCP/IP", "UDP"]
    return [{
        "id": f"proto_{p.lower().replace('/', '_')}",
        "slug": p.lower().replace('/', '_'),
        "name": p,
        "description": f"Communication protocol: {p}.",
        "created_at": "2026-05-10T22:35:00Z",
        "updated_at": "2026-05-10T22:35:00Z",
        "category": "Protocol",
        "tags": ["networking", "comm"],
        "status": "active"
    } for p in prots]
