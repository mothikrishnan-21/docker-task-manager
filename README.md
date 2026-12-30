
# Docker Task Manager

A simple task manager built using Python Flask and SQLite, containerized with Docker.

## Features
- Add, complete, undo, and delete tasks
- SQLite database stored in a persistent Docker volume
- Docker bridge network
- Docker Compose configuration
- Health endpoint at `/health`

## Run locally with Docker Compose

1. Install and start Docker Desktop.
2. Run the following command:

   ```bash
   docker compose up --build -d
   ```

3. Open http://localhost:5000
4. Check application health at http://localhost:5000/health
5. Stop the application:

   ```bash
   docker compose down
   ```

The named volume `task_data` keeps tasks when the container is recreated.

## Docker Hub Image

Docker Hub Repository:

https://hub.docker.com/r/mothikrish1810/docker-task-manager

Pull the image:

```bash
docker pull mothikrish1810/docker-task-manager:1.0
```

Run the published image:

```bash
docker run -d --name task-manager -p 5000:5000 -v task_data:/data mothikrish1810/docker-task-manager:1.0
```

## Build and Publish

```bash
docker login
docker build -t mothikrish1810/docker-task-manager:1.0 .
docker push mothikrish1810/docker-task-manager:1.0
```

## Technologies Used

Python, Flask, SQLite, Docker, Docker Compose, Docker Hub, Git and GitHub.
