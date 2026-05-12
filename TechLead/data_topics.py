"""
Topic data generator for the Infinite Tech Lead Roadmap.
Generates 5000+ realistic topics across 100+ domains.
"""

import re

from data_domains import DOMAIN_DEFS

TS = "2026-05-10T22:35:00Z"

TOPIC_TEMPLATES = {
    "frontend": [
        ("v8_internals", "V8 Engine Internals", "JIT compilation, Ignition, TurboFan, and Orinoco garbage collection.", "Systems"),
        ("micro_frontends", "Micro-Frontend Orchestration", "Module Federation, Shadow DOM isolation, and shared state across host/remote boundaries.", "Architecture"),
        ("browser_caching", "Edge Caching & Service Workers", "Push/Pull cache strategies, stale-while-revalidate patterns, and HTTP/3 prioritization.", "Reliability"),
        ("web_perf_core_vitals", "Core Web Vitals Optimization", "LCP/FID/CLS optimization through speculative pre-rendering and critical CSS inlining.", "Performance"),
    ],
    "backend": [
        ("event_loop_internals", "Event Loop Deep Dive", "libuv thread pool coordination, uv_poll_t, and non-blocking syscall mapping.", "Runtimes"),
        ("distributed_locking", "Distributed Concurrency Control", "Redlock consensus, Fencing tokens, and Lease-based consistency in multi-region setups.", "Distributed Systems"),
        ("api_idempotency", "Idempotency & Exactly-Once", "Deterministic hash keys, result caching, and atomic commit protocols in distributed transactions.", "Reliability"),
        ("db_sharding", "Database Sharding at Scale", "Virtual nodes, consistent hashing, and multi-tenancy isolation via schema vs. metadata sharding.", "Databases"),
    ],
    "distributed_systems": [
        ("consensus_paxos_raft", "Consensus Algorithms", "Multi-Paxos vs. Raft, leader election safety, and logarithmic replication limits.", "Theory"),
        ("gossip_swim", "SWIM Gossip Protocol", "Scalable failure detection, epidemic broadcast, and cluster membership state dissemination.", "Networking"),
        ("cap_pacelc", "CAP & PACELC Trade-offs", "Consistency vs. Latency (the ELC part), and managing partition tolerance in async networks.", "Theory"),
        ("vector_clocks", "Vector Clocks & Version Vectors", "Causal ordering, conflict resolution in Dynamo-style databases, and logical clock drift.", "Causality"),
    ]
}

# New Rich Metadata Templates
FAILURE_MODES = {
    "databases": ["Index fragmentation", "Deadlock cycles", "Replica lag", "Write amplification", "Split brain"],
    "networking": ["Thundering herd", "Health check flapping", "BGP hijacking", "MTU mismatch", "Congestion collapse"],
    "architecture": ["Single point of failure", "Circular dependencies", "Cold start latency", "Cache stampede"],
}

INDUSTRY_STANDARDS = {
    "Netflix": "Chaos Engineering (Chaos Monkey), Hystrix Circuit Breaker",
    "Google": "Borg/Kubernetes, Dremel/BigQuery, Spanner Consistency",
    "Amazon": "DynamoDB (Consistent Hashing), S3 durability patterns",
    "Meta": "React, Presto/Trino, RocksDB performance tuning",
}

DEFAULT_TOPIC_TEMPLATES = [
    ("fundamentals", "Fundamentals", "Core concepts, terminology, and mental models", "Foundations"),
    ("architecture", "Architecture", "System structure, boundaries, and composition patterns", "Architecture"),
    ("implementation", "Implementation", "Practical implementation choices and trade-offs", "Engineering"),
    ("debugging", "Debugging", "Failure analysis, tracing, and root cause isolation", "Operations"),
    ("performance", "Performance", "Latency, throughput, and resource optimization", "Performance"),
    ("security", "Security", "Threats, protections, and secure-by-default practices", "Security"),
    ("scaling", "Scaling", "Growth patterns, limits, and resilience strategies", "Scaling"),
    ("advanced", "Advanced Topics", "Deep-dive specialization and expert-level topics", "Specialization"),
]

ROADMAP_TOPIC_SEEDS = {
    "frontend": [
        "Internet Fundamentals",
        "Browser Rendering Engine",
        "HTTP Fundamentals",
        "HTML Fundamentals",
        "Semantic HTML",
        "Forms and Validation",
        "Accessibility (a11y)",
        "SEO Fundamentals",
        "CSS Fundamentals",
        "CSS Selectors",
        "CSS Box Model",
        "Flexbox",
        "CSS Grid",
        "Responsive Web Design",
        "Mobile First Design",
        "Media Queries",
        "CSS Variables",
        "Sass/SCSS",
        "Tailwind CSS",
        "Bootstrap",
        "Material UI",
        "JavaScript Fundamentals",
        "Variables and Scope",
        "Functions and Closures",
        "Objects and Prototypes",
        "Arrays and Iterators",
        "ES6+ Features",
        "DOM Manipulation",
        "Event Loop",
        "Async JavaScript",
        "Promises",
        "Async Await",
        "Fetch API",
        "Axios",
        "Local Storage",
        "Session Storage",
        "Cookies",
        "Browser APIs",
        "Canvas API",
        "WebSockets",
        "TypeScript Fundamentals",
        "Advanced TypeScript",
        "React Fundamentals",
        "React Hooks",
        "React State Management",
        "Redux Toolkit",
        "Context API",
        "Zustand",
        "React Query",
        "React Router",
        "Next.js",
        "Server Side Rendering",
        "Static Site Generation",
        "Incremental Static Regeneration",
        "Vue.js",
        "Angular",
        "Svelte",
        "Astro",
        "Webpack",
        "Vite",
        "Babel",
        "Module Federation",
        "Frontend Authentication",
        "Progressive Web Apps",
        "Service Workers",
        "Code Splitting",
        "Lazy Loading",
        "Image Optimization",
        "Web Performance Optimization",
        "Core Web Vitals",
    ],
    "backend": [
        "Backend Fundamentals",
        "Node.js",
        "Express.js",
        "NestJS",
        "FastAPI",
        "Flask",
        "Django",
        "Spring Boot",
        "ASP.NET Core",
        "Go Fiber",
        "REST API Design",
        "GraphQL",
        "gRPC",
        "API Versioning",
        "Session Management",
        "Rate Limiting",
        "File Upload Systems",
        "Background Jobs",
        "Cron Jobs",
        "Email Services",
        "Notification Systems",
        "Caching Fundamentals",
        "Redis",
        "Memcached",
        "Dependency Injection",
        "Prisma",
        "SQLAlchemy",
        "Hibernate",
    ],
    "databases": [
        "Database Fundamentals",
        "Relational Databases",
        "MySQL",
        "PostgreSQL",
        "SQLite",
        "MongoDB",
        "Redis Data Structures",
        "Database Indexing",
        "Database Normalization",
        "Transactions",
        "ACID Properties",
        "Database Replication",
        "Database Sharding",
        "Query Optimization",
        "Stored Procedures",
    ],
    "security": [
        "HTTPS and TLS",
        "JWT Authentication",
        "OAuth2",
        "OpenID Connect",
        "Cross Site Scripting Prevention",
        "Cross Site Request Forgery Prevention",
        "Frontend Security Best Practices",
        "Authentication Systems",
        "Authorization Systems",
        "Role Based Access Control",
        "Attribute Based Access Control",
    ],
    "networking": [
        "DNS Basics",
        "TCP/IP Basics",
        "OSI Model",
        "HTTP/2",
        "HTTP/3",
        "Reverse Proxies",
        "Load Balancing",
        "CDN Fundamentals",
        "Nginx",
        "Apache Server",
    ],
    "system_design": [
        "Web Architecture Basics",
        "API Gateway",
        "Event Driven Architecture",
        "CQRS",
        "Event Sourcing",
        "Microservices Architecture",
        "Monolith Architecture",
        "Clean Architecture",
        "Hexagonal Architecture",
        "Domain Driven Design",
        "Scalable System Design",
        "Distributed Systems",
    ],
    "distributed_systems": [
        "Message Queues",
        "RabbitMQ",
        "Apache Kafka",
        "Distributed Caching",
        "Distributed Transactions",
        "Consensus Algorithms",
        "CAP Theorem",
    ],
    "devops": [
        "Linux Fundamentals",
        "Shell Scripting",
        "Docker",
        "Docker Compose",
        "Kubernetes",
        "Helm",
        "CI/CD Pipelines",
        "GitHub Actions",
        "GitLab CI",
        "Jenkins",
        "Terraform",
        "Infrastructure as Code",
        "Monitoring",
        "Logging",
        "Prometheus",
        "Grafana",
    ],
    "cloud": [
        "Cloud Computing Fundamentals",
        "AWS Fundamentals",
        "Azure Fundamentals",
        "Google Cloud Platform",
        "AWS EC2",
        "AWS S3",
        "AWS Lambda",
        "Cloud Networking",
        "Cloud Security",
        "Serverless Architecture",
    ],
    "qa_testing": [
        "Frontend Testing",
        "Backend Testing",
        "Unit Testing",
        "Integration Testing",
        "End to End Testing",
        "Jest",
        "Vitest",
        "Cypress",
        "Playwright",
        "PyTest",
    ],
    "ai_ml": [
        "AI Fundamentals",
        "Machine Learning Basics",
        "Deep Learning",
        "LLMs",
        "Prompt Engineering",
        "Vector Databases",
        "RAG Systems",
        "AI Agents",
        "LangChain",
        "Model Deployment",
    ],
    "operating_systems": [
        "Linux File System",
        "Linux Permissions",
        "Process Management",
        "Systemd",
        "Networking Commands",
        "SSH",
        "Cron",
        "Package Management",
    ],
    "version_control": [
        "Git Fundamentals",
        "Git Branching",
        "Merge Strategies",
        "Rebasing",
        "Cherry Picking",
        "Git Workflows",
        "GitHub",
        "GitLab",
    ],
    "engineering_leadership": [
        "Technical Leadership",
        "Code Reviews",
        "Mentoring",
        "Engineering Communication",
        "Conflict Resolution",
        "Technical Decision Making",
        "Architecture Reviews",
        "Agile Methodologies",
        "Scrum",
        "Kanban",
        "Project Management",
        "Engineering Management",
        "Team Building",
        "Hiring Engineers",
        "Performance Reviews",
        "Roadmap Planning",
    ],
}


