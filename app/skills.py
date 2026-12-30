"""Skill taxonomy + deterministic gap analysis (no LLM needed)."""
import re

def _s(a, v=(), wk=1, p=""):
    return dict(a=list(a), v=list(v), wk=wk, p=p)

SKILLS = {
 "Python": _s(["python"], [], 2, "Build a CLI tool that automates a boring task"),
 "Java": _s(["java"], [], 3, "Build a library-management REST service"),
 "JavaScript": _s(["javascript", "js", "es6"], [], 2, "Build an interactive quiz app without frameworks"),
 "TypeScript": _s(["typescript"], [], 1, "Convert one of your JS projects to TypeScript"),
 "C++": _s(["c++"], [], 3, "Implement a simple memory pool or STL-like container"),
 "Go": _s(["golang"], [], 3, "Write a concurrent URL checker"),
 "SQL": _s(["sql"], ["database", "databases", "dbms"], 2, "Design a schema and write 20 analytical queries"),
 "Node.js": _s(["node.js", "nodejs", "node"], ["express", "expressjs", "express.js"], 2, "Build an authenticated REST API with Node"),
 "React": _s(["react", "reactjs", "react.js"], [], 3, "Build a dashboard with routing and state"),
 "Next.js": _s(["next.js", "nextjs"], [], 2, "Build a blog with server-side rendering"),
 "Angular": _s(["angular"], [], 3, "Build a CRUD admin panel"),
 "Vue": _s(["vue", "vue.js"], [], 3, "Build a to-do app with Pinia/Vuex"),
 "HTML/CSS": _s(["html", "css", "html5", "css3"], [], 1, "Clone a landing page responsively"),
 "Tailwind CSS": _s(["tailwind", "tailwindcss"], [], 1, "Restyle a project with Tailwind"),
 "REST APIs": _s(["rest api", "rest apis", "restful", "rest"], ["api", "apis", "server routes", "web services", "endpoints"], 2, "Design and document an API with OpenAPI"),
 "GraphQL": _s(["graphql"], [], 2, "Expose one of your APIs through GraphQL"),
 "FastAPI": _s(["fastapi"], [], 1, "Build a typed CRUD API with FastAPI"),
 "Django": _s(["django"], [], 3, "Build a blog with auth and admin"),
 "Flask": _s(["flask"], [], 2, "Build a URL shortener"),
 "Spring Boot": _s(["spring boot", "spring"], [], 4, "Build a REST service with JPA"),
 "PostgreSQL": _s(["postgresql", "postgres"], ["sql database", "relational database", "rdbms", "sql"], 2, "Migrate a project to Postgres with indexes"),
 "MySQL": _s(["mysql"], ["sql database", "rdbms"], 1, "Model an e-commerce schema"),
 "MongoDB": _s(["mongodb", "mongo"], ["nosql"], 2, "Build an app with aggregation pipelines"),
 "Redis": _s(["redis"], ["caching", "cache"], 1, "Add caching and rate limiting to an API"),
 "Docker": _s(["docker", "dockerfile", "docker-compose"], ["containers", "containerized", "containerised"], 1, "Dockerize a full-stack project"),
 "Kubernetes": _s(["kubernetes", "k8s"], ["container orchestration"], 4, "Deploy a 2-service app on minikube"),
 "AWS": _s(["aws", "amazon web services", "ec2", "s3", "lambda"], ["cloud", "cloud platform"], 2, "Deploy a project on EC2 with S3 storage"),
 "Azure": _s(["azure"], ["cloud"], 2, "Deploy a web app to Azure App Service"),
 "GCP": _s(["gcp", "google cloud"], ["cloud"], 2, "Deploy a container to Cloud Run"),
 "CI/CD": _s(["ci/cd", "github actions", "jenkins", "gitlab ci", "cicd"], ["automated deployment", "deployment pipeline", "pipeline"], 1, "Add test + deploy workflow in GitHub Actions"),
 "Git": _s(["git", "github", "gitlab"], ["version control"], 1, "Contribute a pull request to an open-source repo"),
 "Linux": _s(["linux", "ubuntu", "bash", "shell scripting"], ["unix"], 1, "Automate a server setup with a shell script"),
 "Machine Learning": _s(["machine learning", "scikit-learn", "sklearn"], ["ml", "predictive models", "data models"], 4, "Train and evaluate a classifier on a real dataset"),
 "Deep Learning": _s(["deep learning", "tensorflow", "pytorch", "keras"], ["neural networks"], 6, "Fine-tune a small model on your own data"),
 "Pandas": _s(["pandas"], ["data analysis"], 1, "Clean and analyse a messy public dataset"),
 "NumPy": _s(["numpy"], [], 1, "Implement linear regression with NumPy only"),
 "Data Structures & Algorithms": _s(["data structures", "algorithms", "dsa", "leetcode"], ["problem solving", "competitive programming"], 8, "Solve 100 curated problems and write up patterns"),
 "System Design": _s(["system design", "scalable systems", "scalability"], ["distributed systems"], 4, "Design and load-test a URL shortener"),
 "Testing": _s(["pytest", "jest", "unit test", "unit tests", "unit testing", "junit", "selenium", "tdd", "playwright"], ["testing", "tested", "qa"], 1, "Reach 80% test coverage on an existing project"),
 "Microservices": _s(["microservices", "microservice"], [], 3, "Split a monolith into two services"),
 "Kafka": _s(["kafka", "rabbitmq"], ["message queue", "messaging"], 2, "Build a producer/consumer pipeline"),
 "Agile": _s(["agile", "scrum", "jira"], ["sprints"], 1, "Run a 2-week sprint on a team project"),
 "LLMs": _s(["llm", "llms", "openai", "langchain", "generative ai", "prompt engineering", "rag"], ["chatbot", "ai"], 3, "Build a RAG app with an evaluation set"),
 "IoT": _s(["iot", "mqtt", "esp32", "arduino", "raspberry pi"], ["sensors", "embedded"], 3, "Stream ESP32 sensor data to a cloud dashboard"),
}

