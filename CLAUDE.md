# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**capixa-solver** is a FastAPI-based CAPTCHA solving service that uses the NopeCHA API. The service is designed to run in Docker containers with Redis for caching/queue management.

## Architecture

- **Framework**: FastAPI with Uvicorn server
- **CAPTCHA Solver**: NopeCHA API integration
- **Cache/Queue**: Redis
- **Browser Automation**: Playwright (Python) - base image includes Playwright dependencies
- **Deployment**: Docker + Docker Compose, with Kubernetes/Helm configurations prepared

## Environment Configuration

Create a `.env` file based on `.env.example`:
- `NOPECHA_API_KEY`: Your NopeCHA API key (required)
- `REDIS_URL`: Redis connection URL (default: `redis://redis:6379`)

## Development Commands

### Local Development
```bash
# Install dependencies
pip install -r requirements.txt

# Run the API locally (ensure Redis is running)
uvicorn src.app:app --reload --host 0.0.0.0 --port 8000
```

### Docker Development
```bash
# Build and start all services (API + Redis)
docker-compose up --build

# Start services in detached mode
docker-compose up -d

# View logs
docker-compose logs -f api

# Stop services
docker-compose down
```

### Testing
```bash
# Run load tests with Locust
locust -f tests/locustfile.py --host=http://localhost:8000
```

## Project Structure

- `src/` - Main application source code
  - `app.py` - FastAPI application entry point (to be created)
- `tests/` - Test files
- `k8s/helm/` - Kubernetes Helm chart configurations
- `Dockerfile` - Uses Playwright Python base image for browser automation
- `docker-compose.yml` - Local development orchestration
- `requirements.txt` - Python dependencies

## Key Dependencies

- **fastapi** (0.115.0): Web framework
- **uvicorn** (0.30.6): ASGI server
- **nopecha** (0.5.3): CAPTCHA solving API client
- **redis** (5.0.8): Redis client for caching/queuing
- **locust** (2.31.0): Load testing framework
- **playwright**: Browser automation (from base Docker image)

## NopeCHA Integration

NopeCHA provides API bindings for solving various CAPTCHA types. The library supports:

### Supported HTTP Libraries
- **requests** (sync) - recommended for simple use cases
- **aiohttp** (async)
- **httpx** (sync & async)
- **urllib** (sync, built-in but not recommended)

### Common CAPTCHA Types
- hCaptcha
- reCAPTCHA
- Image recognition tasks

### API Client Usage Examples

**Synchronous (requests)**:
```python
from nopecha.api.requests import RequestsAPIClient

api = RequestsAPIClient("YOUR_API_KEY")
solution = api.solve_hcaptcha(
    "b4c45857-0e23-48e6-9017-e28fff99ffb2",
    "https://nopecha.com/demo/hcaptcha#easy"
)
token = solution["data"]
```

**Asynchronous (httpx)**:
```python
from nopecha.api.httpx import AsyncHTTPXAPIClient

api = AsyncHTTPXAPIClient("YOUR_API_KEY")
solution = await api.solve_hcaptcha(
    "b4c45857-0e23-48e6-9017-e28fff99ffb2",
    "https://nopecha.com/demo/hcaptcha#easy"
)
token = solution["data"]
```

**Image Recognition**:
```python
clicks = api.recognize_hcaptcha(
    'Please click each image containing a cat-shaped cookie.',
    [f"https://nopecha.com/image/demo/hcaptcha/{i}.png" for i in range(9)]
)
```

**Check Balance**:
```python
balance = api.status()
```

### Extension Builder (for Browser Automation)
```python
from nopecha.extension import build_chromium

# Download and configure extension
output = build_chromium({"key": "YOUR_API_KEY"})

# Use with undetected_chromedriver
import undetected_chromedriver as uc
options = uc.ChromeOptions()
options.add_argument(f"load-extension={output}")
```

## Deployment Notes

- The application exposes port 8000
- Docker image based on `mcr.microsoft.com/playwright/python:v1.47.0-jammy` to support browser-based CAPTCHA solving
- Redis service runs on alpine image for lightweight deployment
- Helm templates available in `k8s/helm/templates/` for Kubernetes deployments
