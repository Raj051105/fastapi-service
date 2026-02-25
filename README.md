# fastapi-agent-service

A simple fastapi service that can easily be extended upon, to add agentic functionalities

## Development & DORA Metrics

We use a structured workflow to support DORA metrics tracking.
See [CONTRIBUTING.md](CONTRIBUTING.md) for details on:
*   Standard branching strategy (Main, Staging, Feature branches).
*   CI/CD pipelines for testing and deployment simulation.
*   How to trigger releases.

## How to run

### Locally
1. Install dependencies: `pip install -r requirements.txt`
2. Run with uvicorn: `uvicorn app.main:app --reload`


### Docker
1. Build: `docker build -t fastapi-agent-service .`
2. Run: `docker run -p 8000:8000 fastapi-agent-service`


## Testing Health
Once running, you can verify the service is up:
```bash
curl http://localhost:8000/api/v1/health
```

## CI/CD

This project includes a GitHub Actions workflow in `.github/workflows/ci.yml` that performs:
- **Linting**: Uses `ruff` to check for style and common errors.
- **Type Checking**: Uses `mypy` to verify static types.
- **Testing**: Runs unit tests with `pytest`.
- **Docker Build**: Automatically builds the Docker image if the `Dockerfile` is present.