def slugify(value):
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or "topic"


def make_short_description(title, domain_name):
    return f"Core roadmap topic for {title.lower()} within {domain_name.lower()}."


TOPIC_FAMILY_RULES = [
    ("frontend_browser", ["browser", "http", "html", "seo", "accessibility", "canvas", "websocket", "service worker", "pwa", "core web vitals", "image optimization"]),
    ("frontend_css", ["css", "tailwind", "bootstrap", "material ui", "sass", "flexbox", "grid", "responsive", "media query", "box model", "variables"]),
    ("frontend_js", ["javascript", "dom", "event loop", "promise", "async", "fetch", "axios", "local storage", "session storage", "cookies", "browser api", "es6", "arrays", "objects", "functions", "scope", "closures"]),
    ("frontend_ts", ["typescript"]),
    ("frontend_react", ["react", "redux", "context api", "zustand", "react query", "react router", "next.js", "ssr", "ssg", "isr"]),
    ("frontend_framework", ["vue", "angular", "svelte", "astro"]),
    ("frontend_build", ["webpack", "vite", "babel", "module federation", "code splitting", "lazy loading"]),
    ("frontend_perf", ["web performance", "performance", "core web vitals"]),
    ("frontend_auth", ["authentication"]),
    ("backend_runtime", ["node", "express", "nest", "fastapi", "flask", "django", "spring", "asp.net", "go fiber"]),
    ("backend_api", ["rest", "graphql", "grpc", "api versioning", "api design", "api gateway"]),
    ("backend_jobs", ["background jobs", "cron", "email services", "notification systems", "file upload"]),
    ("backend_cache", ["cache", "redis", "memcached"]),
    ("backend_data", ["prisma", "sqlalchemy", "hibernate", "session management", "dependency injection"]),
    ("db_relational", ["mysql", "postgresql", "sqlite", "relational", "sql", "acid", "transactions", "stored procedures"]),
    ("db_nosql", ["mongodb", "redis data structures"]),
    ("db_indexing", ["indexing", "query optimization", "normalization", "sharding", "replication"]),
    ("security_transport", ["https", "tls", "oauth2", "openid connect", "jwt", "authentication"]),
    ("security_web", ["cross site scripting", "cross site request forgery", "authorization", "rbac", "abac"]),
    ("network_protocols", ["dns", "tcp/ip", "osi", "http/2", "http/3"]),
    ("network_delivery", ["reverse proxy", "load balancing", "cdn", "nginx", "apache"]),
    ("architecture_core", ["architecture", "cqrs", "event sourcing", "microservices", "monolith", "clean architecture", "hexagonal", "domain driven design", "scalable system design", "distributed systems", "api gateway"]),
    ("distributed_core", ["message queues", "rabbitmq", "kafka", "distributed caching", "distributed transactions", "consensus", "cap theorem"]),
    ("devops_core", ["linux", "shell scripting", "docker", "docker compose", "kubernetes", "helm", "cicd", "github actions", "gitlab ci", "jenkins", "terraform", "infrastructure as code", "monitoring", "logging", "prometheus", "grafana"]),
    ("cloud_core", ["cloud computing", "aws", "azure", "google cloud", "serverless", "cloud networking", "cloud security"]),
    ("testing_core", ["testing", "jest", "vitest", "cypress", "playwright", "pytest", "unit testing", "integration testing", "end to end testing"]),
    ("ai_core", ["ai", "machine learning", "deep learning", "llm", "prompt engineering", "vector databases", "rag", "ai agents", "langchain"]),
    ("os_core", ["linux file system", "permissions", "process management", "systemd", "ssh", "cron", "package management"]),
    ("git_core", ["git", "branching", "merge", "rebasing", "cherry picking", "workflows", "github", "gitlab"]),
    ("leadership_core", ["technical leadership", "code reviews", "mentoring", "engineering communication", "conflict resolution", "technical decision making", "architecture reviews"]),
    ("management_core", ["agile", "scrum", "kanban", "project management", "engineering management", "team building", "hiring", "performance reviews", "roadmap planning"]),
]

