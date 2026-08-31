# Test-Docker

A small, clean **Python + Docker learning scaffold**. It contains a minimal
[Flask](https://flask.palletsprojects.com/) web app, a real
[pytest](https://docs.pytest.org/) test suite, and a Docker setup so you can
practice building images, running containers, and running tests both locally
and inside Docker.

> Note: the file `test.py` in this repo is unrelated to this scaffold and is
> intentionally left untouched. Everything below is self-contained and does
> not use it.

## Project layout

```
.
├── app.py              # Minimal Flask app (health + greet endpoints)
├── test_app.py         # pytest suite for the app
├── requirements.txt    # App + test dependencies (pinned)
├── Dockerfile          # Builds a slim, non-root Python image
├── docker-compose.yml  # Runs the app; also runs tests in a container
└── .dockerignore       # Keeps the build context small
```

## The app

`app.py` exposes two endpoints:

| Method | Path            | Response                                          |
| ------ | --------------- | ------------------------------------------------- |
| GET    | `/health`       | `{"status": "ok", "service": "test-docker"}`      |
| GET    | `/greet/<name>` | `{"message": "Hello, <name>!"}`                   |

---

## Run locally (without Docker)

Create a virtual environment, install dependencies, then run:

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Start the app
python app.py
```

The app listens on <http://localhost:8000>. Try it:

```bash
curl http://localhost:8000/health
# {"service":"test-docker","status":"ok"}

curl http://localhost:8000/greet/Docker
# {"message":"Hello, Docker!"}
```

### Run the tests locally

```bash
pytest -v
```

---

## Run with Docker

Make sure [Docker](https://docs.docker.com/get-docker/) is installed and
running.

### 1. Build the image

```bash
docker build -t test-docker-app .
```

`-t test-docker-app` tags (names) the image. The `.` tells Docker to use the
current directory as the build context.

### 2. Run the container

```bash
docker run --rm -p 8000:8000 test-docker-app
```

- `--rm` removes the container when it stops.
- `-p 8000:8000` maps host port 8000 to the container's port 8000.

Now hit the endpoint from your host:

```bash
curl http://localhost:8000/health
```

Stop the container with `Ctrl+C`.

### 3. Run the tests inside Docker

You can run the test suite using the same image:

```bash
docker run --rm test-docker-app python -m pytest -v
```

---

## Run with Docker Compose

Compose lets you build and run everything with one command.

### Start the web app

```bash
docker compose up --build
```

Then visit <http://localhost:8000/health>. Press `Ctrl+C` to stop, and clean
up with:

```bash
docker compose down
```

### Run the tests via Compose

A dedicated `tests` service runs pytest in a container:

```bash
docker compose run --rm tests
```

---

## What this scaffold demonstrates

- **Slim base image** (`python:3.11-slim`) for a smaller footprint.
- **Layer caching**: dependencies are installed before copying source, so
  editing `app.py` does not reinstall packages.
- **Non-root user**: the container runs as `appuser`, not `root`.
- **`.dockerignore`**: keeps the build context small and avoids shipping
  unnecessary files.
- **Testable app factory**: `create_app()` makes the app easy to unit test.

Happy learning! 🐳