W = {"required": 3, "nice": 1}
NICE = re.compile(r"preferred|nice to have|good to have|bonus|\bplus\b|desirable|optional", re.I)

def _rx(t):
    return re.compile(r"(?<![\w+#.])" + re.escape(t) + r"(?![\w+#])", re.I)

RX = {n: dict(a=[_rx(t) for t in d["a"]], v=[_rx(t) for t in d["v"]]) for n, d in SKILLS.items()}

def split_lines(text):
    return [l.strip() for l in re.split(r"[\n\r•;]", text or "") if l.strip()]

def _find(lines, rxs):
    for l in lines:
        for rx in rxs:
            m = rx.search(l)
            if m:
                return l[:180], m.group(0)
    return None

def score(results, upgrade=False):
    num = den = 0.0
    for r in results:
        w = W[r["level"]]
        den += w
        v = {"matched": 1, "partial": 1 if upgrade else 0.5, "missing": 0}[r["status"]]
        num += w * v
    return round(100 * num / den) if den else 0

def analyze(resume, jd):
    rl, jl = split_lines(resume), split_lines(jd)
    results = []
    for name, r in RX.items():
        hits = [l for l in jl if any(x.search(l) for x in r["a"])]
        if not hits:
            continue
        level = "nice" if all(NICE.search(l) for l in hits) else "required"
        hit = _find(rl, r["a"])
        status = "matched"
        if not hit:
            hit = _find(rl, r["v"])
            status = "partial" if hit else "missing"
        results.append(dict(skill=name, level=level, status=status,
                            evidence=hit[0] if hit else None, term=hit[1] if hit else None))
    # Grounded suggestions: only for skills the resume already hints at, always citing the resume line.
    suggestions = []
    for r in results:
        ev = r["evidence"]
        if r["status"] == "partial" and ev and any(ev in l for l in rl):
            suggestions.append(dict(
                skill=r["skill"], evidence=ev,
                advice=f"You wrote \"{r['term']}\". If you really used {r['skill']}, name it explicitly in this line so ATS filters can find it."))
    return dict(results=results, suggestions=suggestions,
                score=score(results), projected=score(results, upgrade=True))