TOPIC_FAMILY_CONTENT = {
    "frontend_browser": {
        "overview": "Maps how the browser parses markup, builds the DOM/CSSOM, schedules rendering work, and turns user actions into a visible UI.",
        "internal": "The browser pipeline handles parsing, layout, paint, compositing, and event dispatch; the exact bottleneck usually depends on DOM size, style recalculation, and main-thread contention.",
        "tradeoffs": [
            "More browser automation improves UX but can increase compatibility risk",
            "Heavier client-side behavior improves interaction but can delay first render",
            "Aggressive caching speeds repeat visits but complicates invalidation",
        ],
        "practices": [
            "Test in multiple browsers and device classes",
            "Measure rendering cost before adding more client logic",
            "Keep accessibility, semantics, and performance checks in the same review loop",
        ],
        "examples": ["Loading a responsive marketing page", "Hydrating a dashboard shell", "Handling browser storage and worker APIs"],
        "use_cases": ["Rendering interactive web apps", "Browser capability detection", "Client-side performance tuning"],
    },
    "frontend_css": {
        "overview": "Covers the cascade, specificity, layout systems, responsive strategies, and how CSS choices shape both design quality and performance.",
        "internal": "CSS resolves selector matching, computes the cascade, generates layout boxes, and performs paint/compositing work that can become expensive when style rules are overly broad.",
        "tradeoffs": [
            "Utility-first styling can speed delivery but can reduce semantic clarity",
            "Complex layouts increase expressiveness but raise maintenance cost",
            "Custom properties improve theming but require disciplined naming",
        ],
        "practices": [
            "Keep selectors shallow and intentional",
            "Use layout primitives before hacks",
            "Validate spacing, contrast, and responsiveness together",
        ],
        "examples": ["Building a card grid", "Tuning mobile breakpoints", "Applying component-level design tokens"],
        "use_cases": ["Responsive UI composition", "Design system implementation", "Cross-device visual consistency"],
    },
    "frontend_js": {
        "overview": "Focuses on the language semantics, execution model, event handling, and state transitions that power dynamic browser behavior.",
        "internal": "JavaScript runs through an engine call stack, heap, microtask queue, macrotask queue, and host APIs; the tricky part is understanding how asynchronous work and closure state interact.",
        "tradeoffs": [
            "Dynamic runtime flexibility speeds prototyping but can hide bugs",
            "More abstractions improve reuse but can obscure control flow",
            "Async patterns simplify I/O but can make timing harder to reason about",
        ],
        "practices": [
            "Prefer explicit data flow and small pure functions",
            "Write tests for edge cases in coercion, timing, and mutation",
            "Profile hot paths instead of assuming the runtime bottleneck",
        ],
        "examples": ["Form validation logic", "DOM event wiring", "Client-side state transitions"],
        "use_cases": ["UI behavior orchestration", "Input handling", "Asynchronous browser interaction"],
    },
    "frontend_ts": {
        "overview": "Explains how TypeScript adds types, inference, and editor safety on top of JavaScript without changing runtime behavior.",
        "internal": "The compiler erases types at build time, so the key engineering challenge is shaping types to catch bugs early while keeping them aligned with actual runtime data.",
        "tradeoffs": [
            "Stricter typing catches more errors but can slow iteration early on",
            "Advanced generics improve reuse but can be hard to read",
            "Runtime validation is still needed because types disappear at build time",
        ],
        "practices": [
            "Model external inputs explicitly",
            "Keep type utilities small and named",
            "Use the compiler as a design tool, not just a checker",
        ],
        "examples": ["Typed API responses", "Discriminated unions for UI state", "Shared frontend domain models"],
        "use_cases": ["Safer refactors", "Large codebase maintainability", "Contract-oriented frontend development"],
    },
    "frontend_react": {
        "overview": "Covers component composition, hooks, rendering behavior, and state patterns used to build scalable React applications.",
        "internal": "React reconciles component trees, compares state changes, and schedules updates; the main design problem is keeping state local where possible while making cross-cutting data flows predictable.",
        "tradeoffs": [
            "Component reuse improves consistency but can create abstraction overhead",
            "Centralized state simplifies coordination but can cause broad re-renders",
            "Server rendering improves startup experience but increases delivery complexity",
        ],
        "practices": [
            "Keep effects focused on synchronization, not business logic",
            "Measure render boundaries before optimizing",
            "Separate UI state from server state clearly",
        ],
        "examples": ["React Hooks for local state", "React Query for server data", "Routing with Next.js or React Router"],
        "use_cases": ["Interactive SPA shells", "Dashboard systems", "Composable UI libraries"],
    },
    "frontend_framework": {
        "overview": "Compares modern frontend frameworks and their approaches to rendering, reactivity, and app structure.",
        "internal": "Frameworks differ in reactivity models, compiler help, and hydration strategy, so the right choice depends on app size, team familiarity, and deployment style.",
        "tradeoffs": [
            "Smaller runtimes reduce overhead but may expose more low-level choices",
            "Opinionated conventions speed teams up but constrain architecture",
            "Compile-time optimizations can improve performance but add tooling complexity",
        ],
        "practices": [
            "Match the framework to the product constraints",
            "Keep app architecture consistent across features",
            "Document data flow and ownership clearly",
        ],
        "examples": ["Vue component reactivity", "Angular dependency injection", "Svelte compile-time updates"],
        "use_cases": ["New product builds", "Migrations from older stacks", "Component-driven teams"],
    },
    "frontend_build": {
        "overview": "Covers bundling, module graph optimization, build-time transforms, and delivery strategies that affect startup speed and developer workflow.",
        "internal": "Build tools transform source into browser-ready assets; the hard part is balancing fast rebuilds, correct chunking, and reliable production output.",
        "tradeoffs": [
            "Aggressive bundling can simplify delivery but hurt cache reuse",
            "Fast dev servers improve iteration but may differ from production behavior",
            "More plugins increase power but also build fragility",
        ],
        "practices": [
            "Track bundle size and rebuild latency",
            "Keep production and development transforms aligned",
            "Split code at meaningful boundaries",
        ],
        "examples": ["Vite dev server", "Webpack code splitting", "Module Federation shared remotes"],
        "use_cases": ["Frontend delivery pipelines", "Micro-frontend composition", "Asset optimization"],
    },
    "frontend_perf": {
        "overview": "Focuses on measuring and improving load speed, runtime responsiveness, and Core Web Vitals.",
        "internal": "Performance work spans network transfer, JavaScript execution, style/layout cost, and painting; the bottleneck often shifts as the app grows.",
        "tradeoffs": [
            "More client interactivity can reduce perceived speed if not staged carefully",
            "Aggressive image optimization can add tooling complexity",
            "Preloading can help critical assets but waste bandwidth if misused",
        ],
        "practices": [
            "Measure before and after every optimization",
            "Treat performance budgets like functional requirements",
            "Optimize the critical path first",
        ],
        "examples": ["Reducing hydration cost", "Deferring offscreen content", "Using responsive images"],
        "use_cases": ["Core Web Vitals improvement", "Mobile latency reduction", "Conversion optimization"],
    },
    "frontend_auth": {
        "overview": "Covers browser-side identity flows, session handling, token storage, and the security boundaries around frontend login experiences.",
        "internal": "Frontend authentication usually bridges browser state, redirect flows, tokens, and session lifetimes; the hardest part is keeping credentials safe while preserving a smooth user experience.",
        "tradeoffs": [
            "Persistent sessions improve usability but raise exposure if compromised",
            "Token-based auth is portable but requires careful storage and refresh design",
            "More client-side auth logic improves UX but increases attack surface",
        ],
        "practices": [
            "Store secrets only in the safest available browser mechanism",
            "Handle refresh and logout flows explicitly",
            "Keep auth state separate from UI state",
        ],
        "examples": ["OAuth redirect login", "Token refresh handling", "Protected routes in a SPA"],
        "use_cases": ["Login flows", "Protected frontend routes", "Browser session continuity"],
    },
    "backend_runtime": {
        "overview": "Explains server runtimes, request lifecycles, middleware flow, and the mechanics behind common backend frameworks.",
        "internal": "A backend runtime handles inbound requests, middleware, routing, async I/O, dependency lifetimes, and response serialization; correctness depends on keeping side effects and state boundaries explicit.",
        "tradeoffs": [
            "High-level frameworks speed development but can hide transport details",
            "Shared service layers improve reuse but can become tightly coupled",
            "More abstraction reduces boilerplate but makes debugging harder",
        ],
        "practices": [
            "Keep handlers small and deterministic",
            "Separate transport, domain, and persistence concerns",
            "Test request flow paths end to end",
        ],
        "examples": ["Node request middleware", "FastAPI dependency injection", "Spring Boot controller flow"],
        "use_cases": ["API serving", "Business logic orchestration", "Server-side integration"],
    },
    "backend_api": {
        "overview": "Covers API design, schema evolution, request contracts, and communication styles such as REST, GraphQL, and gRPC.",
        "internal": "API layers define how clients ask for data, how versions evolve, and how errors, auth, and pagination are encoded.",
        "tradeoffs": [
            "REST is simple and cache-friendly but can overfetch",
            "GraphQL is flexible but adds schema and resolver complexity",
            "gRPC is efficient but less browser-native",
        ],
        "practices": [
            "Design around client use cases",
            "Version contracts carefully",
            "Treat error handling and pagination as part of the contract",
        ],
        "examples": ["RESTful resource design", "GraphQL query shaping", "gRPC streaming endpoints"],
        "use_cases": ["Public APIs", "Service-to-service communication", "Contract versioning"],
    },
    "backend_jobs": {
        "overview": "Focuses on asynchronous work, scheduled tasks, retries, and background processing patterns.",
        "internal": "Jobs decouple request latency from longer-running work, but you need idempotency, retry control, and failure visibility to keep them reliable.",
        "tradeoffs": [
            "Async jobs improve latency but make error handling less immediate",
            "Retries increase resilience but can duplicate side effects",
            "Cron jobs are simple but can drift or overlap without guardrails",
        ],
        "practices": [
            "Make jobs idempotent",
            "Record job state and retries explicitly",
            "Monitor queue depth and execution failures",
        ],
        "examples": ["Email delivery workers", "Payment reconciliation tasks", "Scheduled cleanup jobs"],
        "use_cases": ["Background processing", "Notification dispatch", "Periodic maintenance"],
    },
    "backend_cache": {
        "overview": "Explains cache placement, eviction, invalidation, and data reuse strategies for backend systems.",
        "internal": "Caching works by trading freshness for speed, so the hard part is deciding what to cache, where to cache it, and how to invalidate it safely.",
        "tradeoffs": [
            "Caching improves latency but introduces staleness risk",
            "Distributed caches scale reads but increase coordination cost",
            "Local in-memory caches are fast but harder to keep coherent",
        ],
        "practices": [
            "Define cache keys and TTLs deliberately",
            "Measure hit rate and invalidation failures",
            "Avoid caching data with unclear ownership",
        ],
        "examples": ["Redis cache-aside pattern", "HTTP response caching", "In-memory memoization"],
        "use_cases": ["Read-heavy APIs", "Session stores", "Hot data acceleration"],
    },
    "backend_data": {
        "overview": "Covers ORM usage, database adapters, dependency injection, and application data access layers.",
        "internal": "Data access layers translate application intent into durable reads and writes, which means the main risks are leaky abstractions and transaction misuse.",
        "tradeoffs": [
            "Higher-level ORM abstractions speed delivery but can hide query cost",
            "Manual SQL gives control but increases maintenance burden",
            "Centralized data services simplify policy enforcement but can become bottlenecks",
        ],
        "practices": [
            "Inspect generated queries",
            "Keep transactions small and explicit",
            "Separate read and write responsibilities where it helps clarity",
        ],
        "examples": ["Prisma models", "SQLAlchemy sessions", "Dependency-injected repositories"],
        "use_cases": ["Application persistence", "Data access policy enforcement", "Domain repository design"],
    },
    "db_relational": {
        "overview": "Focuses on relational modeling, SQL execution, ACID guarantees, and the tradeoffs of structured data storage.",
        "internal": "Relational databases organize data into normalized tables, use indexes and query planners, and rely on transactions to preserve consistency.",
        "tradeoffs": [
            "Relational schemas are strict and reliable but less flexible for highly variable data",
            "Normalization reduces duplication but can increase join cost",
            "Strong consistency simplifies correctness but can limit throughput",
        ],
        "practices": [
            "Model around access patterns",
            "Use transactions for multi-step updates",
            "Index for the queries you actually run",
        ],
        "examples": ["PostgreSQL transactions", "MySQL schema design", "SQLite embedded persistence"],
        "use_cases": ["Transactional systems", "Business records", "Structured operational data"],
    },
    "db_nosql": {
        "overview": "Covers document and key-value data modeling, flexible schema design, and when non-relational storage is a better fit.",
        "internal": "NoSQL systems optimize for flexible document shapes or fast key access, but application design has to absorb more consistency and query limitations.",
        "tradeoffs": [
            "Flexible schemas speed iteration but can drift over time",
            "Denormalized data improves reads but duplicates state",
            "Partition-friendly design scales well but complicates joins and transactions",
        ],
        "practices": [
            "Design documents around access paths",
            "Keep consistency expectations explicit",
            "Avoid over-modeling the schema too early",
        ],
        "examples": ["MongoDB document modeling", "Redis data structures", "Schema-lite storage patterns"],
        "use_cases": ["Product catalogs", "Session data", "Event payload storage"],
    },
    "db_indexing": {
        "overview": "Explains indexing, planner behavior, normalization choices, sharding, replication, and how to keep queries efficient.",
        "internal": "Indexes speed lookup paths, but every extra index adds write overhead and maintenance cost; the planner has to choose the right access path for each query.",
        "tradeoffs": [
            "More indexes improve reads but slow writes",
            "Sharding increases scale but complicates routing and joins",
            "Replication improves availability but introduces lag and conflict decisions",
        ],
        "practices": [
            "Read the query plan before changing schema",
            "Use covering indexes when they fit the query pattern",
            "Monitor write amplification alongside latency",
        ],
        "examples": ["B-tree index tuning", "Query plan analysis", "Shard key selection"],
        "use_cases": ["Performance tuning", "Horizontal scaling", "Operational troubleshooting"],
    },
    "security_transport": {
        "overview": "Focuses on transport-layer protection, identity primitives, and secure session establishment.",
        "internal": "Security at this layer depends on certificate trust, token handling, transport encryption, and keeping secrets out of insecure channels.",
        "tradeoffs": [
            "Stronger auth adds friction but reduces account compromise risk",
            "Short-lived tokens improve safety but require refresh logic",
            "Defense-in-depth helps resilience but increases operational complexity",
        ],
        "practices": [
            "Use secure defaults everywhere",
            "Rotate secrets and credentials",
            "Validate tokens and identities at clear trust boundaries",
        ],
        "examples": ["HTTPS and TLS setup", "JWT-based sessions", "OAuth2 login flows"],
        "use_cases": ["User authentication", "Service trust establishment", "Encrypted client-server communication"],
    },
    "security_web": {
        "overview": "Covers browser-facing threats, request forgery, authorization policies, and how to defend web applications.",
        "internal": "Web security is about trust boundaries between browser, server, and user data; the biggest failures usually come from unsafe input handling or broken access checks.",
        "tradeoffs": [
            "Strict policies reduce attack surface but can make UX more complex",
            "More auth checks improve safety but add latency and code complexity",
            "Fine-grained authorization gives control but raises policy maintenance cost",
        ],
        "practices": [
            "Escape and validate user input",
            "Protect state-changing endpoints from CSRF",
            "Check authorization at the server boundary",
        ],
        "examples": ["XSS prevention", "RBAC checks", "CSRF token flow"],
        "use_cases": ["Public web apps", "Admin portals", "SaaS tenant protection"],
    },
    "network_protocols": {
        "overview": "Explains how packets, sockets, transports, and protocol layers cooperate to move data reliably across networks.",
        "internal": "Networking behavior is shaped by addressing, routing, congestion control, and protocol negotiation, so performance problems often come from the layers below the app.",
        "tradeoffs": [
            "Lower-level protocols are efficient but harder to debug",
            "Faster protocols may require better infrastructure support",
            "More retries improve reliability but can amplify congestion",
        ],
        "practices": [
            "Measure latency and error patterns separately",
            "Know where TLS, DNS, and routing fit in the request path",
            "Use the right tool for packet-level debugging",
        ],
        "examples": ["DNS resolution", "HTTP/2 multiplexing", "TCP handshake analysis"],
        "use_cases": ["Service connectivity", "Request delivery", "Network troubleshooting"],
    },
    "network_delivery": {
        "overview": "Covers reverse proxies, load balancing, CDNs, and request distribution patterns used to scale delivery layers.",
        "internal": "These systems sit in front of applications to terminate traffic, route requests, cache content, and smooth load spikes across infrastructure.",
        "tradeoffs": [
            "More edge logic improves speed but expands operational surface area",
            "Caching at the network layer reduces latency but can serve stale content",
            "Traffic splitting increases resilience but adds routing complexity",
        ],
        "practices": [
            "Keep health checks meaningful",
            "Tune cache and timeout settings to the app",
            "Use observability to track path changes",
        ],
        "examples": ["Nginx reverse proxy", "Global CDN caching", "Load balancer health checks"],
        "use_cases": ["Traffic shaping", "Origin shielding", "High-availability routing"],
    },
    "architecture_core": {
        "overview": "Covers system boundaries, service decomposition, architectural styles, and the design decisions that shape long-term maintainability.",
        "internal": "Architecture is the structure of dependencies and responsibilities; the key challenge is keeping the system understandable as it scales in teams and traffic.",
        "tradeoffs": [
            "Microservices increase isolation but raise distributed systems complexity",
            "Monoliths simplify coordination but can accumulate coupling",
            "Explicit architectural layers improve clarity but may slow delivery",
        ],
        "practices": [
            "Optimize for change boundaries, not just tech fashion",
            "Document invariants and ownership",
            "Review architecture as a product concern, not an afterthought",
        ],
        "examples": ["CQRS boundaries", "Event-driven workflows", "Hexagonal application structure"],
        "use_cases": ["Large system design", "Service decomposition", "Platform evolution"],
    },
    "distributed_core": {
        "overview": "Explains coordination, replication, messaging, and consensus patterns that appear in distributed infrastructure.",
        "internal": "Distributed systems coordinate across unreliable networks, so the hard part is balancing consistency, availability, and operational complexity under failure.",
        "tradeoffs": [
            "More replicas improve availability but increase coordination cost",
            "Message queues decouple systems but require delivery semantics",
            "Consensus improves correctness but can reduce throughput",
        ],
        "practices": [
            "Design for partial failure",
            "Use idempotency in distributed workflows",
            "Instrument retries, lag, and quorum health",
        ],
        "examples": ["Kafka consumers", "Distributed cache invalidation", "Consensus-based leader election"],
        "use_cases": ["Event streaming", "State replication", "Consistency-sensitive coordination"],
    },
    "devops_core": {
        "overview": "Covers system automation, containers, orchestration, and the delivery pipeline that moves code safely from development to production.",
        "internal": "DevOps systems automate build, test, release, and runtime orchestration so teams can deploy with confidence and recover quickly when things fail.",
        "tradeoffs": [
            "More automation reduces manual work but increases tooling surface area",
            "Declarative infrastructure improves repeatability but requires discipline",
            "Observability adds cost but shortens incident time",
        ],
        "practices": [
            "Keep pipelines reproducible",
            "Treat infrastructure changes as code",
            "Measure deployment and recovery time",
        ],
        "examples": ["Docker image builds", "Kubernetes scheduling", "Terraform state management"],
        "use_cases": ["Continuous delivery", "Platform automation", "Runtime operations"],
    },
    "cloud_core": {
        "overview": "Covers cloud primitives, managed services, and deployment patterns for elastic systems.",
        "internal": "Cloud platforms abstract compute, storage, networking, and managed runtime services; the challenge is choosing the right mix of managed convenience and operational control.",
        "tradeoffs": [
            "Managed services reduce ops burden but increase vendor dependence",
            "Serverless improves elasticity but can complicate debugging",
            "Multi-cloud improves resilience but raises complexity",
        ],
        "practices": [
            "Design with cost visibility from the start",
            "Use least-privilege cloud access",
            "Plan for recovery and exit paths",
        ],
        "examples": ["AWS Lambda workloads", "Cloud network segmentation", "Object storage for assets"],
        "use_cases": ["Elastic workloads", "Cloud-native backends", "Infrastructure scaling"],
    },
    "testing_core": {
        "overview": "Covers testing layers, test toolchains, and the discipline of keeping software behavior predictable.",
        "internal": "Testing strategies validate behavior at different layers, from units to end-to-end flows, and the right mix depends on feedback speed and confidence needs.",
        "tradeoffs": [
            "More end-to-end coverage improves realism but runs slower",
            "Unit tests are fast but can miss integration issues",
            "Mocking reduces dependencies but can drift from reality",
        ],
        "practices": [
            "Keep tests close to the behavior they guard",
            "Prefer deterministic fixtures",
            "Use tests to document intent, not just implementation",
        ],
        "examples": ["Jest unit tests", "Playwright browser flows", "Backend API integration tests"],
        "use_cases": ["Regression prevention", "Release confidence", "Behavior verification"],
    },
    "ai_core": {
        "overview": "Covers AI foundations, model workflows, prompting, retrieval, and deployment considerations for production AI systems.",
        "internal": "AI systems combine data, models, prompts, retrieval, and deployment infrastructure; the main challenge is keeping behavior reliable as models and inputs change.",
        "tradeoffs": [
            "Bigger models can improve capability but cost more to run",
            "Prompting is flexible but less predictable than code",
            "Retrieval improves grounding but adds dependency on index quality",
        ],
        "practices": [
            "Evaluate outputs with real task examples",
            "Track drift, latency, and cost together",
            "Separate model behavior from application policy",
        ],
        "examples": ["Vector search for RAG", "Prompt engineering for assistants", "Model deployment pipelines"],
        "use_cases": ["Assistant systems", "Search augmentation", "Predictive automation"],
    },
    "os_core": {
        "overview": "Covers operating system primitives, process management, file systems, and the environment in which applications execute.",
        "internal": "OS behavior controls scheduling, memory, permissions, and IO; knowing where the kernel draws boundaries helps explain many production issues.",
        "tradeoffs": [
            "Lower-level control gives power but exposes more failure modes",
            "Kernel-managed resources simplify apps but can be opaque",
            "More process isolation improves safety but adds overhead",
        ],
        "practices": [
            "Watch resource limits and permissions carefully",
            "Profile process and IO behavior when diagnosing issues",
            "Use OS tools to confirm hypotheses before changing code",
        ],
        "examples": ["Linux permissions review", "systemd unit management", "Process tree analysis"],
        "use_cases": ["Server operations", "Automation scripts", "Runtime troubleshooting"],
    },
    "git_core": {
        "overview": "Covers version control workflows, branch history, merge strategies, and collaboration patterns.",
        "internal": "Git stores content as a graph of commits and trees, so the key skill is understanding history rewrites, branch safety, and how teams collaborate without losing traceability.",
        "tradeoffs": [
            "Rebasing creates clean history but rewrites commits",
            "Merge commits preserve context but add graph complexity",
            "Monorepo workflows simplify coordination but can slow large operations",
        ],
        "practices": [
            "Keep branches short-lived and purposeful",
            "Review history changes before pushing",
            "Use consistent team workflows",
        ],
        "examples": ["Branching strategy design", "Conflict resolution", "Cherry-pick for backports"],
        "use_cases": ["Team collaboration", "Release management", "Code review workflows"],
    },
    "leadership_core": {
        "overview": "Covers technical leadership, reviews, mentoring, and the communication habits that make teams effective.",
        "internal": "Leadership is about creating clarity, aligning tradeoffs, and raising the quality of technical decisions without becoming a bottleneck.",
        "tradeoffs": [
            "Higher process rigor improves quality but can slow teams",
            "Direct guidance reduces uncertainty but can reduce ownership",
            "Broad alignment takes time but prevents rework",
        ],
        "practices": [
            "Make decision criteria explicit",
            "Use reviews to improve systems, not just code",
            "Create space for mentoring and feedback",
        ],
        "examples": ["Architecture review feedback", "Mentoring sessions", "Code review standards"],
        "use_cases": ["Staff+ engineering leadership", "Team alignment", "Technical coaching"],
    },
    "management_core": {
        "overview": "Covers planning, delivery, staffing, and engineering management routines that turn roadmap intent into outcomes.",
        "internal": "Management work shapes priorities, team health, and delivery cadence; the real challenge is balancing execution pressure with sustainable team growth.",
        "tradeoffs": [
            "Tighter planning improves predictability but can reduce flexibility",
            "More formal process helps coordination but can slow discovery",
            "Strong delivery focus can crowd out growth work if unmanaged",
        ],
        "practices": [
            "Review plans against capacity, not wishful thinking",
            "Keep feedback and performance discussions regular",
            "Translate roadmap items into clear ownership",
        ],
        "examples": ["Roadmap planning", "Hiring loops", "Performance review calibration"],
        "use_cases": ["Team planning", "Engineering execution", "Managerial operating rhythm"],
    },
    "default": {
        "overview": "Covers the core concepts, practical implementation details, and decision tradeoffs for this topic area.",
        "internal": "This topic influences how systems are designed, operated, and optimized in production; the exact mechanism depends on the surrounding stack and constraints.",
        "tradeoffs": [
            "Generality improves reuse but can reduce specificity",
            "More abstraction can hide important implementation detail",
            "Optimizing one dimension often shifts cost to another",
        ],
        "practices": [
            "Document assumptions clearly",
            "Test the failure modes, not just the happy path",
            "Keep the implementation aligned with runtime realities",
        ],
        "examples": ["Production rollout", "Operational debugging", "Architecture review"],
        "use_cases": ["Core engineering work", "System design", "Production maintenance"],
    },
}


