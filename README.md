# Docker Task Manager

A small task manager built with Python Flask and SQLite, containerized with Docker.

## Features
- Add, complete, undo, and delete tasks
- SQLite database stored in a named Docker volume
- Docker bridge network
- Docker Compose configuration
- Health endpoint at `/health`

## Run locally with Docker Compose
1. Install and start Docker Desktop.
2. In this folder, run:
   ```bash
   docker compose up --build -d
   ```
3. Open http://localhost:5000
4. Check health: http://localhost:5000/health
5. Stop: `docker compose down`

The named volume `task_data` keeps tasks when the container is recreated. To remove the volume and all saved tasks, run `docker compose down -v`.

## Build and publish to Docker Hub
Replace `YOUR_DOCKERHUB_USERNAME` with your Docker Hub username:
```bash
docker login
docker build -t YOUR_DOCKERHUB_USERNAME/docker-task-manager:1.0 .
docker push YOUR_DOCKERHUB_USERNAME/docker-task-manager:1.0
```

Run the published image:
```bash
docker run -d --name task-manager -p 5000:5000 -v task_data:/data YOUR_DOCKERHUB_USERNAME/docker-task-manager:1.0
```

## Technologies
Python, Flask, SQLite, Docker, Docker Compose, Docker Hub, Git, GitHub.
