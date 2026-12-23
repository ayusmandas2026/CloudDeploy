# CloudDeploy — Containerized CI/CD Deployment Platform

CloudDeploy is a containerized FastAPI application with an automated CI/CD workflow that builds, tests, publishes, and deploys application updates.

The project demonstrates automated testing, Docker image publishing, cloud deployment, health monitoring, and periodic deployment updates using AWS EC2.

## Architecture

CloudDeploy uses GitHub Actions for continuous integration and Docker image publishing. An AWS EC2 instance periodically checks GitHub Container Registry (GHCR) for updated images and deploys them.

```mermaid
flowchart TD
    A["Developer pushes code"] --> B["GitHub Repository"]
    B --> C["GitHub Actions"]
    C --> D["Run automated tests"]
    D --> E["Build Docker image"]
    E --> F["Publish image to GHCR"]
    F --> G["AWS EC2 systemd timer"]
    G --> H["Check for newer image"]
    H --> I["Update Docker container"]
    I --> J["FastAPI application"]
    J --> K["Public REST API"]
    J --> L["Health and version endpoints"]
```

**Deployment model:** GitHub Actions builds and publishes the image. The EC2 instance checks for updates periodically; it does not receive a direct SSH deployment trigger from GitHub Actions.

## Tech Stack

- **Backend:** Python, FastAPI
- **Testing:** Pytest, HTTPX
- **Containerization:** Docker
- **CI/CD:** GitHub Actions
- **Container Registry:** GitHub Container Registry (GHCR)
- **Cloud Infrastructure:** AWS EC2
- **Deployment Automation:** Bash, systemd timer
- **Version Control:** Git, GitHub

## Features

- REST API with health and version endpoints
- Automated tests executed through GitHub Actions
- Docker image build and publishing to GHCR
- Containerized deployment on AWS EC2
- Periodic image checks and automated application updates
- Previous-container preservation during updates to support rollback
- Health-check endpoint for basic service verification

## API Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Application information and running status |
| `/health` | Health check |
| `/version` | Application version information |
| `/docs` | Interactive FastAPI documentation |

## CI/CD Workflow

1. Code changes are pushed to the GitHub repository.
2. GitHub Actions installs dependencies and runs automated tests.
3. The workflow builds a Docker image and publishes it to GHCR.
4. An AWS EC2 systemd timer periodically checks for a newer image.
5. When a new image is detected, the deployment script updates the running container.

**Note:** The EC2 instance currently checks the registry periodically; GitHub Actions does not directly initiate deployment over SSH.

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/ayusmandas2026/CloudDeploy.git
cd CloudDeploy
```

### 2. Install dependencies

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**Linux/macOS**
```bash
source .venv/bin/activate
```

Install the required packages:

```bash
pip install -r requirements-dev.txt
```

### 3. Start the application

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### 4. Open the endpoints

- Application: http://127.0.0.1:8000/
- Health check: http://127.0.0.1:8000/health
- Version: http://127.0.0.1:8000/version
- API documentation: http://127.0.0.1:8000/docs

### 5. Lint and run tests

```bash
ruff check .
pytest -v
```

## Deployment Verification

After deployment, verify that the application responds correctly:

```bash
curl http://localhost/health
curl http://localhost/version
```

Expected health-check response:

```json
{"status":"healthy"}
```

The version endpoint reports the deployed application version.

## Repository Structure

```text
CloudDeploy/
├── .github/
│   └── workflows/
├── app/
├── tests/
├── Dockerfile
├── .dockerignore
├── pyproject.toml
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Project Evidence

The following links demonstrate the CI/CD workflow, container image publishing, and live deployment.

- **CI/CD Pipeline:** [GitHub Actions](https://github.com/ayusmandas2026/CloudDeploy/actions)
- **Docker Image Registry:** [GitHub Container Registry (GHCR)](https://github.com/ayusmandas2026/CloudDeploy/pkgs/container/clouddeploy)
- **Live Application:** [CloudDeploy API](http://43.204.232.40/)
- **Health Check:** [API Health Endpoint](http://43.204.232.40/health)
- **API Documentation:** [Interactive Swagger UI](http://43.204.232.40/docs)

### Verified Capabilities

- Automated application testing through GitHub Actions
- Docker image build and publishing to GHCR
- Containerized deployment on AWS EC2
- Periodic image updates using a systemd timer
- Health and version endpoints for deployment verification

## Future Improvements

- HTTPS with a domain and TLS certificate
- Deployment notifications and improved observability
- Automated rollback based on health-check failures
- Infrastructure provisioning using Terraform
- More comprehensive integration tests

## Author

**ayusmandas2026**

GitHub: [@ayusmandas2026](https://github.com/ayusmandas2026)

---

*Educational DevOps project demonstrating containerization, CI/CD automation, container registry integration, and cloud deployment.*