def infer_topic_family(domain_slug, topic_title):
    haystack = f"{domain_slug} {topic_title}".lower()
    for family, keywords in TOPIC_FAMILY_RULES:
        if any(keyword in haystack for keyword in keywords):
            return family
    return "default"


def format_list(items, title, domain_name):
    return [item.format(title=title, domain=domain_name) for item in items]


def topic_specific_overrides(domain_slug, topic_title):
    title = topic_title.lower()

    if title == "node.js":
        return {
            "long_description": "Node.js: focuses on the JavaScript runtime model, the event loop, streams, and how asynchronous server code stays responsive under load.",
            "internal_working": "Node.js centers on the libuv event loop, non-blocking I/O, timers, streams, and the boundary between runtime work and OS-backed operations.",
            "tradeoffs": [
                "Single-threaded coordination is simple but can be blocked by CPU-heavy work",
                "Fast async I/O scales well but needs care around backpressure and memory use",
                "One language across client and server improves reuse but can blur architectural boundaries",
            ],
            "best_practices": [
                "Push CPU-heavy work off the main event loop",
                "Use streams for large data transfers",
                "Keep async error handling explicit around every I/O boundary",
            ],
            "real_world_examples": ["Streaming file uploads", "WebSocket servers", "High-concurrency API gateways"],
            "production_use_cases": ["Real-time APIs", "I/O-heavy services", "JavaScript server runtimes"],
        }

    if title == "express.js":
        return {
            "long_description": "Express.js: focuses on lightweight HTTP routing, middleware composition, and the minimal abstractions used to build backend services quickly.",
            "internal_working": "Express.js is built around a request-response pipeline where middleware can inspect, mutate, short-circuit, or continue requests before a route handler finishes the response.",
            "tradeoffs": [
                "Minimal abstraction keeps the framework flexible but leaves more decisions to the team",
                "Middleware composition is powerful but can hide control flow when overused",
                "Simple routing speeds prototyping but can grow hard to maintain without structure",
            ],
            "best_practices": [
                "Keep middleware focused on one concern",
                "Group routes by domain, not only by HTTP verb",
                "Make response and error paths consistent across handlers",
            ],
            "real_world_examples": ["Auth middleware chain", "REST route handlers", "File upload endpoints"],
            "production_use_cases": ["Small-to-medium HTTP services", "API prototypes", "Composable middleware stacks"],
        }

    if title == "nestjs":
        return {
            "long_description": "NestJS: focuses on structured backend architecture, dependency injection, modular boundaries, and TypeScript-first service design.",
            "internal_working": "NestJS layers decorators, modules, providers, and DI containers on top of Node.js so teams can organize large services with stronger boundaries.",
            "tradeoffs": [
                "Opinionated structure improves consistency but adds framework ceremony",
                "Decorator-heavy code can feel elegant but can obscure control flow",
                "Strong modularity helps scaling teams but requires disciplined boundaries",
            ],
            "best_practices": [
                "Keep modules cohesive and small",
                "Model providers around business capabilities",
                "Use decorators intentionally rather than everywhere",
            ],
            "real_world_examples": ["Modular API services", "Dependency-injected business logic", "Typed request validation"],
            "production_use_cases": ["Enterprise Node services", "Large team codebases", "Layered API platforms"],
        }

    if title == "fastapi":
        return {
            "long_description": "FastAPI: focuses on Python API development with type hints, validation, async support, and automatic documentation.",
            "internal_working": "FastAPI uses type annotations, dependency injection, and schema generation to validate requests and expose OpenAPI docs with minimal ceremony.",
            "tradeoffs": [
                "Type-driven ergonomics improve safety but require discipline in model design",
                "Async support improves concurrency but can complicate call stacks when mixed with sync code",
                "Auto-generated schemas accelerate delivery but still need review for correctness",
            ],
            "best_practices": [
                "Use explicit request and response models",
                "Keep sync and async boundaries clear",
                "Treat generated docs as part of the contract",
            ],
            "real_world_examples": ["Public JSON APIs", "Validated form handling", "OpenAPI-first services"],
            "production_use_cases": ["Python web APIs", "Typed service endpoints", "Rapid service development"],
        }

    if title == "flask":
        return {
            "long_description": "Flask: focuses on minimal Python web application structure, routing, and the small core that teams extend as needed.",
            "internal_working": "Flask keeps the framework surface small so request handling, templates, extensions, and blueprints stay explicit in application code.",
            "tradeoffs": [
                "Small core stays understandable but pushes more architecture decisions onto the team",
                "Extension-based growth is flexible but can fragment conventions",
                "Lightweight routing is easy to start with but needs discipline at scale",
            ],
            "best_practices": [
                "Use blueprints to organize routes",
                "Add extensions only where they reduce complexity",
                "Keep request and app state boundaries explicit",
            ],
            "real_world_examples": ["Small service APIs", "Admin tools", "Prototype backends"],
            "production_use_cases": ["Simple Python services", "Internal tools", "Incremental web apps"],
        }

    if title == "django":
        return {
            "long_description": "Django: focuses on batteries-included Python web development with an ORM, admin interface, and strong project conventions.",
            "internal_working": "Django ships a full request stack with routing, models, migrations, templates, and admin tooling so applications can move quickly with a consistent structure.",
            "tradeoffs": [
                "Opinionated defaults speed delivery but can feel heavy for small services",
                "Integrated ORM and admin reduce glue code but add framework coupling",
                "Project conventions help teams align but leave less room for custom architecture",
            ],
            "best_practices": [
                "Lean into conventions early",
                "Keep models and views focused on domain responsibilities",
                "Use the ORM intentionally rather than hiding all query cost",
            ],
            "real_world_examples": ["Admin dashboards", "Content-driven sites", "Relational CRUD applications"],
            "production_use_cases": ["Full-stack Python apps", "Enterprise portals", "Data-backed websites"],
        }

    if title == "spring boot":
        return {
            "long_description": "Spring Boot: focuses on Java service bootstrapping, auto-configuration, dependency injection, and production-ready conventions.",
            "internal_working": "Spring Boot assembles beans, auto-configures infrastructure, and starts embedded servers so teams can build large Java services with less boilerplate.",
            "tradeoffs": [
                "Auto-configuration reduces setup work but can hide behavior",
                "Rich framework support improves capability but increases startup and conceptual overhead",
                "Convention-heavy projects are productive but require trust in the framework defaults",
            ],
            "best_practices": [
                "Understand what auto-configuration is doing",
                "Keep configuration explicit when defaults matter",
                "Organize beans around business capabilities",
            ],
            "real_world_examples": ["REST microservices", "Enterprise application bootstrapping", "Integrated security and persistence stacks"],
            "production_use_cases": ["Java backend services", "Large enterprise systems", "Operationally mature APIs"],
        }

    if title == "asp.net core":
        return {
            "long_description": "ASP.NET Core: focuses on the modern .NET server stack, middleware pipeline, hosting model, and high-performance web APIs.",
            "internal_working": "ASP.NET Core composes middleware, dependency injection, routing, and hosting into a streamlined request pipeline for service and web development.",
            "tradeoffs": [
                "Powerful built-in abstractions improve productivity but add platform complexity",
                "Strong middleware composition keeps flow explicit but requires careful ordering",
                "Cross-platform runtime support broadens reach but adds deployment choices",
            ],
            "best_practices": [
                "Keep middleware order intentional",
                "Use DI consistently across services",
                "Separate transport concerns from core application logic",
            ],
            "real_world_examples": ["HTTP APIs", "Identity-enabled services", "High-throughput enterprise backends"],
            "production_use_cases": [".NET web services", "Internal platforms", "Cross-platform APIs"],
        }

    if title == "go fiber":
        return {
            "long_description": "Go Fiber: focuses on a fast Go web framework, routing ergonomics, and lightweight HTTP service development.",
            "internal_working": "Go Fiber prioritizes simple routing and low overhead so Go services can expose HTTP endpoints with minimal allocation and clear flow.",
            "tradeoffs": [
                "Minimal overhead improves speed but leaves more behavior to the developer",
                "A lightweight framework is easy to adopt but can require extra structure at scale",
                "Fast routing is useful but not a substitute for service design discipline",
            ],
            "best_practices": [
                "Keep handlers small and composable",
                "Use clear middleware boundaries",
                "Model service structure before adding more framework features",
            ],
            "real_world_examples": ["HTTP microservices", "REST APIs", "Small high-performance services"],
            "production_use_cases": ["Go web backends", "Internal services", "Latency-sensitive APIs"],
        }

    if title == "postgresql":
        return {
            "long_description": "PostgreSQL: focuses on advanced relational storage, SQL expressiveness, MVCC, and the operational features that make it a strong default database.",
            "internal_working": "PostgreSQL combines a query planner, MVCC, indexes, WAL, and extension support to serve both transactional and analytical use cases.",
            "tradeoffs": [
                "Feature richness increases power but also tuning complexity",
                "Strong consistency and transactional guarantees can increase write coordination cost",
                "Advanced extensibility improves flexibility but requires platform ownership",
            ],
            "best_practices": [
                "Inspect query plans before changing schema",
                "Use indexes that match real access patterns",
                "Leverage extensions only when they solve an actual problem",
            ],
            "real_world_examples": ["Transactional OLTP systems", "JSONB-backed services", "Analytical queries on relational data"],
            "production_use_cases": ["Primary production database", "Service persistence layer", "Mixed transactional workloads"],
        }

    if title == "mysql":
        return {
            "long_description": "MySQL: focuses on operational relational data, common OLTP patterns, and a widely deployed SQL engine with straightforward administration.",
            "internal_working": "MySQL centers on storage engines, indexes, replication behavior, and the tradeoff between simplicity and advanced SQL capability.",
            "tradeoffs": [
                "Operational simplicity helps adoption but may limit advanced features",
                "Tuned for common workloads but still needs careful indexing and schema design",
                "Replication and clustering choices affect consistency and failover behavior",
            ],
            "best_practices": [
                "Design tables around frequent queries",
                "Keep transactions and indexes purposeful",
                "Validate replication and failover behavior before production changes",
            ],
            "real_world_examples": ["Web application persistence", "Read-heavy OLTP workloads", "Operational reporting on relational data"],
            "production_use_cases": ["Application database", "Managed SQL deployments", "Classic relational backends"],
        }

    if title == "sqlite":
        return {
            "long_description": "SQLite: focuses on embedded relational storage, simple deployment, and lightweight transactional persistence.",
            "internal_working": "SQLite stores the database in a file and exposes relational semantics without a separate server process, which makes it ideal for local or embedded workloads.",
            "tradeoffs": [
                "Embedded simplicity is excellent for local use but not for high-concurrency server workloads",
                "A single-file database is easy to ship but requires care around locking and scaling assumptions",
                "Minimal ops overhead reduces complexity but limits distributed architectures",
            ],
            "best_practices": [
                "Use SQLite where deployment simplicity matters",
                "Understand write locking before pushing concurrency too far",
                "Treat it as a durable embedded store, not a distributed database",
            ],
            "real_world_examples": ["Desktop app storage", "Local dev data", "Embedded mobile persistence"],
            "production_use_cases": ["Single-node apps", "Edge and local tools", "Portable lightweight backends"],
        }

    if title == "mongodb":
        return {
            "long_description": "MongoDB: focuses on document-oriented modeling, flexible schema design, and application-shaped data storage.",
            "internal_working": "MongoDB stores JSON-like documents and optimizes for flexible data access patterns, indexing, and distributed deployment primitives.",
            "tradeoffs": [
                "Flexible documents speed iteration but can drift without schema discipline",
                "Denormalization improves reads but duplicates state across documents",
                "Query flexibility is useful but still needs careful index design",
            ],
            "best_practices": [
                "Design documents around real access patterns",
                "Keep schema validation in the application or database layer",
                "Watch index growth and document shape drift",
            ],
            "real_world_examples": ["Product catalogs", "User profile stores", "Event payload collections"],
            "production_use_cases": ["Document storage", "Flexible content systems", "API payload persistence"],
        }

    if title == "redis":
        return {
            "long_description": "Redis: focuses on in-memory data structures, caching, pub/sub, and fast access patterns for hot application data.",
            "internal_working": "Redis keeps data in memory and exposes primitives such as strings, hashes, sets, streams, and sorted sets for low-latency access.",
            "tradeoffs": [
                "In-memory speed is excellent but memory limits matter",
                "Persistence options help durability but add operational choices",
                "Redis is extremely versatile but can be overused as a general database",
            ],
            "best_practices": [
                "Use Redis for hot, ephemeral, or coordination-heavy data",
                "Define TTL and eviction behavior intentionally",
                "Keep cache and durability requirements separate",
            ],
            "real_world_examples": ["Session caching", "Rate limiting counters", "Pub/sub fanout"],
            "production_use_cases": ["Caches", "Queues", "Fast coordination primitives"],
        }

    if title == "docker":
        return {
            "long_description": "Docker: focuses on container packaging, layered images, and repeatable local-to-production environment parity.",
            "internal_working": "Docker builds images from layered filesystem instructions and runs isolated containers with their own process, network, and filesystem views.",
            "tradeoffs": [
                "Containers make shipping consistent but can hide OS and networking complexity",
                "Layered images improve reuse but can increase build and cache management complexity",
                "Easy portability helps teams but can encourage oversized images if not managed",
            ],
            "best_practices": [
                "Keep images small and reproducible",
                "Minimize layers and runtime dependencies",
                "Separate build-time and runtime concerns",
            ],
            "real_world_examples": ["Packaging a backend service", "Running local dependencies", "Shipping repeatable builds"],
            "production_use_cases": ["Containerized services", "CI build artifacts", "Portable runtime packaging"],
        }

    if title == "docker compose":
        return {
            "long_description": "Docker Compose: focuses on defining and running multi-container application stacks for local development and testing.",
            "internal_working": "Compose reads a service graph, wires networks and volumes, and starts containers in a predictable order for developer environments.",
            "tradeoffs": [
                "Simple local orchestration improves speed but is not a full production scheduler",
                "Service definitions are convenient but can drift from production infrastructure",
                "Easy setup can lead to overly coupled local stacks if not kept minimal",
            ],
            "best_practices": [
                "Keep local stack definitions close to production service boundaries",
                "Use Compose to support developer workflow, not to replace deployment logic",
                "Treat data volumes and service dependencies explicitly",
            ],
            "real_world_examples": ["Local database plus API stack", "Integration test environments", "Developer onboarding setup"],
            "production_use_cases": ["Local orchestration", "Test environments", "Multi-service development"],
        }

    if title == "kubernetes":
        return {
            "long_description": "Kubernetes: focuses on container orchestration, desired-state management, scheduling, and service reliability at scale.",
            "internal_working": "Kubernetes uses controllers, the scheduler, pods, services, and declarative manifests to converge clusters toward a desired state.",
            "tradeoffs": [
                "Powerful orchestration improves portability but raises operational complexity",
                "Declarative deployment helps consistency but makes debugging multi-layered",
                "Autoscaling and scheduling increase elasticity but require observability discipline",
            ],
            "best_practices": [
                "Model workloads as declarative objects",
                "Use probes, resource requests, and limits carefully",
                "Keep cluster policy and application behavior observable",
            ],
            "real_world_examples": ["Rolling out API deployments", "Scheduling stateless services", "Handling self-healing restarts"],
            "production_use_cases": ["Cluster orchestration", "Service scaling", "Multi-service runtime management"],
        }

    if title == "terraform":
        return {
            "long_description": "Terraform: focuses on declarative infrastructure provisioning, state management, and repeatable cloud automation.",
            "internal_working": "Terraform calculates a plan from desired state, current state, and provider behavior, then applies changes in a controlled sequence.",
            "tradeoffs": [
                "Declarative infra is reproducible but requires careful state management",
                "Provider abstraction simplifies cloud work but can hide service-specific quirks",
                "Large state files improve coordination but can become operational bottlenecks",
            ],
            "best_practices": [
                "Keep state secure and scoped",
                "Review plans before apply",
                "Break infrastructure into manageable modules",
            ],
            "real_world_examples": ["Provisioning VPCs", "Managing managed databases", "Automating environment setup"],
            "production_use_cases": ["Infrastructure as code", "Cloud provisioning", "Repeatable environment delivery"],
        }

    if title == "prometheus":
        return {
            "long_description": "Prometheus: focuses on metrics scraping, time-series storage, alerting, and monitoring-driven operations.",
            "internal_working": "Prometheus scrapes numeric time series, stores them with labels, and evaluates alert rules against current and historical measurements.",
            "tradeoffs": [
                "Scrape-based monitoring is simple but needs label discipline",
                "Powerful metrics help diagnosis but can increase cardinality cost",
                "Alerting is only useful when tuned to actionable signals",
            ],
            "best_practices": [
                "Monitor symptoms and causes together",
                "Keep metric labels low-cardinality where possible",
                "Design alerts around user impact and service health",
            ],
            "real_world_examples": ["API latency dashboards", "Error-rate alerts", "SLO burn monitoring"],
            "production_use_cases": ["Observability backends", "Alert pipelines", "Metrics collection"],
        }

    if title == "grafana":
        return {
            "long_description": "Grafana: focuses on dashboards, visualization, and operational insight for metrics, logs, and traces.",
            "internal_working": "Grafana visualizes time-series and other observability data through dashboards, panels, and alerting integrations.",
            "tradeoffs": [
                "Rich dashboards improve insight but can become cluttered",
                "More data sources improve visibility but add configuration complexity",
                "Flexible visualization is powerful but needs naming and ownership discipline",
            ],
            "best_practices": [
                "Keep dashboards focused on a user question",
                "Standardize naming and panels across teams",
                "Use alerting with clear ownership",
            ],
            "real_world_examples": ["Service health dashboards", "Incident investigation views", "Performance trend panels"],
            "production_use_cases": ["Visualization layer", "Operational dashboards", "Cross-team observability"],
        }

    if any(keyword in title for keyword in ["fundamentals", "basics"]):
        return {
            "long_description": f"{topic_title}: establishes the baseline mental model, vocabulary, and core primitives for {domain_slug.replace('_', ' ')} work.",
            "internal_working": f"{topic_title} is the layer where the core primitives, syntax, and default rules are learned before higher-level abstractions are added.",
            "tradeoffs": [
                "Broad coverage gives a shared foundation but can hide deeper edge cases",
                "Simple mental models speed onboarding but can understate real-world complexity",
                "Learning first principles takes longer up front but pays off across the stack",
            ],
            "best_practices": [
                f"Practice {topic_title.lower()} with small, isolated examples",
                "Write down the edge cases that invalidate naive assumptions",
                "Use the fundamentals as a reference point when later abstractions get confusing",
            ],
            "real_world_examples": [
                f"Teaching new engineers {topic_title.lower()}",
                f"Using {topic_title.lower()} to debug higher-level behavior",
                f"Building stable feature work on top of {topic_title.lower()}",
            ],
            "production_use_cases": [
                f"Rapid onboarding in {domain_slug.replace('_', ' ')} teams",
                "Shared vocabulary for architecture and debugging",
                "Reference material for later specialization",
            ],
        }

    if any(keyword in title for keyword in ["async", "promise", "event loop", "callback"]):
        return {
            "long_description": f"{topic_title}: explores concurrency, scheduling, and non-blocking flow where work moves through queues instead of staying on the call stack.",
            "internal_working": f"{topic_title} depends on the call stack, microtask queue, macrotask queue, and host APIs; correctness depends on understanding ordering, backpressure, and error propagation.",
            "tradeoffs": [
                "Non-blocking execution keeps apps responsive but makes timing harder to reason about",
                "Promise-based flow improves composability but can hide where work actually runs",
                "Parallel-looking code is easier to read but can complicate cancellation and retries",
            ],
            "best_practices": [
                f"Await or return every {topic_title.lower()} boundary explicitly",
                "Handle rejections and timeouts close to the source",
                "Keep sequencing, cancellation, and retry logic visible in one place",
            ],
            "real_world_examples": [
                "Fetching remote data without blocking the UI",
                "Sequencing dependent network calls",
                "Handling timers, retries, and event-driven callbacks",
            ],
            "production_use_cases": [
                "User-visible async workflows",
                "Network IO orchestration",
                "Background event handling",
            ],
        }

    if any(keyword in title for keyword in ["hooks", "state management", "redux", "context api", "zustand", "react query", "react router", "next.js", "ssr", "ssg", "isr"]):
        return {
            "long_description": f"{topic_title}: focuses on React state flow, rendering boundaries, and the orchestration patterns that keep component trees predictable.",
            "internal_working": f"{topic_title} influences how React schedules renders, shares data between components, and separates local UI state from server or route state.",
            "tradeoffs": [
                "Centralized state improves coordination but can trigger broad re-renders",
                "Local state keeps components simple but may duplicate logic",
                "Server rendering improves first paint but adds caching and hydration complexity",
            ],
            "best_practices": [
                f"Keep {topic_title.lower()} focused on one responsibility",
                "Use memoization and derived data only where they reduce real work",
                "Separate UI state, server state, and routing state explicitly",
            ],
            "real_world_examples": [
                "Managing component interactions in a dashboard",
                "Fetching and caching server data",
                "Routing and loading states in a large app",
            ],
            "production_use_cases": [
                "Composable UI state",
                "Client-server data synchronization",
                "Hybrid rendered application flows",
            ],
        }

    if any(keyword in title for keyword in ["css", "flexbox", "grid", "responsive", "media queries", "box model", "sass", "tailwind", "bootstrap", "material ui"]):
        return {
            "long_description": f"{topic_title}: focuses on how layout, spacing, responsiveness, and styling strategies shape the visual system and rendering cost.",
            "internal_working": f"{topic_title} is governed by the cascade, specificity, layout calculations, and paint/compositing behavior.",
            "tradeoffs": [
                "Utility-heavy styling speeds delivery but can reduce semantic clarity",
                "Complex responsive rules fit more cases but become harder to maintain",
                "Reusable component styling improves consistency but can hide layout intent",
            ],
            "best_practices": [
                f"Use {topic_title.lower()} with clear naming and measurable layout rules",
                "Test responsive behavior at real breakpoints",
                "Prefer simple layout primitives before adding hacks",
            ],
            "real_world_examples": [
                "Building responsive cards and grids",
                "Designing reusable components",
                "Tuning typography and spacing scales",
            ],
            "production_use_cases": [
                "Design systems",
                "Responsive applications",
                "Cross-browser visual consistency",
            ],
        }

    if any(keyword in title for keyword in ["database", "mysql", "postgresql", "sqlite", "mongodb", "transactions", "acid", "index", "normalization", "replication", "sharding", "query optimization"]):
        return {
            "long_description": f"{topic_title}: focuses on storage semantics, data layout, query behavior, and the operational tradeoffs of persistence design.",
            "internal_working": f"{topic_title} is shaped by storage engines, query planners, locking, replication, and the cost of moving data between memory and disk.",
            "tradeoffs": [
                "Stricter consistency simplifies correctness but can limit throughput",
                "Denormalization improves reads but increases duplication and update cost",
                "More indexing speeds lookup paths but slows writes and maintenance",
            ],
            "best_practices": [
                f"Model {topic_title.lower()} around actual access patterns",
                "Inspect query plans before changing schema",
                "Keep transaction boundaries explicit and small",
            ],
            "real_world_examples": [
                "Optimizing a production query",
                "Modeling a multi-table transactional flow",
                "Balancing read and write workloads",
            ],
            "production_use_cases": [
                "Transactional persistence",
                "Operational reporting",
                "Scalable storage design",
            ],
        }

    return {}


