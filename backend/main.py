from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest
from starlette.requests import Request
from starlette.responses import Response


app = FastAPI(
    title="Semiconductor R&D DevSecOps Platform",
    description="A local dashboard and deployment starter for a secure delivery toolchain.",
    version="1.0.0",
)

REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP requests",
    ["method", "endpoint", "status"],
)
REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds",
    "HTTP request duration in seconds",
    ["method", "endpoint"],
)

app.mount("/static", StaticFiles(directory="frontend"), name="static")


@app.middleware("http")
async def observe_requests(request: Request, call_next):
    with REQUEST_LATENCY.labels(request.method, request.url.path).time():
        response = await call_next(request)
    REQUEST_COUNT.labels(
        request.method, request.url.path, str(response.status_code)
    ).inc()
    return response


@app.get("/", include_in_schema=False)
async def dashboard():
    return FileResponse("frontend/index.html")


@app.get("/api/health")
async def health():
    return {"status": "ok", "service": "devsecops-dashboard"}


@app.get("/api/overview")
async def overview():
    integrations = [
        {"name": "AWS", "category": "Cloud", "status": "template included"},
        {"name": "Terraform", "category": "Infrastructure", "status": "template included"},
        {"name": "Docker", "category": "Containers", "status": "template included"},
        {"name": "Kubernetes", "category": "Orchestration", "status": "template included"},
        {"name": "GitHub Actions", "category": "CI/CD", "status": "template included"},
        {"name": "Jenkins", "category": "CI/CD", "status": "template included"},
        {"name": "SonarQube", "category": "Code quality", "status": "configure credentials"},
        {"name": "Trivy", "category": "Security", "status": "configure credentials"},
        {"name": "Prometheus", "category": "Monitoring", "status": "template included"},
        {"name": "Grafana", "category": "Monitoring", "status": "template included"},
    ]
    return {
        "project": "Semiconductor R&D DevSecOps Platform",
        "environment": "local",
        "api_status": "healthy",
        "integrations": integrations,
        "pipeline_stages": [
            {"name": "Source checkout", "tool": "GitHub"},
            {"name": "Tests and quality gate", "tool": "Python / SonarQube"},
            {"name": "Dependency and image scan", "tool": "Trivy"},
            {"name": "Container build and publish", "tool": "Docker / AWS ECR"},
            {"name": "Deployment", "tool": "Kubernetes"},
        ],
        "notice": (
            "This dashboard reports local platform readiness, not live scan or "
            "deployment results. Configure CI secrets and a cluster to run those integrations."
        ),
    }


@app.get("/metrics", include_in_schema=False)
async def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
