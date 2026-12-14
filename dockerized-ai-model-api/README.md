# Dockerized AI Model API

A hands-on ML deployment project: train a scikit-learn Iris classifier, serve predictions with FastAPI, and run it in Docker or Docker Compose.

## What you will learn
- Build a Docker image for a Python API.
- Package dependencies and a trained model.
- Expose REST endpoints from a container.
- Use Docker Compose, port mapping, restart policies, and health checks.
- Validate requests and test API endpoints.

## Architecture
Client -> HTTP port 8000 -> FastAPI container -> scikit-learn model -> Iris species prediction.

## Run with Docker Compose
From this directory, run:

    docker compose up --build

Open http://localhost:8000/docs for interactive API documentation.

Check service health:

    curl http://localhost:8000/health

Make a prediction:

    curl -X POST http://localhost:8000/predict -H "Content-Type: application/json" -d '{"sepal_length":5.1,"sepal_width":3.5,"petal_length":1.4,"petal_width":0.2}'

Stop the service:

    docker compose down

## Run locally
Requires Python 3.11 or newer.

    python -m venv .venv
    # Windows: .venv\Scripts\activate
    # macOS/Linux: source .venv/bin/activate
    pip install -r requirements.txt
    python train_model.py
    uvicorn app.main:app --reload

## Run tests

    pytest -q

## Endpoints
| Method | Path | Purpose |
|---|---|---|
| GET | / | Service information |
| GET | /health | Model health |
| POST | /predict | Predict Iris species |

## Project structure
    dockerized-ai-model-api/
    ├── app/main.py
    ├── tests/test_api.py
    ├── Dockerfile
    ├── compose.yaml
    ├── requirements.txt
    └── train_model.py

## Production improvements
This is a learning project using the public Iris dataset, not a production decision system. For production, add authentication, logging, monitoring, model versioning, and resource limits. The Docker image trains and stores the model during its build.


## CI/CD with GitHub Actions and Docker Hub

The workflow at `.github/workflows/docker-ai-api.yml` runs when files in this project change:

1. Installs Python dependencies.
2. Trains the Iris model.
3. Runs the API tests.
4. Builds the Docker image after tests pass.
5. Publishes the image to Docker Hub on pushes to `master`, if Docker Hub credentials are configured.

### Enable Docker Hub publishing

1. Create a Docker Hub account and a personal access token in Docker Hub.
2. Open this GitHub repository's **Settings → Secrets and variables → Actions**.
3. Add these repository secrets:
   - `DOCKERHUB_USERNAME`: your Docker Hub username.
   - `DOCKERHUB_TOKEN`: your Docker Hub access token (not your account password).
4. Push a change to the `dockerized-ai-model-api/` folder on `master`.

After the workflow succeeds, the image is published as:

- `YOUR_DOCKERHUB_USERNAME/dockerized-ai-model-api:latest`
- `YOUR_DOCKERHUB_USERNAME/dockerized-ai-model-api:COMMIT_SHA`

Without these secrets, GitHub Actions still runs tests and builds the image, but skips publishing. Never commit Docker Hub credentials to source code.