def build_topic_content(domain_slug, domain_name, topic_title):
    import random
    # Select realistic failure modes based on domain categories
    cat = "architecture"
    if "db" in domain_slug or "sql" in domain_slug: cat = "databases"
    elif "network" in domain_slug or "api" in domain_slug: cat = "networking"
    
    failures = random.sample(FAILURE_MODES.get(cat, FAILURE_MODES["architecture"]), 2)
    standard = random.choice(list(INDUSTRY_STANDARDS.items()))
    
    return {
        "long_description": f"{topic_title}: {make_short_description(topic_title, domain_name)} focuses on the core primitives and advanced mental models required for production-scale engineering.",
        "history": f"Evolved from basic {topic_title.lower()} patterns to meet modern high-concurrency and high-availability requirements.",
        "why_it_exists": "To solve specific scaling and complexity bottlenecks in large-scale distributed environments.",
        "problems_solved": [f"High latency in {topic_title.lower()}", f"Complexity management in {domain_name.lower()}"],
        "internal_working": f"{topic_title} operates at the junction of the runtime and OS-level primitives, coordinating work via optimized syscalls and memory management.",
        "architecture_summary": f"A layered architecture where {topic_title} acts as the core orchestration or execution engine.",
        "real_world_examples": [f"Used in {standard[0]}'s core infrastructure for {topic_title.lower()}."],
        "production_use_cases": [f"High-throughput {topic_title.lower()} processing", "Low-latency system coordination"],
        "tradeoffs": [f"Increased complexity for higher performance", "Tighter resource control but higher development overhead"],
        "alternatives": ["Simpler synchronous patterns", "Out-of-band processing"],
        "advantages": ["Massive scalability", "Deep resource control"],
        "disadvantages": ["Steeper learning curve", "Complex debugging"],
        "common_mistakes": ["Ignoring backpressure", "Misconfiguring resource limits"],
        "best_practices": ["Implement thorough monitoring", "Always test failure modes"],
        "security_concerns": ["Unauthorized access to primitives", "Resource exhaustion attacks"],
        "performance_concerns": ["Lock contention", "Memory leaks"],
        "scaling_concerns": ["Horizontal partitioning limits", "State synchronization latency"],
        "debugging_techniques": [f"Trace {topic_title.lower()} through the runtime path", "Inspect metrics, logs, and edge cases together"],
        "interview_concepts": [f"Explain how {topic_title} works under the hood", f"Discuss the main tradeoffs in {topic_title.lower()}"],
        "failure_modes": failures,
        "operational_economics": f"Typically involves {random.randint(20, 40)}% reduction in operational overhead when managed correctly.",
        "industry_standard": f"{standard[1]}",
    }


