# Semiconductor R&D DevSecOps Platform

A Python/FastAPI platform starter with a browser dashboard and deployment examples for AWS, Terraform, Docker, Kubernetes, GitHub Actions, Jenkins, SonarQube, Trivy, Prometheus, and Grafana.

The dashboard and API run locally. CI, scanners, AWS, and Kubernetes are integration templates; they do not run until their credentials/services are configured. The dashboard deliberately reports SonarQube and Trivy as not connected instead of displaying invented scan results.

## Run locally with Python

Requires Python 3.10+ and pip.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m uvicorn backend.main:app --reload
```

Open <http://127.0.0.1:8000>. API documentation is at <http://127.0.0.1:8000/docs>, health at `/api/health`, and Prometheus metrics at `/metrics`.

## Run with Docker

```powershell
docker compose up --build
```

Open <http://127.0.0.1:8000>. For the optional Prometheus/Grafana stack, set a private `GRAFANA_ADMIN_PASSWORD` in your environment before starting:

```powershell
$env:GRAFANA_ADMIN_PASSWORD = "choose-a-private-password"
docker compose --profile observability up --build
```

Prometheus is at <http://127.0.0.1:9090>; Grafana is at <http://127.0.0.1:3000> (`admin` and the password you set).

## CI and security integrations

- GitHub Actions runs tests and a Trivy filesystem scan on pushes and pull requests. SonarQube runs when repository variable `SONAR_HOST_URL` and secret `SONAR_TOKEN` are configured.
- Jenkins uses the `Jenkinsfile`. Configure a Linux agent with Python/pip, Docker CLI access to a daemon, a SonarQube installation named `sonarqube`, and a SonarScanner tool named `SonarScanner` to enable those stages.
- Trivy and SonarQube need to be installed/configured in CI; the local dashboard does not claim that a scan has run.

## Kubernetes

Build and publish the image to a registry accessible by your cluster, update the image in `k8s/deployment.yaml`, then deploy:

```powershell
kubectl apply -f k8s/deployment.yaml
kubectl port-forward service/semiconductor-devsecops 8000:80
```

The dashboard is then available at <http://127.0.0.1:8000>.

## AWS ECR with Terraform (optional)

Terraform provisions only an ECR repository with immutable tags, encryption, scan-on-push, and a lifecycle policy. It does not create an EKS cluster, networking, or other hosting resources. ECR storage and AWS scanning may incur charges.

```powershell
cd terraform
terraform init
terraform plan
# Review the plan and AWS costs before applying.
terraform apply
```

Use AWS CLI credentials/profile configuration before Terraform; do not put credentials in this repository. Destroy the repository when finished if it is no longer needed:

```powershell
terraform destroy
```