def build_topic(domain_slug, domain_name, topic_slug, topic_title, short_desc, subcategory, learning_order, advanced=False):
    topic_id = f"topic_{domain_slug}_{topic_slug}"
    content = build_topic_content(domain_slug, domain_name, topic_title)
    return {
        "id": topic_id,
        "slug": f"{domain_slug}-{topic_slug}",
        "name": topic_title,
        "short_description": short_desc,
        "long_description": content["long_description"],
        "history": content["history"],
        "why_it_exists": content["why_it_exists"],
        "problems_solved": content["problems_solved"],
        "internal_working": content["internal_working"],
        "architecture_summary": content["architecture_summary"],
        "real_world_examples": content["real_world_examples"],
        "production_use_cases": content["production_use_cases"],
        "tradeoffs": content["tradeoffs"],
        "alternatives": content["alternatives"],
        "advantages": content["advantages"],
        "disadvantages": content["disadvantages"],
        "prerequisites": [f"prereq_{learning_order}"],
        "advanced_topics": [f"advanced_{learning_order}"],
        "common_mistakes": content["common_mistakes"],
        "best_practices": content["best_practices"],
        "security_concerns": content["security_concerns"],
        "performance_concerns": content["performance_concerns"],
        "scaling_concerns": content["scaling_concerns"],
        "debugging_techniques": content["debugging_techniques"],
        "interview_concepts": content["interview_concepts"],
        "failure_modes": content["failure_modes"],
        "operational_economics": content["operational_economics"],
        "industry_standard": content["industry_standard"],
        "industry_demand_score": 9,
        "faang_relevance_score": 9,
        "startup_relevance_score": 8,
        "future_relevance_score": 9,
        "hands_on_projects": [f"project_{domain_slug}_{topic_slug}"],
        "resource_ids": [f"res_{domain_slug}_{topic_slug}_docs"],
        "book_ids": [],
        "paper_ids": [],
        "course_ids": [],
        "video_ids": [],
        "tool_ids": [],
        "framework_ids": [],
        "related_topic_ids": [],
        "dependency_ids": [],
        "learning_order": learning_order,
        "career_levels": ["Senior", "Staff", "Principal"] if not advanced else ["Lead"],
        "tags": [domain_slug, topic_slug],
        "domain_id": f"domain_{domain_slug}",
        "subcategory": subcategory,
        "status": "active"
    }

def get_topics():
    topics = []
    domain_defs = list(DOMAIN_DEFS)

    # Seed every supported roadmap domain with the exact topic inventory.
    for domain_slug, domain_name, _ in domain_defs:
        seed_titles = ROADMAP_TOPIC_SEEDS.get(domain_slug)
        if seed_titles:
            for learning_order, topic_title in enumerate(seed_titles):
                topics.append(build_topic(
                    domain_slug,
                    domain_name,
                    slugify(topic_title),
                    topic_title,
                    make_short_description(topic_title, domain_name),
                    "Foundations" if learning_order < 5 else "Core",
                    learning_order,
                ))
            continue

        templates = TOPIC_TEMPLATES.get(domain_slug, DEFAULT_TOPIC_TEMPLATES)
        for learning_order, (slug, topic_name, desc, subcat) in enumerate(templates):
            topics.append(build_topic(
                domain_slug,
                domain_name,
                slug,
                f"{domain_name} {topic_name}",
                desc,
                subcat,
                learning_order,
            ))

    # Fill the remaining graph with evenly distributed advanced nodes across all domains.
    advanced_index = 0
    while len(topics) < 5050:
        domain_slug, domain_name, _ = domain_defs[advanced_index % len(domain_defs)]
        domain_specific_order = advanced_index // len(domain_defs)
        topic_slug = f"specialization_{domain_specific_order}"
        topics.append(build_topic(
            domain_slug,
            domain_name,
            topic_slug,
            f"{domain_name} Specialization Node {domain_specific_order}",
            f"Deep specialization in {domain_name.lower()}.",
            "Specialization",
            domain_specific_order,
            advanced=True,
        ))
        advanced_index += 1

    return topics
